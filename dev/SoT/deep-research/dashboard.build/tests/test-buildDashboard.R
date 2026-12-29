# Tests of buildDashboard(), which writes the data file of the dashboard of the ariadneX database.
#
#   ARIADNEX=<db> Rscript -e 'testthat::test_file("tests/test-buildDashboard.R")'
#
# <db> is the folder of the database, which holds crossBase.R. The database is only read: a test that needs a
# broken record breaks it in a copy, in a temporary folder.
ARIADNEX <- Sys.getenv("ARIADNEX")
if (!nzchar(ARIADNEX) || !file.exists(file.path(ARIADNEX, "crossBase.R"))) stop("ARIADNEX must be the folder of the database")
ARIADNEX <- normalizePath(ARIADNEX)
source(file.path(ARIADNEX, "crossBase.R"))
source(file.path("..", "buildDashboard.R"))

# The files under a folder with their size and their modification time.
listTree <- function(root) {
  FILES <- list.files(root, recursive = TRUE, all.files = TRUE)
  data.table(file = FILES, file.info(file.path(root, FILES))[, c("size", "mtime")])
}
# The name and the data of a data file as it is written: every array is a list and every null is NULL.
readData <- function(path) {
  Line <- readLines(path, warn = FALSE, encoding = "UTF-8")
  AUX <- regmatches(Line, regexec('^receive[(]"([^"]*)",(.*)[)];$', Line))[[1L]]
  list(name = AUX[[2L]], data = jsonlite::fromJSON(AUX[[3L]], simplifyVector = FALSE))
}
# A table of a data file as crossBase() gives it, by what the file says of each column. A cell of several values
# is a list, also of one or of none, and any other cell is one value or null.
readTable <- function(table) {
  COLS <- lapply(seq_along(table$columns), function(j) {
    Column <- table$columns[[j]]
    LIST <- lapply(table$rows, `[[`, j)
    if (!all(vapply(LIST, is.list, TRUE) == Column$many)) stop("the cells of ", Column$name, " are not what the column says of them")
    if (Column$many) return(lapply(LIST, function(x) as.character(unlist(x))))
    AUX <- switch(Column$kind, flag = NA, count = NA_integer_, key = , page = , url = , text = NA_character_, stop("unrecognized kind: ", Column$kind))
    vapply(LIST, function(x) if (is.null(x)) AUX else x, AUX)
  })
  setNames(COLS, vapply(table$columns, function(x) x$name, ""))
}
# The declaration of a column of a table of a data file.
findColumn <- function(data, table, name) Filter(function(x) x$name == name, data$tables[[table]]$columns)[[1L]]
# A copy of the collections of the database in a new temporary folder.
copyBase <- function() {
  Root <- tempfile("ariadneX.")
  dir.create(Root)
  file.copy(file.path(ARIADNEX, names(KEYS)), Root, recursive = TRUE)
  Root
}
# Rewrites a record of a copy with one of its fields changed.
changeRecord <- function(root, collection, key, field, value) {
  FILE <- file.path(root, collection, paste0(key, ".json"))
  LIST <- jsonlite::fromJSON(FILE, simplifyVector = FALSE)
  LIST[[field]] <- value
  writeLines(jsonlite::toJSON(LIST, auto_unbox = TRUE, null = "null", pretty = TRUE), FILE)
}

Before <- listTree(ARIADNEX)
DIR <- tempfile("dashboard.")
dir.create(DIR)
PATH <- buildDashboard(root = ARIADNEX, notes = setNames(list(), character()), path = file.path(DIR, "ariadneX.js"))
Base <- crossBase(ARIADNEX)
Data <- readData(PATH)$data

test_that("the file is one line that ends in LF and calls receive() with the name of the file", {
  expect_identical(PATH, file.path(DIR, "ariadneX.js"))
  expect_identical(list.files(DIR, all.files = TRUE, no.. = TRUE), "ariadneX.js")
  Bytes <- readBin(PATH, "raw", file.size(PATH))
  expect_identical(which(Bytes == as.raw(0x0a)), length(Bytes))
  expect_false(as.raw(0x0d) %in% Bytes)
  expect_identical(rawToChar(Bytes[1:20]), 'receive("ariadneX",{')
  expect_identical(readData(PATH)$name, "ariadneX")
  expect_identical(names(Data), c("tables", "records", "names", "fields", "pages", "marked", "notes"))
})

test_that("every record is in the file as its JSON has it", {
  expect_identical(names(Data$records), names(KEYS))
  Count <- 0L
  for (Collection in names(KEYS)) {
    FILES <- list.files(file.path(ARIADNEX, Collection), pattern = "\\.json$", full.names = TRUE)
    expect_setequal(names(Data$records[[Collection]]), sub("\\.json$", "", basename(FILES)))
    for (FILE in FILES) {
      Key <- sub("\\.json$", "", basename(FILE))
      if (!identical(Data$records[[Collection]][[Key]], jsonlite::fromJSON(FILE, simplifyVector = FALSE))) fail(paste(Collection, Key, "differs from its JSON"))
      Count <- Count + 1L
    }
  }
  expect_identical(Count, length(list.files(file.path(ARIADNEX, names(KEYS)), pattern = "\\.json$")))
  expect_gt(Count, 800L)
})

test_that("a null, an empty list and a list of one value are written as they are, and the comparison tells a change of each", {
  # The record of the database that has the three: no format, no program and one subject.
  FILE <- file.path(ARIADNEX, "courses", "JHU.EN605633.json")
  Record <- jsonlite::fromJSON(FILE, simplifyVector = FALSE)
  expect_null(Record$format)
  expect_true("format" %in% names(Record))
  expect_identical(Record$programs, list())
  expect_identical(Record$subjects, list("data"))
  Line <- readLines(PATH, warn = FALSE, encoding = "UTF-8")
  Written <- '"JHU.EN605633":{"university":"JHU","course":"EN605633","name":"EN.605.633 Social Media Analytics","subjects":["data"],"programs":[],"level":[],"credits":["3 Credits"],"format":null,'
  expect_true(grepl(Written, Line, fixed = TRUE))
  # The same comparison over a file with one of the three changed has to fail.
  for (Change in list(c('"format":null,', '"format":"",'), c('"programs":[],', '"programs":null,'), c('"subjects":["data"],', '"subjects":"data",'))) {
    Broken <- sub(Written, sub(Change[[1L]], Change[[2L]], Written, fixed = TRUE), Line, fixed = TRUE)
    expect_false(identical(Broken, Line))
    AUX <- jsonlite::fromJSON(sub("[)];$", "", sub('^receive[(]"ariadneX",', "", Broken)), simplifyVector = FALSE)
    expect_false(identical(AUX$records$courses[["JHU.EN605633"]], Record))
  }
  # In its row, the cell without a value is null and the cells of several values are lists.
  Row <- Data$tables$courses$rows[[match("JHU.EN605633", unlist(Data$tables$courses$keys))]]
  names(Row) <- vapply(Data$tables$courses$columns, function(x) x$name, "")
  expect_null(Row$format)
  expect_identical(Row$programs, list())
  expect_identical(Row$subjects, list("data"))
})

test_that("every table is in the file as crossBase() gives it, in the order of the bar", {
  expect_identical(names(Data$tables), c(BAR, setdiff(names(Base$tables), BAR)))
  expect_setequal(names(Data$tables), names(Base$tables))
  for (Name in names(Base$tables)) {
    expect_identical(readTable(Data$tables[[Name]]), lapply(as.list(Base$tables[[Name]]), unname), label = Name)
    expect_length(Data$tables[[Name]]$rows, nrow(Base$tables[[Name]]))
  }
})

test_that("each row of a collection carries the key of its record, and the rows of the other tables none", {
  for (Name in names(Data$tables)) {
    Keys <- unlist(Data$tables[[Name]]$keys)
    if (!Name %in% names(KEYS)) {
      expect_null(Keys, label = Name)
      next
    }
    expect_identical(Keys, do.call(paste, c(unname(readTable(Data$tables[[Name]])[KEYS[[Name]]]), sep = ".")), label = Name)
    expect_setequal(Keys, names(Data$records[[Name]]))
    expect_false(anyDuplicated(Keys) > 0L, label = Name)
  }
})

test_that("each column says what it holds", {
  expectColumn <- function(table, name, kind, collection = NULL, many = FALSE, listed = TRUE) {
    Column <- findColumn(Data, table = table, name = name)
    expect_identical(Column$kind, kind, label = paste(table, name, "kind"))
    expect_identical(Column$collection, collection, label = paste(table, name, "collection"))
    expect_identical(Column$many, many, label = paste(table, name, "many"))
    expect_identical(Column$listed, listed, label = paste(table, name, "listed"))
  }
  # By the class of the column.
  expectColumn("courses", "confirmed", kind = "flag")
  expectColumn("universities", "subjects", kind = "count")
  expectColumn("subjects", "universities", kind = "count")
  # By the name of the column, as DOMAINS says of a field; the key field of a record names the record itself.
  expectColumn("courses", "university", kind = "key", collection = "universities")
  expectColumn("courses", "subjects", kind = "key", collection = "subjects", many = TRUE)
  expectColumn("courses", "programs", kind = "key", collection = "programs", many = TRUE)
  expectColumn("careerSubjects", "career", kind = "key", collection = "careers")
  expectColumn("plans", "career", kind = "key", collection = "careers")
  expectColumn("universities", "university", kind = "text")
  expectColumn("subjects", "subject", kind = "text")
  expectColumn("programs", "program", kind = "text")
  # The key of a page and its address.
  expectColumn("programs", "page", kind = "page")
  expectColumn("works", "pages", kind = "page", many = TRUE)
  expectColumn("sources", "url", kind = "url")
  # What the cross fills with keys.
  expectColumn("courses", "subjectCareers", kind = "key", collection = "careers", many = TRUE)
  expectColumn("courses", "works", kind = "key", collection = "works", many = TRUE)
  expectColumn("works", "courses", kind = "key", collection = "courses", many = TRUE)
  expectColumn("universities", "plans", kind = "key", collection = "careers", many = TRUE)
  # Texts, of one value or of several.
  expectColumn("courses", "name", kind = "text")
  expectColumn("courses", "level", kind = "text", many = TRUE)
  expectColumn("plans", "plans", kind = "text", many = TRUE)
  expectColumn("programs", "route", kind = "text")
  expectColumn("sources", "key", kind = "text")
  # The columns that the list of courses leaves to the view of a course, and no other of any table.
  Aside <- unlist(lapply(names(Data$tables), function(Name) lapply(Data$tables[[Name]]$columns, function(x) if (!x$listed) paste(Name, x$name))))
  expect_identical(Aside, paste("courses", c("course", "page", "own", "url")))
  # A drop-down for keys, flags and texts that repeat.
  Filtered <- function(table, name) findColumn(Data, table = table, name = name)$filtered
  expect_true(all(mapply(Filtered, c("courses", "courses", "courses", "courses", "programs"), c("university", "confirmed", "level", "format", "page"))))
  expect_false(any(mapply(Filtered, c("courses", "subjects", "sources", "subjects", "sources"), c("name", "subject", "key", "courses", "url"))))
  # The section of a program titles a part of the text of the route that names the program.
  expect_identical(findColumn(Data, table = "programs", name = "section")$part, list(table = "routes", column = "programs"))
  expect_identical(sum(vapply(unlist(lapply(Data$tables, function(x) x$columns), recursive = FALSE), function(x) !is.null(x$part), TRUE)), 1L)
})

test_that("every key that a cell holds names a record, and every key of a page has its reference", {
  Pages <- unlist(readTable(Data$tables[[Data$pages$table]])[[Data$pages$column]])
  for (Name in names(Data$tables)) {
    Table <- readTable(Data$tables[[Name]])
    for (Column in Data$tables[[Name]]$columns) {
      AUX <- unlist(Table[[Column$name]])
      AUX <- AUX[!is.na(AUX)]
      if (Column$kind == "key") expect_true(all(AUX %in% names(Data$records[[Column$collection]])), label = paste(Name, Column$name))
      if (Column$kind == "page") expect_true(all(AUX %in% Pages), label = paste(Name, Column$name))
    }
  }
})

test_that("the file says the field that names each collection, what the name of a field holds, the table of the pages and the marked field", {
  expect_identical(Data$names, list(courses = "name", works = "title", universities = "label", subjects = "title", careers = "title", programs = "title", plans = NULL, routes = "title"))
  for (Collection in names(Data$names)) {
    if (is.null(Data$names[[Collection]])) next
    expect_true(all(vapply(Data$records[[Collection]], function(x) is.character(x[[Data$names[[Collection]]]]), TRUE)), label = Collection)
  }
  Key <- function(collection) list(kind = "key", collection = collection)
  expect_mapequal(Data$fields, list(
    university = Key("universities"), subject = Key("subjects"), subjects = Key("subjects"), career = Key("careers"), careers = Key("careers"),
    programs = Key("programs"), page = list(kind = "page"), url = list(kind = "url")
  ))
  expect_identical(Data$pages, list(table = "sources", column = "key"))
  expect_identical(Data$marked, "text")
})

test_that("the notes are written unchanged, and without notes their place is empty", {
  expect_identical(Data$notes, setNames(list(), character()))
  expect_true(endsWith(readLines(PATH, warn = FALSE), '"notes":{}});'))
  Notes <- list(lang = "en", text = list(confirmed = "A current distance section", own = NULL), order = I("confirmed"))
  Other <- readData(buildDashboard(root = ARIADNEX, notes = Notes, path = file.path(DIR, "other.js")))
  expect_identical(Other$name, "other")
  expect_identical(Other$data$notes, list(lang = "en", text = list(confirmed = "A current distance section", own = NULL), order = list("confirmed")))
  expect_identical(Other$data[names(Other$data) != "notes"], Data[names(Data) != "notes"])
  unlink(file.path(DIR, "other.js"))
})

test_that("an argument that the function cannot take stops it with its message and writes nothing", {
  Notes <- setNames(list(), character())
  expect_error(buildDashboard(root = file.path(DIR, "nothing"), notes = Notes, path = file.path(DIR, "new.js")), "root must be the folder of the database")
  expect_error(buildDashboard(root = c(ARIADNEX, ARIADNEX), notes = Notes, path = file.path(DIR, "new.js")), "root must be the folder of the database")
  expect_error(buildDashboard(root = ARIADNEX, notes = "confirmed", path = file.path(DIR, "new.js")), "notes must be a list")
  expect_error(buildDashboard(root = ARIADNEX, notes = Notes, path = file.path(DIR, "new.json")), "path must be one file with the extension .js in a folder that exists")
  expect_error(buildDashboard(root = ARIADNEX, notes = Notes, path = file.path(DIR, "nothing", "new.js")), "path must be one file with the extension .js in a folder that exists")
  expect_error(buildDashboard(root = ARIADNEX, notes = Notes, path = file.path(DIR, ".js")), "path must be one file with the extension .js in a folder that exists")
  expect_identical(list.files(DIR, all.files = TRUE, no.. = TRUE), "ariadneX.js")
})

test_that("a record that breaks a rule stops the run naming it and leaves the file that was there as it was", {
  Root <- copyBase()
  Out <- tempfile("out.")
  dir.create(Out)
  on.exit(unlink(c(Root, Out), recursive = TRUE), add = TRUE)
  FILE <- buildDashboard(root = Root, notes = setNames(list(), character()), path = file.path(Out, "ariadneX.js"))
  Written <- readBin(FILE, "raw", file.size(FILE))
  # A copy of the database gives the file of the database.
  expect_identical(Written, readBin(PATH, "raw", file.size(PATH)))
  expectRefusal <- function(message) {
    expect_error(buildDashboard(root = Root, notes = setNames(list(), character()), path = FILE), message)
    expect_identical(readBin(FILE, "raw", file.size(FILE)), Written)
    # Neither another file nor the one beside the destination where the new one is written.
    expect_identical(list.files(Out, all.files = TRUE, no.. = TRUE), "ariadneX.js")
  }
  # A rule of this function: the section of a program is the title of a part of the text of its route.
  Program <- "Harvard.harvard-extension-school-course-registration"
  Record <- jsonlite::fromJSON(file.path(Root, "programs", paste0(Program, ".json")), simplifyVector = FALSE)
  changeRecord(Root, collection = "programs", key = Program, field = "section", value = "Harvard Extension")
  expectRefusal(paste0("programs/", Program, ".json: section is not the title of one part of the text of one record of routes"))
  changeRecord(Root, collection = "programs", key = Program, field = "section", value = Record$section)
  # A rule of the database, which crossBase() checks: a field named subjects holds keys of subjects.
  changeRecord(Root, collection = "courses", key = "JHU.EN605633", field = "subjects", value = list("nothing"))
  expectRefusal("no record of subject nothing, named by JHU.EN605633")
  changeRecord(Root, collection = "courses", key = "JHU.EN605633", field = "subjects", value = list("data"))
  # A collection whose records carry two of the fields that name a record.
  for (Career in names(Data$records$careers)) changeRecord(Root, collection = "careers", key = Career, field = "label", value = Career)
  expectRefusal("the records of careers carry more than one field that names them: label, title")
})

test_that("the database is only read", {
  expect_identical(listTree(ARIADNEX), Before)
})

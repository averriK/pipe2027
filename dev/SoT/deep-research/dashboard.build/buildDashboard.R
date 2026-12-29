# Writes the data file of the dashboard of the ariadneX database.
#
# buildDashboard(root, notes, path) takes the folder of the database, the notes of the fields and the file to write,
# and returns that file. crossBase.R must be sourced first: its crossBase() reads, checks and crosses the records,
# and its KEYS and DOMAINS say how a record is named and which collection a field refers to.
#
# The file says what the page of the dashboard draws and cannot deduce: the tables in the order of its bar, what
# each of their columns holds, the key of the record of each row, the field that names the records of each
# collection and what the name of a field says that it holds. The records are written whole and the notes unchanged.
# It is one line, receive("<name>",<data>); with LF, where <name> is the name of the file without its extension: a
# browser reads it from disk and from a site alike. It is written beside its destination and takes its name when it
# is complete, so a failure leaves the file that was there.

# The tables that the bar of the dashboard lists first, in its order; the others follow in the order of crossBase().
BAR <- c("subjects", "careers", "universities", "programs", "courses", "works", "sources")
# The columns that the list of a table leaves to the view of a record.
ASIDE <- list(courses = c("course", "page", "own", "url"))
# The fields that name a record on the page; a collection has at most one of them.
NAMES <- c("label", "title", "name")
# The field that holds the key of a page and the one that holds its address.
PAGE <- "page"
URL <- "url"
# The table of the references of the pages and its column of their keys. Its texts carry no marks.
SOURCES <- list(table = "sources", column = "key")
# The field whose lines carry the marks of a line: "- " opens an item of a list and "**...**" opens a line in bold.
MARKED <- "text"
# The columns that the cross fills with keys of records and that the rule of DOMAINS does not reach by their name.
CROSSED <- c(courses.subjectCareers = "careers", courses.works = "works", works.courses = "courses", universities.plans = "careers")
# The column that holds the title of a part of a text: the section of a program is a line in bold of the text of
# its route, and the table of the routes says in its column programs which programs are of each one.
PART <- list(table = "programs", column = "section", of = "routes", by = "programs")

buildDashboard <- function(root, notes, path) {
  if (!is.character(root) || length(root) != 1L || is.na(root) || !dir.exists(root)) stop("root must be the folder of the database")
  if (!is.list(notes)) stop("notes must be a list")
  if (!is.character(path) || length(path) != 1L || is.na(path) || !grepl("[^/]\\.js$", path) || !dir.exists(dirname(path))) {
    stop("path must be one file with the extension .js in a folder that exists")
  }
  Base <- crossBase(root)
  Keys <- lapply(setNames(nm = names(KEYS)), function(Name) Base$tables[[Name]][, do.call(paste, c(.SD, sep = ".")), .SDcols = KEYS[[Name]]])

  # What the name of a field says that it holds, in the singular or in the plural as in crossBase(): the keys of
  # the records of a collection, the key of a page or the address of a page. NULL when the name says nothing.
  describeField <- function(name) {
    isNamed <- function(field) name == field | name == paste0(field, "s")
    if (isNamed(PAGE)) return(list(kind = "page"))
    if (name == URL) return(list(kind = "url"))
    Field <- names(DOMAINS)[isNamed(names(DOMAINS))]
    if (length(Field) == 1L) return(list(kind = "key", collection = DOMAINS[[Field]]))
    NULL
  }
  # What the cells of a column hold: a flag, a count or texts, and of these what the cross or the name says.
  describeCells <- function(table, name, values) {
    if (is.logical(values)) return(list(kind = "flag"))
    if (is.integer(values)) return(list(kind = "count"))
    if (!is.character(values) && !(is.list(values) && all(vapply(values, is.character, TRUE)))) {
      stop("table ", table, ": the dashboard does not read a column of the class of ", name, call. = FALSE)
    }
    Crossed <- paste(table, name, sep = ".")
    if (Crossed %in% names(CROSSED)) return(list(kind = "key", collection = CROSSED[[Crossed]]))
    # The key field of a record names the record itself, not another one.
    if (name %in% names(DOMAINS) && DOMAINS[[name]] == table) return(list(kind = "text"))
    describeField(name) %||% list(kind = "text")
  }
  # A column as the page reads it. kind is flag, count, key (with its collection), page, url or text; many says
  # that a cell holds several values, listed that the list of the table shows the column, and filtered that the
  # list has a drop-down of its values: a column of keys or of flags, and a text that repeats.
  describeColumn <- function(table, name) {
    Values <- Base$tables[[table]][[name]]
    Cells <- describeCells(table = table, name = name, values = Values)
    AUX <- unlist(Values)
    OUT <- c(list(name = name), Cells, list(
      many = is.list(Values), listed = !name %in% ASIDE[[table]],
      filtered = Cells$kind %in% c("key", "flag", "page") || Cells$kind == "text" && anyDuplicated(AUX[!is.na(AUX)]) > 0L
    ))
    if (table == PART$table && name == PART$column) OUT$part <- list(table = PART$of, column = PART$by)
    OUT
  }
  # A table as the page reads it: its columns, its rows as lists of cells and the key of the record of each row.
  # A cell of several values is a list, also when it holds one or none; a cell without a value is NULL.
  describeTable <- function(table) {
    DT <- Base$tables[[table]]
    list(
      columns = lapply(names(DT), describeColumn, table = table),
      rows = lapply(seq_len(nrow(DT)), function(i) unname(lapply(DT, function(x) {
        if (is.list(x)) return(as.list(x[[i]]))
        if (is.na(x[[i]])) return(NULL)
        x[[i]]
      }))),
      keys = if (table %in% names(KEYS)) I(Keys[[table]])
    )
  }

  # The title of each part of the text of a record: the lines that "**...**" opens.
  listTitles <- function(record) {
    AUX <- unlist(record[[MARKED]])
    AUX <- regmatches(AUX, regexpr("^\\*\\*[^*]+\\*\\*", AUX))
    substr(AUX, 3L, nchar(AUX) - 2L)
  }
  DT <- Base$tables[[PART$table]]
  for (i in which(!is.na(DT[[PART$column]]))) {
    Key <- Keys[[PART$table]][[i]]
    AUX <- Keys[[PART$of]][vapply(Base$tables[[PART$of]][[PART$by]], function(x) Key %chin% x, TRUE)]
    if (length(AUX) != 1L || sum(listTitles(Base$records[[PART$of]][[AUX]]) == DT[[PART$column]][[i]]) != 1L) {
      stop(PART$table, "/", Key, ".json: ", PART$column, " is not the title of one part of the text of one record of ", PART$of, call. = FALSE)
    }
  }

  Names <- lapply(setNames(nm = names(Base$records)), function(Collection) {
    AUX <- NAMES[vapply(NAMES, function(Field) all(vapply(Base$records[[Collection]], function(x) is.character(x[[Field]]), TRUE)), TRUE)]
    if (length(AUX) > 1L) stop("the records of ", Collection, " carry more than one field that names them: ", toString(AUX), call. = FALSE)
    if (length(AUX) == 1L) AUX
  })
  # The fields of the records by their name, at any depth, without the key field that names the record itself.
  listFields <- function(x) if (is.list(x)) c(names(x), unlist(lapply(x, listFields)))
  Fields <- unique(unlist(lapply(names(Base$records), function(Collection) {
    lapply(Base$records[[Collection]], function(x) c(setdiff(names(x), names(DOMAINS)[DOMAINS == Collection]), unlist(lapply(x, listFields))))
  })))
  Fields <- Filter(Negate(is.null), lapply(setNames(nm = Fields), describeField))

  Data <- list(
    tables = lapply(setNames(nm = c(intersect(BAR, names(Base$tables)), setdiff(names(Base$tables), BAR))), describeTable),
    records = Base$records, names = Names, fields = Fields, pages = SOURCES, marked = MARKED, notes = notes
  )
  Line <- paste0(
    "receive(", jsonlite::toJSON(sub("\\.js$", "", basename(path)), auto_unbox = TRUE), ",",
    jsonlite::toJSON(Data, auto_unbox = TRUE, null = "null", na = "null", digits = NA), ");\n"
  )
  Work <- tempfile(pattern = paste0(".", basename(path), "."), tmpdir = dirname(path))
  on.exit(unlink(Work), add = TRUE)
  writeBin(charToRaw(enc2utf8(Line)), Work)
  Failure <- tryCatch(if (!file.rename(Work, path)) "the rename failed", warning = conditionMessage)
  if (!is.null(Failure)) stop("could not write ", path, ": ", Failure)
  invisible(path)
}

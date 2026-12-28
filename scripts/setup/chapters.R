# The callers of _book/ and the chapter and bibliography lists of the book
# masters, written from the registry of params.yml, the courses of _local/courses.tsv,
# the books of _local/books.tsv and the files of _chapters/. Quarto builds the navigation of a book from its
# unexecuted sources, so a chapter gets its sidebar entry only from its own
# file with a static heading, listed by each master that carries it. Run from
# the project root after a change of params.book, of courses.tsv, of books.tsv,
# of the topics of a fragment or of the universities a file cites:
#
#   Rscript scripts/setup/chapters.R
#
# A chapter that the registry lists with sections is composed when it renders:
# its caller holds its heading and the call of scripts/setup/book.R. A chapter
# without sections is the page of a subject and its caller is the whole page:
# its heading, the table of its courses in the order of courses.tsv, the
# bibliography of the subject when books.tsv lists books for it and, for each
# course, a section with its name, its university with the address of its page
# and the include of its fragment _chapters/<chapter>.<university>.<course>.md,
# which holds no heading. books.tsv has one row for each book of a subject and
# page that lists it: the work, its reference and, as evidence, the key of the
# page and the text the page prints. The bibliography prints each work once, in
# the order of books.tsv, with the citation of every page that lists it.
#
# A cover includes the summary of its book, _book/summary.<alias>.md: one row
# for each subject of the book, with the universities and the courses that
# courses.tsv lists in it, the courses whose fragment lists topics and the books
# of its bibliography, and a last row for the whole book.
#
# A cover also includes the rankings of its book, _book/rankings.<alias>.md:
# one row for each university the book cites, with its place in each table of
# _local/rankings.tsv that lists the book, the tables of every book first and then
# those of its discipline, in the order of rankings.tsv.
#
# A master keeps the entries it lists outside the registry (its cover before
# the chapters and its references page after them) and the bibliographies that
# belong to no university. It takes its chapters from the registry, in that
# order: a chapter without a part is an entry of its own and consecutive
# chapters of one part share its entry. It takes bib/<university>.bib for each
# university whose keys the blocks of its chapters cite.
base::library(package = "data.table", character.only = TRUE)
root <- normalizePath(here::here())
Book <- yaml::read_yaml(file.path(root, "params.yml"))$params$book
Universities <- rbindlist(Book$universities)
# A citation key is the key of its university, the year and letters.
PREFIX <- "(?<=@)[A-Za-z]+(?=[0-9]{4})"

Blocks <- data.table(file = list.files(file.path(root, "_chapters"), pattern = "\\.md$"))
Blocks[, chapter := tstrsplit(file, ".", fixed = TRUE, keep = 1L)]
AUX <- Blocks[!chapter %chin% vapply(Book$chapters, `[[`, character(1L), "key"), file]
if (length(AUX)) stop("chapters: block of a chapter that params.book.chapters does not list: ", paste(AUX, collapse = ", "), ".", call. = FALSE)
Blocks[, cited := lapply(file.path(root, "_chapters", file), function(path) {
  AUX <- readLines(path, encoding = "UTF-8")
  unique(unlist(regmatches(AUX, gregexpr(PREFIX, AUX, perl = TRUE))))
})]

Courses <- fread(file.path(root, "_local", "courses.tsv"), sep = "\t", quote = "", encoding = "UTF-8", colClasses = list(
  character = c("chapter", "university", "course", "name", "level", "format", "page"), logical = c("own", "confirmed")
))
AUX <- vapply(Filter(function(x) is.null(x$sections), Book$chapters), `[[`, character(1L), "key")
if (!all(Courses$chapter %chin% AUX)) stop("chapters: courses.tsv lists a course of a chapter that params.book.chapters does not list without sections.", call. = FALSE)
if (!all(Courses$university %chin% Universities$key)) stop("chapters: courses.tsv lists a course of a university that params.book.universities does not list.", call. = FALSE)
if (anyDuplicated(Courses, by = c("chapter", "university", "course"))) stop("chapters: courses.tsv lists a course twice in one chapter.", call. = FALSE)
Courses[Universities, on = .(university = key), label := i.label]
Courses[, file := paste(chapter, university, course, "md", sep = ".")]
AUX <- Blocks[chapter %chin% Courses$chapter & !file %chin% Courses$file, file]
if (length(AUX)) stop("chapters: file of a subject that courses.tsv does not list: ", paste(AUX, collapse = ", "), ".", call. = FALSE)
Courses[, anchor := tolower(paste("sec", chapter, university, course, sep = "-"))]

Books <- fread(file.path(root, "_local", "books.tsv"), sep = "\t", quote = "", encoding = "UTF-8", colClasses = "character")
if (!all(Books$subject %chin% Courses$chapter)) stop("chapters: books.tsv lists a book of a subject that courses.tsv does not list.", call. = FALSE)
if (!all(nzchar(Books$title))) stop("chapters: books.tsv lists a book without a title.", call. = FALSE)
if (anyDuplicated(unique(Books[, .(work, author, title, edition, publisher, year, isbn)]), by = "work")) stop("chapters: books.tsv gives a work two references.", call. = FALSE)
# The reference of a book: its author, its title in italics, its edition, its publisher and year, and its ISBN, each closed by one period.
AUX <- Books[, cbind(author, paste0("*", title, "*"), edition, fifelse(nzchar(publisher) & nzchar(year), paste(publisher, year, sep = ", "), paste0(publisher, year)), fifelse(nzchar(isbn), paste("ISBN", isbn), ""))]
AUX[] <- sub("\\.$", "", AUX)
Books[, reference := apply(AUX, 1L, function(x) paste0(paste(x[nzchar(x)], collapse = ". "), "."))]

Rankings <- fread(file.path(root, "_local", "rankings.tsv"), sep = "\t", quote = "", encoding = "UTF-8", colClasses = "character")
if (!all(Rankings$university %chin% Universities$key)) stop("chapters: rankings.tsv lists a university that params.book.universities does not list.", call. = FALSE)
# The note of the table of rankings of a cover.
NOTE <- "THE is the ranking of Times Higher Education and ARWU that of ShanghaiRanking. A place is written as its table prints it; an empty cell is a university the table does not list."

# The address of a page is the url of its entry in the bib of its university.
Urls <- unlist(lapply(file.path(root, "bib", paste0(unique(Courses$university), ".bib")), function(path) {
  AUX <- strsplit(paste(readLines(path, encoding = "UTF-8"), collapse = "\n"), "\n(?=@)", perl = TRUE)[[1L]]
  AUX <- Filter(length, regmatches(AUX, regexec("(?s)^@\\w+\\{([^,]+),.*?\\n\\s*url\\s*=\\s*\\{([^}]*)\\}", AUX, perl = TRUE)))
  setNames(vapply(AUX, `[[`, character(1L), 3L), vapply(AUX, `[[`, character(1L), 2L))
}))
Courses[, url := Urls[page]]
AUX <- Courses[nzchar(page) & is.na(url), page]
if (length(AUX)) stop("chapters: no url in bib/ for the page ", paste(AUX, collapse = ", "), " of courses.tsv.", call. = FALSE)

# The topics of a course are the items of its fragment under the label Topics, the bold text that opens a line.
Courses[, topics := vapply(file.path(root, "_chapters", file), function(path) {
  if (!file.exists(path)) return(0L)
  AUX <- readLines(path, encoding = "UTF-8")
  IDX <- grep("^\\*\\*", AUX)
  sum(startsWith(AUX, "- ") & c(NA, sub("^\\*\\*([^*]+)\\*\\*.*$", "\\1", AUX[IDX]))[findInterval(seq_along(AUX), IDX) + 1L] %in% "Topics")
}, integer(1L))]
# The table of a subject is compact and reads from the left; its count reads from the right.
STYLE <- c(
  "```{=html}", "<style>",
  ".courses table{font-size:.85rem;line-height:1.35}",
  ".courses th,.courses td{padding:.3rem .45rem;text-align:left;vertical-align:top}",
  ".courses th:nth-child(n+5),.courses td:nth-child(n+5){text-align:right}",
  ".courses caption,.courses figcaption{text-align:left;font-weight:600;font-size:.8rem}",
  ".courses + p{font-size:.8rem;color:#555}",
  "</style>", "```"
)

for (Chapter in Book$chapters) {
  FILE <- file.path(root, "_book", paste0(Chapter$key, ".qmd"))
  if (!is.null(Chapter$sections)) {
    writeLines(c(
      "```{r}", "#| include: false", "root <- normalizePath(here::here())",
      "source(file.path(root, \"scripts\", \"setup\", \"book.R\"))", "```", "",
      paste("#", Chapter$title), "",
      "```{r}", "#| results: asis", paste0(".printChapter(\"", Chapter$key, "\", Book, root)"), "```"
    ), con = FILE, useBytes = TRUE)
    next
  }
  Mine <- Courses[chapter == Chapter$key]
  if (!nrow(Mine)) stop("chapters: chapter ", Chapter$key, " has neither sections in params.yml nor courses in courses.tsv.", call. = FALSE)
  writeLines(c(
    paste("#", Chapter$title), "", STYLE, "", "::: {.courses}", "",
    "| University | Course | Level | Format | Topics |", "|:--|:--|:--|:--|--:|",
    Mine[, paste0(
      "| ", label, " | [", gsub("|", "\\|", name, fixed = TRUE), "](#", anchor, ")", fifelse(confirmed, "", "†"), " | ", level, " | ", format, " | ",
      fifelse(topics > 0L, as.character(topics), ""), " |"
    )],
    "", paste0(": Courses in ", Chapter$title, " {#tbl-", Chapter$key, " tbl-colwidths=\"[14,48,9,22,7]\"}"), "", ":::", "",
    if (!all(Mine$confirmed)) c("† No current distance section confirmed in the pages read.", ""),
    if (Chapter$key %chin% Books$subject) c(
      paste0("## Bibliography {#sec-", Chapter$key, "-bibliography .unnumbered .unlisted}"), "",
      Books[subject == Chapter$key, .(line = paste0("- ", reference[1L], " [", paste0("@", unique(page), collapse = "; "), "]")), by = work]$line, ""
    ),
    unlist(lapply(seq_len(nrow(Mine)), function(i) c(
      paste0("## ", Mine$name[i], " {#", Mine$anchor[i], " .unnumbered .unlisted}"), "",
      paste0(Mine$label[i], if (!is.na(Mine$url[i])) paste0(" · ", if (!Mine$own[i]) "listed in ", "<", Mine$url[i], ">")), "",
      if (file.exists(file.path(root, "_chapters", Mine$file[i]))) c(paste0("{{< include /_chapters/", Mine$file[i], " >}}"), "")
    )))
  ), con = FILE, useBytes = TRUE)
}

# The entries of a top-level list of the front matter run from the line after
# its key to the next top-level key.
.listRows <- function(lines, key, file) {
  IDX <- which(lines == paste0(key, ":"))
  if (length(IDX) != 1L) stop(file, ": the master needs one top-level line ", key, ":.", call. = FALSE)
  IDX + seq_len(which(!grepl("^(- | )", lines[-seq_len(IDX)]))[1L] - 1L)
}

Entries <- Filter(function(x) identical(x$profile, "book"), jsonlite::read_json(file.path(root, "manifest.json"))$artifacts)
# A table of rankings.tsv names, separated by a space, the books whose cover prints it; one that names every book is general.
Rankings[, c("books", "general") := {
  AUX <- strsplit(books, " ", fixed = TRUE)
  .(AUX, vapply(AUX, function(x) all(vapply(Entries, `[[`, character(1L), "alias") %chin% x), logical(1L)))
}]
for (Entry in Entries) {
  FILE <- file.path(root, Entry$renderSource)
  LINES <- readLines(FILE, encoding = "UTF-8")
  Mine <- Filter(function(x) Entry$alias %in% x$books, Book$chapters)
  Keys <- vapply(Mine, `[[`, character(1L), "key")
  Parts <- vapply(Mine, function(x) if (is.null(x$part)) NA_character_ else x$part, character(1L))

  IDX <- .listRows(LINES, "chapters", FILE)
  OLD <- grep("^- ", LINES[IDX], value = TRUE)
  MASK <- startsWith(OLD, "- part:") | OLD %chin% paste0("- _book/", vapply(Book$chapters, `[[`, character(1L), "key"), ".qmd")
  if (!any(MASK)) stop(FILE, ": the master needs an entry of the registry (a part or a chapter), which separates its cover from its closing pages.", call. = FALSE)
  AUX <- unlist(lapply(split(seq_along(Keys), rleid(Parts)), function(i) {
    if (is.na(Parts[i[1L]])) return(paste0("- _book/", Keys[i], ".qmd"))
    c(paste0("- part: \"", Parts[i[1L]], "\""), "  chapters:", paste0("  - _book/", Keys[i], ".qmd"))
  }), use.names = FALSE)
  LINES <- c(LINES[seq_len(IDX[1L] - 1L)], OLD[cumsum(MASK) == 0L], AUX, OLD[!MASK & cumsum(MASK) > 0L], LINES[-seq_len(max(IDX))])

  IDX <- .listRows(LINES, "bibliography", FILE)
  AUX <- paste0("- bib/", Universities$key, ".bib")
  Cited <- unique(c(unlist(Blocks[chapter %chin% Keys, cited]), sub("[0-9]{4}[a-z]+$", "", Books[subject %chin% Keys, page])))
  LINES <- c(LINES[seq_len(IDX[1L] - 1L)], setdiff(LINES[IDX], AUX), AUX[Universities$key %chin% Cited], LINES[-seq_len(max(IDX))])
  writeLines(LINES, con = FILE, useBytes = TRUE)

  Subjects <- Courses[chapter %chin% Keys, .(universities = uniqueN(university), courses = .N, topics = sum(topics > 0L)), keyby = .(chapter = factor(chapter, levels = Keys))]
  Subjects[, books := vapply(as.character(chapter), function(key) Books[subject == key, uniqueN(work)], integer(1L))]
  Subjects[, title := vapply(Mine, `[[`, character(1L), "title")[match(chapter, Keys)]]
  writeLines(c(
    "| Subject | Universities | Courses | With topics | Books |", "|:--|--:|--:|--:|--:|",
    Subjects[, paste0("| [", title, "](_book/", chapter, ".qmd) | ", universities, " | ", courses, " | ", topics, " | ", books, " |")],
    paste0("| All subjects | ", Courses[chapter %chin% Keys, uniqueN(university)], " | ", sum(Subjects$courses), " | ", sum(Subjects$topics), " | ", sum(Subjects$books), " |"),
    "", paste0(": Subjects {#tbl-subjects tbl-colwidths=\"[40,15,15,15,15]\"}")
  ), con = file.path(root, "_book", paste0("summary.", Entry$alias, ".md")), useBytes = TRUE)

  Mine <- Rankings[vapply(books, function(x) Entry$alias %chin% x, logical(1L))]
  if (!nrow(Mine)) next
  Tables <- unique(Mine[, .(ranking, table, edition, page, general)])[order(!general)]
  writeLines(c(
    paste0("| University | ", paste(Tables[, fifelse(general, paste(ranking, edition), paste(ranking, table, edition))], collapse = " | "), " |"),
    paste0("|:--|", strrep("--:|", nrow(Tables))),
    Universities[key %chin% Cited, mapply(function(key, label) {
      AUX <- Mine[Tables[, .(university = key, ranking, table)], on = .(university, ranking, table), place]
      paste0("| ", label, " | ", paste(fifelse(is.na(AUX), "", AUX), collapse = " | "), " |")
    }, key, label, USE.NAMES = FALSE)],
    "", paste0(": Rankings [", paste0("@", Tables$page, collapse = "; "), "] {#tbl-rankings}"), "", NOTE
  ), con = file.path(root, "_book", paste0("rankings.", Entry$alias, ".md")), useBytes = TRUE)
}

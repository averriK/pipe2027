# The callers of _book/ and the chapter and bibliography lists of the book
# masters, written from the registry of params.yml and the blocks of
# _chapters/. Quarto builds the navigation of a book from its unexecuted
# sources, so a chapter gets its sidebar entry only from its own file with a
# static heading, listed by each master that carries it. Run from the project
# root after a change of params.book or a block that cites a new university:
#
#   Rscript scripts/setup/chapters.R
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

for (Chapter in Book$chapters) {
  writeLines(c(
    "```{r}", "#| include: false", "root <- normalizePath(here::here())",
    "source(file.path(root, \"scripts\", \"setup\", \"book.R\"))", "```", "",
    paste("#", Chapter$title), "",
    "```{r}", "#| results: asis", paste0(".printChapter(\"", Chapter$key, "\", Book, root)"), "```"
  ), con = file.path(root, "_book", paste0(Chapter$key, ".qmd")), useBytes = TRUE)
}

# The entries of a top-level list of the front matter run from the line after
# its key to the next top-level key.
.listRows <- function(lines, key, file) {
  IDX <- which(lines == paste0(key, ":"))
  if (length(IDX) != 1L) stop(file, ": the master needs one top-level line ", key, ":.", call. = FALSE)
  IDX + seq_len(which(!grepl("^(- | )", lines[-seq_len(IDX)]))[1L] - 1L)
}

Entries <- jsonlite::read_json(file.path(root, "manifest.json"))$artifacts
for (Entry in Filter(function(x) identical(x$profile, "book"), Entries)) {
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
  Cited <- unique(unlist(Blocks[chapter %chin% Keys, cited]))
  LINES <- c(LINES[seq_len(IDX[1L] - 1L)], setdiff(LINES[IDX], AUX), AUX[Universities$key %chin% Cited], LINES[-seq_len(max(IDX))])
  writeLines(LINES, con = FILE, useBytes = TRUE)
}

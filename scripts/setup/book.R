# The registry of the book and the composition of a chapter from its blocks.
# Every caller of _book/ sources this file after it sets root. A block is
# _chapters/<chapter>.<section>.<university>.md: what one university
# contributes to one section, without a heading of its own.
base::library(package = "data.table", character.only = TRUE)
Book <- yaml::read_yaml(file.path(root, "params.yml"))$params$book

# Prints the sections of a chapter that have blocks, in the order of the
# registry, each as one tabset with a tab per university.
.printChapter <- function(key, book, root) {
  Chapter <- Filter(function(x) identical(x$key, key), book$chapters)
  if (length(Chapter) != 1L) stop("book: params.book.chapters needs one chapter with key ", key, ".", call. = FALSE)
  Sections <- rbindlist(Chapter[[1L]]$sections)
  Universities <- rbindlist(book$universities)
  Blocks <- data.table(file = list.files(file.path(root, "_chapters"), pattern = paste0("^", key, "\\.[^.]+\\.[^.]+\\.md$")))
  if (!nrow(Blocks)) stop("book: chapter ", key, " has no block in _chapters/.", call. = FALSE)
  Blocks[, c("section", "university") := tstrsplit(file, ".", fixed = TRUE, keep = 2:3)]
  Blocks[Sections, on = .(section = key), title := i.title]
  Blocks[Universities, on = .(university = key), label := i.label]
  if (anyNA(Blocks$title) || anyNA(Blocks$label)) {
    stop("book: block outside the registry of params.yml: ", paste(Blocks[is.na(title) | is.na(label), file], collapse = ", "), ".", call. = FALSE)
  }
  Blocks[, c("section", "university") := .(factor(section, levels = Sections$key), factor(university, levels = Universities$key))]
  setorder(Blocks, section, university)
  for (Section in split(Blocks, by = "section", drop = TRUE)) {
    cat("\n## ", Section$title[[1L]], " {#sec-", key, "-", as.character(Section$section[[1L]]), "}\n\n::: {.panel-tabset group=\"university\"}\n", sep = "")
    for (i in seq_len(nrow(Section))) {
      cat("\n### ", Section$label[[i]], "\n\n", sep = "")
      cat(readLines(file.path(root, "_chapters", Section$file[[i]]), encoding = "UTF-8"), sep = "\n")
    }
    cat("\n:::\n")
  }
}

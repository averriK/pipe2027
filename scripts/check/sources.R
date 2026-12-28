# Compares the pages the book cites with what the book quotes from them.
# Rscript scripts/check/sources.R <project> <copies>
# <copies> is the directory of one run. A page listed in its index.csv is not
# requested again, so an interrupted run resumes and a finished one repeats the
# comparison without network. The run rewrites ledgers/sources.csv and
# ledgers/quotes.csv in <project> and changes nothing else there.
ARGS <- commandArgs(trailingOnly = TRUE)
stopifnot(length(ARGS) == 2L)
PROJECT <- normalizePath(ARGS[1L], mustWork = TRUE)
COPIES <- ARGS[2L]
base::library(package = "data.table", character.only = TRUE)
AGENT <- "sources-check (R; libcurl)"
# Seconds between requests: e-catalogue.jhu.edu left a request unfinished at 2.
PAUSE <- 6
TOKEN <- "\"[^\"]+\"|\\[[^\\]]*@[^\\]]*\\]"
KEY <- "(?<=@)[\\w:.-]+"

# A page and a fragment break lines, space words and mark inline text differently:
# both are compared without whitespace. The apostrophe a fragment types is the
# right single quotation mark of many pages.
.fold <- function(x) {
  x <- stringi::stri_replace_all_regex(stringi::stri_trans_nfkc(x), "[\\p{White_Space}\\p{Cf}]+", "")
  chartr(old = "\u2019", new = "'", x = x)
}
.readPage <- function(path) {
  Page <- xml2::read_html(path)
  xml2::xml_remove(xml2::xml_find_all(Page, "//script|//style"))
  .fold(xml2::xml_text(Page))
}
# A fragment writes non-ASCII characters as HTML entities and escapes Markdown punctuation.
.readQuote <- function(x) {
  Page <- xml2::read_html(paste0("<body>", paste0("<p>", x, "</p>", collapse = ""), "</body>"), encoding = "UTF-8")
  .fold(gsub("\\\\([[:punct:]])", "\\1", xml2::xml_text(xml2::xml_find_all(Page, "//p"))))
}

# The sources of the book are the entries of bib/<university>.bib, one file for
# each university of the registry.
AUX <- yaml::read_yaml(file.path(PROJECT, "params.yml"))$params$book$universities
FILES <- file.path(PROJECT, "bib", paste0(vapply(AUX, `[[`, character(1L), "key"), ".bib"))
AUX <- system2("pandoc", c("--from=biblatex", "--to=csljson", shQuote(FILES)), stdout = TRUE)
AUX <- jsonlite::fromJSON(paste(AUX, collapse = "\n"))
Sources <- setDT(AUX[c("id", "URL")])[!is.na(URL), .(key = id, url = URL)]
Sources[, host := xml2::url_parse(url)$server]
Sources[, state := NA_character_]
Hosts <- fread(file.path(PROJECT, "ledgers", "hosts.csv"))
for (i in seq_len(nrow(Hosts))) {
  Sources[host == Hosts$host[i] | endsWith(host, paste0(".", Hosts$host[i])), state := Hosts$access[i]]
}

if (!dir.exists(COPIES)) stopifnot(dir.create(COPIES, recursive = TRUE))
FILE <- file.path(COPIES, "index.csv")
Pending <- Sources[is.na(state)]
if (file.exists(FILE)) Pending <- Pending[!fread(FILE, select = "key"), on = "key"]
Handle <- curl::new_handle(followlocation = TRUE, timeout = 60L, useragent = AGENT)
# A host that answers 403 or 429 is refusing this client: its other pages are not requested in this run.
Refused <- character()
for (i in seq_len(nrow(Pending))) {
  ROW <- Pending[i, .(key, url, fetched = as.character(Sys.Date()), status = NA_integer_, final = NA_character_, type = NA_character_, error = NA_character_)]
  if (Pending$host[i] %chin% Refused) {
    fwrite(ROW[, error := "host refused an earlier request of this run"], file = FILE, append = TRUE)
    next
  }
  OUT <- tryCatch(curl::curl_fetch_memory(ROW$url, handle = Handle), curl_error = function(e) e)
  Sys.sleep(PAUSE)
  if (inherits(OUT, "curl_error")) {
    fwrite(ROW[, error := gsub("\\s+", " ", conditionMessage(OUT))], file = FILE, append = TRUE)
    next
  }
  if (OUT$status_code %in% c(403L, 429L)) Refused <- c(Refused, Pending$host[i])
  if (OUT$status_code == 200L) writeBin(OUT$content, file.path(COPIES, ROW$key))
  fwrite(ROW[, c("status", "final", "type") := .(OUT$status_code, OUT$url, OUT$type)], file = FILE, append = TRUE)
}

Index <- fread(FILE, colClasses = list(character = c("key", "url", "fetched", "final", "type", "error"), integer = "status"))
Sources <- Index[, .(key, checked = fetched, status, final, type)][Sources, on = "key"]
Sources[is.na(state), state := fcase(
  status %in% 200L & grepl("html", type, fixed = TRUE), "read",
  status %in% 200L & !grepl("html", type, fixed = TRUE), "unread",
  !status %in% 200L, "failed"
)]
# The identity of a read page is the hash of its compared text; of any other copy, the hash of its bytes.
Text <- vapply(Sources[state == "read", setNames(file.path(COPIES, key), key)], .readPage, character(1L))
Sources[, sha256 := NA_character_]
Sources[state == "read", sha256 := vapply(Text[key], digest::digest, character(1L), algo = "sha256", serialize = FALSE, USE.NAMES = FALSE)]
Sources[state == "unread", sha256 := vapply(file.path(COPIES, key), digest::digest, character(1L), algo = "sha256", file = TRUE, USE.NAMES = FALSE)]
# since is the first run that saw the present content: it survives while the hash does.
Sources[, since := NA_character_]
Changed <- 0L
FILE <- file.path(PROJECT, "ledgers", "sources.csv")
if (file.exists(FILE)) {
  AUX <- fread(FILE, select = c(key = "character", sha256 = "character", since = "character"))
  Sources[AUX, on = .(key, sha256), since := i.since]
  Changed <- AUX[Sources, on = "key", sum(!is.na(x.sha256) & !is.na(i.sha256) & x.sha256 != i.sha256)]
}
Sources[!is.na(sha256) & is.na(since), since := checked]

FILES <- list.files(file.path(PROJECT, "_chapters"), pattern = "\\.md$", full.names = TRUE)
Tokens <- rbindlist(lapply(FILES, function(path) {
  # A Pandoc attribute block carries quoted values that are not text of the book.
  AUX <- gsub("\\{[^}]*\\}", "", readLines(path, encoding = "UTF-8"))
  LIST <- regmatches(AUX, gregexpr(TOKEN, AUX, perl = TRUE))
  data.table(file = basename(path), line = rep(seq_along(LIST), lengths(LIST)), token = as.character(unlist(LIST)))
}))
# A quoted string belongs to the first citation that follows it on its line.
Tokens[, cite := startsWith(token, "[")]
Tokens[, bracket := token[cite][cumsum(cite) - cite + 1L], by = .(file, line)]
Cites <- Tokens[(cite), .(key = unlist(regmatches(token, gregexpr(KEY, token, perl = TRUE)))), by = .(file, line, bracket = token)]
Quotes <- unique(Cites)[Tokens[!(cite), .(file, line, bracket, quote = substr(token, 2L, nchar(token) - 1L))], on = .(file, line, bracket)]
Quotes[, found := NA]
Quotes[key %chin% names(Text), found := stringi::stri_detect_fixed(str = Text[key], pattern = .readQuote(quote))]

Sources[, cited := Cites[Sources, on = "key", .N, by = .EACHI]$N]
Sources[, quotes := Quotes[Sources, on = "key", .N, by = .EACHI]$N]
Sources[, found := Quotes[(found)][Sources, on = "key", .N, by = .EACHI]$N]
Sources[state != "read", found := NA]
setorder(Sources, key)
fwrite(Sources[, .(key, url, host, state, status, final, checked, since, sha256, cited, quotes, found)], file = FILE)
setorder(Quotes, file, line, quote, key)
fwrite(Quotes[, .(file, line, key, found, quote)], file = file.path(PROJECT, "ledgers", "quotes.csv"))

AUX <- Sources[, .N, keyby = state]
message("Sources: ", paste(AUX$state, AUX$N, collapse = ", "))
message("Pages with another content than the ledger had: ", Changed)
# A quote cited to several pages is missing when none of the pages read has it.
AUX <- Quotes[!is.na(found), .(found = any(found)), by = .(file, line, quote)]
message("Quotes compared: ", nrow(AUX), "; missing from their page: ", AUX[!(found), .N])
message("Quotes without a citation on their line: ", Quotes[is.na(key), .N])

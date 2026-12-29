# Writes the data file of the dashboard of the ariadneX database.
#
#   Rscript ariadneX/dashboard.R <db> <file>
#
# <db> is the folder of the database and <file> the data file to write: ariadneX.js, beside the page that reads it,
# ariadneX.html. crossBase.R and buildDashboard.R, beside this script, read, check and cross the records and say
# what the file holds. The run stops when a record breaks a rule of the database, and then the file that was there
# stays as it was. The page shows no notes of the fields yet: their place in the file is written empty.
ARGS <- commandArgs(trailingOnly = TRUE)
stopifnot(length(ARGS) == 2L)
DIR <- dirname(sub("^--file=", "", grep("^--file=", commandArgs(trailingOnly = FALSE), value = TRUE)))
for (FILE in file.path(DIR, c("crossBase.R", "buildDashboard.R"))) source(FILE)

buildDashboard(root = normalizePath(ARGS[1L], mustWork = TRUE), notes = setNames(list(), character()), path = ARGS[2L])

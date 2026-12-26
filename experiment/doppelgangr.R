args <- commandArgs(trailingOnly = TRUE)
suppressMessages(library(doppelgangR))
read <- function(name) {
  table <- as.matrix(read.csv(file.path(args[1], paste0(name, ".csv")), row.names = 1, check.names = FALSE))
  ExpressionSet(assayData = table)
}
sets <- list(GSE113486 = read("GSE113486"), GSE139031 = read("GSE139031"))
found <- doppelgangR(sets, phenoFinder.args = NULL, smokingGunFinder.args = NULL, cache.dir = NULL, BPPARAM = SerialParam())
write.csv(summary(found), file.path(args[1], "found.csv"), row.names = FALSE)

#!/bin/sh
set -e
cd "$(dirname "$0")/.."
export HOME="$PWD/.r/home" MAMBA_ROOT_PREFIX="$PWD/.r/mamba" CONDA_PKGS_DIRS="$PWD/.r/pkgs"
[ -x .r/bin/micromamba ] || curl -fsSL https://micro.mamba.pm/api/micromamba/linux-64/latest | tar -xj -C .r bin/micromamba
.r/bin/micromamba create -y -q --no-rc -p "$PWD/.r/env" -c conda-forge -c bioconda r-base bioconductor-doppelgangr
.r/env/bin/Rscript -e 'library(doppelgangR); cat("ready", as.character(packageVersion("doppelgangR")), R.version.string, "\n")'

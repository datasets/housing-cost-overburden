#!/bin/sh
# Download Eurostat table ilc_lvho07a (housing cost overburden rate by age, sex and poverty status) as SDMX-CSV into
# archive/raw/ (not committed).
set -eu
cd "$(dirname "$0")/.."
mkdir -p archive/raw
curl -sSf -A "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)" \
  -o archive/raw/ilc_lvho07a.csv "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/ilc_lvho07a?format=SDMX-CSV"

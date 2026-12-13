#!/bin/sh
# Rigenera tutto il sito nell'ordine giusto. Uso: sh tools/build-all.sh  (poi: python3 tools/update-lastmod.py)
# L'ordine conta: enhance-pages va dopo build-facili, altrimenti le pagine app perdono demo, galleria, passi e privacy.
set -e
cd "$(dirname "$0")/.."
for s in build-facili build-wynd enhance-pages build-home build-landing build-content build-contatti build-links build-intl build-intl-guides add-lang-auto add-analytics; do
  echo "== $s"; python3 "tools/$s.py" >/dev/null
done

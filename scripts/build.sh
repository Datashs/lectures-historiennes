#!/usr/bin/env bash
# Valide les plugins et produit les fichiers .plugin dans dist/.
# Usage : scripts/build.sh   (depuis la racine du dépôt)
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p dist
if command -v claude >/dev/null 2>&1; then
  claude plugin validate . || exit 1
  for p in plugins/*/; do claude plugin validate "$p" || exit 1; done
else
  echo "claude absent : validation sautée."
fi
for p in plugins/*/; do
  name=$(basename "$p")
  rm -f "dist/$name.plugin"
  (cd "$p" && zip -qr "../../dist/$name.plugin" . -x "*.DS_Store" -x "__pycache__/*")
  echo "dist/$name.plugin"
done

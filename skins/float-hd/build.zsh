#!/bin/zsh
set -euo pipefail
cd "${0:A:h}"
root=$PWD
stage=$root/../../_staging-float
app=/Applications/FigCraft.app/Contents/MacOS/figcraft-cli
mkdir -p "$stage"
if [[ ! -x "$stage/letters" || source/letters.swift -nt "$stage/letters" ]]; then
  swiftc -module-cache-path "$stage/cache" source/letters.swift -o "$stage/letters"
fi
cat source/{drawing,orbit,windows,player,eq,playlist,build}.cjs > "$stage/make.cjs"
skins=("$@")
if (( $# == 0 )); then skins=(Orbit Air); fi
for skin in "$skins[@]"; do
  [[ $skin == Orbit || $skin == Air ]] || exit 2
  mkdir -p "$stage/$skin/4x"
  cd "$stage/$skin"
  name="MacAmp Float $skin"
  node ../make.cjs "$skin" "$app"
  cp "$root"/resources/* 4x/
  (cd 4x; optipng -quiet -o1 -nx *.png; zip -Xq -FS "../$name.msz" *.png *.TXT *.CUR)
  unzip -tq "$name.msz"
  echo "Built $name in $PWD"
done

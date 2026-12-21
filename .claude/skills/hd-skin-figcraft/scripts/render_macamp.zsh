#!/bin/zsh
# Render a local WSZ/MSZ pair using the same Debug objects as MacAmp's build.sh test.
set -euo pipefail
if (( $# != 3 )) || [[ ! -f $1 || ! -f $2 || -e $3 || -L $3 ]]; then
    echo 'Usage: zsh render_macamp.zsh classic.wsz remaster.msz new-output-directory' >&2
    exit 2
fi
source_dir=${0:A:h}
macamp=${MACAMP:-$source_dir/../../../../../MacAmp}
classic=${1:A}
hd=${2:A}
out=${3:A}
cd "$macamp"
objects=(DerivedData/Build/Intermediates.noindex/MacAmp.build/Debug/MacAmp.build/Objects-normal/arm64/*.o(N))
if (( ! $#objects )); then
    echo 'Build MacAmp Debug on Apple silicon first (./build.sh build).' >&2
    exit 1
fi
scratch=$(mktemp -d -t macamp-skin-check)
swiftc -module-cache-path "$PWD/DerivedData/ModuleCache" -target arm64-apple-macos14.0 -DDEBUG -Xcc -DDEBUG=1 \
    -I DerivedData/Build/Products/Debug -I MacAmp/Vendor/GOOM -I MacAmp/Vendor/AVS -I MacAmp/Audio/ObjCBridge \
    -framework Cocoa -framework AVFoundation -framework AppKit -framework WebKit -framework Carbon \
    -framework OpenGL -framework SceneKit -lsqlite3 \
    -L build/projectm/install/lib -lprojectM-4 -L build/goom -lgoom -L build/avs -lavs \
    -Xlinker -rpath -Xlinker "$PWD/build/projectm/install/lib" \
    -Xlinker -rpath -Xlinker "$PWD/build/goom" -Xlinker -rpath -Xlinker "$PWD/build/avs" \
    "${(@)objects:#*/MacAmpApp.o}" DerivedData/Build/Products/Debug/UpdaterCore.o \
    "$source_dir/render_macamp.swift" -o "$scratch/render"
mkdir -p "$scratch/home" "$scratch/tmp" "$scratch/skin/base-2.91"
unzip -q MacAmp/Resources/base-2.91.wsz -d "$scratch/skin/base-2.91"
cd "$scratch"
# SkinLoader replaces the cache matching an archive's stem. Use a unique stem per input.
cp "$classic" "${scratch:t}-classic.wsz"
cp "$hd" "${scratch:t}-hd.msz"
mkdir "$out"
env HOME="$scratch/home" CFFIXED_USER_HOME="$scratch/home" TMPDIR="$scratch/tmp" ./render "$out"

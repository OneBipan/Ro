#!/bin/bash
# Free assets fetched at build time (never committed): CC0 Poly Haven diffuse textures + OFL Google fonts.
# A missing texture falls back to a procedural one in tex.py, so a failed download never breaks a render.
cd "$(dirname "$0")"; mkdir -p assets/tex fonts
PH=https://dl.polyhaven.org/file/ph-assets/Textures/jpg/1k
get(){ [ -s "$2" ] || curl -fsSL -o "$2" "$1" || echo "skip $2"; }
get $PH/laminate_floor_02/laminate_floor_02_diff_1k.jpg assets/tex/wood.jpg
get $PH/wood_floor_deck/wood_floor_deck_diff_1k.jpg assets/tex/planks.jpg
get $PH/red_brick_03/red_brick_03_diff_1k.jpg assets/tex/brick.jpg
get $PH/floor_tiles_02/floor_tiles_02_diff_1k.jpg assets/tex/tiles.jpg
get $PH/dirty_carpet/dirty_carpet_diff_1k.jpg assets/tex/carpet.jpg
get $PH/painted_plaster_wall/painted_plaster_wall_diff_1k.jpg assets/tex/plaster.jpg
get $PH/concrete_floor_02/concrete_floor_02_diff_1k.jpg assets/tex/concrete.jpg
get $PH/aerial_grass_rock/aerial_grass_rock_diff_1k.jpg assets/tex/grass.jpg
get $PH/asphalt_02/asphalt_02_diff_1k.jpg assets/tex/asphalt.jpg
get $PH/roof_tiles_14/roof_tiles_14_diff_1k.jpg assets/tex/shingles.jpg
GF=https://raw.githubusercontent.com/google/fonts/main/ofl
get $GF/poppins/Poppins-ExtraBold.ttf fonts/Poppins-ExtraBold.ttf
get $GF/poppins/Poppins-BlackItalic.ttf fonts/Poppins-BlackItalic.ttf
get $GF/lilitaone/LilitaOne-Regular.ttf fonts/LilitaOne-Regular.ttf
# CC0 KayKit Bits 3D models (Kay Lousberg, kaylousberg.com): Halloween, Furniture, City Builder
for r in Halloween:kk_halloween Furniture:kk_furniture City-Builder:kk_city; do
  [ -d assets/${r#*:} ] || git clone -q --depth 1 https://github.com/KayKit-Game-Assets/KayKit-${r%%:*}-Bits-1.0 assets/${r#*:} || echo "skip ${r}"
done
ls assets/tex fonts assets

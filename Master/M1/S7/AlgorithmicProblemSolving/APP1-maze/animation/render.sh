#!/usr/bin/env bash
# Renders the five chapters, joins them into one film with a running clock in
# the corner and chapter marks a player can jump to, and prints where each
# chapter starts. `./render.sh ql` for a quick draft, `./render.sh` for 1080p60.
set -euo pipefail
cd "$(dirname "$0")"

quality=${1:-qh}
case $quality in
  ql) folder=480p15 ;; qm) folder=720p30 ;; qh) folder=1080p60 ;;
  *) echo "usage: $0 [ql|qm|qh]" >&2; exit 1 ;;
esac

manim -"$quality" tree_scenes.py TreeGeneration TreeSolving
manim -"$quality" graph_scenes.py GraphGeneration AStarSolving
manim -"$quality" comparison_scene.py SideBySide

chapters=(
  "tree_scenes/TreeGeneration|The binary approach: generation"
  "tree_scenes/TreeSolving|The binary approach: solving"
  "graph_scenes/GraphGeneration|The maze as a graph"
  "graph_scenes/AStarSolving|A* on the graph"
  "comparison_scene/SideBySide|Both, side by side"
)

list=media/concat.txt
meta=media/chapters.txt
: > "$list"
printf ';FFMETADATA1\n' > "$meta"
start=0
echo
echo "chapter starts:"
for entry in "${chapters[@]}"; do
  stem_and_scene=${entry%%|*}
  path="media/videos/${stem_and_scene%/*}/$folder/${stem_and_scene#*/}.mp4"
  title=${entry#*|}
  printf "file '%s'\n" "$PWD/$path" >> "$list"
  ms=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$path" \
       | awk '{printf "%d", $1 * 1000}')
  printf '[CHAPTER]\nTIMEBASE=1/1000\nSTART=%d\nEND=%d\ntitle=%s\n' \
         "$start" "$((start + ms))" "$title" >> "$meta"
  printf '  %02d:%02d  %s\n' $((start / 60000)) $((start / 1000 % 60)) "$title"
  start=$((start + ms))
done

# The clock is burned in after the join so every chapter shows film time, not
# its own.
ffmpeg -v error -y -f concat -safe 0 -i "$list" -i "$meta" -map_metadata 1 \
  -vf "drawtext=font=DejaVu Sans:fontsize=34:fontcolor=0x263238:x=w-tw-30:y=h-th-40:\
text='%{eif\:trunc(t/60)\:d\:2}\:%{eif\:mod(trunc(t)\,60)\:d\:2}'" \
  -c:v libx264 -crf 18 -pix_fmt yuv420p -movflags +faststart \
  media/maze-generation-and-solving.mp4
rm -f "$list"
echo "film: media/maze-generation-and-solving.mp4 ($((start / 1000)) s)"

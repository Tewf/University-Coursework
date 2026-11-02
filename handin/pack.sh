#!/usr/bin/env bash
# Packs a hand-in: only what the teacher needs for that deadline, into
# TSPsolver-<deadline>.zip at the project root, with build-TSPsolver.sh at the
# top of the archive (subject, section 2.1.1). What each deadline holds, and
# why: midterm.md and final.md beside this script; the report's section on
# the code structure says the same to the jury.
#
# Usage, from anywhere in the repository:
#   bash handin/pack.sh midterm          pack the committed state, HEAD
#   bash handin/pack.sh final tsp/main   pack another commit or branch
#
# Only committed files are packed, so the archive never carries a build tree
# or an uncommitted edit. Before it is written, the archive is unpacked into a
# temporary folder, built there and its tests run: one that fails is refused.
#
# AI-assisted with Claude Code (Anthropic) on 2026-10-14, 2026-10-18, 2026-10-24 and 2026-11-02. Tooling
# for the hand-in, not part of the solver.
set -euo pipefail
cd "$(dirname "$0")/.."

DEADLINE="${1:-}"; REF="${2:-HEAD}"
# What build-TSPsolver.sh reads, from the project root. The presets (.json)
# are left out: the build does not read them. The mid-term archive held the
# code alone; from the final on the READMEs go in too, since they document the
# code and the report points to them instead of repeating them, and so does
# features/, the extras beyond the subject, apart from solution/; and
# evaluation/ with reference-machines.md, from which section 4 of the report is
# computed, so its every figure can be remade from the archive; and decisions/,
# the design choices with the options that lost. The final archive's root
# README is handin/archive-README.md, renamed: the project's own README names
# what only the repository holds.
NEEDED=(build-TSPsolver.sh solution/CMakeLists.txt solution/cmake solution/third_party
        solution/apps solution/include solution/src solution/tests)
case "$DEADLINE" in
  midterm) LEFT_OUT='\.(md|json)$' ;;
  final)   NEEDED+=(solution/README.md features evaluation decisions reference-machines.md report/main.pdf); LEFT_OUT='\.json$' ;;
  *) echo "usage: bash handin/pack.sh <midterm|final> [ref]" >&2; exit 2 ;;
esac
OUTPUT="TSPsolver-$DEADLINE.zip"

# The project is a whole repository in a plain clone and a subfolder in a
# subtree's host, so the ref's tree is taken at this folder unless the ref
# is already rooted here (a ref fetched from the project's own repository).
TOP="$(git rev-parse --show-toplevel)"
if git cat-file -e "$REF:build-TSPsolver.sh" 2>/dev/null; then
  TREE="$REF"
else
  TREE="$REF:$(git rev-parse --show-prefix)"
fi

mapfile -t FILES < <(git -C "$TOP" ls-tree -r --name-only "$TREE" -- "${NEEDED[@]}" \
                     | grep -vE "$LEFT_OUT")
[ "${#FILES[@]}" -gt 0 ] || { echo "pack: nothing to pack at $REF" >&2; exit 1; }
if [ "$DEADLINE" = final ] && ! printf '%s\n' "${FILES[@]}" | grep -qx report/main.pdf; then
  echo "pack: report/main.pdf is not committed at $REF; build it and commit it first." >&2; exit 1
fi

WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT
git -C "$TOP" archive --format=zip -o "$WORK/$OUTPUT" "$TREE" "${FILES[@]}"
unzip -q "$WORK/$OUTPUT" -d "$WORK/unpacked"
if [ "$DEADLINE" = final ]; then
  # $TREE is either "<ref>" or "<ref>:<prefix>/", so the README's path joins it two ways.
  case "$TREE" in *:*) README_PATH="${TREE}handin/archive-README.md" ;; *) README_PATH="$TREE:handin/archive-README.md" ;; esac
  git -C "$TOP" show "$README_PATH" > "$WORK/unpacked/README.md"
  rm "$WORK/$OUTPUT"
  (cd "$WORK/unpacked" && zip -qr "../$OUTPUT" .)
fi

# A clone that keeps some work back from the hand-in names it in scrub.pattern
# (git config); nothing it matches may be in the archive, by name or content.
if PATTERN="$(git config --get scrub.pattern)"; then
  if (cd "$WORK/unpacked" && { find . | grep -E "$PATTERN" || grep -rlE "$PATTERN" . ; }); then
    echo "pack: the files above match scrub.pattern; nothing written." >&2
    exit 1
  fi
fi

echo "pack: building ${#FILES[@]} files from $REF as the teacher will..."
(cd "$WORK/unpacked" && bash build-TSPsolver.sh > ../build.log 2>&1 && ./build/tests > ../tests.log 2>&1) \
  || { echo "pack: the archive does not build or pass its tests; see $(ls "$WORK"/*.log)" >&2
       trap - EXIT; exit 1; }

mv "$WORK/$OUTPUT" "$OUTPUT"
# The folder handed in, unpacked beside the archive and as clean as it: no build.
FOLDER="${OUTPUT%.zip}"
rm -rf "$FOLDER"
unzip -q "$OUTPUT" -d "$FOLDER"
echo "pack: wrote $OUTPUT and $FOLDER/, ${#FILES[@]} files; it builds and $(grep -o '[0-9]* tests' "$WORK/tests.log" | tail -1) pass."

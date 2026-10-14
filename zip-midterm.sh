#!/usr/bin/env bash
# Packs the mid-term hand-in: only the files build-TSPsolver.sh needs, into
# TSPsolver-midterm.zip at the project root, with build-TSPsolver.sh at the top
# of the archive (subject, section 2.1.1). What goes in, and why it stays out
# of the report: zip-midterm.md.
#
# Usage:
#   bash zip-midterm.sh          pack the committed state, HEAD
#   bash zip-midterm.sh <ref>    pack another commit or branch, e.g. tsp/main
#
# Only committed files are packed, so the archive never carries a build tree
# or an uncommitted edit. Before it is written, the archive is unpacked into a
# temporary folder, built there and its tests run: one that fails is refused.
#
# Written with Claude (Anthropic) on 2026-10-14, at our direction.
# Tooling for the hand-in, not part of the solver.
set -euo pipefail
cd "$(dirname "$0")"

OUTPUT=TSPsolver-midterm.zip
REF="${1:-HEAD}"
# What build-TSPsolver.sh reads, from the project root. Docs and presets are
# filtered out below: the build does not read them.
NEEDED=(build-TSPsolver.sh solution/CMakeLists.txt solution/cmake
        solution/apps solution/include solution/src solution/tests)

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
                     | grep -vE '\.(md|json)$')
[ "${#FILES[@]}" -gt 0 ] || { echo "zip-midterm: nothing to pack at $REF" >&2; exit 1; }

WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT
git -C "$TOP" archive --format=zip -o "$WORK/$OUTPUT" "$TREE" "${FILES[@]}"
unzip -q "$WORK/$OUTPUT" -d "$WORK/unpacked"

# A clone that keeps some work back from the hand-in names it in scrub.pattern
# (git config); nothing it matches may be in the archive, by name or content.
if PATTERN="$(git config --get scrub.pattern)"; then
  if (cd "$WORK/unpacked" && { find . | grep -E "$PATTERN" || grep -rlE "$PATTERN" .; }); then
    echo "zip-midterm: the files above match scrub.pattern; nothing written." >&2
    exit 1
  fi
fi

echo "zip-midterm: building ${#FILES[@]} files from $REF as the teacher will..."
(cd "$WORK/unpacked" && bash build-TSPsolver.sh > ../build.log 2>&1 && ./build/tests > ../tests.log 2>&1) \
  || { echo "zip-midterm: the archive does not build or pass its tests; see $(ls "$WORK"/*.log)" >&2
       trap - EXIT; exit 1; }

mv "$WORK/$OUTPUT" "$OUTPUT"
echo "zip-midterm: wrote $OUTPUT, ${#FILES[@]} files; it builds and $(grep -o '[0-9]* tests' "$WORK/tests.log" | tail -1) pass."

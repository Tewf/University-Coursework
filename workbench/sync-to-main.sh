#!/usr/bin/env bash
# Carries the commits of tewfik that belong on main across, one by one, then
# pushes main. Held back: anything under workbench/ or .cache/ and the
# heuristic's files (the paths HELD_BACK matches). A commit that mixes held-back and shared
# paths is refused, so keep held-back work in commits of its own.
#
# Usage, from a clone of TSP or from the root of the coursework tree:
#   bash workbench/sync-to-main.sh --dry-run    list what would be carried
#   bash workbench/sync-to-main.sh              carry it, push main, move the tag
#
# The tag synced-to-main marks how far tewfik has been considered. Commits
# whose patch is already on main (git cherry) are skipped, and commits of main
# itself are never candidates, so a main merged back into tewfik does not bounce.
#
# Last, main is recorded as merged into tewfik, so that the next merge between
# them does not meet every carried commit twice, under two hashes: only when
# main holds nothing tewfik lacks, held-back paths and the rebuilt PDF aside.
# Otherwise main has work of its own (Yousra's), merged into tewfik by hand.
#
# AI-assisted with Claude Code (Anthropic) on 2026-10-18 and 2026-10-24. Tooling, not part of the solver.
set -euo pipefail
HELD_BACK='^workbench/|^\.cache/|[Ii]somorphic'
REMOTE="${TSP_REMOTE:-$(git remote | grep -x tsp || echo origin)}"
DRY=0; [ "${1:-}" = "--dry-run" ] && DRY=1
git fetch -q "$REMOTE" --tags --force
MAIN="$REMOTE/main"; TEWFIK="$REMOTE/tewfik"
FROM="$(git rev-parse -q --verify 'refs/tags/synced-to-main^{commit}' 2>/dev/null || git merge-base "$MAIN" "$TEWFIK")"

declare -A on_main=()
while read -r mark sha; do [ "$mark" = "-" ] && on_main[$sha]=1; done < <(git cherry "$MAIN" "$TEWFIK")

PICK=()
for c in $(git rev-list --reverse --no-merges "$TEWFIK" "^$FROM" "^$MAIN"); do
  [ -n "${on_main[$c]:-}" ] && { echo "already $(git log -1 --format='%h %s' "$c")"; continue; }
  files="$(git diff-tree --no-commit-id --name-only -r "$c")"
  held="$(grep -cE "$HELD_BACK" <<<"$files" || true)"; total="$(grep -c . <<<"$files" || true)"
  if [ "$held" -eq "$total" ]; then echo "skip    $(git log -1 --format='%h %s' "$c")"; continue; fi
  if [ "$held" -gt 0 ]; then
    echo "sync-to-main: $(git log -1 --format='%h %s' "$c") mixes held-back and shared paths; split it first." >&2; exit 1
  fi
  echo "carry   $(git log -1 --format='%h %s' "$c")"; PICK+=("$c")
done
[ "$DRY" -eq 1 ] && exit 0

WORK="$(mktemp -d)"
git worktree add -q --detach "$WORK" "$MAIN"
for c in ${PICK[@]+"${PICK[@]}"}; do
  if ! git -C "$WORK" cherry-pick "$c" >/dev/null 2>&1; then
    # The committed PDF is rebuilt on each branch, so it conflicts on every
    # carry that touches the report: keep main's and rebuild it below.
    if [ "$(git -C "$WORK" diff --name-only --diff-filter=U)" = "report/main.pdf" ]; then
      git -C "$WORK" checkout HEAD -- report/main.pdf
      git -C "$WORK" -c core.editor=true cherry-pick --continue >/dev/null
    else
      echo "sync-to-main: conflict on $(git log -1 --format='%h %s' "$c"); resolve in $WORK, then push $REMOTE HEAD:main and move the tag by hand." >&2; exit 1
    fi
  fi
  if git -C "$WORK" diff --name-only HEAD~1 HEAD | grep -q '^report/'; then
    (cd "$WORK/report" && make clean >/dev/null 2>&1 && make >/dev/null 2>&1) || { echo "sync-to-main: the report does not build on main after $(git log -1 --format='%h' "$c"); see $WORK/report/main.log" >&2; exit 1; }
    git -C "$WORK" add report/main.pdf && git -C "$WORK" commit -q --amend --no-edit
  fi
done
git -C "$WORK" push -q "$REMOTE" HEAD:main
git worktree remove --force "$WORK"
git fetch -q "$REMOTE"
if git diff --name-only "$MAIN" "$TEWFIK" | grep -vqE "$HELD_BACK|^report/main\.pdf$"; then
  echo "sync-to-main: main holds changes tewfik lacks (Yousra's?); merge main into tewfik by hand." >&2
  git tag -f synced-to-main "$TEWFIK" >/dev/null && git push -q -f "$REMOTE" synced-to-main
  exit 1
fi
BACK="$(mktemp -d)"
git worktree add -q --detach "$BACK" "$TEWFIK"
git -C "$BACK" merge -q -s ours --no-edit -m "Record main as merged into tewfik" \
  -m "Every commit of main is already on tewfik, carried by sync-to-main.sh under another hash; the merge keeps tewfik's tree and lets the next merge between them start from here." "$MAIN"
git -C "$BACK" push -q "$REMOTE" HEAD:tewfik
git worktree remove --force "$BACK"
git fetch -q "$REMOTE"
git tag -f synced-to-main "$TEWFIK" >/dev/null && git push -q -f "$REMOTE" synced-to-main
echo "main is at $(git rev-parse --short "$MAIN"); ${#PICK[@]} carried; main recorded in tewfik at $(git rev-parse --short "$TEWFIK")"
echo "in the coursework tree, take it with: git subtree pull --prefix=Master/M1/S7/Programming/Project-TSPSolver $REMOTE tewfik"

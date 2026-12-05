#!/usr/bin/env bash
# Fetch the fifteen TSPLIB 95 instances the solver is run on, into
# solution/TSP-instances/coord/ and solution/TSP-instances/lower_diag/.
#
#   bash fetch-instances.sh            download what is missing
#   bash fetch-instances.sh --force    download all fifteen again
#
# The instances are TSPLIB's (G. Reinelt, Heidelberg University), which states
# no terms for redistributing them, so this repository does not carry them: it
# fetches them from the library itself. Each file is checked against the
# SHA-256 of the copy the course distributed, the one our results were
# computed on; a file that differs is kept, and named at the end.
# TSPLIB_URL overrides the source, for a mirror.
set -euo pipefail

BASE="${TSPLIB_URL:-https://comopt.ifi.uni-heidelberg.de/software/TSPLIB95/tsp}"
FORCE=0
case "${1:-}" in
  --force) FORCE=1 ;;
  "") ;;
  *) sed -n '2,7p' "$0"; exit 2 ;;
esac
command -v curl >/dev/null || { echo "fetch-instances: curl is needed" >&2; exit 1; }
command -v gunzip >/dev/null || { echo "fetch-instances: gunzip is needed" >&2; exit 1; }
sha256() { if command -v sha256sum >/dev/null; then sha256sum | cut -c1-64; else shasum -a 256 | cut -c1-64; fi; }

DEST="$(cd "$(dirname "$0")" && pwd)/solution/TSP-instances"
TMP="$(mktemp)"
trap 'rm -f "$TMP"' EXIT
fetched=0; kept=0; differ=""

# folder (how the weights are given), name, SHA-256 of the course's copy
while read -r folder name sum; do
  out="$DEST/$folder/$name.tsp"
  if [ -s "$out" ] && [ "$FORCE" -eq 0 ]; then kept=$((kept + 1)); continue; fi
  mkdir -p "$DEST/$folder"
  if ! curl -fsSL --retry 2 "$BASE/$name.tsp.gz" | gunzip >"$TMP"; then
    echo "fetch-instances: could not fetch $name from $BASE" >&2; exit 1
  fi
  mv "$TMP" "$out"
  fetched=$((fetched + 1))
  [ "$(sha256 <"$out")" = "$sum" ] || differ="$differ $name"
done <<'LIST'
coord att48 7a7b04423c4463e873ec5d1f0592ad4a5cba168018e3f4edfd7f7e541fde03ac
coord berlin52 8496a5838133e3c3eb25a9fa8893b1ac302593fc8dc325350643a0cabd8abadc
coord burma14 c2f10b100ad1a00bba19094e33ab3c05fb50203352151e23252eba6f85d5c3e7
coord ch130 b9304715dff0085925598a51f36c24b7cf390cb991bd8262f061dd7497bd8742
coord eil76 74a81d109969e0e46ecc62ff9bd051bfce36b508326bfcd22168e58d03af2447
coord pr1002 2211b491e3b8c6ad087d58ead2a8480f9b1bb006fc4b9a245fc594cedd2ee8a7
coord pr299 5d6f56b38a570e6cb30742b5ef112026f18600828a80993c3f047d20760d976f
coord pr76 5746518c9358041835e887663ad6c8b65432ff4b21eabf69e46417b4324ddcec
coord st70 60c09e8886609bf22d6dc699fe7d7aa1924207d084578aad1a377ec65cf15b1b
coord ulysses16 46064545dbb24b7f53b9b26802b422a903d92bc51ab835a73ec15733ab3cac46
lower_diag dantzig42 44e695b2084b13fe3efe790c783a4db1745df8947a482b1c8edcda63cb15b29d
lower_diag gr17 b18d6060189534ec7c6ea3b50b6ba793d1a3bd22b38e99bf9f422338ffa203fa
lower_diag gr21 3ff0ab452689b2e9ffb7aa206a7dcee4e6053dbb915afa99e66005f84e8b54b4
lower_diag gr24 7fcf61204842785f06c58e7098a3e1eb2786831179e115645083ce500c065779
lower_diag gr48 34270ecc31771f784582a9e0facc0b59fa7b231fb69c203ff9f0a76bf211dbfe
LIST

echo "fetch-instances: $fetched fetched, $kept already there, in $DEST"
if [ -n "$differ" ]; then
  echo "fetch-instances: these differ from the copy our results were computed on:$differ" >&2
fi

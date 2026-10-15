#!/usr/bin/env bash
# Write the locks of the M1 environments from the envs as installed on this machine.
# Run it after changing a declaration (<env>.yml) and updating the env from it:
#
#   conda env update --name m1ai --file m1ai.yml --prune
#   ./lock-environments.sh m1ai
#
# Each env gets two locks: <env>.conda.lock, conda's explicit list of package URLs
# with their md5 sums, and <env>.pip-requirements.txt, the packages pip installed,
# each pinned. install-environments.sh rebuilds an env from exactly these two.
set -euo pipefail

here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
all_environments=(m1ai operations_research)
environments=("${@:-${all_environments[@]}}")
conda="${CONDA_EXE:-$HOME/miniforge3/bin/conda}"

for environment in "${environments[@]}"; do
  {
    echo "# $environment, locked $(date +%F) from $environment.yml. Rebuild: ./install-environments.sh $environment"
    "$conda" list --name "$environment" --explicit --md5
  } > "$here/$environment.conda.lock"
  {
    echo "# $environment, the packages pip installed, locked $(date +%F) from $environment.yml."
    # conda marks what pip installed with the channel "pypi".
    "$conda" list --name "$environment" | awk '$NF == "pypi" { print $1 "==" $2 }'
  } > "$here/$environment.pip-requirements.txt"
  echo "$environment: $(grep -c '^https' "$here/$environment.conda.lock") conda packages," \
       "$(grep -vc '^#' "$here/$environment.pip-requirements.txt") from pip"
done

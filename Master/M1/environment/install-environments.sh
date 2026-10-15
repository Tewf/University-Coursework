#!/usr/bin/env bash
# Build the M1 Python environments from their locks, byte for byte the same on every
# Linux x86-64 machine: the laptop, the Ensimag lab PCs, anywhere else. Installs
# Miniforge into the home folder first when no conda is found (no root needed),
# then registers each env's Jupyter kernels for the current user.
#
#   ./install-environments.sh                    # every env below
#   ./install-environments.sh m1ai               # only the ones named
#
# Running it again rebuilds an env from scratch to match its lock exactly.
set -euo pipefail

here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
all_environments=(m1ai operations_research)
environments=("${@:-${all_environments[@]}}")
miniforge_prefix="${MINIFORGE_PREFIX:-$HOME/miniforge3}"
# One download at a time: on a slow link conda's five parallel streams drop the
# connection on the largest packages (the CUDA libraries are several hundred MB).
export CONDA_FETCH_THREADS="${CONDA_FETCH_THREADS:-1}"

find_conda() {
  for candidate in "${CONDA_EXE:-}" "$miniforge_prefix/bin/conda" "$(command -v conda || true)"; do
    if [[ -n "$candidate" && -x "$candidate" ]]; then echo "$candidate"; return; fi
  done
}

install_miniforge() {
  local installer
  installer="$(mktemp --suffix=.sh)"
  echo "No conda found: installing Miniforge into $miniforge_prefix"
  curl -fsSL -o "$installer" \
    "https://github.com/conda-forge/miniforge/releases/latest/download/Miniforge3-Linux-x86_64.sh"
  bash "$installer" -b -p "$miniforge_prefix"
  rm -f "$installer"
  echo "To have conda in every new shell: $miniforge_prefix/bin/conda init bash"
}

register_kernels() {
  local environment="$1" prefix="$2"
  "$prefix/bin/python" -m ipykernel install --user \
    --name "$environment" --display-name "Python ($environment)"
  # Data Acquisition's handouts and the partner's shared project name the kernel the
  # staff's env registers, datacq. m1ai keeps that env's pins, so it answers to the
  # name and those notebooks open unchanged.
  if [[ "$environment" == m1ai ]]; then
    "$prefix/bin/python" -m ipykernel install --user \
      --name datacq --display-name "Python (datacq, served by m1ai)"
  fi
  # xeus-cpp ships its own C++ kernels inside the env; expose them to the user too.
  for kernel in "$prefix"/share/jupyter/kernels/xcpp*; do
    [[ -d "$kernel" ]] && "$prefix/bin/jupyter" kernelspec install --user --replace "$kernel"
  done
  return 0
}

conda="$(find_conda)"
if [[ -z "$conda" ]]; then
  install_miniforge
  conda="$miniforge_prefix/bin/conda"
fi
[[ "$(uname -sm)" == "Linux x86_64" ]] || { echo "The locks are for Linux x86-64 only." >&2; exit 1; }

for environment in "${environments[@]}"; do
  conda_lock="$here/$environment.conda.lock"
  pip_lock="$here/$environment.pip-requirements.txt"
  [[ -f "$conda_lock" ]] || { echo "No lock for '$environment' in $here" >&2; exit 1; }
  echo "== $environment"
  # An explicit lock is installed as listed, with no solve: the same files everywhere.
  "$conda" create --yes --quiet --name "$environment" --file "$conda_lock"
  # Not `conda run`: on the laptop it has been seen running another env's python.
  prefix="$("$conda" env list | awk -v name="$environment" '$1 == name { print $NF }')"
  [[ -x "$prefix/bin/python" ]] || { echo "Cannot find the '$environment' env after creating it" >&2; exit 1; }
  # --no-deps: the lock already lists every dependency, pinned.
  "$prefix/bin/python" -m pip install --quiet --no-deps --requirement "$pip_lock"
  register_kernels "$environment" "$prefix"
done

echo "Kernels now registered:"
"$prefix/bin/jupyter" kernelspec list
CONDA_EXE="$conda" "$here/check-environments.sh" "${environments[@]}"

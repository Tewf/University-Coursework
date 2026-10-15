#!/usr/bin/env bash
# Prove the M1 environments work on this machine: import every library the
# coursework imports, then run each native solver once, since a broken native
# library shows up only when it runs (CP-SAT segfaulted at solve(), not at import,
# before pyarrow moved to pip). Exits non-zero on the first env that fails.
#
#   ./check-environments.sh                  # every env
#   ./check-environments.sh m1ai             # only the ones named
set -euo pipefail

all_environments=(m1ai operations_research)
environments=("${@:-${all_environments[@]}}")
conda="${CONDA_EXE:-$HOME/miniforge3/bin/conda}"
command -v "$conda" > /dev/null || conda="$(command -v conda)"

# shellcheck disable=SC2034  # read by name below, through ${!check_variable}
check_m1ai='
# ortools first: once the conda libtorch is loaded, CP-SAT crashes (see m1ai.yml).
from ortools.sat.python import cp_model
import importlib
for name in ("IPython PIL bs4 click dokusan duckdb ipywidgets matplotlib mlxtend networkx "
             "numpy ortools pandas pyDatalog pybind11 pyreadr pytest requests scipy seaborn "
             "sklearn torch torchinfo torchvision tqdm z3 ucimlrepo pyarrow openpyxl "
             "nbformat nbconvert yaml tensorboard").split():
    importlib.import_module(name)
print("  imports: all")
import torch
device = "cuda" if torch.cuda.is_available() else "cpu"
x = torch.randn(512, 512, device=device); (x @ x).sum().item()
print(f"  torch {torch.__version__}, a matmul on {device}:",
      torch.cuda.get_device_name(0) if device == "cuda" else "no NVIDIA driver, CPU only")
model = cp_model.CpModel(); v = model.NewIntVar(0, 9, "v"); model.Maximize(v)
solver = cp_model.CpSolver(); assert solver.StatusName(solver.Solve(model)) == "OPTIMAL"
print("  CP-SAT: OPTIMAL")
from pyDatalog import pyDatalog
pyDatalog.create_terms("X, edge"); +edge("a", "b"); assert len(edge("a", X)) == 1
print("  pyDatalog: answers")
import z3; assert z3.Solver().check() == z3.sat
print("  Z3: sat")
'

# shellcheck disable=SC2034
check_operations_research='
import pulp, highspy, pychoco, yaml, nbformat, nbclient
x = pulp.LpVariable("x", 0, 5); problem = pulp.LpProblem("check", pulp.LpMaximize); problem += x
problem.solve(pulp.HiGHS(msg=False)); assert pulp.value(x) == 5
print("  PuLP on HiGHS: optimal")
model = pychoco.Model(); y = model.intvar(0, 9); model.arithm(y, ">", 4).post()
assert model.get_solver().solve()
print("  pychoco: solved")
'

for environment in "${environments[@]}"; do
  prefix="$("$conda" env list | awk -v name="$environment" '$1 == name { print $NF }')"
  [[ -x "$prefix/bin/python" ]] || { echo "$environment: not installed" >&2; exit 1; }
  echo "== $environment ($prefix)"
  check_variable="check_$environment"
  (cd /tmp && "$prefix/bin/python" -I -c "${!check_variable}")
done
echo "All checked environments work."

"""The one random seed every Machine Learning lab uses.

Each lab imports SEED and calls seed_everything() in its first code cell, so a
rerun of any notebook prints exactly the numbers its answers quote. Changing
the value here changes every lab at once: each must then be rerun and its
answers checked again.

    import sys; from pathlib import Path
    sys.path.insert(0, str(Path.cwd().parents[1]))   # this folder, from <Lab>/solution/
    from seed import SEED, seed_everything
    seed_everything()

Wherever a library takes its own seed (random_state=..., a torch Generator),
pass SEED to it as well: seed_everything() fixes the global generators only.
"""

import os
import random

import numpy as np

SEED = 2024  # the value Lab 5's subject sets; every other lab follows it


def seed_everything(seed=SEED):
    """Seed Python's, NumPy's and, when installed, PyTorch's random generators.

    The same steps as the seed_everything() Lab 5's subject gives, so that lab
    keeps its numbers; torch is imported only if present, since Labs 1 to 4
    do not use it. Returns the seed used.
    """
    random.seed(seed)
    os.environ["PYTHONHASHSEED"] = str(seed)
    np.random.seed(seed)
    try:
        import torch
    except ImportError:
        return seed
    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)
    torch.backends.cudnn.deterministic = True
    return seed

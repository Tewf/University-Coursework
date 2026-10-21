# Lab6: Fine-tuning a pretrained ResNet18

Turning an ImageNet-pretrained ResNet18 into an object detector for VOC
images, by training a classifier-and-regressor head on top of its features.

## State

Done: the two heads in `model.py`, the two loops in `utils.py`, the loaders,
optimiser and epochs in the notebook, and the three questions answered under
their cells, in the staff's notebook completed as the hand-in and executed on
the GPU (97 s of training for 15 epochs).

- The data: 5717 training and 2911 validation samples, each a `(3, 224, 224)`
  image in `[0, 1]`, a box as `(cx, cy, w, h)` fractions of the side, and a
  label in 0 to 19; `person` is 19.4 % of the training images.
- The detector: the frozen trunk's 11 176 512 parameters and two heads of
  331 544 trainable ones (512 to 256 to 128, then 20 scores or 4 sigmoid
  coordinates). The trunk is kept in eval mode while the heads train, so its
  batch-normalisation statistics stay ImageNet's.
- Training: Adam at 0.001 on the heads only, batches of 64, 15 epochs,
  cross-entropy plus smooth L1 summed. Validation accuracy 0.692 after one
  epoch, 0.78 to 0.79 from epoch 3 on (best 0.7922 at epoch 12, 0.7894 at the
  end); the training loss keeps falling to 0.56 while the validation loss sits
  at 0.68 to 0.71 from epoch 6.
- Boxes: mean IoU 0.472 on the validation images (0.382 for the mean training
  box drawn on every image), IoU at least 0.5 on 50.5 % of them (27.8 % for
  that constant box); smooth L1 0.0119, about 25 pixels of absolute error per
  coordinate. The predicted centres crowd into the middle of the image, since
  the trunk's average pool discards position; `chair` (0.35) is the worst
  class. The answers list six improvements, the spatial map before the pool
  first.

## Layout

- `solution/` holds the hand-in `Lab6-fine-tuning.ipynb` (the staff's
  notebook, every blank filled, every question answered under its cell,
  executed in place with `nbconvert`), the staff's two modules with their
  blanks filled, `model.py` and `utils.py` (the latter also gained `box_iou`,
  `predict_loader` and `plot_curves`), `seed.py` linked from the course
  folder, `data`, a link to `../data` that the command below creates (ignored
  by git like its target), and two small files the run writes for
  the book: `curves.json` (the four per-epoch lists) and `predictions.json`
  (accuracy, IoU and the first ten boxes on the validation set). The run also
  writes `runs/`: the TensorBoard trace and `heads.pt`, the trained heads'
  weights; `runs/` is ignored by git.

## What the handout provides

`handout/` holds the subject notebook, the two modules it imports, and a short
note on where the data comes from.

- `model.py`: the detector class. The frozen ResNet18 trunk is given; the
  classifier head and the bounding-box head are left blank.
- `utils.py`: normalisation, plotting and prediction are given; the training
  and validation loops are left blank.

## The data is not tracked

The notebook loads `train_data.pt` and `validation_data.pt` from a `data/`
folder beside wherever it runs; the archive also carried a `test_data.pt` the
subject never opens. All three come from the staff's FileSender link in
`handout/readme.md`: one `Archive.zip` of 1.8 GB that unpacks to 6.9 GB
(3.4 GB of training, 1.75 GB each of validation and test). The three tensors,
fetched on 2026-10-15, sit in this folder's `data/`. The 1.8 GB archive is
deleted, and FileSender links expire. `data/` and the `runs/` traces
TensorBoard writes are both ignored by the repository `.gitignore`.

Each file is a pickled `TensorDataset`. Since PyTorch 2.6 a bare `torch.load`
refuses anything but plain tensors, so the subject's two loading lines fail as
written. Their pickles reference only torch's own classes (checked with
`pickletools`, without loading them), so allowing that one class is safe:

```python
from torch.utils.data import TensorDataset
torch.serialization.add_safe_globals([TensorDataset])
```

## Running it

Every lab runs in `m1ai`, the M1 environment that
[install-environments.sh](../../../../environment/install-environments.sh) builds once per machine:

```bash
../../../../environment/install-environments.sh m1ai   # once per machine
conda activate m1ai
ln -s ../data solution/data                             # once: the tensors beside the notebook
(cd solution && jupyter nbconvert --to notebook --execute --inplace Lab6-fine-tuning.ipynb)   # about 2 min on the GPU
```

The notebook picks the GPU when `torch.cuda.is_available()` and the CPU
otherwise. On the RTX 4060 the whole notebook runs in under two minutes, the
training 97 s (6.5 s an epoch, under 1 GB of VRAM, since the frozen trunk
keeps no graph); on a CPU count several minutes an epoch. Loading the two
datasets and their normalised copies takes about 10 GB of RAM. The first run
also downloads the ImageNet ResNet18 weights (about 45 MB) into torch's cache.
Every random draw is seeded with 2024 through `seed.py`; two executions on
this GPU printed the same log to the last digit.

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Introduction to AI/Labs - Machine Learning/Lab 6 - Fine-Tuning a Pretrained Model.md`.

## Source material

The lab notebook and its two modules are by Nguyen Kim Thang (UGA) and are not
redistributed here: see [NOTICE](../../../../../../NOTICE). They sit in `handout/`, and
`.publishignore` keeps that directory out of this copy.

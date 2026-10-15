# Lab6: Fine-tuning a pretrained ResNet18

Turning an ImageNet-pretrained ResNet18 into an object detector for VOC
images, by training a classifier-and-regressor head on top of its features.

## State

Not started. Everything it needs is now here: the two modules arrived in a
second archive on 2026-10-15, and the data is fetched and unpacked into
`data/` below. All
five questions are pending, and so are the blanks in both modules.

## What the handout provides

`handout/` holds the subject notebook, the two modules it imports, a short
note on where the data comes from, and the archive they were unpacked from
(`as-downloaded.zip`, whose copy of the notebook is identical to the subject
already here and was left packed).

- `model.py`: the detector class. The frozen ResNet18 trunk is given; the
  classifier head and the bounding-box head are left blank.
- `utils.py`: normalisation, plotting and prediction are given; the training
  and validation loops are left blank.

## The data is not tracked

The notebook loads `train_data.pt` and `validation_data.pt` from a `data/`
folder beside wherever it runs; the archive also carries a `test_data.pt` the
subject never opens. All three come from the staff's FileSender link in
`handout/readme.md`: one `Archive.zip` of 1.8 GB that unpacks to 6.9 GB
(3.4 GB of training, 1.75 GB each of validation and test). The archive and its
unpacked files, fetched on 2026-10-15, sit in this folder's `data/`.
FileSender links expire, so keep the archive. `data/` and the `runs/` traces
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
```

The work starts in `solution/`, from copies of the subject and both modules,
with `data/` beside them. `handout/` never changes:

```bash
mkdir -p solution
cp handout/Lab6-fine-tuning.ipynb handout/model.py handout/utils.py solution/
ln -s ../data solution/data
jupyter lab solution/Lab6-fine-tuning.ipynb
```

The first run also downloads the ImageNet ResNet18 weights (about 45 MB) into
torch's cache.

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Introduction to AI/Labs - Machine Learning/Lab 6 - Fine-Tuning a Pretrained Model.md`.

## Source material

The lab notebook and its two modules are by Nguyen Kim Thang (UGA) and are not
redistributed here: see [NOTICE](../../../../../../NOTICE). They sit in `handout/`, and
`.publishignore` keeps that directory out of this copy.

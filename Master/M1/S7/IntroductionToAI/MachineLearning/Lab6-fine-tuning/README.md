# Lab6: Fine-tuning a pretrained ResNet18

Turning an ImageNet-pretrained ResNet18 into an object detector for VOC
images, by training a classifier-and-regressor head on top of its features.

## State

Not started. Everything it needs is now here: the two modules arrived in a
second archive on 2026-10-15, and the data is fetched into `data/` below. All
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
folder beside wherever it runs. They come from the staff's FileSender link in
`handout/readme.md`: one `Archive.zip` of about 1.3 GB that unpacks to about
5.5 GB. A copy fetched on 2026-10-15 sits in this folder's `data/`.
FileSender links expire, so keep that copy. `data/` and the `runs/` traces
TensorBoard writes are both ignored by the repository `.gitignore`.

## Running it

One conda environment serves every lab, declared in `../../environment.yml`:

```bash
conda env create -f ../../environment.yml
conda activate m1ai-intro-ai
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

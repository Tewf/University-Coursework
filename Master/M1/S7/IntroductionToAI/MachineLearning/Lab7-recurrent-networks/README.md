# Lab7: Recurrent networks for time-series prediction

Predicting building humidity from the CUBEMS sensor data with a hand-built
RNN and LSTM, one step ahead and then several.

## State

All five questions are answered in `Lab7-recurrent-networks-solved.ipynb` at
the root and committed with its output. Each question has its own answer cell,
which quotes the run's numbers. The notebook runs top to bottom in about 10
minutes on the CPU build of PyTorch: six models, each trained for the 20 epochs
the subject sets, seeded with the shared `SEED` (2024) from `../seed.py` before
each model is built. No model file is written.

Three things the run settles:

- **One minute ahead, the networks copy their input.** The RNN reaches 0.290
  %RH of test MAE and the LSTM 0.267. Repeating the last observed minute, the
  no-learning baseline the notebook adds, scores 0.257 and beats both.
- **The LSTM brings no clear gain at these window lengths.** It has four times
  the parameters (4 513 against 1 153). It leads by 0.02 %RH one minute ahead,
  ties at 10 → 10 and trails at 30 → 10, all from a single seed.
- **Ten minutes ahead costs about 0.75 %RH.** Thirty input minutes beat ten
  for the RNN (0.714 against 0.770) but not for the LSTM (0.788 against
  0.774), and repeating the last value still wins at 0.575.
  The error is flat across the ten predicted minutes, because reading the last
  ten hidden states makes each output a ten-minute forecast. A head on the
  last hidden state alone is the untested next step.

## What the handout provides

`handout/` holds the subject notebook only. The lab root also carries a
windowing-and-training helper module, the CUBEMS humidity data as a CSV, and
the archive it was unpacked from.

## Running it

One conda environment serves every lab, declared in `../../environment.yml`:

```bash
conda env create -f ../../environment.yml
conda activate m1ai-intro-ai
```

The answered notebook is at the root, under the `-solved` suffix that tells it
apart from the subject it was filled from:

```bash
jupyter lab Lab7-recurrent-networks-solved.ipynb
```

To start over from the blank subject, copy it out under that same suffix. The
copy is what gets committed; `handout/` never changes:

```bash
cp handout/Lab7-recurrent-networks.ipynb Lab7-recurrent-networks-solved.ipynb
```

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Introduction to AI/Labs - Machine Learning/Lab 7 - Deep Learning/Lab 7 - Deep Learning.md`.

## Source material

The lab notebook and its helper module are by Nguyen Kim Thang (UGA) and are
not redistributed here: see [NOTICE](../../../../../../NOTICE). `handout/` and
the helper both stay with the work on the private side, and `.publishignore` keeps them out of this copy.

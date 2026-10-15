# Lab7: Recurrent networks for time-series prediction

Forecasting the humidity of one zone of a Bangkok office building (the CUBEMS sensor data) from the minutes just before: a small RNN and an LSTM written by hand, first one minute ahead, then ten minutes at once from ten or thirty minutes of input, each judged against simply repeating the last value.

## State

Done: the five questions, answered in the staff's notebook completed as the hand-in, executed once on the CPU build of PyTorch (about ten minutes: six models, each trained for the 20 epochs the subject sets, seeded with 2024 before it is built), and an explained Quarto book of four chapters that shows the stored outputs and never retrains.

- One minute ahead, the networks copy their input: the RNN reaches 0.290 %RH of test MAE and the LSTM 0.267, while repeating the last observed minute scores 0.257 and beats both.
- The LSTM brings no clear gain at these window lengths: four times the parameters (4 513 against 1 153), a lead of 0.02 %RH one minute ahead, a tie at 10 → 10 and a loss at 30 → 10, all from a single seed.
- Ten minutes ahead costs about 0.75 %RH. Thirty input minutes help the RNN (0.714 against 0.770) but not the LSTM (0.788 against 0.774), and repeating the last value still wins at 0.575. The error is flat across the ten predicted minutes, because reading the last ten hidden states makes each output a ten-minute forecast; a head on the last hidden state alone is the untested next step.

## Layout

- `solution/` holds the hand-in `Lab7-recurrent-networks.ipynb` (the staff's notebook, every blank filled, every question answered under its code, executed), the staff's `utils.py` (windowing, `Trainer`, reconstruction and plotting helpers), the humidity data `data.csv` (15 MB), and `seed.py`.
- `solution-explained/` holds the Quarto book: four chapters following the parts of the lab, plus `recap.json`.

## What the handout provides

The subject notebook, and the staff's files unpacked in `handout/`: the subject again, `utils.py` and `data.csv`, both linked unchanged into `solution/`. No solution was distributed.

## Running it

```bash
conda activate m1ai        # built by ../../../../environment/install-environments.sh
(cd solution && jupyter lab Lab7-recurrent-networks.ipynb)   # about 10 min on a CPU
(cd solution-explained && quarto render)                     # the book, in _book/, from the stored outputs
```

Re-executing the notebook is slow, so it is run in Jupyter rather than with `nbconvert` in place; the seeds make a rerun print the same numbers (the timings aside).

## Where the explanation lives

This folder holds code. The lab note is in the Notes vault, under
`S7/Introduction to AI/Labs - Machine Learning/Lab 7 - Deep Learning/Lab 7 - Deep Learning.md`,
and the concepts under `S7/Introduction to AI/Deep Learning/`.

## Source material

The lab notebook and its helper module are by Nguyen Kim Thang (UGA) and are
not redistributed here: see [NOTICE](../../../../../../NOTICE). The subject sits in
`handout/`, the helper and the data in `solution/`, and `.publishignore` keeps
them out of this copy.

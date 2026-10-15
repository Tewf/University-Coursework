# Python TP2: Image processing with Numpy

Images as Numpy arrays: loading, greyscale, padding, convolution, blurring and edge detection.

## State

All eight questions are answered and run on the ten sample images. The code is
in `solution/` (library, demo and 36 passing tests, the convolution
cross-checked against `scipy.signal.convolve2d`); `solution-explained/` holds
the explained Quarto book, a lesson per question: what is asked, the plan, each step with its keywords, the code from the solution shown and run. The written answer to question 4 is
its own section there.

The `solution/output/` folder the demo writes is generated and git-ignored.

## What the handout provides

`sample_images.zip`, unpacked into `solution/sample_images/` so that the
demo and the book find the pictures beside the code. The archive itself stays
beside this README for reference; the `provided-files/` wrapper it unpacked
into does not.

From `sample_images.zip`:

- `060811_131006_GM6A0103.jpg`
- `060814_073026__M6A0169.jpg`
- `1022.jpg`
- `1062.jpg`
- `1104.jpg`
- `1192.jpg`
- `1320.jpg`
- `1473.jpg`
- `README.txt`
- `bmp_24.bmp`
- `small_image.bmp`

## Layout

`solution/` holds what the handout asks for; `solution-explained/` holds the
explained Quarto book, one section per question, which imports `solution/` and shows its code.

| File | Role |
|------|------|
| [`solution/image_io.py`](solution/image_io.py) | Loading and saving images as arrays (questions 1, 2) |
| [`solution/filters.py`](solution/filters.py) | Greyscale, padding, convolution, box and Gaussian blur, Sobel edges (3, 5 to 8) |
| [`solution/demo.py`](solution/demo.py) | Runs every filter over a folder of images |
| `solution/test_*.py` | The checks, including the scipy cross-check of the convolution |
| [`solution-explained/`](solution-explained/) | A lesson per question: what is asked, the plan, each step with its keywords, the code from the solution shown and run; includes the written answer to question 4 |
| `solution/sample_images/`, `sample_images.zip` | The handout's pictures |

The library functions take paths as arguments and never name a folder; only
the demo has defaults (`sample_images/` in, `output/` out).

## Running it

```bash
conda activate m1ai-programming
cd solution
python -m pytest -q
python demo.py
cd ../solution-explained
quarto render   # kernel "Python (m1ai-programming)"; the output _book/ is committed and served by the site
```

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Programming/TP - Python/TP2 - Image Processing with Numpy.md`.

## Source material

The handout is by E. Foussard (UGA) and is **not redistributed here**: see
[NOTICE](../../../../../../NOTICE). It sits in `handout/`, the PDF beside the `.txt`
extraction that makes it greppable, and `.publishignore` keeps that whole directory
out of this copy. The code the handout provides is listed above and is
credited in NOTICE.

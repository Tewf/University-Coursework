# Python TP2: Image processing with Numpy

Images as Numpy arrays: loading, greyscale, padding, convolution, blurring and edge detection.

## State

All eight questions are answered and run on the ten sample images. The
library is two modules, the demo writes every filter's output, and 36 pytest
tests pass, the convolution among them checked against
`scipy.signal.convolve2d`. The written answer to question 4 is below.

The `output/` folder the demo writes is not git-ignored yet; it is generated
(13 MB) and should not be committed.

## What the handout provides

Unpacked and set up in place, so this folder reads as a working project
rather than an archive next to a drop zone. The archive itself stays for
reference; the `provided-files/` wrapper it unpacked into does not.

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

| File | Role | Questions |
|------|------|-----------|
| [`image_io.py`](solution/image_io.py) | Image file to Numpy array and back, through Pillow | 1, 2 |
| [`filters.py`](solution/filters.py) | Filters from one image array to another: greyscale, convolution, box and Gaussian blur, Sobel edges | 3, 5 to 8 |
| [`demo.py`](solution/demo.py) | Runs every question over a folder of images and saves the results | all |
| `test_image_io.py`, `test_filters.py` | The docstrings' promises, one test each | |

The library takes paths as arguments and never names a folder; only the demo
has defaults (`sample_images/` in, `output/` out).

## Question 4

For a kernel of m rows and n columns, the image needs m &minus; 1 extra rows and
n &minus; 1 extra columns of zeros in total to keep its size: (m &minus; 1)/2 on
each side for an odd kernel. For an even size one side gets one more, on the
top or left. `filters.padding_for_kernel` returns exactly that, in the form
`np.pad` takes.

## Running it

```bash
conda activate m1ai-programming
python -m pytest -q          # 36 passed
python demo.py               # sample_images/ -> output/<filter>/, about 13 s
python demo.py --images my_photos --output out --blur-sizes 3 5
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

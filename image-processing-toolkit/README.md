# 🖼️ Image Processing Toolkit — Python & MATLAB

[![Tests](https://github.com/dokess-07/image-processing-toolkit/actions/workflows/tests.yml/badge.svg)](https://github.com/dokess-07/image-processing-toolkit/actions)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![MATLAB](https://img.shields.io/badge/MATLAB-compatible-orange)
![License](https://img.shields.io/badge/license-MIT-green)

Basic digital image processing implemented **from scratch** in two languages — **Python (NumPy)** and **MATLAB** — with the same set of operations in each, so the two approaches can be compared side by side.

Mini-project by **API2 – Groupe 4**, **ENSA Khouribga**, supervised by **Pr. ABOUTABIT**.

![Demo results](assets/demo_results.png)

## ✨ Features

| Part | Operations |
|------|------------|
| **I. Input / Output** | read, display and save an image |
| **II. Black & white** | black image, white image, checkerboard, negative |
| **III. Grayscale metrics** | luminance (mean), contrast (variance), depth (max value) |
| **IV. Elementary operations** | invert, horizontal flip, stack vertically / horizontally |
| **VI. RGB images** | random RGB image, horizontal / vertical symmetry, RGB → grayscale |

## 📁 Project structure

```
.
├── image_processing/     # Python package (one module per project part)
│   ├── io.py             # Part I
│   ├── basic.py          # Part II
│   ├── grayscale.py      # Parts III & IV
│   ├── compose.py        # Part IV (stacking)
│   └── rgb.py            # Part VI
├── matlab/               # Equivalent MATLAB functions (one per file)
├── examples/demo.py      # Runs every operation on a sample image
├── tests/                # pytest unit tests
├── assets/               # Sample image + demo output
├── docs/presentation.pptx# Project report / slides (French)
├── requirements.txt
└── LICENSE
```

## 🚀 Getting started

### Python

```bash
git clone https://github.com/dokess-07/image-processing-toolkit.git
cd image-processing-toolkit

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python examples/demo.py --show   # run the demo
```

Use it in your own code:

```python
from image_processing import load_image, invert, to_grayscale, show_image

img = load_image("assets/sample.png")[..., :3]
show_image(to_grayscale(img))
show_image(invert(img))
```

### MATLAB

Open MATLAB, `cd` into the `matlab/` folder and run:

```matlab
MainTest
```

Or call functions individually:

```matlab
img = lectureImage('../assets/sample.png');
imshow(symetrieV(img))
```

## 🧪 Tests

```bash
pip install -r requirements-dev.txt
pytest
```

## 🔁 Python ↔ MATLAB function map

| Operation | Python | MATLAB |
|-----------|--------|--------|
| Read image | `load_image` | `lectureImage` |
| Display | `show_image` | `AfficheImage` |
| Save | `save_image` | `SaveImage` |
| Black image | `black_image` | `image_Noir` |
| White image | `white_image` | `image_blanche` |
| Checkerboard | `checkerboard` | `Noir_Blanc` |
| Negative | `negative` | `Negatif` |
| Luminance | `luminance` | `Luminance` |
| Contrast | `contrast` | `Contrast` |
| Depth | `depth` | `Profondeur` |
| Invert | `invert` | `inverser` |
| Horizontal flip | `flip_horizontal` | `flipH` |
| Stack vertical | `stack_vertical` | `PoserV` |
| Stack horizontal | `stack_horizontal` | `PoserH` |
| Random RGB | `random_rgb_image` | `initImageRGB` |
| Symmetry H / V | `flip_vertical_axis` / `flip_horizontal_axis` | `symetrieH` / `symetrieV` |
| RGB → gray | `to_grayscale` | `grayscale` |

## 🔧 Notes on the code

The algorithms are deliberately written with explicit loops (as required by the course exercises) rather than relying on library shortcuts. Compared with the original submission, this version also fixes a few bugs — see [CHANGELOG.md](CHANGELOG.md).

## 👥 Authors

- Abderrahmane Khayakkoute
- Amine Khettab
- Ahmed Khazzar
- Hajar Ihssane
- Aymen Hafsaoui
- Fousseyni D. Keita

Supervised by **Pr. Aboutabit** — ENSA Khouribga.

## 📄 License

Released under the [MIT License](LICENSE).

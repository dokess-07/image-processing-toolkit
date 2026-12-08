# Changelog

## 1.0.0 — Repository cleanup

### Structure
- Split the single `Projet_Python.py` into a documented `image_processing` package.
- Renamed functions to consistent English `snake_case` names (see the function map in the README).
- Removed hard-coded Windows paths; the demo and `MainTest.m` use the bundled sample image.
- Added tests, CI, license, `.gitignore`, requirements and a demo script.

### Bug fixes (Python)
- `Negatif`: used `==` instead of `=` in the `else` branch, so 1-pixels never became 0. It also modified the input in place.
- `luminance`: returned `sum / height * width` (operator precedence) instead of the mean `sum / (height * width)`.
- `Contrast`: recomputed the luminance for every pixel (O(n²)); now computed once.
- `FlipH`: wrote into the same array it was reading, so the image ended up mirrored only half-way. Now works on a copy.
- `Inverse`: hard-coded `255`, which breaks float images in `[0, 1]`; now adapts to the dtype.
- `grayscale`: used `(max - min) / 2` (that is not lightness); corrected to `(max + min) / 2`.
- `Profondeur`: loops started at index 1 and skipped the first row/column.
- `initImageRGB`: values were integers 0–9, which render as near-black; now random floats in `[0, 1)`.
- `MainTest`: typo `cmap="gary"`.

### Bug fixes (MATLAB)
- `grayscale`: operator precedence made it compute `max + min/2`; also did not index the 3 channels correctly.
- `Luminance`: returned the sum instead of the mean.
- `SaveImage`: used `save` (writes a `.mat` file) instead of `imwrite`.
- `initImageRGB`: removed the unused argument.
- Removed `fact.m` (unrelated to the project) and `Ouvrir_Image.m` (duplicate of `lectureImage.m`).

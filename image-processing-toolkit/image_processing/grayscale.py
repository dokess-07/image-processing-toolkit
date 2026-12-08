"""Parts III & IV - Grayscale images and elementary operations."""

from __future__ import annotations

import numpy as np


def luminance(img: np.ndarray) -> float:
    """Mean pixel value of the image."""
    total = 0.0
    for i in range(img.shape[0]):
        for j in range(img.shape[1]):
            total += img[i, j]
    return total / (img.shape[0] * img.shape[1])


def contrast(img: np.ndarray) -> float:
    """Variance of pixel values around the luminance."""
    n_pixels = img.shape[0] * img.shape[1]
    mean = luminance(img)  # computed once, not once per pixel
    total = 0.0
    for i in range(img.shape[0]):
        for j in range(img.shape[1]):
            total += (img[i, j] - mean) ** 2
    return total / n_pixels


def depth(img: np.ndarray):
    """Maximum pixel value of the image."""
    best = img[0, 0]
    for i in range(img.shape[0]):
        for j in range(img.shape[1]):
            if img[i, j] > best:
                best = img[i, j]
    return best


def invert(img: np.ndarray, max_value: float | None = None) -> np.ndarray:
    """Invert an image: ``max_value - pixel``.

    ``max_value`` defaults to 255 for integer images and 1.0 for float images.
    """
    arr = np.asarray(img)
    if max_value is None:
        max_value = 255 if np.issubdtype(arr.dtype, np.integer) else 1.0
    return max_value - arr


def flip_horizontal(img: np.ndarray) -> np.ndarray:
    """Mirror the image left <-> right (new array, input untouched)."""
    arr = np.asarray(img)
    out = arr.copy()
    for i in range(arr.shape[0]):
        for j in range(arr.shape[1]):
            out[i, j] = arr[i, -j - 1]
    return out

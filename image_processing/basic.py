"""Part II - Black and white images."""

from __future__ import annotations

import numpy as np


def black_image(h: int, w: int) -> np.ndarray:
    """Return an h x w black image (all zeros)."""
    return np.zeros((h, w), dtype=float)


def white_image(h: int, w: int) -> np.ndarray:
    """Return an h x w white image (all ones)."""
    return np.ones((h, w), dtype=float)


def checkerboard(h: int, w: int) -> np.ndarray:
    """Return an h x w image alternating black and white pixels."""
    img = black_image(h, w)
    for i in range(h):
        for j in range(w):
            img[i, j] = (i + j) % 2
    return img


def negative(img: np.ndarray) -> np.ndarray:
    """Return the negative of a binary (0/1) image. The input is not modified."""
    out = img.copy()
    for i in range(out.shape[0]):
        for j in range(out.shape[1]):
            out[i, j] = 1 if out[i, j] == 0 else 0
    return out

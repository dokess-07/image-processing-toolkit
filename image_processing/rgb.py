"""Part VI - RGB images."""

from __future__ import annotations

import numpy as np


def random_rgb_image(h: int = 200, w: int = 300, seed: int | None = None) -> np.ndarray:
    """Return an h x w x 3 image with random values in [0, 1)."""
    rng = np.random.default_rng(seed)
    return rng.random((h, w, 3))


def flip_vertical_axis(img: np.ndarray) -> np.ndarray:
    """Mirror top <-> bottom (horizontal symmetry axis)."""
    return np.asarray(img)[::-1]


def flip_horizontal_axis(img: np.ndarray) -> np.ndarray:
    """Mirror left <-> right (vertical symmetry axis)."""
    return np.asarray(img)[:, ::-1]


def to_grayscale(img_rgb: np.ndarray) -> np.ndarray:
    """Convert RGB to grayscale with the lightness method.

    gray = (max(R, G, B) + min(R, G, B)) / 2
    """
    arr = np.asarray(img_rgb)[..., :3].astype(float)
    return (arr.max(axis=2) + arr.min(axis=2)) / 2

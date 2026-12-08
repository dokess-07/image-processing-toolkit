"""Part IV - Combining images."""

from __future__ import annotations

import numpy as np


def stack_vertical(img1: np.ndarray, img2: np.ndarray) -> np.ndarray:
    """Place ``img2`` below ``img1`` (same width required)."""
    return np.concatenate((img1, img2), axis=0)


def stack_horizontal(img1: np.ndarray, img2: np.ndarray) -> np.ndarray:
    """Place ``img2`` to the right of ``img1`` (same height required)."""
    return np.concatenate((img1, img2), axis=1)

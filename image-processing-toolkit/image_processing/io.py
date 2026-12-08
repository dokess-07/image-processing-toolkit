"""Part I - Image input / output."""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np


def load_image(path: str) -> np.ndarray:
    """Read an image file and return its pixel matrix."""
    return plt.imread(path)


def show_image(img: np.ndarray, title: str | None = None) -> None:
    """Display an image (grayscale colormap is used for 2D matrices)."""
    plt.axis("off")
    if title:
        plt.title(title)
    plt.imshow(img, cmap="gray" if img.ndim == 2 else None)
    plt.show()


def save_image(img: np.ndarray, path: str = "output.png") -> None:
    """Save an image matrix to disk."""
    plt.imsave(path, img, cmap="gray" if img.ndim == 2 else None)

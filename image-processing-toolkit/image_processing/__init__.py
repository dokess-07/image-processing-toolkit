"""Image processing from scratch with NumPy and Matplotlib.

Educational mini-project (ENSA Khouribga, API2): basic image I/O, black & white
and grayscale images, elementary operations and RGB manipulation, written
without relying on high-level image libraries.
"""

from .io import load_image, show_image, save_image
from .basic import black_image, white_image, checkerboard, negative
from .grayscale import luminance, contrast, depth, invert, flip_horizontal
from .compose import stack_vertical, stack_horizontal
from .rgb import random_rgb_image, flip_vertical_axis, flip_horizontal_axis, to_grayscale

__version__ = "1.0.0"

__all__ = [
    "load_image", "show_image", "save_image",
    "black_image", "white_image", "checkerboard", "negative",
    "luminance", "contrast", "depth", "invert", "flip_horizontal",
    "stack_vertical", "stack_horizontal",
    "random_rgb_image", "flip_vertical_axis", "flip_horizontal_axis", "to_grayscale",
]

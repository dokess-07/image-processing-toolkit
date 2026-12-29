"""Run every operation on the sample image and save a comparison figure.

Usage:
    python examples/demo.py                 # saves assets/demo_results.png
    python examples/demo.py --show          # also opens an interactive window
    python examples/demo.py path/to/img.png
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from image_processing import (  # noqa: E402
    load_image, invert, flip_horizontal, flip_horizontal_axis,
    flip_vertical_axis, stack_horizontal, to_grayscale,
)

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", nargs="?", default=str(ROOT / "assets" / "sample.png"))
    parser.add_argument("--output", default=str(ROOT / "assets" / "demo_results.png"))
    parser.add_argument("--show", action="store_true", help="open an interactive window")
    args = parser.parse_args()

    img = load_image(args.image)
    rgb = img[..., :3]

    results = [
        ("Original", rgb),
        ("Inverse", invert(rgb)),
        ("Flip horizontal", flip_horizontal(rgb)),
        ("Symmetry (vertical axis)", flip_horizontal_axis(rgb)),
        ("Symmetry (horizontal axis)", flip_vertical_axis(rgb)),
        ("Grayscale", to_grayscale(rgb)),
    ]

    fig, axes = plt.subplots(2, 3, figsize=(12, 7))
    for ax, (title, data) in zip(axes.ravel(), results):
        ax.imshow(data, cmap="gray" if data.ndim == 2 else None)
        ax.set_title(title)
        ax.axis("off")
    fig.tight_layout()
    fig.savefig(args.output, dpi=120)
    print(f"Saved {args.output}")
    if args.show:
        plt.show()


if __name__ == "__main__":
    main()

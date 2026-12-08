import numpy as np
import pytest

from image_processing import (
    black_image, white_image, checkerboard, negative,
    luminance, contrast, depth, invert, flip_horizontal,
    stack_vertical, stack_horizontal,
    random_rgb_image, flip_vertical_axis, flip_horizontal_axis, to_grayscale,
)


def test_black_and_white_images():
    assert black_image(3, 4).shape == (3, 4)
    assert black_image(3, 4).sum() == 0
    assert white_image(3, 4).sum() == 12


def test_checkerboard_alternates():
    img = checkerboard(4, 4)
    assert img[0, 0] == 0 and img[0, 1] == 1 and img[1, 0] == 1 and img[1, 1] == 0


def test_negative_is_involution_and_does_not_mutate():
    img = checkerboard(5, 6)
    original = img.copy()
    neg = negative(img)
    assert np.array_equal(img, original)
    assert np.array_equal(neg, 1 - img)
    assert np.array_equal(negative(neg), img)


def test_luminance_is_mean():
    assert luminance(white_image(10, 20)) == pytest.approx(1.0)
    assert luminance(black_image(10, 20)) == pytest.approx(0.0)
    assert luminance(checkerboard(4, 4)) == pytest.approx(0.5)


def test_contrast_is_variance():
    img = np.random.default_rng(0).random((8, 9))
    assert contrast(img) == pytest.approx(img.var())
    assert contrast(white_image(5, 5)) == pytest.approx(0.0)


def test_depth_is_max():
    assert depth(np.array([[0.1, 0.9], [0.3, 0.2]])) == 0.9
    assert depth(np.array([[5, 1], [2, 3]])) == 5  # max in first cell is kept


def test_invert_float_and_uint8():
    assert np.allclose(invert(np.array([[0.0, 0.25]])), [[1.0, 0.75]])
    assert np.array_equal(invert(np.array([[0, 255]], dtype=np.uint8)), [[255, 0]])


def test_flip_horizontal_matches_numpy_and_keeps_input():
    img = np.arange(12).reshape(3, 4)
    original = img.copy()
    assert np.array_equal(flip_horizontal(img), img[:, ::-1])
    assert np.array_equal(img, original)


def test_stacking_shapes():
    a, b = white_image(2, 3), black_image(2, 3)
    assert stack_vertical(a, b).shape == (4, 3)
    assert stack_horizontal(a, b).shape == (2, 6)


def test_random_rgb_shape_range_and_seed():
    img = random_rgb_image(20, 30, seed=1)
    assert img.shape == (20, 30, 3)
    assert img.min() >= 0 and img.max() < 1
    assert np.array_equal(img, random_rgb_image(20, 30, seed=1))


def test_symmetries():
    img = np.arange(24).reshape(2, 4, 3)
    assert np.array_equal(flip_vertical_axis(img), img[::-1])
    assert np.array_equal(flip_horizontal_axis(img), img[:, ::-1])


def test_grayscale_lightness_formula():
    rgb = np.array([[[1.0, 0.0, 0.0], [0.2, 0.4, 0.6]]])
    gray = to_grayscale(rgb)
    assert gray.shape == (1, 2)
    assert gray[0, 0] == pytest.approx(0.5)
    assert gray[0, 1] == pytest.approx(0.4)

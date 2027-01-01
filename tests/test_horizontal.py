from math import atan, sqrt

import numpy as np
import pytest
from pytest import approx

import ts2vg
from ts2vg.graph.base import NotBuiltError
from ts2vg.graph.types import Float64Vector
from naive_implementations import horizontal_visibility_graph as naive_hvg


def test_basic(sample_ts: list[float]) -> None:
    vg = ts2vg.HorizontalVG()
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1),
        (1, 2),
        (2, 3),
    ]

    assert sorted(sorted(e) for e in out_got) == sorted(sorted(e) for e in out_truth)


def test_basic_2(sample_ts_2: list[float]) -> None:
    vg = ts2vg.HorizontalVG()
    out_got = vg.build(sample_ts_2).edges

    out_truth = [
        (0, 1),
        (0, 2),
        (1, 2),
        (2, 3),
        (2, 5),
        (2, 6),
        (2, 7),
        (2, 8),
        (3, 4),
        (3, 5),
        (4, 5),
        (5, 6),
        (6, 7),
        (7, 8),
        (8, 9),
    ]

    assert sorted(sorted(e) for e in out_got) == sorted(sorted(e) for e in out_truth)


def test_white_noise(white_noise_ts: Float64Vector) -> None:
    ts = white_noise_ts
    xs = list(range(len(ts)))

    vg = ts2vg.HorizontalVG()
    out_got = vg.build(ts, xs).edges

    out_truth = naive_hvg(ts, xs)

    assert sorted(sorted(e) for e in out_got) == sorted(sorted(e) for e in out_truth)


def test_brownian_motion_ts(brownian_motion_ts: Float64Vector) -> None:
    ts = brownian_motion_ts
    xs = list(range(len(ts)))

    vg = ts2vg.HorizontalVG()
    out_got = vg.build(ts, xs).edges

    out_truth = naive_hvg(ts, xs)

    assert sorted(sorted(e) for e in out_got) == sorted(sorted(e) for e in out_truth)


def test_left_to_right(sample_ts: list[float]) -> None:
    vg = ts2vg.HorizontalVG(directed="left_to_right")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1),
        (1, 2),
        (2, 3),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_left_to_right_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.HorizontalVG(directed="left_to_right", weighted="distance")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, approx(sqrt(2.0))),
        (1, 2, approx(sqrt(5.0))),
        (2, 3, approx(sqrt(2.0))),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_left_to_right_sq_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.HorizontalVG(directed="left_to_right", weighted="sq_distance")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, approx(2.0)),
        (1, 2, approx(5.0)),
        (2, 3, approx(2.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_left_to_right_v_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.HorizontalVG(directed="left_to_right", weighted="v_distance")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, approx(1.0)),
        (1, 2, approx(-2.0)),
        (2, 3, approx(-1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_left_to_right_abs_v_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.HorizontalVG(directed="left_to_right", weighted="abs_v_distance")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, approx(1.0)),
        (1, 2, approx(2.0)),
        (2, 3, approx(1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_left_to_right_h_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.HorizontalVG(directed="left_to_right", weighted="h_distance")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, approx(1.0)),
        (1, 2, approx(1.0)),
        (2, 3, approx(1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_left_to_right_abs_h_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.HorizontalVG(directed="left_to_right", weighted="abs_h_distance")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, approx(1.0)),
        (1, 2, approx(1.0)),
        (2, 3, approx(1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_left_to_right_slope(sample_ts: list[float]) -> None:
    vg = ts2vg.HorizontalVG(directed="left_to_right", weighted="slope")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, approx(1.0)),
        (1, 2, approx(-2.0)),
        (2, 3, approx(-1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_left_to_right_abs_slope(sample_ts: list[float]) -> None:
    vg = ts2vg.HorizontalVG(directed="left_to_right", weighted="abs_slope")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, approx(1.0)),
        (1, 2, approx(2.0)),
        (2, 3, approx(1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_left_to_right_angle(sample_ts: list[float]) -> None:
    vg = ts2vg.HorizontalVG(directed="left_to_right", weighted="angle")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, approx(atan(1.0))),
        (1, 2, approx(atan(-2.0))),
        (2, 3, approx(atan(-1.0))),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_left_to_right_abs_angle(sample_ts: list[float]) -> None:
    vg = ts2vg.HorizontalVG(directed="left_to_right", weighted="abs_angle")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, approx(atan(1.0))),
        (1, 2, approx(atan(2.0))),
        (2, 3, approx(atan(1.0))),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_top_to_bottom(sample_ts: list[float]) -> None:
    vg = ts2vg.HorizontalVG(directed="top_to_bottom")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (1, 0),
        (1, 2),
        (2, 3),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_top_to_bottom_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.HorizontalVG(directed="top_to_bottom", weighted="distance")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (1, 0, approx(sqrt(2.0))),
        (1, 2, approx(sqrt(5.0))),
        (2, 3, approx(sqrt(2.0))),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_top_to_bottom_sq_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.HorizontalVG(directed="top_to_bottom", weighted="sq_distance")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (1, 0, approx(2.0)),
        (1, 2, approx(5.0)),
        (2, 3, approx(2.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_top_to_bottom_v_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.HorizontalVG(directed="top_to_bottom", weighted="v_distance")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (1, 0, approx(-1.0)),
        (1, 2, approx(-2.0)),
        (2, 3, approx(-1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_top_to_bottom_abs_v_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.HorizontalVG(directed="top_to_bottom", weighted="abs_v_distance")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (1, 0, approx(1.0)),
        (1, 2, approx(2.0)),
        (2, 3, approx(1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_top_to_bottom_h_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.HorizontalVG(directed="top_to_bottom", weighted="h_distance")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (1, 0, approx(-1.0)),
        (1, 2, approx(1.0)),
        (2, 3, approx(1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_top_to_bottom_abs_h_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.HorizontalVG(directed="top_to_bottom", weighted="abs_h_distance")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (1, 0, approx(1.0)),
        (1, 2, approx(1.0)),
        (2, 3, approx(1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_top_to_bottom_slope(sample_ts: list[float]) -> None:
    vg = ts2vg.HorizontalVG(directed="top_to_bottom", weighted="slope")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (1, 0, approx(1.0)),
        (1, 2, approx(-2.0)),
        (2, 3, approx(-1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_top_to_bottom_abs_slope(sample_ts: list[float]) -> None:
    vg = ts2vg.HorizontalVG(directed="top_to_bottom", weighted="abs_slope")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (1, 0, approx(1.0)),
        (1, 2, approx(2.0)),
        (2, 3, approx(1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_top_to_bottom_angle(sample_ts: list[float]) -> None:
    vg = ts2vg.HorizontalVG(directed="top_to_bottom", weighted="angle")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (1, 0, approx(atan(1.0))),
        (1, 2, approx(atan(-2.0))),
        (2, 3, approx(atan(-1.0))),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_top_to_bottom_abs_angle(sample_ts: list[float]) -> None:
    vg = ts2vg.HorizontalVG(directed="top_to_bottom", weighted="abs_angle")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (1, 0, approx(atan(1.0))),
        (1, 2, approx(atan(2.0))),
        (2, 3, approx(atan(1.0))),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_adjacency_matrix(sample_ts: list[float]) -> None:
    vg = ts2vg.HorizontalVG()
    out_got = vg.build(sample_ts).adjacency_matrix(triangle="upper")

    out_truth = [
        [0, 1, 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 1],
        [0, 0, 0, 0],
    ]

    np.testing.assert_array_equal(out_got, out_truth)


def test_degrees(sample_ts: list[float]) -> None:
    vg = ts2vg.HorizontalVG()
    out_got = vg.build(sample_ts).degrees

    out_truth = [1, 2, 2, 1]

    np.testing.assert_array_equal(out_got, out_truth)


def test_unbuilt() -> None:
    vg = ts2vg.HorizontalVG()
    with pytest.raises(NotBuiltError):
        vg.edges


def test_empty_ts(empty_ts: list[float]) -> None:
    vg = ts2vg.HorizontalVG()
    out_got = vg.build(empty_ts).edges

    out_truth: list[tuple[int, int]] = []

    assert out_got == out_truth


def test_flat_ts(flat_ts: list[float]) -> None:
    vg = ts2vg.HorizontalVG()
    out_got = vg.build(flat_ts).edges

    out_truth = [
        (0, 1),
        (1, 2),
        (2, 3),
    ]

    assert out_got == out_truth


def test_with_xs(sample_ts: list[float]) -> None:
    xs = [0.0, 1.0, 2.0, 2.1]

    vg = ts2vg.HorizontalVG()
    out_got = vg.build(sample_ts, xs=xs).edges

    out_truth = [
        (0, 1),
        (1, 2),
        (2, 3),
    ]

    assert sorted(sorted(e) for e in out_got) == sorted(sorted(e) for e in out_truth)


def test_with_incompatible_xs(sample_ts: list[float]) -> None:
    xs = [0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0]

    vg = ts2vg.HorizontalVG()
    with pytest.raises(ValueError):
        vg.build(sample_ts, xs=xs)


def test_with_non_monotonic_increasing_xs(sample_ts: list[float]) -> None:
    xs = [0.0, 4.0, 2.0, 3.0]

    vg = ts2vg.HorizontalVG()
    with pytest.raises(ValueError):
        vg.build(sample_ts, xs=xs)


def test_with_non_monotonic_increasing_xs_2(sample_ts: list[float]) -> None:
    xs = [0.0, 0.0, 2.0, 3.0]

    vg = ts2vg.HorizontalVG()
    with pytest.raises(ValueError):
        vg.build(sample_ts, xs=xs)

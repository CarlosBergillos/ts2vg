from math import atan, sqrt

import numpy as np
import pytest
from pytest import approx

import ts2vg
from ts2vg.graph.base import NotBuiltError
from naive_implementations import natural_visibility_graph as naive_nvg
from ts2vg.graph.types import Float64Vector


def test_basic(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG()
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1),
        (1, 2),
        (1, 3),
        (2, 3),
    ]

    assert sorted(sorted(e) for e in out_got) == sorted(sorted(e) for e in out_truth)


def test_basic_2(sample_ts_2: list[float]) -> None:
    vg = ts2vg.NaturalVG()
    out_got = vg.build(sample_ts_2).edges

    out_truth = [
        (0, 1),
        (0, 2),
        (1, 2),
        (2, 3),
        (2, 4),
        (2, 5),
        (2, 6),
        (2, 7),
        (2, 8),
        (3, 4),
        (3, 5),
        (3, 6),
        (3, 7),
        (3, 8),
        (4, 5),
        (4, 7),
        (4, 8),
        (5, 6),
        (5, 7),
        (5, 8),
        (6, 7),
        (7, 8),
        (8, 9),
    ]

    assert sorted(sorted(e) for e in out_got) == sorted(sorted(e) for e in out_truth)


def test_white_noise(white_noise_ts: Float64Vector) -> None:
    ts = white_noise_ts
    xs = list(range(len(ts)))

    vg = ts2vg.NaturalVG()
    out_got = vg.build(ts, xs).edges

    out_truth = naive_nvg(ts, xs)

    assert sorted(sorted(e) for e in out_got) == sorted(sorted(e) for e in out_truth)


def test_brownian_motion_ts(brownian_motion_ts: Float64Vector) -> None:
    ts = brownian_motion_ts
    xs = list(range(len(ts)))

    vg = ts2vg.NaturalVG()
    out_got = vg.build(ts, xs).edges

    out_truth = naive_nvg(ts, xs)

    assert sorted(sorted(e) for e in out_got) == sorted(sorted(e) for e in out_truth)


def test_left_to_right(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="left_to_right")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1),
        (1, 2),
        (1, 3),
        (2, 3),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_left_to_right_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="left_to_right", weighted="distance")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, approx(sqrt(2.0))),
        (1, 2, approx(sqrt(5.0))),
        (1, 3, approx(sqrt(13.0))),
        (2, 3, approx(sqrt(2.0))),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_left_to_right_sq_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="left_to_right", weighted="sq_distance")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, approx(2.0)),
        (1, 2, approx(5.0)),
        (1, 3, approx(13.0)),
        (2, 3, approx(2.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_left_to_right_v_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="left_to_right", weighted="v_distance")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, approx(1.0)),
        (1, 2, approx(-2.0)),
        (1, 3, approx(-3.0)),
        (2, 3, approx(-1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_left_to_right_abs_v_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="left_to_right", weighted="abs_v_distance")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, approx(1.0)),
        (1, 2, approx(2.0)),
        (1, 3, approx(3.0)),
        (2, 3, approx(1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_left_to_right_h_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="left_to_right", weighted="h_distance")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, approx(1.0)),
        (1, 2, approx(1.0)),
        (1, 3, approx(2.0)),
        (2, 3, approx(1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_left_to_right_abs_h_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="left_to_right", weighted="abs_h_distance")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, approx(1.0)),
        (1, 2, approx(1.0)),
        (1, 3, approx(2.0)),
        (2, 3, approx(1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_left_to_right_slope(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="left_to_right", weighted="slope")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, approx(1.0)),
        (1, 2, approx(-2.0)),
        (1, 3, approx(-1.5)),
        (2, 3, approx(-1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_left_to_right_abs_slope(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="left_to_right", weighted="abs_slope")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, approx(1.0)),
        (1, 2, approx(2.0)),
        (1, 3, approx(1.5)),
        (2, 3, approx(1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_left_to_right_angle(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="left_to_right", weighted="angle")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, approx(atan(1.0))),
        (1, 2, approx(atan(-2.0))),
        (1, 3, approx(atan(-1.5))),
        (2, 3, approx(atan(-1.0))),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_left_to_right_abs_angle(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="left_to_right", weighted="abs_angle")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, approx(atan(1.0))),
        (1, 2, approx(atan(2.0))),
        (1, 3, approx(atan(1.5))),
        (2, 3, approx(atan(1.0))),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_top_to_bottom(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="top_to_bottom")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (1, 0),
        (1, 2),
        (1, 3),
        (2, 3),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_top_to_bottom_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="top_to_bottom", weighted="distance")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (1, 0, approx(sqrt(2.0))),
        (1, 2, approx(sqrt(5.0))),
        (1, 3, approx(sqrt(13.0))),
        (2, 3, approx(sqrt(2.0))),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_top_to_bottom_sq_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="top_to_bottom", weighted="sq_distance")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (1, 0, approx(2.0)),
        (1, 2, approx(5.0)),
        (1, 3, approx(13.0)),
        (2, 3, approx(2.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_top_to_bottom_v_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="top_to_bottom", weighted="v_distance")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (1, 0, approx(-1.0)),
        (1, 2, approx(-2.0)),
        (1, 3, approx(-3.0)),
        (2, 3, approx(-1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_top_to_bottom_abs_v_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="top_to_bottom", weighted="abs_v_distance")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (1, 0, approx(1.0)),
        (1, 2, approx(2.0)),
        (1, 3, approx(3.0)),
        (2, 3, approx(1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_top_to_bottom_h_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="top_to_bottom", weighted="h_distance")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (1, 0, approx(-1.0)),
        (1, 2, approx(1.0)),
        (1, 3, approx(2.0)),
        (2, 3, approx(1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_top_to_bottom_abs_h_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="top_to_bottom", weighted="abs_h_distance")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (1, 0, approx(1.0)),
        (1, 2, approx(1.0)),
        (1, 3, approx(2.0)),
        (2, 3, approx(1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_top_to_bottom_slope(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="top_to_bottom", weighted="slope")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (1, 0, approx(1.0)),
        (1, 2, approx(-2.0)),
        (1, 3, approx(-1.5)),
        (2, 3, approx(-1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_top_to_bottom_abs_slope(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="top_to_bottom", weighted="abs_slope")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (1, 0, approx(1.0)),
        (1, 2, approx(2.0)),
        (1, 3, approx(1.5)),
        (2, 3, approx(1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_top_to_bottom_angle(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="top_to_bottom", weighted="angle")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (1, 0, approx(atan(1.0))),
        (1, 2, approx(atan(-2.0))),
        (1, 3, approx(atan(-1.5))),
        (2, 3, approx(atan(-1.0))),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_top_to_bottom_abs_angle(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="top_to_bottom", weighted="abs_angle")
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (1, 0, approx(atan(1.0))),
        (1, 2, approx(atan(2.0))),
        (1, 3, approx(atan(1.5))),
        (2, 3, approx(atan(1.0))),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_adjacency_matrix_upper(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG()
    out_got = vg.build(sample_ts).adjacency_matrix(triangle="upper")

    out_truth = [
        [0, 1, 0, 0],
        [0, 0, 1, 1],
        [0, 0, 0, 1],
        [0, 0, 0, 0],
    ]

    np.testing.assert_array_equal(out_got, out_truth)


def test_adjacency_matrix_lower(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG()
    out_got = vg.build(sample_ts).adjacency_matrix(triangle="lower")

    out_truth = [
        [0, 0, 0, 0],
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 1, 1, 0],
    ]

    np.testing.assert_array_equal(out_got, out_truth)


def test_adjacency_matrix_both(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG()
    out_got = vg.build(sample_ts).adjacency_matrix(triangle="both")

    out_truth = [
        [0, 1, 0, 0],
        [1, 0, 1, 1],
        [0, 1, 0, 1],
        [0, 1, 1, 0],
    ]

    np.testing.assert_array_equal(out_got, out_truth)


def test_adjacency_matrix_use_weights(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(weighted="distance").build(sample_ts)
    out_got = vg.adjacency_matrix(triangle="both", use_weights=True)

    out_truth = [
        [np.nan,    sqrt(2.0),  np.nan,     np.nan      ],
        [sqrt(2.0), np.nan,     sqrt(5.0),  sqrt(13.0)  ],
        [np.nan,    sqrt(5.0),  np.nan,     sqrt(2.0)   ],
        [np.nan,    sqrt(13.0), sqrt(2.0),  np.nan      ],
    ]  # fmt: skip

    np.testing.assert_allclose(out_got, out_truth)


def test_adjacency_matrix_use_weights_no_weight_value(
    sample_ts: list[float],
) -> None:
    vg = ts2vg.NaturalVG(weighted="distance").build(sample_ts)
    out_got = vg.adjacency_matrix(triangle="both", use_weights=True, no_weight_value=-1)

    out_truth = [
        [-1,        sqrt(2.0),  -1,         -1          ],
        [sqrt(2.0), -1,         sqrt(5.0),  sqrt(13.0)  ],
        [-1,        sqrt(5.0),  -1,         sqrt(2.0)   ],
        [-1,        sqrt(13.0), sqrt(2.0),  -1          ],
    ]  # fmt: skip

    np.testing.assert_allclose(out_got, out_truth)


def test_adjacency_matrix_directed_upper(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="left_to_right").build(sample_ts)

    with pytest.raises(ValueError):
        vg.adjacency_matrix(triangle="upper")


def test_adjacency_matrix_directed_lower(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="left_to_right").build(sample_ts)

    with pytest.raises(ValueError):
        vg.adjacency_matrix(triangle="lower")


def test_adjacency_matrix_directed_both(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="left_to_right").build(sample_ts)
    out_got = vg.adjacency_matrix(triangle="both")

    out_truth = [
        [0, 1, 0, 0],
        [0, 0, 1, 1],
        [0, 0, 0, 1],
        [0, 0, 0, 0],
    ]

    np.testing.assert_array_equal(out_got, out_truth)


def test_adjacency_matrix_unbuilt() -> None:
    vg = ts2vg.NaturalVG()

    with pytest.raises(NotBuiltError):
        vg.adjacency_matrix()


def test_degrees(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG()
    out_got = vg.build(sample_ts).degrees

    out_truth = [1, 3, 2, 2]

    np.testing.assert_array_equal(out_got, out_truth)


def test_degrees_in(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG()
    out_got = vg.build(sample_ts).degrees_in

    out_truth = [0, 1, 1, 2]

    np.testing.assert_array_equal(out_got, out_truth)


def test_degrees_out(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG()
    out_got = vg.build(sample_ts).degrees_out

    out_truth = [1, 2, 1, 0]

    np.testing.assert_array_equal(out_got, out_truth)


def test_degrees_in_ltr(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="left_to_right")
    out_got = vg.build(sample_ts).degrees_in

    out_truth = [0, 1, 1, 2]

    np.testing.assert_array_equal(out_got, out_truth)


def test_degrees_out_ltr(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="left_to_right")
    out_got = vg.build(sample_ts).degrees_out

    out_truth = [1, 2, 1, 0]

    np.testing.assert_array_equal(out_got, out_truth)


def test_degrees_in_ttb(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="top_to_bottom")
    out_got = vg.build(sample_ts).degrees_in

    out_truth = [1, 0, 1, 2]

    np.testing.assert_array_equal(out_got, out_truth)


def test_degrees_out_ttb(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="top_to_bottom")
    out_got = vg.build(sample_ts).degrees_out

    out_truth = [0, 3, 1, 0]

    np.testing.assert_array_equal(out_got, out_truth)


def test_degrees_only_degrees(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG().build(sample_ts, only_degrees=True)
    out_got = vg.degrees

    out_truth = [1, 3, 2, 2]

    np.testing.assert_array_equal(out_got, out_truth)


def test_degrees_in_only_degrees(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG().build(sample_ts, only_degrees=True)
    out_got = vg.degrees_in

    out_truth = [0, 1, 1, 2]

    np.testing.assert_array_equal(out_got, out_truth)


def test_degrees_out_only_degrees(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG().build(sample_ts, only_degrees=True)
    out_got = vg.degrees_out

    out_truth = [1, 2, 1, 0]

    np.testing.assert_array_equal(out_got, out_truth)


def test_degrees_in_ltr_only_degrees(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="left_to_right").build(sample_ts, only_degrees=True)
    out_got = vg.degrees_in

    out_truth = [0, 1, 1, 2]

    np.testing.assert_array_equal(out_got, out_truth)


def test_degrees_out_ltr_only_degrees(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="left_to_right").build(sample_ts, only_degrees=True)
    out_got = vg.degrees_out

    out_truth = [1, 2, 1, 0]

    np.testing.assert_array_equal(out_got, out_truth)


def test_degrees_in_ttb_only_degrees(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="top_to_bottom").build(sample_ts, only_degrees=True)
    out_got = vg.degrees_in

    out_truth = [1, 0, 1, 2]

    np.testing.assert_array_equal(out_got, out_truth)


def test_degrees_out_ttb_only_degrees(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="top_to_bottom").build(sample_ts, only_degrees=True)
    out_got = vg.degrees_out

    out_truth = [0, 3, 1, 0]

    np.testing.assert_array_equal(out_got, out_truth)


def test_degree_counts(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG()
    out_got = vg.build(sample_ts).degree_counts

    out_truth = ([1, 2, 3], [1, 2, 1])

    np.testing.assert_array_equal(out_got, out_truth)


def test_degree_distribution(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG()
    out_got = vg.build(sample_ts).degree_distribution

    out_truth = ([1, 2, 3], [0.25, 0.5, 0.25])

    np.testing.assert_allclose(out_got, out_truth)


def test_unbuilt() -> None:
    vg = ts2vg.NaturalVG()

    with pytest.raises(NotBuiltError):
        vg.edges


def test_unbuilt_only_degrees(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG().build(sample_ts, only_degrees=True)

    with pytest.raises(NotBuiltError):
        vg.edges


def test_empty_ts(empty_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG()
    out_got = vg.build(empty_ts).edges

    out_truth: list[tuple[int, int]] = []

    assert out_got == out_truth


def test_flat_ts(flat_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG()
    out_got = vg.build(flat_ts).edges

    out_truth = [
        (0, 1),
        (1, 2),
        (2, 3),
    ]

    assert out_got == out_truth


def test_with_xs(sample_ts: list[float]) -> None:
    xs = [0.0, 1.0, 2.0, 2.1]

    vg = ts2vg.NaturalVG()
    out_got = vg.build(sample_ts, xs=xs).edges

    out_truth = [
        (0, 1),
        (1, 2),
        (2, 3),
    ]

    assert sorted(sorted(e) for e in out_got) == sorted(sorted(e) for e in out_truth)


def test_with_incompatible_xs(sample_ts: list[float]) -> None:
    xs = [0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0]

    vg = ts2vg.NaturalVG()
    with pytest.raises(ValueError):
        vg.build(sample_ts, xs=xs)


def test_with_non_monotonic_increasing_xs(sample_ts: list[float]) -> None:
    xs = [0.0, 4.0, 2.0, 3.0]

    vg = ts2vg.NaturalVG()
    with pytest.raises(ValueError):
        vg.build(sample_ts, xs=xs)


def test_with_non_monotonic_increasing_xs_2(sample_ts: list[float]) -> None:
    xs = [0.0, 0.0, 2.0, 3.0]

    vg = ts2vg.NaturalVG()
    with pytest.raises(ValueError):
        vg.build(sample_ts, xs=xs)


def test_floating_point_linear(linear_ts_small: list[float]) -> None:
    vg = ts2vg.NaturalVG()
    out_got = vg.build(linear_ts_small).edges

    out_truth = [
        (0, 1),
        (1, 2),
        (2, 3),
        (3, 4),
        (4, 5),
        (5, 6),
        (6, 7),
        (7, 8),
        (8, 9),
        (9, 10),
    ]

    assert sorted(sorted(e) for e in out_got) == sorted(sorted(e) for e in out_truth)


def test_floating_point_linear_large(linear_ts_large: Float64Vector) -> None:
    vg = ts2vg.NaturalVG()
    out_got = vg.build(linear_ts_large).n_edges

    out_truth = len(linear_ts_large) - 1

    assert out_got == out_truth


def test_floating_point_linear_large_negative(
    linear_ts_large_negative: Float64Vector,
) -> None:
    vg = ts2vg.NaturalVG()
    out_got = vg.build(linear_ts_large_negative).n_edges

    out_truth = len(linear_ts_large_negative) - 1

    assert out_got == out_truth


@pytest.mark.parametrize(
    "x_0, step",
    [
        (0.0, 1e-6),
        (1.7e9, 60.0),  # timestamps in seconds
        (1.7e18, 60e9),  # timestamps in nanoseconds
    ],
)
def test_xs_origin_and_unit(x_0: float, step: float) -> None:
    ts = [3.0, 1.0, 2.0, 0.5, 2.25, 1.0, 2.5, 4.0]
    xs = [x_0 + step * i for i in range(len(ts))]

    out_got = ts2vg.NaturalVG().build(ts, xs).edges
    out_truth = ts2vg.NaturalVG().build(ts).edges

    assert sorted(out_got) == sorted(out_truth)
    assert sorted(out_truth) == sorted(naive_nvg(ts, range(len(ts))))

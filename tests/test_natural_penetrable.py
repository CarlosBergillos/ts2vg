from math import atan, sqrt

import numpy as np
import pytest
from pytest import approx

import ts2vg
from ts2vg.graph.types import Float64Vector
from naive_implementations import natural_visibility_graph as naive_nvg


def test_negative_parametric(sample_ts: list[float]) -> None:
    with pytest.raises(ValueError):
        ts2vg.NaturalVG(penetrable_limit=-1)


def test_penetrable_0(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(penetrable_limit=0)
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1),
        (1, 2),
        (1, 3),
        (2, 3),
    ]

    assert sorted(sorted(e) for e in out_got) == sorted(sorted(e) for e in out_truth)


def test_penetrable_1(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(penetrable_limit=1)
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1),
        (0, 2),
        (1, 2),
        (1, 3),
        (2, 3),
    ]

    assert sorted(sorted(e) for e in out_got) == sorted(sorted(e) for e in out_truth)


def test_penetrable_1_2(sample_ts_2: list[float]) -> None:
    vg = ts2vg.NaturalVG(penetrable_limit=1)
    out_got = vg.build(sample_ts_2).edges

    out_truth = [
        (0, 1),
        (0, 2),
        (0, 3),
        (0, 5),
        (0, 6),
        (0, 7),
        (0, 8),
        (1, 2),
        (1, 3),
        (1, 5),
        (1, 6),
        (1, 7),
        (1, 8),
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
        (4, 6),
        (4, 7),
        (4, 8),
        (5, 6),
        (5, 7),
        (5, 8),
        (6, 7),
        (6, 8),
        (7, 8),
        (7, 9),
        (8, 9),
    ]

    assert sorted(sorted(e) for e in out_got) == sorted(sorted(e) for e in out_truth)


def test_penetrable_2(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(penetrable_limit=2)
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1),
        (0, 2),
        (0, 3),
        (1, 2),
        (1, 3),
        (2, 3),
    ]

    assert sorted(sorted(e) for e in out_got) == sorted(sorted(e) for e in out_truth)


def test_penetrable_3(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(penetrable_limit=3)
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1),
        (0, 2),
        (0, 3),
        (1, 2),
        (1, 3),
        (2, 3),
    ]

    assert sorted(sorted(e) for e in out_got) == sorted(sorted(e) for e in out_truth)


def test_penetrable_1_white_noise(white_noise_ts: Float64Vector) -> None:
    ts = white_noise_ts
    xs = list(range(len(ts)))

    vg = ts2vg.NaturalVG(penetrable_limit=1)

    out_got = vg.build(ts, xs).edges

    out_truth = naive_nvg(ts, xs, penetrable_limit=1)

    assert sorted(sorted(e) for e in out_got) == sorted(sorted(e) for e in out_truth)


def test_penetrable_3_white_noise(white_noise_ts: Float64Vector) -> None:
    ts = white_noise_ts
    xs = list(range(len(ts)))

    vg = ts2vg.NaturalVG(penetrable_limit=3)

    out_got = vg.build(ts, xs).edges

    out_truth = naive_nvg(ts, xs, penetrable_limit=3)

    assert sorted(sorted(e) for e in out_got) == sorted(sorted(e) for e in out_truth)


def test_penetrable_1_brownian_motion(brownian_motion_ts: Float64Vector) -> None:
    ts = brownian_motion_ts
    xs = list(range(len(ts)))

    vg = ts2vg.NaturalVG(penetrable_limit=1)

    out_got = vg.build(ts, xs).edges

    out_truth = naive_nvg(ts, xs, penetrable_limit=1)

    assert sorted(sorted(e) for e in out_got) == sorted(sorted(e) for e in out_truth)


def test_penetrable_3_brownian_motion(brownian_motion_ts: Float64Vector) -> None:
    ts = brownian_motion_ts
    xs = list(range(len(ts)))

    vg = ts2vg.NaturalVG(penetrable_limit=3)

    out_got = vg.build(ts, xs).edges

    out_truth = naive_nvg(ts, xs, penetrable_limit=3)

    assert sorted(sorted(e) for e in out_got) == sorted(sorted(e) for e in out_truth)


def test_penetrable_1_ltr(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="left_to_right", penetrable_limit=1)
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1),
        (0, 2),
        (1, 2),
        (1, 3),
        (2, 3),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_penetrable_1_ltr_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(
        directed="left_to_right", weighted="distance", penetrable_limit=1
    )
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, approx(sqrt(2.0))),
        (0, 2, approx(sqrt(5.0))),
        (1, 2, approx(sqrt(5.0))),
        (1, 3, approx(sqrt(13.0))),
        (2, 3, approx(sqrt(2.0))),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_penetrable_1_ltr_sq_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(
        directed="left_to_right", weighted="sq_distance", penetrable_limit=1
    )
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, approx(2.0)),
        (0, 2, approx(5.0)),
        (1, 2, approx(5.0)),
        (1, 3, approx(13.0)),
        (2, 3, approx(2.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_penetrable_1_ltr_v_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(
        directed="left_to_right", weighted="v_distance", penetrable_limit=1
    )
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, approx(1.0)),
        (0, 2, approx(-1.0)),
        (1, 2, approx(-2.0)),
        (1, 3, approx(-3.0)),
        (2, 3, approx(-1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_penetrable_1_ltr_abs_v_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(
        directed="left_to_right", weighted="abs_v_distance", penetrable_limit=1
    )
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, approx(1.0)),
        (0, 2, approx(1.0)),
        (1, 2, approx(2.0)),
        (1, 3, approx(3.0)),
        (2, 3, approx(1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_penetrable_1_ltr_h_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(
        directed="left_to_right", weighted="h_distance", penetrable_limit=1
    )
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, approx(1.0)),
        (0, 2, approx(2.0)),
        (1, 2, approx(1.0)),
        (1, 3, approx(2.0)),
        (2, 3, approx(1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_penetrable_1_ltr_abs_h_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(
        directed="left_to_right", weighted="abs_h_distance", penetrable_limit=1
    )
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, approx(1.0)),
        (0, 2, approx(2.0)),
        (1, 2, approx(1.0)),
        (1, 3, approx(2.0)),
        (2, 3, approx(1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_penetrable_1_ltr_slope(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="left_to_right", weighted="slope", penetrable_limit=1)
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, approx(1.0)),
        (0, 2, approx(-0.5)),
        (1, 2, approx(-2.0)),
        (1, 3, approx(-1.5)),
        (2, 3, approx(-1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_penetrable_1_ltr_abs_slope(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(
        directed="left_to_right", weighted="abs_slope", penetrable_limit=1
    )
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, approx(1.0)),
        (0, 2, approx(0.5)),
        (1, 2, approx(2.0)),
        (1, 3, approx(1.5)),
        (2, 3, approx(1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_penetrable_1_ltr_angle(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="left_to_right", weighted="angle", penetrable_limit=1)
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, approx(atan(1.0))),
        (0, 2, approx(atan(-0.5))),
        (1, 2, approx(atan(-2.0))),
        (1, 3, approx(atan(-1.5))),
        (2, 3, approx(atan(-1.0))),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_penetrable_1_ltr_abs_angle(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(
        directed="left_to_right", weighted="abs_angle", penetrable_limit=1
    )
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, approx(atan(1.0))),
        (0, 2, approx(atan(0.5))),
        (1, 2, approx(atan(2.0))),
        (1, 3, approx(atan(1.5))),
        (2, 3, approx(atan(1.0))),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_penetrable_0_ltr_num_penetrations(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(
        directed="left_to_right", weighted="num_penetrations", penetrable_limit=0
    )
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, 0.0),
        (1, 2, 0.0),
        (1, 3, 0.0),
        (2, 3, 0.0),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_penetrable_2_ltr_num_penetrations(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(
        directed="left_to_right", weighted="num_penetrations", penetrable_limit=2
    )
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 1, 0.0),
        (0, 2, 1.0),
        (0, 3, 2.0),
        (1, 2, 0.0),
        (1, 3, 0.0),
        (2, 3, 0.0),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_penetrable_1_ttb(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="top_to_bottom", penetrable_limit=1)
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 2),
        (1, 0),
        (1, 2),
        (1, 3),
        (2, 3),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_penetrable_1_ttb_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(
        directed="top_to_bottom", weighted="distance", penetrable_limit=1
    )
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 2, approx(sqrt(5.0))),
        (1, 0, approx(sqrt(2.0))),
        (1, 2, approx(sqrt(5.0))),
        (1, 3, approx(sqrt(13.0))),
        (2, 3, approx(sqrt(2.0))),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_penetrable_1_ttb_sq_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(
        directed="top_to_bottom", weighted="sq_distance", penetrable_limit=1
    )
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 2, approx(5.0)),
        (1, 0, approx(2.0)),
        (1, 2, approx(5.0)),
        (1, 3, approx(13.0)),
        (2, 3, approx(2.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_penetrable_1_ttb_v_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(
        directed="top_to_bottom", weighted="v_distance", penetrable_limit=1
    )
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 2, approx(-1.0)),
        (1, 0, approx(-1.0)),
        (1, 2, approx(-2.0)),
        (1, 3, approx(-3.0)),
        (2, 3, approx(-1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_penetrable_1_ttb_abs_v_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(
        directed="top_to_bottom", weighted="abs_v_distance", penetrable_limit=1
    )
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 2, approx(1.0)),
        (1, 0, approx(1.0)),
        (1, 2, approx(2.0)),
        (1, 3, approx(3.0)),
        (2, 3, approx(1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_penetrable_1_ttb_h_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(
        directed="top_to_bottom", weighted="h_distance", penetrable_limit=1
    )
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 2, approx(2.0)),
        (1, 0, approx(-1.0)),
        (1, 2, approx(1.0)),
        (1, 3, approx(2.0)),
        (2, 3, approx(1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_penetrable_1_ttb_abs_h_distance(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(
        directed="top_to_bottom", weighted="abs_h_distance", penetrable_limit=1
    )
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 2, approx(2.0)),
        (1, 0, approx(1.0)),
        (1, 2, approx(1.0)),
        (1, 3, approx(2.0)),
        (2, 3, approx(1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_penetrable_1_ttb_slope(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="top_to_bottom", weighted="slope", penetrable_limit=1)
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 2, approx(-0.5)),
        (1, 0, approx(1.0)),
        (1, 2, approx(-2.0)),
        (1, 3, approx(-1.5)),
        (2, 3, approx(-1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_penetrable_1_ttb_abs_slope(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(
        directed="top_to_bottom", weighted="abs_slope", penetrable_limit=1
    )
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 2, approx(0.5)),
        (1, 0, approx(1.0)),
        (1, 2, approx(2.0)),
        (1, 3, approx(1.5)),
        (2, 3, approx(1.0)),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_penetrable_1_ttb_angle(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="top_to_bottom", weighted="angle", penetrable_limit=1)
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 2, approx(atan(-0.5))),
        (1, 0, approx(atan(1.0))),
        (1, 2, approx(atan(-2.0))),
        (1, 3, approx(atan(-1.5))),
        (2, 3, approx(atan(-1.0))),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_penetrable_1_ttb_abs_angle(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(
        directed="top_to_bottom", weighted="abs_angle", penetrable_limit=1
    )
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (0, 2, approx(atan(0.5))),
        (1, 0, approx(atan(1.0))),
        (1, 2, approx(atan(2.0))),
        (1, 3, approx(atan(1.5))),
        (2, 3, approx(atan(1.0))),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_penetrable_0_ttb_num_penetrations(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(
        directed="top_to_bottom", weighted="num_penetrations", penetrable_limit=0
    )
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (1, 0, 0.0),
        (1, 2, 0.0),
        (1, 3, 0.0),
        (2, 3, 0.0),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_penetrable_2_ttb_num_penetrations(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(
        directed="top_to_bottom", weighted="num_penetrations", penetrable_limit=2
    )
    out_got = vg.build(sample_ts).edges

    out_truth = [
        (1, 0, 0.0),
        (0, 2, 1.0),
        (0, 3, 2.0),
        (1, 2, 0.0),
        (1, 3, 0.0),
        (2, 3, 0.0),
    ]

    assert sorted(out_got) == sorted(out_truth)


def test_penetrable_1_adjacency_matrix_upper(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(penetrable_limit=1)
    out_got = vg.build(sample_ts).adjacency_matrix(triangle="upper")

    out_truth = [
        [0, 1, 1, 0],
        [0, 0, 1, 1],
        [0, 0, 0, 1],
        [0, 0, 0, 0],
    ]

    np.testing.assert_array_equal(out_got, out_truth)


def test_penetrable_1_degrees(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(penetrable_limit=1)
    out_got = vg.build(sample_ts).degrees

    out_truth = [2, 3, 3, 2]

    np.testing.assert_array_equal(out_got, out_truth)


def test_penetrable_1_degrees_in(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(penetrable_limit=1)
    out_got = vg.build(sample_ts).degrees_in

    out_truth = [0, 1, 2, 2]

    np.testing.assert_array_equal(out_got, out_truth)


def test_penetrable_1_degrees_out(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(penetrable_limit=1)
    out_got = vg.build(sample_ts).degrees_out

    out_truth = [2, 2, 1, 0]

    np.testing.assert_array_equal(out_got, out_truth)


def test_penetrable_1_degrees_in_ltr(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="left_to_right", penetrable_limit=1)
    out_got = vg.build(sample_ts).degrees_in

    out_truth = [0, 1, 2, 2]

    np.testing.assert_array_equal(out_got, out_truth)


def test_penetrable_1_degrees_out_ltr(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="left_to_right", penetrable_limit=1)
    out_got = vg.build(sample_ts).degrees_out

    out_truth = [2, 2, 1, 0]

    np.testing.assert_array_equal(out_got, out_truth)


def test_penetrable_1_degrees_in_ttb(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="top_to_bottom", penetrable_limit=1)
    out_got = vg.build(sample_ts).degrees_in

    out_truth = [1, 0, 2, 2]

    np.testing.assert_array_equal(out_got, out_truth)


def test_penetrable_1_degrees_out_ttb(sample_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(directed="top_to_bottom", penetrable_limit=1)
    out_got = vg.build(sample_ts).degrees_out

    out_truth = [1, 3, 1, 0]

    np.testing.assert_array_equal(out_got, out_truth)


def test_penetrable_1_empty(empty_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(penetrable_limit=1)
    out_got = vg.build(empty_ts).edges

    out_truth: list[tuple[int, int]] = []

    assert out_got == out_truth


def test_penetrable_1_flat_ts(flat_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(penetrable_limit=1)
    out_got = vg.build(flat_ts).edges

    out_truth = [
        (0, 1),
        (0, 2),
        (1, 2),
        (1, 3),
        (2, 3),
    ]

    assert out_got == out_truth


def test_penetrable_2_flat_ts(flat_ts: list[float]) -> None:
    vg = ts2vg.NaturalVG(penetrable_limit=2)
    out_got = vg.build(flat_ts).edges

    out_truth = [
        (0, 1),
        (0, 2),
        (0, 3),
        (1, 2),
        (1, 3),
        (2, 3),
    ]

    assert out_got == out_truth


def test_penetrable_1_with_xs(sample_ts: list[float]) -> None:
    xs = [0.0, 1.0, 2.0, 2.1]

    vg = ts2vg.NaturalVG(penetrable_limit=1)
    out_got = vg.build(sample_ts, xs=xs).edges

    out_truth = [
        (0, 1),
        (0, 2),
        (1, 2),
        (1, 3),
        (2, 3),
    ]

    assert sorted(sorted(e) for e in out_got) == sorted(sorted(e) for e in out_truth)


def test_penetrable_1_with_incompatible_xs(sample_ts: list[float]) -> None:
    xs = [0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0]

    vg = ts2vg.NaturalVG(penetrable_limit=1)

    with pytest.raises(ValueError):
        vg.build(sample_ts, xs=xs)


def test_penetrable_1_with_non_monotonic_increasing_xs(
    sample_ts: list[float],
) -> None:
    xs = [0.0, 4.0, 2.0, 3.0]

    vg = ts2vg.NaturalVG(penetrable_limit=1)

    with pytest.raises(ValueError):
        vg.build(sample_ts, xs=xs)


def test_penetrable_1_with_non_monotonic_increasing_xs_2(
    sample_ts: list[float],
) -> None:
    xs = [0.0, 0.0, 2.0, 3.0]

    vg = ts2vg.NaturalVG(penetrable_limit=1)

    with pytest.raises(ValueError):
        vg.build(sample_ts, xs=xs)


def test_penetrable_1_floating_point_linear(linear_ts_small: list[float]) -> None:
    vg = ts2vg.NaturalVG(penetrable_limit=1)
    out_got = vg.build(linear_ts_small).edges

    out_truth = [
        (0, 1),
        (0, 2),
        (1, 2),
        (1, 3),
        (2, 3),
        (2, 4),
        (3, 4),
        (3, 5),
        (4, 5),
        (4, 6),
        (5, 6),
        (5, 7),
        (6, 7),
        (6, 8),
        (7, 8),
        (7, 9),
        (8, 9),
        (8, 10),
        (9, 10),
    ]

    assert sorted(sorted(e) for e in out_got) == sorted(sorted(e) for e in out_truth)


def test_penetrable_2_floating_point_linear(linear_ts_small: list[float]) -> None:
    vg = ts2vg.NaturalVG(penetrable_limit=2)
    out_got = vg.build(linear_ts_small).edges

    out_truth = [
        (0, 1),
        (0, 2),
        (0, 3),
        (1, 2),
        (1, 3),
        (1, 4),
        (2, 3),
        (2, 4),
        (2, 5),
        (3, 4),
        (3, 5),
        (3, 6),
        (4, 5),
        (4, 6),
        (4, 7),
        (5, 6),
        (5, 7),
        (5, 8),
        (6, 7),
        (6, 8),
        (6, 9),
        (7, 8),
        (7, 9),
        (7, 10),
        (8, 9),
        (8, 10),
        (9, 10),
    ]

    assert sorted(sorted(e) for e in out_got) == sorted(sorted(e) for e in out_truth)


def test_penetrable_1_floating_point_linear_large(
    linear_ts_large: Float64Vector,
) -> None:
    vg = ts2vg.NaturalVG(penetrable_limit=1)
    out_got = vg.build(linear_ts_large).n_edges

    out_truth = 2 * len(linear_ts_large) - 3

    assert out_got == out_truth


def test_penetrable_100_floating_point_linear_large(
    linear_ts_large: Float64Vector,
) -> None:
    n = len(linear_ts_large)
    m = 100

    vg = ts2vg.NaturalVG(penetrable_limit=m)
    out_got = vg.build(linear_ts_large).n_edges

    # number of edges of a linear time series of length n, with penetrable limit = m, is:
    #   |E| = n-1 + n-2 + ... + n-(m+1)
    #       = (m+1)*n - (1 + 2 + ... + m+1)

    out_truth = (m + 1) * n - ((m + 1) * (m + 2) / 2)

    assert out_got == out_truth


def test_penetrable_100_floating_point_linear_large_num_penetrations(
    linear_ts_large: Float64Vector,
) -> None:
    n = len(linear_ts_large)
    m = 100

    vg = ts2vg.NaturalVG(penetrable_limit=m, weighted="num_penetrations")
    weights = vg.build(linear_ts_large).weights
    assert weights is not None
    out_got = sum(weights)

    # sum of num_penetrations =  0 * (n - 1) + 1 * (n - 2) + ... + m * (n - (m + 1))
    out_truth = sum((i * (n - (i + 1))) for i in range(m + 1))

    assert out_got == out_truth


def test_penetrable_100_floating_point_linear_large_negative(
    linear_ts_large_negative: Float64Vector,
) -> None:
    n = len(linear_ts_large_negative)
    m = 100

    vg = ts2vg.NaturalVG(penetrable_limit=m)
    out_got = vg.build(linear_ts_large_negative).n_edges

    out_truth = (m + 1) * n - ((m + 1) * (m + 2) / 2)

    assert out_got == out_truth


def test_penetrable_100_floating_point_linear_large_negative_num_penetrations(
    linear_ts_large_negative: Float64Vector,
) -> None:
    n = len(linear_ts_large_negative)
    m = 100

    vg = ts2vg.NaturalVG(penetrable_limit=m, weighted="num_penetrations")
    weights = vg.build(linear_ts_large_negative).weights
    assert weights is not None
    out_got = sum(weights)

    out_truth = sum((i * (n - (i + 1))) for i in range(m + 1))

    assert out_got == out_truth


@pytest.mark.parametrize(
    "x_0, step",
    [
        (0.0, 1e-6),
        (1.7e9, 60.0),  # timestamps in seconds
        (1.7e18, 60e9),  # timestamps in nanoseconds
    ],
)
def test_penetrable_1_xs_origin_and_unit(x_0: float, step: float) -> None:
    ts = [3.0, 1.0, 2.0, 0.5, 2.25, 1.0, 2.5, 4.0]
    xs = [x_0 + step * i for i in range(len(ts))]

    out_got = ts2vg.NaturalVG(penetrable_limit=1).build(ts, xs).edges
    out_truth = ts2vg.NaturalVG(penetrable_limit=1).build(ts).edges

    assert sorted(out_got) == sorted(out_truth)
    assert sorted(out_truth) == sorted(naive_nvg(ts, range(len(ts)), penetrable_limit=1))

import numpy as np
import pytest

from ts2vg.graph.types import Float64Vector


@pytest.fixture
def empty_ts() -> list[float]:
    return []


@pytest.fixture
def sample_ts() -> list[float]:
    return [3.0, 4.0, 2.0, 1.0]


@pytest.fixture
def sample_ts_2() -> list[float]:
    return [0.25, 0.10, 1.50, -0.10, -0.30, 0.0, 0.20, 1.20, 1.85, -0.35]


@pytest.fixture
def flat_ts() -> list[float]:
    return [1.0, 1.0, 1.0, 1.0]


@pytest.fixture
def white_noise_ts() -> Float64Vector:
    rng = np.random.default_rng(0)
    ts = rng.standard_normal(size=1000)

    return ts


@pytest.fixture
def brownian_motion_ts() -> Float64Vector:
    rng = np.random.default_rng(0)
    ts = rng.standard_normal(size=1000)
    ts = np.cumsum(ts)

    return ts


@pytest.fixture
def linear_ts_small() -> list[float]:
    return [
        9999 + 0.0,
        9999 + 0.1,
        9999 + 0.2,
        9999 + 0.3,
        9999 + 0.4,
        9999 + 0.5,
        9999 + 0.6,
        9999 + 0.7,
        9999 + 0.8,
        9999 + 0.9,
        9999 + 1.0,
    ]


@pytest.fixture
def linear_ts_large() -> Float64Vector:
    return 99999999 + np.arange(0, 1_000, 0.1, dtype=np.float64)


@pytest.fixture
def linear_ts_large_negative() -> Float64Vector:
    return -99999999 - np.arange(0, 1_000, 0.1, dtype=np.float64)

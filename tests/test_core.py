import pytest
import numpy as np
from fieldcheck import ndvi_value


def test_red_too_low():
    assert np.isnan(ndvi_value(-0.1, 0.5, 0))


def test_red_too_high():
    assert np.isnan(ndvi_value(+1.1, 0.5, 0))


def test_nir_too_low():
    assert np.isnan(ndvi_value(0.5, -0.1, 0))


def test_nir_too_high():
    assert np.isnan(ndvi_value(0.5, +1.1, 0))


def test_quality():
    assert np.isnan(ndvi_value(0.2, 0.6, 1))


def test_denominator():
    assert np.isnan(ndvi_value(0.0, 0.0, 0.0))


def test_positive_clear_observation():
    assert ndvi_value(0.2, 0.6, 0) == pytest.approx(0.5)

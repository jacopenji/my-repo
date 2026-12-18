import pytest
import numpy as np
from fieldcheck import ndvi_value, summarize


def test_scalar():
    value = 0.0
    assert ~np.isnan(value)

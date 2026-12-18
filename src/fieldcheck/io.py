"""Read a tiny CSV; data validation belongs at the input boundary."""

import csv
from pathlib import Path

import numpy as np


def read_csv(path: Path):
    """Read reflectance data from a CSV file.

    Reads the required ``red``, ``nir``, and ``quality`` columns; additional
    columns such as ``id`` are allowed and ignored.

    Args:
        path (pathlib.Path): Path to the CSV file to read.

    Returns:
        tuple[numpy.ndarray, numpy.ndarray, numpy.ndarray]: Three 1-D arrays
        containing the red reflectance values, near-infrared reflectance
        values, and integer quality flags, respectively.

    Raises:
        ValueError: If the required columns are missing or a row contains an
            invalid numeric value.
        OSError: If the file cannot be opened or read.
    """
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        if not {"red", "nir", "quality"}.issubset(reader.fieldnames or []):
            raise ValueError("CSV requires red,nir,quality columns")
        red, nir, quality = [], [], []
        for row_number, row in enumerate(reader, 2):
            try:
                red.append(float(row["red"]))
                nir.append(float(row["nir"]))
                quality.append(int(row["quality"]))
            except (ValueError, TypeError) as exc:
                raise ValueError(
                    f"invalid numeric value on CSV row {row_number}"
                ) from exc
    return np.array(red), np.array(nir), np.array(quality, dtype=int)

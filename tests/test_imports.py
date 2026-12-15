"""Smoke tests to check that the packages and data the notebook needs are available."""

from pathlib import Path

DATA_FILES = ["mlb_did.csv", "nfl_did.csv", "nba_did.csv", "nhl_did.csv"]


def test_import_packages():
    """Test that the packages used in the notebook can be imported."""
    import matplotlib.pyplot  # noqa: F401
    import numpy  # noqa: F401
    import pandas  # noqa: F401
    from csdid.att_gt import ATTgt  # noqa: F401


def test_data_files_exist():
    """Test that the four league data files are in the data folder."""
    data_folder = Path(__file__).parent.parent / "data"
    for file_name in DATA_FILES:
        assert (data_folder / file_name).exists(), f"Missing data/{file_name}"

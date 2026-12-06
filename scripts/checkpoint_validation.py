"""Compare rebuilt records with a frozen biodiversity checkpoint."""

import pandas as pd


LOG1P_COLUMNS = ("individualCount_log1p", "coordinateUncertaintyInMeters_log1p")
LOG1P_ABSOLUTE_TOLERANCE = 1e-12


def assert_checkpoint_values(rebuilt, frozen):
    pd.testing.assert_index_equal(rebuilt.columns, frozen.columns)
    columns = list(LOG1P_COLUMNS)
    pd.testing.assert_frame_equal(
        rebuilt.drop(columns=columns), frozen.drop(columns=columns),
        check_dtype=False, check_exact=True,
    )
    pd.testing.assert_frame_equal(
        rebuilt[columns], frozen[columns], check_dtype=False, check_exact=False,
        rtol=0, atol=LOG1P_ABSOLUTE_TOLERANCE,
    )

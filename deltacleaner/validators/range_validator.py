from __future__ import annotations

import pandas as pd

from ..validators.base_validator import BaseValidator
from ..logger import logger


class RangeValidator(BaseValidator):

    def __init__(self, rules: dict, ):
        self.rules = rules

    def validate(self, df: pd.DataFrame, ) -> dict:

        report = {}

        for column, limits in self.rules.items():

            if column not in df.columns:

                continue

            minimum = limits.get("min")

            maximum = limits.get("max")

            invalid = df[
                (df[column] < minimum)
                |
                (df[column] > maximum)
            ]

            report[column] = {

                "min": minimum,

                "max": maximum,

                "invalid_rows": len(invalid),

                "valid": len(invalid) == 0,
            }

        logger.info("Range validation complete.")

        return report
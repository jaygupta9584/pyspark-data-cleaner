from __future__ import annotations

import pandas as pd

from ..validators.base_validator import BaseValidator
from ..logger import logger


class DatatypeValidator(BaseValidator):

    def __init__(self, schema: dict[str, str], ):
        self.schema = schema

    def validate(self, df: pd.DataFrame, ) -> dict:

        report = {}

        for column, expected in self.schema.items():
            if column not in df.columns:
                continue

            actual = str(df[column].dtype)

            passed = expected.lower() in actual.lower()

            report[column] = {
                "expected": expected,
                "actual": actual,
                "valid": passed,
            }

        logger.info("Datatype validation complete.")

        return report
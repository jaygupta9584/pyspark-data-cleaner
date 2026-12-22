from __future__ import annotations

import pandas as pd

from ..validators.base_validator import BaseValidator
from ..logger import logger


class SchemaValidator(BaseValidator):
    
    def __init__(
        self,
        required_columns: list[str],
    ):

        self.required_columns = required_columns

    def validate(
        self,
        df: pd.DataFrame,
    ) -> dict:

        missing = []

        extra = []

        for col in self.required_columns:

            if col not in df.columns:

                missing.append(col)

        for col in df.columns:

            if col not in self.required_columns:

                extra.append(col)

        logger.info("Schema Validation Complete.")

        return {
            "success": len(missing) == 0,

            "missing_columns": missing,

            "extra_columns": extra,

            "total_columns": len(df.columns),
        }
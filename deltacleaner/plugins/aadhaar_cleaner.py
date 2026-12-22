from __future__ import annotations

import pandas as pd

from deltacleaner.plugins.base_plugin import BasePlugin


class AadhaarCleaner(BasePlugin):

    @property
    def name(self) -> str:
        return "aadhaar"

    def transform(self, df: pd.DataFrame):

        if "AADHAAR" not in df.columns:
            return df

        df["AADHAAR"] = (
            df["AADHAAR"]
            .astype(str)
            .str.replace(" ", "", regex=False)
            .str.replace("-", "", regex=False)
        )

        df["AADHAAR_VALID"] = (
            df["AADHAAR"]
            .str.match(r"^\d{12}$")
        )

        return df
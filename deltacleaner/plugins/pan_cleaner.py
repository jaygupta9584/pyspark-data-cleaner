from __future__ import annotations

import pandas as pd

from deltacleaner.plugins.base_plugin import BasePlugin

class PANCleaner(BasePlugin):

    @property
    def name(self) -> str:
        return "pan"

    def transform(self, df: pd.DataFrame):

        if "PAN" not in df.columns:
            return df

        df["PAN"] = (
            df["PAN"]
            .astype(str)
            .str.upper()
            .str.strip()
        )

        pattern = r"^[A-Z]{5}[0-9]{4}[A-Z]$"

        df["PAN_VALID"] = (
            df["PAN"]
            .str.match(pattern)
        )

        return df
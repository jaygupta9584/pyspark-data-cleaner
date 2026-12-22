from __future__ import annotations

import pandas as pd

from deltacleaner.logger import logger
from ..plugins.base_plugin import BasePlugin

class CustomCleaner(BasePlugin):
    @property
    def name(self) -> str:
        return "custom"

    def transform(self, df: pd.DataFrame):
        logger.info("Running CustomCleaner...")

        # Example:
        if "Name" in df.columns:

            df["Name"] = (
                df["Name"]
                .astype(str)
                .str.title()
                .str.strip()
            )

        logger.info("CustomCleaner completed.")

        return df
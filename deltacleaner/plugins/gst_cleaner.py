from __future__ import annotations

import pandas as pd

from ..plugins.base_plugin import BasePlugin


class GSTCleaner(BasePlugin):

    @property
    def name(self):
        return "gst"

    def transform(self, df: pd.DataFrame):

        if "GST" in df.columns:
            df["GST"] = (df["GST"].astype(str).str.upper().str.strip())

        return df
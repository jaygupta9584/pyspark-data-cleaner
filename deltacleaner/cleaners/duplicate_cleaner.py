from __future__ import annotations

from typing import Optional

from pyspark.sql import DataFrame

from deltacleaner.core.base import BaseCleaner
from deltacleaner.logger import logger


class DuplicateCleaner(BaseCleaner):
    VALID_KEEP = {"first", "none"}

    def __init__(self,
        subset: Optional[list[str]] = None,
        keep: str = "first",
    ) -> None:

        self.subset = subset
        self.keep = keep.lower()

        if self.keep not in self.VALID_KEEP:
            raise ValueError(f"keep must be one of {self.VALID_KEEP}")

    def clean(self, df: DataFrame) -> DataFrame:

        if not isinstance(df, DataFrame):
            raise TypeError("Expected a Spark DataFrame.")

        logger.info(
            "DuplicateCleaner started "
            "(subset=%s, keep=%s)",
            self.subset,
            self.keep,
        )

        # Validate columns
        if self.subset:

            missing = [
                col
                for col in self.subset
                if col not in df.columns
            ]

            if missing:
                raise ValueError(f"Columns not found: {missing}")

        before = df.count()

        # Remove duplicates

        if self.subset:
            cleaned_df = df.dropDuplicates(self.subset)
        else:
            cleaned_df = df.dropDuplicates()

        after = cleaned_df.count()

        removed = before - after

        logger.info("Removed %d duplicate row(s).", removed)

        return cleaned_df
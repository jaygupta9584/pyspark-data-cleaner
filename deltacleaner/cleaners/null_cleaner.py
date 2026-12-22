from __future__ import annotations

from typing import Any

from pyspark.sql import DataFrame
from pyspark.sql import functions as F

from deltacleaner.core.base import BaseCleaner
from deltacleaner.logger import logger


class NullCleaner(BaseCleaner):

    VALID_STRATEGIES = {
        "drop",
        "value",
        "mean",
        "median",
        "mode",
    }

    def __init__(
        self,
        strategy: str = "drop",
        fill_value: Any = None,
        columns: list[str] | None = None,
    ) -> None:

        self.strategy = strategy.lower()
        self.fill_value = fill_value
        self.columns = columns

        if self.strategy not in self.VALID_STRATEGIES:
            raise ValueError(f"strategy must be one of {self.VALID_STRATEGIES}")

    def clean(self, df: DataFrame) -> DataFrame:

        logger.info("NullCleaner started (strategy=%s)", self.strategy)

        cols = self.columns or df.columns

        # Validate columns
        missing = [c for c in cols if c not in df.columns]

        if missing:
            raise ValueError(f"Columns not found: {missing}")

        if self.strategy == "drop":

            return df.na.drop(subset=cols)

        if self.strategy == "value":

            fill_dict = {
                col: self.fill_value
                for col in cols
            }

            return df.na.fill(fill_dict)

        if self.strategy == "mean":

            fill_dict = {}

            for col in cols:

                mean = df.select(
                    F.avg(col)
                ).first()[0]

                if mean is not None:
                    fill_dict[col] = mean

            return df.na.fill(fill_dict)

        if self.strategy == "median":

            fill_dict = {}

            for col in cols:

                median = df.approxQuantile(
                    col,
                    [0.5],
                    0.01,
                )[0]

                fill_dict[col] = median

            return df.na.fill(fill_dict)

        if self.strategy == "mode":
            fill_dict = {}

            for col in cols:
                row = (
                    df.groupBy(col)
                      .count()
                      .orderBy(F.desc("count"))
                      .first()
                )

                if row:
                    fill_dict[col] = row[0]

            return df.na.fill(fill_dict)

        return df
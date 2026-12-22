from __future__ import annotations

from typing import Optional

from pyspark.sql import DataFrame
from pyspark.sql import functions as F

from deltacleaner.core.base import BaseCleaner
from deltacleaner.logger import logger


class EmailCleaner(BaseCleaner):

    EMAIL_REGEX = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

    VALID_ACTIONS = {"null", "drop", "ignore"}

    def __init__(
        self,
        columns: Optional[list[str]] = None,
        lowercase: bool = True,
        remove_duplicates: bool = False,
        invalid_action: str = "null",
    ) -> None:

        self.columns = columns
        self.lowercase = lowercase
        self.remove_duplicates = remove_duplicates
        self.invalid_action = invalid_action.lower()

        if self.invalid_action not in self.VALID_ACTIONS:
            raise ValueError(
                f"invalid_action must be one of {self.VALID_ACTIONS}"
            )

    def clean(self, df: DataFrame) -> DataFrame:

        cleaned_df = df

        if not self.columns:
            logger.info("No email columns supplied. Skipping EmailCleaner.")
            return cleaned_df

        for column in self.columns:

            if column not in cleaned_df.columns:
                logger.warning("Column '%s' not found.", column)
                continue

            logger.info("Cleaning email column '%s'", column)

            expr = F.trim(F.col(column))

            if self.lowercase:
                expr = F.lower(expr)

            cleaned_df = cleaned_df.withColumn(column, expr)

            if self.invalid_action == "null":
                cleaned_df = cleaned_df.withColumn(
                    column,
                    F.when(
                        F.col(column).rlike(self.EMAIL_REGEX),
                        F.col(column),
                    ).otherwise(None),
                )

            elif self.invalid_action == "drop":
                cleaned_df = cleaned_df.filter(F.col(column).rlike(self.EMAIL_REGEX))

            elif self.invalid_action == "ignore":
                pass

            if self.remove_duplicates:
                cleaned_df = cleaned_df.dropDuplicates([column])

        logger.info("EmailCleaner completed.")

        return cleaned_df
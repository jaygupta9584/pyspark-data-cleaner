from typing import Optional

from pyspark.sql import DataFrame
from pyspark.sql.functions import (
    col,
    regexp_replace,
    when,
    length,
    concat,
    lit
)

from ..core.base import BaseCleaner
from ..logger import logger


class PhoneCleaner(BaseCleaner):

    def __init__(
        self,
        columns: Optional[list[str]] = None,
        country_code: str = "+91",
        invalid_action: str = "null",
    ):

        self.columns = columns
        self.country_code = country_code
        self.invalid_action = invalid_action

    def clean(self, df: DataFrame) -> DataFrame:

        if not self.columns:
            logger.info("No phone columns provided. Skipping PhoneCleaner.")
            return df

        for column in self.columns:

            logger.info("Cleaning phone column: %s", column)

            # Remove all non-digits
            cleaned = regexp_replace(col(column), r"\D", "")

            # Remove leading country code 91
            cleaned = when(
                (length(cleaned) == 12) & cleaned.startswith("91"),
                cleaned.substr(3, 10)
            ).otherwise(cleaned)

            # Keep only valid 10-digit numbers
            standardized = when(
                length(cleaned) == 10,
                concat(
                    lit(self.country_code),
                    lit("-"),
                    cleaned
                )
            )

            if self.invalid_action == "ignore":
                standardized = when(
                    length(cleaned) == 10,
                    concat(lit(self.country_code), lit("-"), cleaned)
                ).otherwise(col(column))

            df = df.withColumn(column, standardized)

            if self.invalid_action == "drop":
                df = df.filter(col(column).isNotNull())

        return df
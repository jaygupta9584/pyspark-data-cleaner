from __future__ import annotations

from typing import Optional

from pyspark.sql import DataFrame
from pyspark.sql import functions as F

from deltacleaner.core.base import BaseCleaner
from deltacleaner.logger import logger


class DateCleaner(BaseCleaner):

    def __init__(
        self,
        columns: Optional[list[str]] = None,
        input_format: Optional[str] = None,
        output_format: str = "yyyy-MM-dd",
        timezone: Optional[str] = None,
        min_date: Optional[str] = None,
        max_date: Optional[str] = None,
    ):

        self.columns = columns
        self.input_format = input_format
        self.output_format = output_format
        self.timezone = timezone
        self.min_date = min_date
        self.max_date = max_date

    def clean(self, df: DataFrame) -> DataFrame:

        cleaned_df = df

        if not self.columns:
            logger.info("No date columns supplied.")
            return cleaned_df

        for column in self.columns:
            if column not in cleaned_df.columns:
                logger.warning("Column '%s' not found.", column)
                continue

            logger.info("Cleaning date column %s", column)

            # Convert to Date
            if self.input_format:
                expr = F.to_date(F.col(column), self.input_format)
            else:
                expr = F.to_date(F.col(column))

            # Timezone conversion
            if self.timezone:
                expr = F.from_utc_timestamp(expr, self.timezone)

            # Minimum Date
            if self.min_date:
                expr = F.when(expr < F.lit(self.min_date), None).otherwise(expr)

            # Maximum Date
            if self.max_date:
                expr = F.when(expr > F.lit(self.max_date), None).otherwise(expr)

            cleaned_df = cleaned_df.withColumn(
                column,
                F.date_format(expr, self.output_format)
            )

        logger.info("DateCleaner completed.")

        return cleaned_df
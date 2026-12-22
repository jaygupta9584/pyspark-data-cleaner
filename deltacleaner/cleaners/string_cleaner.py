from __future__ import annotations

from typing import Optional

from pyspark.sql import DataFrame
from pyspark.sql import functions as F

from deltacleaner.core.base import BaseCleaner
from deltacleaner.logger import logger


class StringCleaner(BaseCleaner):

    def __init__(
        self,
        columns: Optional[list[str]] = None,
        strip: bool = True,
        lowercase: bool = False,
        uppercase: bool = False,
        titlecase: bool = False,
        capitalize: bool = False,
        remove_extra_spaces: bool = True,
        remove_special_chars: bool = False,
    ) -> None:

        self.columns = columns
        self.strip = strip
        self.lowercase = lowercase
        self.uppercase = uppercase
        self.titlecase = titlecase
        self.capitalize = capitalize
        self.remove_extra_spaces = remove_extra_spaces
        self.remove_special_chars = remove_special_chars

    def clean(self, df: DataFrame) -> DataFrame:

        logger.info("Running StringCleaner")

        cleaned_df = df

        if self.columns is None:

            string_types = {
                "string",
                "varchar",
                "char"
            }

            columns = [
                field.name
                for field in cleaned_df.schema.fields
                if field.dataType.simpleString() in string_types
            ]

        else:

            columns = self.columns

        for col in columns:

            if col not in cleaned_df.columns:

                logger.warning("Column '%s' not found. Skipping.", col)

                continue

            logger.info("Cleaning column: %s", col)

            expr = F.col(col)

            # Trim spaces

            if self.strip:
                expr = F.trim(expr)

            # Remove multiple spaces

            if self.remove_extra_spaces:
                expr = F.regexp_replace(
                    expr,
                    r"\s+",
                    " "
                )

            # Case conversion

            if self.lowercase:
                expr = F.lower(expr)

            elif self.uppercase:
                expr = F.upper(expr)

            elif self.titlecase:
                expr = F.initcap(expr)

            elif self.capitalize:
                expr = F.concat(
                    F.upper(F.substring(expr, 1, 1)),
                    F.lower(F.substring(expr, 2, 100000))
                )

            # Remove special characters

            if self.remove_special_chars:
                expr = F.regexp_replace(
                    expr,
                    r"[^A-Za-z0-9 ]",
                    ""
                )

            cleaned_df = cleaned_df.withColumn(
                col,
                expr,
            )

        logger.info("StringCleaner completed successfully")

        return cleaned_df
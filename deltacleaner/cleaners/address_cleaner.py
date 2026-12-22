from pyspark.sql import DataFrame
from pyspark.sql import functions as F

from deltacleaner.core.base import BaseCleaner
from deltacleaner.logger import logger


class AddressCleaner(BaseCleaner):

    ABBREVIATIONS = {
        r"\bst\b": "Street",
        r"\brd\b": "Road",
        r"\bave\b": "Avenue",
        r"\bblvd\b": "Boulevard",
        r"\bdr\b": "Drive",
        r"\bln\b": "Lane",
        r"\bhwy\b": "Highway",
        r"\bapt\b": "Apartment",
    }

    def __init__(self, columns=None, title_case=True, remove_special=True, invalid_action="null"):

        self.columns = columns
        self.title_case = title_case
        self.remove_special = remove_special
        self.invalid_action = invalid_action.lower()

    def clean(self, df: DataFrame) -> DataFrame:

        cleaned_df = df

        if not self.columns:

            self.columns = [
                c
                for c in cleaned_df.columns
                if any(
                    x in c.lower()
                    for x in (
                        "address",
                        "addr",
                        "street",
                        "city",
                        "state",
                        "zip",
                    )
                )
            ]

        for column in self.columns:

            if column not in cleaned_df.columns:
                continue

            expr = F.trim(F.col(column))

            expr = F.regexp_replace(expr, r"\s+", " ")

            expr = F.regexp_replace(expr, r",+", ",")

            if self.remove_special:
                expr = F.regexp_replace(expr, r"[^A-Za-z0-9,\-/# ]", "")

            for pattern, replacement in self.ABBREVIATIONS.items():
                expr = F.regexp_replace(expr, pattern, replacement)

            if self.title_case:
                expr = F.initcap(expr)

            cleaned_df = cleaned_df.withColumn(column, expr)

            if self.invalid_action == "null":
                cleaned_df = cleaned_df.withColumn(
                    column,
                    F.when(F.length(F.col(column)) < 5, None).otherwise(F.col(column))
                )

            elif self.invalid_action == "drop":
                cleaned_df = cleaned_df.filter(F.length(F.col(column)) >= 5)

        logger.info("Address cleaning completed.")

        return cleaned_df
from __future__ import annotations

from typing import Any

from pyspark.ml.feature import (
    StringIndexer,
    OneHotEncoder,
)
from pyspark.sql import DataFrame
from pyspark.sql import functions as F

from ..logger import logger
from .base_transformer import BaseTransformer


class EncodingTransformer(BaseTransformer):

    SUPPORTED_METHODS = {
        "label",
        "onehot",
        "ordinal",
        "frequency",
    }

    def __init__(
        self,
        columns: list[str],
        method: str = "label",
        mapping: dict[str, dict[Any, int]] | None = None,
    ):

        super().__init__()

        self.columns = columns
        self.method = method.lower()
        self.mapping = mapping or {}

        if self.method not in self.SUPPORTED_METHODS:
            raise ValueError(
                f"Unsupported encoding method: {self.method}"
            )

    def transform(self, df: DataFrame) -> DataFrame:

        self.validate_dataframe(df)

        transformed_df = df

        for column in self.columns:

            if column not in transformed_df.columns:

                logger.warning(
                    "Column '%s' not found.",
                    column,
                )

                continue

            logger.info(
                "Encoding '%s' using %s",
                column,
                self.method,
            )

            # -------------------
            # Label Encoding
            # -------------------

            if self.method == "label":

                indexer = StringIndexer(
                    inputCol=column,
                    outputCol=f"{column}_label",
                    handleInvalid="keep",
                )

                transformed_df = indexer.fit(
                    transformed_df
                ).transform(
                    transformed_df
                )

            # -------------------
            # One Hot Encoding
            # -------------------

            elif self.method == "onehot":

                indexer = StringIndexer(
                    inputCol=column,
                    outputCol=f"{column}_index",
                    handleInvalid="keep",
                )

                transformed_df = indexer.fit(
                    transformed_df
                ).transform(
                    transformed_df
                )

                encoder = OneHotEncoder(
                    inputCols=[f"{column}_index"],
                    outputCols=[f"{column}_onehot"],
                )

                transformed_df = encoder.fit(
                    transformed_df
                ).transform(
                    transformed_df
                )

            # -------------------
            # Ordinal Encoding
            # -------------------

            elif self.method == "ordinal":

                if column not in self.mapping:

                    raise ValueError(
                        f"No mapping provided for {column}"
                    )

                mapping = self.mapping[column]

                expr = F.create_map(
                    *[
                        x
                        for kv in mapping.items()
                        for x in (
                            F.lit(kv[0]),
                            F.lit(kv[1]),
                        )
                    ]
                )

                transformed_df = transformed_df.withColumn(
                    column,
                    expr[F.col(column)]
                )

            # -------------------
            # Frequency Encoding
            # -------------------

            elif self.method == "frequency":

                freq = (
                    transformed_df
                    .groupBy(column)
                    .count()
                )

                total = transformed_df.count()

                freq = freq.withColumn(
                    "frequency",
                    F.col("count") / total,
                )

                transformed_df = (
                    transformed_df
                    .join(
                        freq.select(
                            column,
                            "frequency",
                        ),
                        column,
                        "left",
                    )
                )

        logger.info(
            "Encoding completed successfully."
        )

        return transformed_df
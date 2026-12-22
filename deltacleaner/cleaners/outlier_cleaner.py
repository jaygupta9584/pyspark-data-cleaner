from typing import Optional

from pyspark.sql import DataFrame
from pyspark.sql.functions import (
    col,
    when,
    avg,
    stddev,
)
from pyspark.sql.types import NumericType

from ..core.base import BaseCleaner
from ..logger import logger


class OutlierCleaner(BaseCleaner):

    VALID_METHODS = {"iqr", "zscore"}
    VALID_ACTIONS = {"remove", "null", "cap"}

    def __init__(
        self,
        columns: Optional[list[str]] = None,
        method: str = "iqr",
        action: str = "remove",
        threshold: float = 3.0,
    ):

        self.columns = columns
        self.method = method.lower()
        self.action = action.lower()
        self.threshold = threshold

        if self.method not in self.VALID_METHODS:
            raise ValueError(f"method must be one of {self.VALID_METHODS}")

        if self.action not in self.VALID_ACTIONS:
            raise ValueError(f"action must be one of {self.VALID_ACTIONS}")

    def clean(self, df: DataFrame) -> DataFrame:

        if self.columns is None:
            self.columns = [
                field.name
                for field in df.schema.fields
                if isinstance(field.dataType, NumericType)
            ]

        if not self.columns:
            logger.info("No numeric columns found.")
            return df

        for column in self.columns:

            logger.info("Processing column %s", column)

            if self.method == "iqr":
                df = self._iqr(df, column)
            else:
                df = self._zscore(df, column)

        return df

    def _iqr(self, df: DataFrame, column: str):

        q1, q3 = df.approxQuantile(column, [0.25, 0.75], 0.01)

        iqr = q3 - q1

        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr

        logger.info("%s lower=%s upper=%s", column, lower, upper)

        return self._apply_action(df, column, lower, upper)

    def _zscore(self, df: DataFrame, column: str):

        stats = df.select(
            avg(col(column)).alias("mean"),
            stddev(col(column)).alias("std")
        ).first()

        mean = stats["mean"]
        std = stats["std"]

        if std is None or std == 0:
            return df

        lower = mean - self.threshold * std
        upper = mean + self.threshold * std

        logger.info("%s lower=%s upper=%s", column, lower, upper)

        return self._apply_action(df, column, lower, upper)

    def _apply_action(
        self,
        df: DataFrame,
        column: str,
        lower: float,
        upper: float,
    ):

        condition = (
            (col(column) >= lower)
            & (col(column) <= upper)
        )

        if self.action == "remove":
            return df.filter(condition)

        if self.action == "null":
            return df.withColumn(
                column,
                when(condition, col(column))
            )

        if self.action == "cap":
            return df.withColumn(
                column,
                when(col(column) < lower, lower)
                .when(col(column) > upper, upper)
                .otherwise(col(column))
            )

        return df
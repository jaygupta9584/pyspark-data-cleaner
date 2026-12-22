from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any

from pyspark.sql import DataFrame

from ..logger import logger


class BaseTransformer(ABC):
    def __init__(self, **kwargs: Any) -> None:
        self.kwargs = kwargs

    @abstractmethod
    def transform(self, df: DataFrame) -> DataFrame:
        pass

    def validate_dataframe(self, df: DataFrame) -> None:
        if not isinstance(df, DataFrame):
            logger.error("Expected Spark DataFrame.")
            raise TypeError("Expected pyspark.sql.DataFrame.")

        if len(df.columns) == 0:
            logger.warning("Input DataFrame has no columns.")

    def log_transformation(
        self,
        name: str,
        before_count: int,
        after_count: int,
    ) -> None:

        logger.info("Transformer : %s", name)

        logger.info("Rows Before : %d", before_count)

        logger.info("Rows After  : %d", after_count)

    def __repr__(self) -> str:

        return (
            f"{self.__class__.__name__}"
            f"({self.kwargs})"
        )
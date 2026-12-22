from abc import ABC, abstractmethod
from pyspark.sql import DataFrame


class BaseCleaner(ABC):

    @abstractmethod
    def clean(self, df: DataFrame) -> DataFrame:
        pass
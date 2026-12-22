from pyspark.sql import DataFrame
from pyspark.sql.functions import col, trim, regexp_replace
from pyspark.sql.types import StringType

from ..core.base import BaseCleaner
from ..logger import logger


class WhitespaceCleaner(BaseCleaner):

    def __init__(self, columns=None):
        self.columns = columns

    def clean(self, df: DataFrame) -> DataFrame:

        # If columns are not provided, clean all string columns
        if self.columns is None:
            columns = [
                field.name
                for field in df.schema.fields
                if isinstance(field.dataType, StringType)
            ]
        else:
            columns = self.columns

        logger.info("Cleaning whitespace in %s column(s).", len(columns))

        for column in columns:
            df = df.withColumn(
                column,
                trim(
                    regexp_replace(
                        col(column),
                        r"\s+",
                        " "
                    )
                )
            )

        return df
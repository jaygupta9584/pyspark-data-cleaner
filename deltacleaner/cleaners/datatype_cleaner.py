from pyspark.sql import DataFrame
from pyspark.sql import functions as F

from deltacleaner.core.base import BaseCleaner
from deltacleaner.logger import logger


class DatatypeCleaner(BaseCleaner):

    def __init__(self, schema: dict[str, str]):

        self.schema = schema

    def clean(self, df: DataFrame) -> DataFrame:

        cleaned_df = df

        for column, dtype in self.schema.items():

            if column not in cleaned_df.columns:
                logger.warning("Column '%s' not found.", column)
                continue

            logger.info("Casting %s -> %s", column, dtype)

            try:

                if dtype == "int":

                    cleaned_df = cleaned_df.withColumn(
                        column,
                        F.col(column).cast("int")
                    )

                elif dtype == "double":

                    cleaned_df = cleaned_df.withColumn(
                        column,
                        F.col(column).cast("double")
                    )

                elif dtype == "float":

                    cleaned_df = cleaned_df.withColumn(
                        column,
                        F.col(column).cast("float")
                    )

                elif dtype == "long":

                    cleaned_df = cleaned_df.withColumn(
                        column,
                        F.col(column).cast("long")
                    )

                elif dtype == "string":

                    cleaned_df = cleaned_df.withColumn(
                        column,
                        F.col(column).cast("string")
                    )

                elif dtype == "boolean":

                    cleaned_df = cleaned_df.withColumn(
                        column,
                        F.col(column).cast("boolean")
                    )

                elif dtype == "date":

                    cleaned_df = cleaned_df.withColumn(
                        column,
                        F.to_date(F.col(column))
                    )

                elif dtype == "timestamp":

                    cleaned_df = cleaned_df.withColumn(
                        column,
                        F.to_timestamp(F.col(column))
                    )

                else:

                    logger.warning(
                        "Unsupported datatype '%s'",
                        dtype
                    )

            except Exception as e:

                logger.error(
                    "Failed converting %s : %s",
                    column,
                    e
                )

        return cleaned_df
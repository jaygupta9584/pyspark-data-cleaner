from pyspark.sql import SparkSession


class DeltaReader:

    def __init__(self, spark: SparkSession):
        self.spark = spark

    def read_table(self, table_name):
        return self.spark.table(table_name)

    def read_path(self, path):
        return (
            self.spark.read
            .format("delta")
            .load(path)
        )
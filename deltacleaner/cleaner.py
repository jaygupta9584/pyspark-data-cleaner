from pyspark.sql import DataFrame, SparkSession

from .core.pipeline import Pipeline

from .readers.delta_reader import DeltaReader
from .writers.delta_writer import DeltaWriter

from .cleaners.null_cleaner import NullCleaner
from .cleaners.duplicate_cleaner import DuplicateCleaner
from .cleaners.string_cleaner import StringCleaner
from .cleaners.whitespace_cleaner import WhitespaceCleaner
from .cleaners.email_cleaner import EmailCleaner
from .cleaners.phone_cleaner import PhoneCleaner
from .cleaners.address_cleaner import AddressCleaner
from .cleaners.date_cleaner import DateCleaner
from .cleaners.datatype_cleaner import DatatypeCleaner
from .cleaners.outlier_cleaner import OutlierCleaner


class DeltaCleaner:

    def __init__(self, spark: SparkSession):
        self.spark = spark
        self.df: DataFrame | None = None
        self.pipeline = Pipeline()
        self.reader = DeltaReader(spark)

    # ==========================================================
    # Readers
    # ==========================================================

    def read_table(self, table: str):
        self.df = self.reader.read_table(table)
        return self

    def read_path(self, path: str):
        self.df = self.reader.read_path(path)
        return self

    # ==========================================================
    # Cleaners
    # ==========================================================

    def add_null_cleaner(self, **kwargs):
        self.pipeline.add_step(NullCleaner(**kwargs))
        return self

    def add_duplicate_cleaner(self, **kwargs):
        self.pipeline.add_step(DuplicateCleaner(**kwargs))
        return self

    def add_string_cleaner(self, **kwargs):
        self.pipeline.add_step(StringCleaner(**kwargs))
        return self

    def add_whitespace_cleaner(self, **kwargs):
        self.pipeline.add_step(WhitespaceCleaner(**kwargs))
        return self

    def add_email_cleaner(self, **kwargs):
        self.pipeline.add_step(EmailCleaner(**kwargs))
        return self

    def add_phone_cleaner(self, **kwargs):
        self.pipeline.add_step(PhoneCleaner(**kwargs))
        return self

    def add_address_cleaner(self, **kwargs):
        self.pipeline.add_step(AddressCleaner(**kwargs))
        return self

    def add_date_cleaner(self, **kwargs):
        self.pipeline.add_step(DateCleaner(**kwargs))
        return self

    def add_datatype_cleaner(self, **kwargs):
        self.pipeline.add_step(DatatypeCleaner(**kwargs))
        return self

    def add_outlier_cleaner(self, **kwargs):
        self.pipeline.add_step(OutlierCleaner(**kwargs))
        return self

    # ==========================================================
    # Execute Pipeline
    # ==========================================================

    def clean(self, df: DataFrame | None = None) -> DataFrame:
        """
        Execute all configured cleaners.
        """

        if df is not None:
            self.df = df

        if self.df is None:
            raise ValueError(
                "No DataFrame found. Use read_table(), read_path(), or pass a DataFrame to clean()."
            )

        self.df = self.pipeline.run(self.df)
        return self.df

    # ==========================================================
    # Writers
    # ==========================================================

    def write_table(self, table: str, mode: str = "overwrite"):
        """
        Write DataFrame to a Delta table.
        """

        if self.df is None:
            raise ValueError("Nothing to write. Run clean() first.")

        DeltaWriter(mode).write_table(self.df, table)
        return self

    def write_path(self, path: str, mode: str = "overwrite"):
        """
        Write DataFrame to a Delta path.
        """

        if self.df is None:
            raise ValueError("Nothing to write. Run clean() first.")

        DeltaWriter(mode).write_path(self.df, path)
        return self
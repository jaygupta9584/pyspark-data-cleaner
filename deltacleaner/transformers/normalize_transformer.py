from __future__ import annotations

from pyspark.sql import DataFrame

from ..logger import logger
from ..transformers.base_transformer import BaseTransformer


class NormalizeTransformer(BaseTransformer):
    def __init__(
        self,
        lowercase: bool = True,
        replace_spaces: bool = True,
        remove_special_chars: bool = True,
        strip: bool = True,
    ) -> None:

        super().__init__()

        self.lowercase = lowercase
        self.replace_spaces = replace_spaces
        self.remove_special_chars = remove_special_chars
        self.strip = strip

    def transform(self, df: DataFrame) -> DataFrame:

        self.validate_dataframe(df)

        old_columns = df.columns

        new_columns = []

        for col in old_columns:

            name = col

            if self.strip:
                name = name.strip()

            if self.lowercase:
                name = name.lower()

            if self.replace_spaces:
                name = name.replace(" ", "_")

            if self.remove_special_chars:
                import re

                name = re.sub(r"[^a-zA-Z0-9_]", "", name)

            new_columns.append(name)

        transformed_df = df.toDF(*new_columns)

        logger.info("Column normalization completed.")
        logger.info("Columns Before: %s", old_columns)
        logger.info("Columns After : %s", new_columns)

        return transformed_df
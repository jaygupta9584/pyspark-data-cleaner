from __future__ import annotations

from typing import Any

import pandas as pd

from ..logger import logger
from ..transformers.base_transformer import BaseTransformer


class StandardizeTransformer(BaseTransformer):
    def __init__(
        self,
        mappings: dict[str, dict[Any, Any]],
        ignore_case: bool = True,
        copy: bool = True,
    ) -> None:
        super().__init__(copy=copy)

        self.mappings = mappings
        self.ignore_case = ignore_case

    def transform(self, df: pd.DataFrame):
        self.validate_dataframe(df)

        df = self.prepare_dataframe(df)

        before_shape = df.shape

        for column, mapping in self.mappings.items():

            if column not in df.columns:
                logger.warning("Column '%s' not found.", column)
                continue

            logger.info("Standardizing column '%s'", column)

            if self.ignore_case:
                normalized_mapping = {
                    str(key).lower(): value
                    for key, value in mapping.items()
                }

                df[column] = df[column].apply(
                    lambda value: (
                        normalized_mapping.get(str(value).lower(), value)

                        if pd.notna(value)
                        else value
                    )
                )

            else:

                df[column] = df[column].replace(mapping)

        self.log_transformation(self.__class__.__name__,
            before_shape,
            df.shape,
        )

        logger.info("Standardization completed successfully.")

        return df
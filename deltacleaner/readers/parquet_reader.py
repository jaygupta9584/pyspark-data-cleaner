from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd

from datacleaner.logger import logger
from datacleaner.readers.base_reader import BaseReader


class ParquetReader(BaseReader):
    def __init__(self,engine: str = "auto", **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.engine = engine

    def read(self, file_path: str | Path) -> pd.DataFrame:
        path = self.validate_file(file_path)

        try:
            logger.info("Reading parquet file: %s", path)

            df = pd.read_parquet(
                path,
                engine=self.engine,
                **self.kwargs,
            )

            self.log_dataframe_info(df)

            logger.info("Parquet file loaded successfully.")

            return df
        except ImportError:

            logger.exception("Parquet engine is not installed.")
            raise

        except ValueError:

            logger.exception("Invalid parquet engine.")
            raise

        except Exception as e:

            logger.exception("Unexpected error while reading parquet: %s",e)
            raise
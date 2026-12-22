from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd

from datacleaner.logger import logger
from datacleaner.readers.base_reader import BaseReader


class CSVReader(BaseReader):
    def __init__(self, encoding: str = "utf-8", **kwargs: Any) -> None:

        super().__init__(
            encoding=encoding,
            **kwargs,
        )

    def read(self, file_path: str | Path) -> pd.DataFrame:
        path = self.validate_file(file_path)

        try:
            logger.info("Loading CSV file: %s",path)

            df = pd.read_csv(
                path,
                encoding=self.encoding,
                **self.kwargs,
            )

            self.log_dataframe_info(df)

            logger.info("CSV loaded successfully.")

            return df

        except pd.errors.EmptyDataError:
            logger.error("CSV file is empty.")
            raise

        except pd.errors.ParserError:
            logger.error("Invalid CSV format.")
            raise

        except UnicodeDecodeError:
            logger.error("Encoding error.")
            raise

        except Exception as e:
            logger.exception("Unexpected error: %s", e)
            raise
from __future__ import annotations

from pathlib import Path

import pandas as pd

from datacleaner.logger import logger
from datacleaner.readers.base_reader import BaseReader


class JSONReader(BaseReader):
    """
    Reader for JSON files.
    """

    def read(self, file_path: str | Path) -> pd.DataFrame:
        file_path = Path(file_path)

        logger.info("Reading JSON file: %s", file_path)

        return pd.read_json(
            file_path,
            encoding=self.encoding,
            **self.kwargs,
        )
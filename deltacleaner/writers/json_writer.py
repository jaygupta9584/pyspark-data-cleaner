from __future__ import annotations

from pathlib import Path

import pandas as pd

from datacleaner.logger import logger
from datacleaner.writers.base_writer import BaseWriter


class JSONWriter(BaseWriter):

    def write(self, df: pd.DataFrame, file_path: str | Path) -> None:

        path = Path(file_path)

        logger.info("Writing JSON: %s", path)

        df.to_json(path, orient="records", indent=4)

        logger.info("JSON written successfully.")
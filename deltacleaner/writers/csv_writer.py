from __future__ import annotations

from pathlib import Path

import pandas as pd

from datacleaner.logger import logger
from datacleaner.writers.base_writer import BaseWriter


class CSVWriter(BaseWriter):

    def write(self, df: pd.DataFrame, file_path: str | Path) -> None:

        path = Path(file_path)

        logger.info("Writing CSV: %s", path)

        df.to_csv(path,index=False)

        logger.info("CSV written successfully.")
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any

import pandas as pd

from datacleaner.logger import logger


class BaseReader(ABC):
    def __init__(self, encoding: str = "utf-8", **kwargs: Any) -> None:
        self.encoding = encoding
        self.kwargs = kwargs

    @abstractmethod
    def read(self, file_path: str | Path) -> pd.DataFrame:
        pass

    def validate_file(self, file_path: str | Path) -> Path:

        path = Path(file_path)

        if not path.exists():
            logger.error("File not found: %s", path)

            raise FileNotFoundError(f"File not found: {path}")

        logger.info("Reading file: %s", path)

        return path

    def log_dataframe_info(self, df: pd.DataFrame) -> None:
        logger.info("Rows=%s Columns=%s", df.shape[0], df.shape[1])

        logger.info("Column Names: %s", list(df.columns))

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}"
            f"(encoding='{self.encoding}')"
        )
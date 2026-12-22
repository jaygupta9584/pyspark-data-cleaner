from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

import pandas as pd


class BaseWriter(ABC):

    @abstractmethod
    def write(self, df: pd.DataFrame, file_path: str | Path) -> None:
        pass
from __future__ import annotations

from abc import ABC, abstractmethod

import pandas as pd


class BaseValidator(ABC):
    @abstractmethod
    def validate(self, df: pd.DataFrame) -> dict:
        pass
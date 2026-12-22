from __future__ import annotations

from typing import List

from pyspark.sql import DataFrame

from ..logger import logger


class Pipeline:
    
    def __init__(self) -> None:
        self.steps: List[object] = []

    def add_step(self, step) -> "Pipeline":
        
        self.steps.append(step)

        logger.info(
            "Added pipeline step: %s",
            step.__class__.__name__,
        )

        return self

    def clear(self) -> None:

        self.steps.clear()

        logger.info("Pipeline cleared.")

    def run(self, df: DataFrame) -> DataFrame:
        if df is None:
            raise ValueError("DataFrame cannot be None.")

        if not self.steps:
            logger.warning("Pipeline contains no steps.")
            return df

        logger.info(
            "Executing pipeline (%d step(s)).",
            len(self.steps),
        )

        for step in self.steps:

            logger.info(
                "Running %s",
                step.__class__.__name__,
            )

            df = step.clean(df)

        logger.info("Pipeline completed successfully.")

        return df

    def __len__(self) -> int:
        return len(self.steps)

    def __repr__(self) -> str:
        names = [
            step.__class__.__name__
            for step in self.steps
        ]

        return f"Pipeline(steps={names})"
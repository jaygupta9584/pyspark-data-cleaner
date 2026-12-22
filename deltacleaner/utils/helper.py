from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from pyspark.sql import DataFrame
from pyspark.sql import functions as F

from ..utils.constants import DEFAULT_NULL_VALUES


def normalize_whitespace(value: Any) -> Any:
    if value is None:
        return None

    return re.sub(
        r"\s+",
        " ",
        str(value).strip(),
    )


def is_null(value: Any) -> bool:

    if value is None:
        return True

    return str(value).strip().lower() in {
        str(v).lower()
        for v in DEFAULT_NULL_VALUES
    }


def remove_special_characters(text: Any) -> Any:
    if text is None:
        return None

    return re.sub(
        r"[^A-Za-z0-9 ]",
        "",
        str(text),
    )


def convert_to_title_case(text: Any) -> Any:
    if text is None:
        return None

    return str(text).title()


def get_file_extension(file_path: str) -> str:
    return Path(file_path).suffix.lower()


def validate_columns(
    df: DataFrame,
    columns: list[str],
) -> None:
    missing = [
        column
        for column in columns
        if column not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing columns: {missing}"
        )


def safe_numeric(column: str):
    return F.col(column).cast("double")


def dataframe_shape(df: DataFrame) -> tuple[int, int]:
    return (
        df.count(),
        len(df.columns),
    )


def count_rows(df: DataFrame) -> int:
    return df.count()


def count_columns(df: DataFrame) -> int:
    return len(df.columns)


def duplicate_count(df: DataFrame) -> int:
    return df.count() - df.dropDuplicates().count()


def missing_percentage(df: DataFrame) -> dict[str, float]:
    total_rows = df.count()

    if total_rows == 0:
        return {
            column: 0.0
            for column in df.columns
        }

    result = {}

    for column in df.columns:

        null_count = df.filter(
            F.col(column).isNull()
        ).count()

        result[column] = round(
            (null_count / total_rows) * 100,
            2,
        )

    return result


def null_summary(df: DataFrame) -> DataFrame:
    return df.select(

        *[
            F.count(
                F.when(
                    F.col(column).isNull(),
                    column,
                )
            ).alias(column)

            for column in df.columns
        ]

    )


def rename_columns(df: DataFrame) -> DataFrame:
    new_columns = [

        re.sub(
            r"_+",
            "_",
            re.sub(
                r"[^a-zA-Z0-9_]",
                "",
                column.strip()
                .lower()
                .replace(" ", "_"),
            ),
        ).strip("_")

        for column in df.columns
    ]

    return df.toDF(*new_columns)


def print_schema(df: DataFrame) -> None:
    df.printSchema()


def dataframe_info(df: DataFrame) -> None:
    print("-" * 50)
    print(f"Rows    : {df.count()}")
    print(f"Columns : {len(df.columns)}")
    print(f"Names   : {df.columns}")
    print("-" * 50)


def column_exists(
    df: DataFrame,
    column: str,
) -> bool:
    return column in df.columns


def select_existing_columns(
    df: DataFrame,
    columns: list[str],
) -> list[str]:

    return [
        column
        for column in columns
        if column in df.columns
    ]
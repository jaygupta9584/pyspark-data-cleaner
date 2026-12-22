"""
constants.py

Global constants used throughout the datacleaner package.
"""

from __future__ import annotations

# ==========================
# Missing Values
# ==========================

DEFAULT_NULL_VALUES = {
    "",
    " ",
    "NA",
    "N/A",
    "NULL",
    "null",
    "None",
    "none",
    "-",
    "--",
    "?",
    "nan",
    "NaN",
}

# ==========================
# Supported File Formats
# ==========================

SUPPORTED_READERS = (
    ".csv",
    ".xlsx",
    ".json",
    ".parquet",
)

SUPPORTED_WRITERS = (
    ".csv",
    ".json",
    ".parquet",
)

# ==========================
# Date Formats
# ==========================

COMMON_DATE_FORMATS = [

    "%Y-%m-%d",

    "%d-%m-%Y",

    "%m-%d-%Y",

    "%d/%m/%Y",

    "%m/%d/%Y",

    "%Y/%m/%d",

    "%d %b %Y",

    "%d %B %Y",

    "%b %d %Y",

    "%B %d %Y",

]

# ==========================
# Email Regex
# ==========================

EMAIL_REGEX = (
    r"^[A-Za-z0-9._%+-]+"
    r"@[A-Za-z0-9.-]+"
    r"\.[A-Za-z]{2,}$"
)

# ==========================
# Phone Regex
# ==========================

PHONE_REGEX = r"^\d{10}$"

# ==========================
# Cleaning Actions
# ==========================

ACTION_NULL = "null"

ACTION_DROP = "drop"

ACTION_IGNORE = "ignore"

ACTION_CAP = "cap"

ACTION_REMOVE = "remove"

# ==========================
# Outlier Methods
# ==========================

OUTLIER_IQR = "iqr"

OUTLIER_ZSCORE = "zscore"

# ==========================
# Boolean Mapping
# ==========================

BOOLEAN_MAPPING = {

    "true": True,

    "false": False,

    "yes": True,

    "no": False,

    "1": True,

    "0": False,

    "y": True,

    "n": False,

}

# ==========================
# Default Encoding
# ==========================

DEFAULT_ENCODING = "utf-8"

# ==========================
# Default Delimiter
# ==========================

DEFAULT_DELIMITER = ","

# ==========================
# Logger
# ==========================

DEFAULT_LOG_LEVEL = "INFO"
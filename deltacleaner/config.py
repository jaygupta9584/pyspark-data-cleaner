from dataclasses import dataclass


@dataclass
class CleanerConfig:
    remove_duplicates: bool = True
    trim_whitespace: bool = True
    lowercase: bool = False
    date_format: str = "%Y-%m-%d"
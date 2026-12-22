# DeltaCleaner

A production-ready PySpark data cleaning framework for Databricks and Apache Spark.

---

## Features

- Read Delta Tables
- Read Parquet
- Read CSV
- Read JSON

- Remove Nulls
- Remove Duplicates
- Standardize Data
- Normalize Column Names
- Data Type Conversion
- Date Cleaning

- Pipeline API
- Spark Native
- Databricks Ready

---

## Installation

```bash
pip install deltacleaner
```

or

```bash
pip install deltacleaner-0.1.0-py3-none-any.whl
```

---

## Example

```python
from deltacleaner import DeltaCleaner

cleaner = (
    DeltaCleaner(spark)
        .read_delta("catalog.bronze.customer")
        .normalize_columns()
        .remove_nulls()
        .remove_duplicates()
        .standardize({
            "gender":{
                "Male":"M",
                "Female":"F"
            }
        })
)

df = cleaner.clean()

cleaner.write_delta(
    "catalog.silver.customer"
)
```

---

## Architecture

```
Bronze
    ↓
DeltaCleaner
    ↓
Transformers
    ↓
Validators
    ↓
Cleaners
    ↓
Silver
```

---

## Package Structure

```
deltacleaner
    cleaners/
    transformers/
    readers/
    writers/
    validators/
    utils/
```

---

## Supported Formats

- Delta
- Parquet
- CSV
- JSON

---

## Requirements

Python 3.11+

PySpark 4.0+

Databricks Runtime 15+

---

## Author

Jay Gupta

---

## License

MIT
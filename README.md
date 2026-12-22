# PySpark Data Cleaner

A modular Python package for building reusable data-cleaning workflows
with PySpark.

This repository is organized as a package named `deltacleaner`. Its
structure separates cleaning logic, readers, transformers, validators,
writers, shared utilities, and extension points so that data-cleaning
functionality can be maintained and extended in a clear way.

> **Project note:** The README describes the structure visible in the
> repository. Exact public APIs, supported input formats, configuration
> options, and runtime requirements should be documented after checking
> the implementation and `pyproject.toml`.

## Repository structure

``` text
pyspark-data-cleaner/
├── deltacleaner.egg-info/    # Package build metadata
├── deltacleaner/
│   ├── cleaners/             # Data-cleaning components
│   ├── core/                 # Core package functionality
│   ├── plugins/              # Plugin / extension components
│   ├── readers/              # Data-reading components
│   ├── transformers/         # Data-transformation components
│   ├── utils/                # Shared utility functions
│   ├── validators/           # Data-validation components
│   ├── writers/              # Data-writing components
│   ├── __init__.py           # Package initialization
│   ├── cleaner.py            # Main cleaner module
│   ├── config.py             # Configuration
│   ├── exceptions.py         # Package-specific exceptions
│   └── logger.py             # Logging setup / helpers
├── dist/                     # Built distribution artifacts
├── CHANGELOG.md              # Change history
├── README.md                 # Project documentation
├── LICENCE                   # License file
└── pyproject.toml            # Project and build configuration
```

## Architecture

The package is split into focused modules:

  Module            Responsibility
  ----------------- --------------------------------------------------
  `cleaners/`       Data-cleaning operations
  `core/`           Shared core behavior and package foundations
  `plugins/`        Extension points for additional functionality
  `readers/`        Reading data from supported sources
  `transformers/`   Transforming data
  `utils/`          Reusable helper functions
  `validators/`     Data-quality and validation checks
  `writers/`        Writing processed data to supported destinations
  `cleaner.py`      Main cleaner module
  `config.py`       Configuration-related code
  `exceptions.py`   Custom exception definitions
  `logger.py`       Logging-related code

## Technology

-   Python
-   PySpark / Apache Spark
-   Python packaging with `pyproject.toml`
-   Git and GitHub

## Getting started

### 1. Clone the repository

``` bash
git clone https://github.com/jaygupta9584/pyspark-data-cleaner.git
cd pyspark-data-cleaner
```

### 2. Install the package

From the repository root, install the project into your active Python
environment:

``` bash
pip install .
```

For local development, an editable installation can be used:

``` bash
pip install -e .
```

Check `pyproject.toml` for the project's declared dependencies and
supported Python versions. A compatible Java runtime may also be
required by the Apache Spark version used by the project.

## Project status

The repository contains a modular package layout. Refer to the
implementation in `deltacleaner/` and the project metadata in
`pyproject.toml` for the currently implemented features and supported
configuration.

## Roadmap

Potential documentation and quality improvements:

-   Document the public cleaner API with working examples.
-   List supported file formats and data sources.
-   Document configuration options and validation rules.
-   Add unit tests and usage examples.
-   Add CI checks for formatting, linting, and tests.
-   Document supported Python, Java, and PySpark versions.

## Contributing

Contributions, suggestions, and improvements are welcome. Please include
clear reproduction steps and tests where applicable.

## License

See the `LICENCE` file for the license terms.

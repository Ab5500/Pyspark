# PySpark Practice

This workspace is set up for local PySpark practice with Python 3.14, PySpark
4.3.0, and Java 17.

## Run the starter exercise

The project virtual environment is `.venv`. Activate it in a terminal:

```bash
source .venv/bin/activate
python practice.py
```

The starter script creates a local Spark session and demonstrates DataFrames,
filtering, aggregation, and Spark SQL. Edit `practice.py` to try your own
queries.

## Recreate the environment

Create and select a project virtual environment in VS Code, then install the
dependencies:

```bash
python -m pip install -r requirements.txt
```

PySpark requires a Java runtime. This setup uses Java 17.

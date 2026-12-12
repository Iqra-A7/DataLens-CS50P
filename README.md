# DataLens – CSV Data Analyzer

#### Video Demo: TODO

#### Description

DataLens is a Python command-line application for exploring and cleaning CSV datasets. It is designed to make common first steps in data analysis easier to perform without requiring a spreadsheet application.

The finished program should allow a user to load a CSV file, inspect its columns and records, identify missing values and duplicate rows, calculate summary statistics for numeric columns, search or filter records, and export a cleaned dataset. The original input file should remain unchanged.

## Files

- `project.py` contains the application entry point and the main data-processing functions.
- `test_project.py` contains pytest tests for important functions. Add more tests for invalid paths, empty files, missing columns, and non-numeric values.
- `data/sample_students.csv` is a small sample dataset for testing.
- `requirements.txt` lists the Python packages needed to run the tests.
- `.gitignore` excludes generated Python and virtual-environment files from Git.

## Design decisions

The project uses Python's built-in `csv` module so that reading and writing CSV files does not require a large external dependency. The analysis functions are kept separate from `main()` so they can be tested independently. The program should avoid modifying the original dataset and should write cleaned data to a separate output file.

## Installation

1. Create and activate a virtual environment.
2. Install dependencies with `pip install -r requirements.txt`.
3. Run the application with `python project.py`.
4. Run tests with `pytest -q`.

## Usage

TODO: Explain the completed menu, supported operations, and an example workflow.

## Limitations and future improvements

TODO: Document any limitations in your implementation and possible improvements, such as charts, support for larger files, and additional data validation.

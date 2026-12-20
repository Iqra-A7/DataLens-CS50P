# DataLens – CSV Data Analyzer

#### Video Demo: https://youtu.be/1DFsYFOwMco?si=aYCTPqfJGvouNwa3

#### Author: Iqra Arain

## Description

DataLens is a command-line CSV Data Analyzer developed in Python as my final project for Harvard's CS50's Introduction to Programming with Python (CS50P).

The purpose of DataLens is to make working with CSV (Comma-Separated Values) files easier. It allows users to load datasets, inspect their contents, identify missing values, detect duplicate records, calculate numerical statistics, and export CSV files.

I developed this project to practice Python programming concepts learned throughout CS50P, including functions, loops, conditionals, exception handling, file I/O, libraries, and unit testing.

The application runs in the terminal and provides an interactive menu so users can select different data analysis operations.

## Features

DataLens includes the following features:

1. **Load CSV Files:** Reads CSV files and converts their contents into a list of dictionaries using Python's built-in CSV library.

2. **View First Five Rows:** Displays the first five records of the loaded dataset to help users inspect their data.

3. **Count Missing Values:** Identifies and counts missing values in each column. Empty strings and whitespace-only values are treated as missing.

4. **Find Duplicate Rows:** Detects duplicate records by comparing complete rows without modifying the original dataset.

5. **Numeric Column Summary:** Calculates statistical information for a selected numeric column, including:
   - Count
   - Mean
   - Median
   - Minimum
   - Maximum

   Non-numeric and empty values are ignored during calculations.

6. **Export CSV:** Exports the dataset into a new CSV file. The application also creates the required parent directories when necessary.

7. **Error Handling:** Handles common errors, including missing files, invalid menu choices, unavailable columns, and export problems.

## Technologies Used

- Python 3
- CSV module
- pathlib module
- statistics module
- pytest
- Visual Studio Code
- Git and GitHub

## Project Structure

```text
datalens_starter/
│
├── project.py
│   Main application containing CSV loading,
│   data analysis, cleaning, exporting,
│   and the interactive menu.
│
├── test_project.py
│   Contains automated tests for the
│   project's main data-processing functions.
│
├── requirements.txt
│   Lists the required Python testing dependency.
│
├── README.md
│   Project documentation.
│
└── data/
    ├── sample_students.csv
    └── cleaned.csv
```

## Installation and Setup

Follow these steps to run DataLens on your computer.

### 1. Clone the Repository

```bash
git clone https://github.com/Iqra-A7/DataLens-CS50P.git
```

### 2. Open the Project Folder

```bash
cd DataLens-CS50P
```

If the repository contains the project inside `datalens_starter`, enter that folder:

```bash
cd datalens_starter
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Run DataLens

```bash
python project.py
```

Enter the CSV file path when prompted. For the included sample dataset, use:

```text
data/sample_students.csv
```

Follow the interactive menu to perform different operations.

## Running Tests

DataLens uses pytest to test its data-processing functions.

Run the following command:

```bash
python -m pytest -q
```

The tests check the behavior of functions such as:

- `count_missing_values()`
- `find_duplicate_rows()`
- `numeric_summary()`

## Sample Dataset

The project includes a sample student dataset containing information such as:

- Student name
- Department
- Score
- Attendance

The sample dataset helps demonstrate missing-value detection, duplicate detection, and numerical analysis.

## Design Decisions

I chose Python's built-in `csv` module because it provides a straightforward way to read and write CSV files without requiring an additional data-processing library.

I used dictionaries to represent individual CSV records because they make it easier to access values using column names.

The `statistics` module is used for calculating mean and median, while `pathlib` makes file-path handling and directory creation easier.

I also separated the main data-processing operations into individual functions. This makes the program easier to understand, maintain, and test.

The interactive menu was chosen to make the application simple to operate without requiring users to understand Python code.

## Future Improvements

There are several features I would like to add in future versions:

- Support for larger datasets.
- More advanced statistical analysis.
- Graphs and data visualizations.
- More flexible data-cleaning options.
- Support for additional file formats.
- A graphical user interface.

## Learning Outcomes

Through this project, I practiced working with CSV files, organizing Python programs into functions, handling exceptions, using built-in libraries, writing automated tests, and managing a project with Git and GitHub.

DataLens represents my practical application of the programming concepts learned during CS50P.

---

**Project:** DataLens – CSV Data Analyzer  
**Author:** Iqra Arain  
**GitHub:** Iqra-A7  
**Course:** CS50's Introduction to Programming with Python  
**Location:** Nawabshah, Pakistan

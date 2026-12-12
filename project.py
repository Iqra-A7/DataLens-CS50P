
import csv
from pathlib import Path
from statistics import mean, median


def load_csv(file_path):
    """Read a CSV file and return a list of dictionaries."""
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    with file_path.open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError("CSV file is empty or has no header.")

        return list(reader)


def count_missing_values(rows):
    """Return each column's missing-value count."""
    if not rows:
        return {}

    missing = {}

    for column in rows[0]:
        count = 0

        for row in rows:
            value = row.get(column)

            if value is None or str(value).strip() == "":
                count += 1

        missing[column] = count

    return missing


def find_duplicate_rows(rows):
    """Return duplicate rows, excluding their first occurrence."""
    seen = set()
    duplicates = []

    for row in rows:
        row_key = tuple(sorted(row.items()))

        if row_key in seen:
            duplicates.append(row)
        else:
            seen.add(row_key)

    return duplicates


def numeric_summary(rows, column):
    """Return statistical information for numeric values."""
    numbers = []

    for row in rows:
        value = row.get(column)

        try:
            if value is not None and str(value).strip() != "":
                numbers.append(float(value))
        except (ValueError, TypeError):
            continue

    if not numbers:
        return None

    return {
        "count": len(numbers),
        "mean": mean(numbers),
        "median": median(numbers),
        "min": min(numbers),
        "max": max(numbers)
    }


def clean_data(rows):
    """Remove rows with missing values and duplicate rows."""
    cleaned = []
    seen = set()

    for row in rows:
        # Skip rows containing missing values
        if any(
            value is None or str(value).strip() == ""
            for value in row.values()
        ):
            continue

        # Create a unique key for each row
        row_key = tuple(sorted(row.items()))

        # Keep only the first occurrence
        if row_key not in seen:
            seen.add(row_key)
            cleaned.append(row)

    return cleaned


def export_csv(rows, output_path):
    """Write rows to a CSV file and return the output path."""
    if not rows:
        raise ValueError("There are no rows to export.")

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    return str(output_path)


def main():
    """Run the DataLens command-line menu."""
    print("\n========== DataLens ==========")
    print("       CSV Data Analyzer")
    print("==============================")

    file_path = input("Enter the path of your CSV file: ").strip()

    try:
        rows = load_csv(file_path)
    except (FileNotFoundError, ValueError, OSError) as error:
        print(f"Error: {error}")
        return

    if not rows:
        print("The CSV file contains no data.")
        return

    print(f"\nSuccessfully loaded {len(rows)} rows.")

    while True:
        print("\n========== MENU ==========")
        print("1. View first 5 rows")
        print("2. Count missing values")
        print("3. Find duplicate rows")
        print("4. Numeric column summary")
        print("5. Export original CSV")
        print("6. Clean data and export")
        print("7. Exit")

        choice = input("\nChoose an option (1-7): ").strip()

        if choice == "1":
            for row in rows[:5]:
                print(row)

        elif choice == "2":
            results = count_missing_values(rows)

            print("\nMissing values:")
            for column, count in results.items():
                print(f"{column}: {count}")

        elif choice == "3":
            duplicates = find_duplicate_rows(rows)

            if duplicates:
                print("\nDuplicate rows:")
                for row in duplicates:
                    print(row)
            else:
                print("No duplicate rows found.")

        elif choice == "4":
            column = input("Enter the column name: ").strip()

            if column not in rows[0]:
                print("Column not found.")
                continue

            result = numeric_summary(rows, column)

            if result is None:
                print("No numeric values found in this column.")
            else:
                print("\nNumeric Summary:")
                for key, value in result.items():
                    print(f"{key.capitalize()}: {value}")

        elif choice == "5":
            output_path = input(
                "Enter output path (e.g. data/exported.csv): "
            ).strip()

            try:
                saved_path = export_csv(rows, output_path)
                print(f"File exported successfully: {saved_path}")
            except (ValueError, OSError) as error:
                print(f"Export error: {error}")

        elif choice == "6":
            cleaned_rows = clean_data(rows)

            print(f"\nOriginal rows: {len(rows)}")
            print(f"Cleaned rows: {len(cleaned_rows)}")

            output_path = input(
                "Enter output path (e.g. data/cleaned_data.csv): "
            ).strip()

            try:
                saved_path = export_csv(cleaned_rows, output_path)
                print(f"Cleaned data exported to: {saved_path}")
            except (ValueError, OSError) as error:
                print(f"Export error: {error}")

        elif choice == "7":
            print("Thank you for using DataLens!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()

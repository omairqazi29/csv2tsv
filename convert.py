#!/usr/bin/env python3
import csv
import sys

def csv_to_tsv(input_file, output_file=None):
    """Convert CSV file to TSV."""
    try:
        with open(input_file, 'r', newline='', encoding='utf-8') as csvfile:
            reader = csv.reader(csvfile)
            rows = list(reader)

        output_lines = '\n'.join(['\t'.join(row) for row in rows])

        if output_file:
            with open(output_file, 'w', encoding='utf-8') as tsvfile:
                tsvfile.write(output_lines)
            print(f"Converted to {output_file}")
        else:
            print(output_lines)

    except FileNotFoundError:
        print(f"Error: File '{input_file}' not found")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

def main():
    if len(sys.argv) < 2:
        print("Usage: convert.py <input.csv> [output.tsv]")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None

    csv_to_tsv(input_file, output_file)

if __name__ == "__main__":
    main()

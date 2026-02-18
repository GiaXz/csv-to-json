#!/usr/bin/env python3

import argparse
import csv
import json
import sys
from pathlib import Path


def convert(input_path, output_path=None, pretty=False, delimiter=','):
    input_file = Path(input_path)

    if not input_file.exists():
        print(f"Error: File '{input_path}' not found.", file=sys.stderr)
        sys.exit(1)

    if not input_file.suffix.lower() == '.csv':
        print(f"Warning: '{input_path}' does not have a .csv extension.")

    with open(input_file, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f, delimiter=delimiter)
        rows = list(reader)

    if not rows:
        print("Warning: CSV file is empty or has no data rows.")
        rows = []

    indent = 2 if pretty else None
    json_output = json.dumps(rows, indent=indent)

    if output_path:
        out_file = Path(output_path)
        out_file.write_text(json_output, encoding='utf-8')
        print(f"Converted {len(rows)} rows -> {out_file}")
    else:
        print(json_output)


def main():
    parser = argparse.ArgumentParser(
        description='Convert a CSV file to JSON.',
        epilog='Examples:\n'
               '  python csv_to_json.py data.csv\n'
               '  python csv_to_json.py data.csv -o output.json --pretty\n'
               '  python csv_to_json.py data.csv --delimiter ";"',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    parser.add_argument('input', help='Path to the input CSV file')
    parser.add_argument('-o', '--output', help='Path to the output JSON file (default: stdout)', default=None)
    parser.add_argument('--pretty', action='store_true', help='Pretty-print the JSON output')
    parser.add_argument('--delimiter', default=',', help='CSV delimiter character (default: ",")')

    args = parser.parse_args()
    convert(args.input, args.output, args.pretty, args.delimiter)


if __name__ == '__main__':
    main()

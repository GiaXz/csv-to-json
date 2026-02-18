# csv-to-json

A simple CLI tool to convert CSV files to JSON. No dependencies, just Python 3.

## Usage

```bash
# Output to stdout
python csv_to_json.py data.csv

# Write to file
python csv_to_json.py data.csv -o output.json

# Pretty print
python csv_to_json.py data.csv --pretty

# Custom delimiter (e.g. semicolon)
python csv_to_json.py data.csv --delimiter ";"
```

## Options

| Flag | Description |
|------|-------------|
| `-o`, `--output` | Output file path (default: stdout) |
| `--pretty` | Pretty-print JSON with indentation |
| `--delimiter` | CSV delimiter character (default: `,`) |

## Example

Given `employees.csv`:
```
name,age,department
Alice,30,Engineering
Bob,25,Marketing
```

Running:
```bash
python csv_to_json.py employees.csv --pretty
```

Output:
```json
[
  {
    "name": "Alice",
    "age": "30",
    "department": "Engineering"
  },
  {
    "name": "Bob",
    "age": "25",
    "department": "Marketing"
  }
]
```

## Requirements

- Python 3.6+
- No external dependencies

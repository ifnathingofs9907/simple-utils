#!/usr/bin/env python3
"""
CSV Parser Utility

A simple, minimal utility for parsing and processing CSV files.
Supports basic operations like filtering, sorting, and exporting to different formats.

Usage:
    python csv_parser.py <input_file> [options]

Examples:
    python csv_parser.py data.csv --output parsed_data.json
    python csv_parser.py data.csv --filter name="John" --output filtered.csv
    python csv_parser.py data.csv --sort age --reverse --output sorted.csv
"""

import csv
import json
import argparse
from pathlib import Path
from typing import List, Dict, Any

def read_csv(file_path: str) -> List[Dict[str, Any]]:
    """
    Read a CSV file and return a list of dictionaries.
    
    Args:
        file_path: Path to the CSV file
        
    Returns:
        List of dictionaries where keys are column headers
    """
    data = []
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            data = list(reader)
        print(f"✓ Successfully read {len(data)} rows from {file_path}")
        return data
    except FileNotFoundError:
        print(f"✗ Error: File '{file_path}' not found")
        return []
    except Exception as e:
        print(f"✗ Error reading file: {e}")
        return []

def filter_data(data: List[Dict], column: str, value: str) -> List[Dict]:
    """
    Filter data by a specific column value.
    
    Args:
        data: List of dictionaries
        column: Column name to filter by
        value: Value to match
        
    Returns:
        Filtered list of dictionaries
    """
    if not data:
        return []
    
    filtered = [row for row in data if row.get(column) == value]
    print(f"✓ Filtered {len(filtered)} rows where {column}='{value}'")
    return filtered

def sort_data(data: List[Dict], column: str, reverse: bool = False) -> List[Dict]:
    """
    Sort data by a specific column.
    
    Args:
        data: List of dictionaries
        column: Column name to sort by
        reverse: Sort in descending order if True
        
    Returns:
        Sorted list of dictionaries
    """
    if not data or column not in data[0]:
        print(f"✗ Error: Column '{column}' not found")
        return data
    
    try:
        # Try to sort numerically first
        sorted_data = sorted(data, key=lambda x: float(x[column]), reverse=reverse)
    except ValueError:
        # Fall back to string sorting
        sorted_data = sorted(data, key=lambda x: x[column], reverse=reverse)
    
    order = "descending" if reverse else "ascending"
    print(f"✓ Sorted by {column} ({order})")
    return sorted_data

def save_csv(data: List[Dict], output_path: str) -> bool:
    """
    Save data to a CSV file.
    
    Args:
        data: List of dictionaries
        output_path: Path for the output CSV file
        
    Returns:
        True if successful, False otherwise
    """
    if not data:
        print("✗ No data to save")
        return False
    
    try:
        keys = data[0].keys()
        with open(output_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            writer.writerows(data)
        print(f"✓ Saved {len(data)} rows to {output_path}")
        return True
    except Exception as e:
        print(f"✗ Error saving file: {e}")
        return False

def save_json(data: List[Dict], output_path: str) -> bool:
    """
    Save data to a JSON file.
    
    Args:
        data: List of dictionaries
        output_path: Path for the output JSON file
        
    Returns:
        True if successful, False otherwise
    """
    if not data:
        print("✗ No data to save")
        return False
    
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"✓ Saved {len(data)} rows to {output_path}")
        return True
    except Exception as e:
        print(f"✗ Error saving file: {e}")
        return False

def print_summary(data: List[Dict]) -> None:
    """Print a summary of the data."""
    if not data:
        return
    
    print(f"\nSummary:")
    print(f"  Rows: {len(data)}")
    print(f"  Columns: {len(data[0])}")
    print(f"  Column names: {', '.join(data[0].keys())}")

def main():
    parser = argparse.ArgumentParser(
        description='Simple CSV parser utility',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''Examples:
  python csv_parser.py data.csv --output parsed.json
  python csv_parser.py data.csv --filter name="John" --output filtered.csv
  python csv_parser.py data.csv --sort age --reverse --output sorted.csv
'''
    )
    
    parser.add_argument('input', help='Input CSV file path')
    parser.add_argument('-o', '--output', help='Output file path (auto-detects format from extension)')
    parser.add_argument('-f', '--filter', help='Filter data by column=value (e.g., name="John")')
    parser.add_argument('-s', '--sort', help='Sort by column name')
    parser.add_argument('-r', '--reverse', action='store_true', help='Sort in reverse order')
    parser.add_argument('--summary', action='store_true', help='Print data summary')
    
    args = parser.parse_args()
    
    # Read CSV
    data = read_csv(args.input)
    if not data:
        return
    
    # Apply filter if specified
    if args.filter:
        try:
            column, value = args.filter.split('=', 1)
            value = value.strip('"\'')
            data = filter_data(data, column.strip(), value)
        except ValueError:
            print("✗ Invalid filter format. Use: column=value")
            return
    
    # Apply sort if specified
    if args.sort:
        data = sort_data(data, args.sort, args.reverse)
    
    # Print summary if requested
    if args.summary:
        print_summary(data)
    
    # Save output if specified
    if args.output:
        output_ext = Path(args.output).suffix.lower()
        if output_ext == '.json':
            save_json(data, args.output)
        elif output_ext == '.csv':
            save_csv(data, args.output)
        else:
            print(f"✗ Unsupported output format: {output_ext}")

if __name__ == '__main__':
    main()

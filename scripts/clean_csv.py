# py-scripts (oliver-w81): Personal setup and utility scripts.
import csv
import sys

def normalize_row(row: dict[str, str]) -> dict[str, str]:
    return {k.strip(): v.strip() for k, v in row.items()}

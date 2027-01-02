#!/usr/bin/env python3
"""Download a public license list (.xlsx) and print it as tab-separated rows.

Run by .github/workflows/license-list.yml, because the build sandbox cannot reach
some city sites. Usage: read_xlsx.py <https url of a .xlsx file>
"""
import io
import sys
import urllib.request

import openpyxl

url = sys.argv[1]
if not url.startswith("https://") or not url.lower().endswith(".xlsx"):
    sys.exit("need an https .xlsx url")
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (license list check)"})
data = urllib.request.urlopen(req, timeout=60).read()
wb = openpyxl.load_workbook(io.BytesIO(data), read_only=True, data_only=True)
for ws in wb.worksheets:
    print(f"### SHEET {ws.title}")
    for row in ws.iter_rows(values_only=True):
        if any(v is not None for v in row):
            print("\t".join("" if v is None else str(v).strip() for v in row))

import csv
import io

import numpy as np


def read_data(text, upload, grouped=False):
    if upload:
        try:
            text = upload[0].contents.decode("utf-8-sig")
        except UnicodeDecodeError:
            raise ValueError("Upload a UTF-8 CSV file.") from None
    rows = list(csv.reader(io.StringIO(text.strip())))
    rows = [row for row in rows if any(item.strip() for item in row)]
    # Spreadsheet exports and pasted examples often end every row with a comma.
    # Remove only columns that are empty in every row; preserve missing cells
    # within a sample column so validation can report them.
    while rows and all(row and not row[-1].strip() for row in rows):
        rows = [row[:-1] for row in rows]
    offset = 2 if grouped else 1
    if len(rows) < 3 or len(rows[0]) <= offset:
        raise ValueError("Include a header, at least two data rows, and at least one sample column.")
    headers = [x.strip() for x in rows[0]]
    if any(not h for h in headers) or len(set(headers)) != len(headers):
        raise ValueError("Column names must be non-empty and unique.")
    if any(len(row) != len(headers) for row in rows[1:]):
        raise ValueError("Each row must have the same number of columns as the header.")
    try:
        data = np.array([[float(x) for x in row[offset:]] for row in rows[1:]])
    except ValueError:
        raise ValueError("Sample measurements must all be numbers.") from None
    if not np.isfinite(data).all() or (data < 0).any():
        raise ValueError("Measurements must be finite, non-negative numbers.")
    labels = [row[0].strip() for row in rows[1:]]
    if any(not label for label in labels) or len(set(labels)) != len(labels):
        raise ValueError("Fraction labels or measurement times must be non-empty and unique.")
    groups = [row[1].strip() for row in rows[1:]] if grouped else []
    return headers[offset:], labels, groups, data

def figure_bytes(fig, fmt):
    buffer = io.BytesIO()
    fig.savefig(buffer, format=fmt, dpi=180, bbox_inches="tight", facecolor="white")
    return buffer.getvalue()

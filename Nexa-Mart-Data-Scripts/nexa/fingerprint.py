"""CSV file fingerprints used to prove every student generated identical data."""
import hashlib
from pathlib import Path


def file_fingerprint(path):
    """Row count and SHA-256 of a CSV file; line endings are normalised so Windows and Mac match."""
    h = hashlib.sha256()
    lines = 0
    with open(path, "rb") as f:
        for line in f:
            h.update(line.rstrip(b"\r\n") + b"\n")
            lines += 1
    return dict(rows=max(lines - 1, 0), sha256=h.hexdigest())


def folder_fingerprints(csv_dir, tables):
    return {name: file_fingerprint(Path(csv_dir) / f"{name}.csv") for name in tables}

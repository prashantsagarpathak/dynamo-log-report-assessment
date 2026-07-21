import json
import os
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

def test_report_file():
    """Success criterion 1: /app/report.json exists as a real JSON file."""
    assert REPORT_PATH.exists(), "/app/report.json was not created"
    assert not os.path.islink(REPORT_PATH), "report.json must not be a symlink"
    assert REPORT_PATH.is_file(), "report.json must be a regular file"


def test_report_schema():
    """Success criterion 2: the report contains exactly the required JSON fields."""
    data = json.loads(REPORT_PATH.read_text(encoding="utf-8"))

    assert set(data) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }


def test_total_requests():
    """Success criterion 3: total_requests equals the number of access-log records."""
    data = json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    assert data["total_requests"] == 6


def test_unique_ips():
    """Success criterion 4: unique_ips equals the number of distinct client IP addresses."""
    data = json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    assert data["unique_ips"] == 3


def test_top_path():
    """Success criterion 5: top_path is the most frequently requested path."""
    data = json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    assert data["top_path"] == "/index.html"
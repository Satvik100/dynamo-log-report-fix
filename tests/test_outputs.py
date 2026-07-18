import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def _load():
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    return json.loads(REPORT_PATH.read_text())


def test_report_is_valid_json():
    """Criterion 1: /app/report.json exists and contains valid JSON."""
    _load()


def test_schema_has_required_keys():
    """Criterion 2: report contains exactly the keys total_requests, unique_ips, top_path."""
    data = _load()
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests_correct():
    """Criterion 3: total_requests equals the number of request lines in access.log (6)."""
    data = _load()
    assert data["total_requests"] == 6


def test_unique_ips_correct():
    """Criterion 4: unique_ips equals the count of distinct client IP addresses (3)."""
    data = _load()
    assert data["unique_ips"] == 3


def test_top_path_correct():
    """Criterion 5: top_path is the most-requested path, ties broken by first appearance (/index.html, 3 hits)."""
    data = _load()
    assert data["top_path"] == "/index.html"
import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report():
    """Load the generated report from the expected output location."""
    assert REPORT_PATH.exists(), "Expected output file '/app/report.json' was not created."
    return json.loads(REPORT_PATH.read_text())


def test_total_requests():
    """Success criterion 1: The report includes the correct total_requests value."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Success criterion 2: The report includes the correct unique_ips value."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Success criterion 3: The report includes the correct top_path value."""
    report = load_report()
    assert report["top_path"] == "/index.html"


def test_report_output():
    """Success criterion 4: A valid JSON report is written to /app/report.json."""
    report = load_report()

    assert isinstance(report, dict)

    assert set(report.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }
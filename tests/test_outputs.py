import json
import re
from collections import Counter
from pathlib import Path


REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")
REQUEST_RE = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ')


def load_report() -> dict:
    assert REPORT_PATH.exists(), "no /app/report.json found"
    with REPORT_PATH.open("r", encoding="utf-8") as f:
        data = json.load(f)
    assert isinstance(data, dict), "report.json must contain a JSON object"
    return data


def expected_summary() -> dict:
    total = 0
    ips = set()
    paths = Counter()

    with LOG_PATH.open("r", encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            match = REQUEST_RE.search(line)
            if match:
                paths[match.group(1)] += 1

    assert total > 0, "access.log appears empty"
    assert paths, "no valid HTTP request path found in access.log"

    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def test_success_criterion_1_report_exists():
    """Success criterion 1: `/app/report.json` exists."""
    assert REPORT_PATH.exists(), "no /app/report.json found"


def test_success_criterion_2_schema_and_types():
    """Success criterion 2: JSON is valid and has exactly the required keys."""
    report = load_report()
    assert set(report.keys()) == {"total_requests", "unique_ips", "top_path"}, (
        "report.json must contain exactly: total_requests, unique_ips, top_path"
    )
    assert isinstance(report["total_requests"], int), "total_requests must be an integer"
    assert isinstance(report["unique_ips"], int), "unique_ips must be an integer"
    assert isinstance(report["top_path"], str), "top_path must be a string"


def test_success_criterion_3_values_match_log():
    """Success criterion 3: values are correct for `/app/access.log`."""
    assert load_report() == expected_summary(), "report.json does not match /app/access.log"

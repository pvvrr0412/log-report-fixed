import json
import re
from collections import Counter
from pathlib import Path


REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")


def expected_report():
    paths = Counter()
    ips = set()
    total = 0

    for line in LOG_PATH.read_text().splitlines():
        line = line.strip()
        if not line:
            continue

        total += 1
        ips.add(line.split()[0])

        match = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        if match:
            paths[match.group(1)] += 1

    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def test_report_exists():
    # Verifies success criterion 1: create /app/report.json.
    assert REPORT_PATH.exists(), "no report.json found"


def test_report_is_valid_json():
    # Verifies success criterion 2: report.json must contain valid JSON.
    json.loads(REPORT_PATH.read_text())


def test_report_has_exact_keys():
    # Verifies success criterion 3: JSON object must contain exactly the required keys.
    data = json.loads(REPORT_PATH.read_text())
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests_value():
    # Verifies success criterion 4: total_requests is correct.
    data = json.loads(REPORT_PATH.read_text())
    assert data["total_requests"] == expected_report()["total_requests"]


def test_unique_ips_value():
    # Verifies success criterion 5: unique_ips is correct.
    data = json.loads(REPORT_PATH.read_text())
    assert data["unique_ips"] == expected_report()["unique_ips"]


def test_top_path_value():
    # Verifies success criterion 6: top_path is correct.
    data = json.loads(REPORT_PATH.read_text())
    assert data["top_path"] == expected_report()["top_path"]
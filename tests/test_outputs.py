import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")


def _expected_from_log() -> dict:
    paths: Counter[str] = Counter()
    ips: set[str] = set()
    total = 0

    for line in LOG_PATH.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        if m:
            paths[m.group(1)] += 1

    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def test_criterion_1_report_exists():
    """Success criterion 1: The file `/app/report.json` exists."""
    assert REPORT_PATH.exists(), "no report.json found"


def test_criterion_2_report_schema():
    """Success criterion 2: `/app/report.json` is a JSON object with exactly the keys `total_requests`, `unique_ips`, and `top_path`."""
    data = json.loads(REPORT_PATH.read_text())
    assert isinstance(data, dict), "report.json must be a JSON object"
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}


def test_criterion_3_report_values_match_log():
    """Success criterion 3: Values are correct for `/app/access.log` (total_requests, unique_ips, top_path)."""
    data = json.loads(REPORT_PATH.read_text())
    expected = _expected_from_log()
    assert data["total_requests"] == expected["total_requests"]
    assert data["unique_ips"] == expected["unique_ips"]
    assert data["top_path"] == expected["top_path"]

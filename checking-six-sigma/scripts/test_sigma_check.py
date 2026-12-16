import json
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).with_name("sigma_check.py")


def run(args):
    completed = subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        capture_output=True,
        text=True,
    )
    payload = json.loads(completed.stdout)
    return completed.returncode, payload


def test_self_test_passes_only_with_the_shift():
    code, payload = run(["--self-test"])
    assert code == 0
    assert payload["sigma"] == 6.0
    assert payload["dpmo"] == 3.4
    assert payload["unshifted_sigma"] == 4.5
    assert payload["pushed_forward"] is True


def test_letter_week_is_4_sigma_and_fails():
    code, payload = run(
        [
            "--units",
            "150000",
            "--opportunities-per-unit",
            "1",
            "--defects",
            "750",
            "--span-days",
            "7",
            "--source",
            "mail log",
            "--start",
            "2026-12-01",
            "--end",
            "2026-12-07",
        ]
    )
    assert code == 1
    assert payload["dpmo"] == 5000
    assert payload["yield_percent"] == 99.5
    assert abs(payload["sigma"] - 4.0758293035489) < 1e-9
    assert payload["sigma"] != 2.5758293035489
    assert payload["pushed_forward"] is False


def test_one_defect_at_six_sigma_passes():
    code, payload = run(
        [
            "--units",
            "294118",
            "--opportunities-per-unit",
            "1",
            "--defects",
            "1",
            "--span-days",
            "7",
            "--source",
            "counter",
            "--start",
            "2026-12-01",
            "--end",
            "2026-12-07",
        ]
    )
    assert code == 0
    assert payload["dpmo"] <= 3.4
    assert payload["sigma"] >= 5.999
    assert payload["sigma"] < 6.0
    assert payload["pushed_forward"] is True


def test_one_defect_just_under_six_sigma_fails():
    code, payload = run(
        [
            "--units",
            "293255",
            "--opportunities-per-unit",
            "1",
            "--defects",
            "1",
            "--span-days",
            "7",
            "--source",
            "counter",
            "--start",
            "2026-12-01",
            "--end",
            "2026-12-07",
        ]
    )
    assert code == 1
    assert payload["sigma"] < 6.0
    assert payload["dpmo"] > 3.4
    assert payload["pushed_forward"] is False


def test_zero_defects_on_a_short_span_sends_no_sigma():
    code, payload = run(
        [
            "--units",
            "500",
            "--opportunities-per-unit",
            "1",
            "--defects",
            "0",
            "--span-days",
            "5",
            "--source",
            "plant tally",
            "--start",
            "2026-12-01",
            "--end",
            "2026-12-05",
        ]
    )
    assert code == 1
    assert payload["sigma"] is None
    assert payload["dpmo"] is None
    assert payload["pushed_forward"] is False
    assert "span" in " ".join(payload["reasons"])
    assert "no defects" in " ".join(payload["reasons"])


def test_monthly_workflow_installs_python_and_pytest():
    root = Path(__file__).resolve().parents[2]
    workflow = (root / ".github" / "workflows" / "thirty-day-sigma-check.yml").read_text(
        encoding="utf-8"
    )
    requirements = (root / "requirements.txt").read_text(encoding="utf-8")
    assert "actions/setup-python@v5" in workflow
    assert 'python-version: "3.12"' in workflow
    assert "python -m pip install -r requirements.txt" in workflow
    assert "python -m pytest checking-six-sigma/scripts/test_sigma_check.py" in workflow
    assert any(line.startswith("pytest") for line in requirements.splitlines())


def test_zero_defects_on_a_full_week_still_sends_no_sigma():
    code, payload = run(
        [
            "--units",
            "1000000",
            "--opportunities-per-unit",
            "1",
            "--defects",
            "0",
            "--span-days",
            "7",
            "--source",
            "counter",
            "--start",
            "2026-12-01",
            "--end",
            "2026-12-07",
        ]
    )
    assert code == 1
    assert payload["sigma"] is None
    assert payload["pushed_forward"] is False

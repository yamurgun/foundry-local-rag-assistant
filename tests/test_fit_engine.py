import subprocess
import sys


def run_fit_engine():
    return subprocess.run(
        [
            sys.executable,
            "fit_engine.py",
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )


def test_fit_engine_runs_successfully():
    result = run_fit_engine()

    assert result.returncode == 0, result.stderr
    assert "STRONGEST MATCH" in result.stdout


def test_customer_insights_is_strongest_match():
    result = run_fit_engine()

    assert result.returncode == 0, result.stderr
    assert (
        "Customer Insights Analyst (100.0 - STRONG)"
        in result.stdout
    )


def test_expected_role_order_is_preserved():
    result = run_fit_engine()
    output = result.stdout

    customer_position = output.find(
        "Role: Customer Insights Analyst"
    )
    data_position = output.find(
        "Role: Junior Data Analyst"
    )
    bi_position = output.find(
        "Role: Business Intelligence Analyst"
    )

    assert customer_position != -1
    assert data_position != -1
    assert bi_position != -1

    assert customer_position < data_position < bi_position
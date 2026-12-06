from pathlib import Path
import numpy as np
import pandas as pd


def generate_build_history(
    n_records: int = 600, seed: int = 42
) -> pd.DataFrame:
    """Generate synthetic CI build history records."""
    rng = np.random.default_rng(seed)

    files_changed = rng.integers(1, 35, size=n_records)
    lines_added = rng.integers(5, 450, size=n_records)
    lines_deleted = rng.integers(0, 300, size=n_records)
    prev_failures = rng.integers(0, 6, size=n_records)

    risk_score = (
        -2.4
        + 0.065 * files_changed
        + 0.0045 * lines_added
        + 0.0035 * lines_deleted
        + 0.45 * prev_failures
        + rng.normal(0, 0.5, size=n_records)
    )
    prob_fail = 1.0 / (1.0 + np.exp(-risk_score))
    failed = (rng.random(size=n_records) < prob_fail).astype(int)

    return pd.DataFrame(
        {
            "files_changed": files_changed,
            "lines_added": lines_added,
            "lines_deleted": lines_deleted,
            "prev_failures": prev_failures,
            "failed": failed,
        }
    )


def generate_test_runs(
    tests: list[str] | None = None,
    runs_per_test: int = 20,
    seed: int = 42,
) -> pd.DataFrame:
    """Generate test execution history across tests and runs."""
    if tests is None:
        tests = [
            "tests/test_orders.py::test_parse_valid_orders_core",
            "tests/test_orders.py::test_calculate_order_total_core",
            "tests/test_orders.py::test_parse_orders_invalid_quantity",
            "tests/test_orders.py::test_parse_orders_negative_price",
            "tests/test_orders.py::test_parse_orders_invalid_type",
        ]

    rng = np.random.default_rng(seed)
    rows: list[dict[str, object]] = []

    for idx, test_name in enumerate(tests):
        for run_num in range(1, runs_per_test + 1):
            if idx == 2:
                status = "FAIL" if rng.random() < 0.25 else "PASS"
            elif idx == 4:
                status = "FAIL" if rng.random() < 0.05 else "PASS"
            else:
                status = "PASS"

            duration_ms = round(float(rng.uniform(12.0, 85.0)), 2)
            rows.append(
                {
                    "test_name": test_name,
                    "run_number": run_num,
                    "status": status,
                    "duration_ms": duration_ms,
                }
            )

    return pd.DataFrame(rows)


def main() -> None:
    ml_dir = Path("ml")
    ml_dir.mkdir(parents=True, exist_ok=True)

    history_df = generate_build_history(n_records=600, seed=42)
    history_df.to_csv(ml_dir / "build_history.csv", index=False)

    runs_df = generate_test_runs(runs_per_test=20, seed=42)
    runs_df.to_csv(ml_dir / "test_runs.csv", index=False)

    print(
        f"Generated {len(history_df)} build history rows "
        f"and {len(runs_df)} test run rows."
    )


if __name__ == "__main__":
    main()

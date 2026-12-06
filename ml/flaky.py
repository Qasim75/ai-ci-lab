from pathlib import Path
import pandas as pd


def detect_flaky_tests(
    runs_df: pd.DataFrame, min_flaky_rate: float = 0.10
) -> list[str]:
    """Identify tests with mixed PASS/FAIL outcomes above threshold."""
    quarantined: list[str] = []

    for test_name, group in runs_df.groupby("test_name"):
        statuses = set(group["status"].astype(str).str.upper())
        fail_rate = float(
            (group["status"].astype(str).str.upper() == "FAIL").mean()
        )
        if ("PASS" in statuses and "FAIL" in statuses) and (
            fail_rate >= min_flaky_rate
        ):
            quarantined.append(str(test_name))

    return sorted(quarantined)


def main() -> None:
    runs_path = Path("ml") / "test_runs.csv"
    df = pd.read_csv(runs_path)

    flaky_tests = detect_flaky_tests(df, min_flaky_rate=0.10)
    quarantine_path = Path("quarantine.txt")
    content = "\n".join(flaky_tests) + ("\n" if flaky_tests else "")
    quarantine_path.write_text(content, encoding="utf-8")

    print(f"Quarantined flaky tests ({len(flaky_tests)}):")
    for name in flaky_tests:
        print(f"  - {name}")


if __name__ == "__main__":
    main()

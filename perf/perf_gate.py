import argparse
import json
from pathlib import Path
import sys


def check_performance_gate(
    baseline_p95: float, current_p95: float, max_regression: float = 0.10
) -> tuple[bool, float]:
    """Return (passed, pct_change). Fail if current is >10% worse."""
    if baseline_p95 <= 0:
        raise ValueError("baseline_p95 must be positive")
    pct_change = (current_p95 - baseline_p95) / baseline_p95
    passed = pct_change <= max_regression
    return passed, pct_change


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Compare current latency against baseline."
    )
    parser.add_argument("--baseline", default="perf/baseline.json")
    parser.add_argument("--current", default="perf/current.json")
    parser.add_argument(
        "--max-regression",
        type=float,
        default=0.10,
        help="Allowed fractional slowdown (default: 0.10 = 10%)",
    )
    args = parser.parse_args()

    baseline_data = json.loads(
        Path(args.baseline).read_text(encoding="utf-8")
    )
    current_data = json.loads(
        Path(args.current).read_text(encoding="utf-8")
    )

    baseline_p95 = float(baseline_data["p95_ms"])
    current_p95 = float(current_data["p95_ms"])

    passed, pct_change = check_performance_gate(
        baseline_p95, current_p95, max_regression=args.max_regression
    )

    print(
        f"Baseline p95: {baseline_p95:.6f} ms | "
        f"Current p95: {current_p95:.6f} ms | "
        f"Change: {pct_change:+.2%}"
    )

    if not passed:
        print(
            f"PERF GATE FAILED: p95 degraded by {pct_change:.2%} "
            f"(limit: {args.max_regression:.0%})"
        )
        sys.exit(1)

    print("PERF GATE PASSED.")


if __name__ == "__main__":
    main()

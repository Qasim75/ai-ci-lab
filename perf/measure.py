import argparse
import json
from pathlib import Path
import time
import numpy as np

from app.orders import parse_orders


def build_sample_orders(size: int = 2000) -> list[dict[str, object]]:
    """Build deterministic sample orders for latency benchmarking."""
    return [
        {
            "id": f"ORD-{i}",
            "item": f"Item-{i % 20}",
            "quantity": (i % 5) + 1,
            "unit_price": round(10.0 + (i % 30) * 1.25, 2),
        }
        for i in range(size)
    ]


def measure_parse_orders(
    iterations: int = 200, sample_size: int = 2000
) -> dict[str, object]:
    """Measure parse_orders() across iterations and compute p95 latency."""
    sample_orders = build_sample_orders(size=sample_size)
    durations_ms: list[float] = []

    for _ in range(iterations):
        start = time.perf_counter()
        parse_orders(sample_orders)
        elapsed_ms = (time.perf_counter() - start) * 1000.0
        durations_ms.append(elapsed_ms)

    arr = np.array(durations_ms, dtype=float)
    p95_ms = float(np.percentile(arr, 95))
    mean_ms = float(np.mean(arr))

    return {
        "iterations": iterations,
        "sample_size": sample_size,
        "p95_ms": round(p95_ms, 6),
        "mean_ms": round(mean_ms, 6),
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Measure parse_orders() latency and save JSON."
    )
    parser.add_argument(
        "--output",
        default="perf/baseline.json",
        help="Output JSON file path",
    )
    parser.add_argument(
        "--iterations",
        type=int,
        default=200,
        help="Number of measurement runs (default: 200)",
    )
    args = parser.parse_args()

    metrics = measure_parse_orders(iterations=args.iterations)
    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(metrics, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {out_path}: p95_ms={metrics['p95_ms']}")


if __name__ == "__main__":
    main()

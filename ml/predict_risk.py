import argparse
from pathlib import Path
import subprocess
import joblib
import pandas as pd

FEATURES = [
    "files_changed",
    "lines_added",
    "lines_deleted",
    "prev_failures",
]


def get_git_diff_stats(base_ref: str = "HEAD") -> dict[str, int]:
    """Calculate changed files, added lines, and deleted lines from git."""
    cmd = ["git", "diff", "--numstat", base_ref]
    proc = subprocess.run(
        cmd, capture_output=True, text=True, check=False
    )
    output = proc.stdout.strip()

    if not output:
        cmd_cached = ["git", "diff", "--cached", "--numstat"]
        proc_cached = subprocess.run(
            cmd_cached, capture_output=True, text=True, check=False
        )
        output = proc_cached.stdout.strip()

    files_changed = 0
    lines_added = 0
    lines_deleted = 0

    for line in output.splitlines():
        parts = line.split("\t")
        if len(parts) < 3:
            continue
        added_str, deleted_str = parts[0], parts[1]
        files_changed += 1
        if added_str.isdigit():
            lines_added += int(added_str)
        if deleted_str.isdigit():
            lines_deleted += int(deleted_str)

    return {
        "files_changed": files_changed,
        "lines_added": lines_added,
        "lines_deleted": lines_deleted,
    }


def classify_risk(probability: float) -> str:
    """Classify failure probability into LOW, MEDIUM, or HIGH."""
    if probability >= 0.65:
        return "HIGH"
    if probability >= 0.35:
        return "MEDIUM"
    return "LOW"


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Predict PR failure risk using trained model."
    )
    parser.add_argument(
        "--base-ref",
        default="HEAD",
        help="Git ref to diff against (default: HEAD)",
    )
    parser.add_argument(
        "--prev-failures",
        type=int,
        default=0,
        help="Recent consecutive build failures count",
    )
    parser.add_argument(
        "--files-changed",
        type=int,
        default=None,
        help="Override files_changed count",
    )
    parser.add_argument(
        "--lines-added",
        type=int,
        default=None,
        help="Override lines_added count",
    )
    parser.add_argument(
        "--lines-deleted",
        type=int,
        default=None,
        help="Override lines_deleted count",
    )
    args = parser.parse_args()

    stats = get_git_diff_stats(args.base_ref)
    files_changed = (
        args.files_changed
        if args.files_changed is not None
        else stats["files_changed"]
    )
    lines_added = (
        args.lines_added
        if args.lines_added is not None
        else stats["lines_added"]
    )
    lines_deleted = (
        args.lines_deleted
        if args.lines_deleted is not None
        else stats["lines_deleted"]
    )

    row = pd.DataFrame(
        [
            {
                "files_changed": files_changed,
                "lines_added": lines_added,
                "lines_deleted": lines_deleted,
                "prev_failures": args.prev_failures,
            }
        ]
    )[FEATURES]

    model_path = Path("ml") / "model.joblib"
    model = joblib.load(model_path)
    prob = float(model.predict_proba(row)[0][1])
    risk_level = classify_risk(prob)

    Path("risk_level.txt").write_text(risk_level + "\n", encoding="utf-8")

    comment = (
        "### CI Predictive Risk Report\n\n"
        f"- **Risk Level:** {risk_level}\n"
        f"- **Predicted Failure Probability:** {prob:.2%}\n"
        f"- **Files Changed:** {files_changed}\n"
        f"- **Lines Added:** {lines_added}\n"
        f"- **Lines Deleted:** {lines_deleted}\n"
        f"- **Previous Failures:** {args.prev_failures}\n"
    )
    Path("risk_comment.md").write_text(comment, encoding="utf-8")
    print(f"Risk Level: {risk_level} (probability={prob:.4f})")


if __name__ == "__main__":
    main()

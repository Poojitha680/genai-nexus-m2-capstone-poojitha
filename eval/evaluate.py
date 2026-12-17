import argparse
import subprocess
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
TEST_SET = PROJECT_ROOT / "eval" / "test_set.json"
SCORER = PROJECT_ROOT / "data" / "score.py"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Score saved help desk results against the independent test set."
    )
    parser.add_argument(
        "results",
        nargs="?",
        type=Path,
        default=PROJECT_ROOT / "eval_results.json",
        help="Path to the saved JSON results.",
    )
    args = parser.parse_args()

    if not args.results.is_file():
        parser.error(f"Results file not found: {args.results}")

    completed = subprocess.run([
        sys.executable,
        str(SCORER),
        str(TEST_SET),
        str(args.results),
    ])
    return completed.returncode


if __name__ == "__main__":
    raise SystemExit(main())
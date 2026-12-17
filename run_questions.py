import argparse
import json
from pathlib import Path
from google.genai.errors import ServerError
import sys

from helpdesk.pipeline import ask

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run the help desk on a JSON question set."
    )
    parser.add_argument("questions", type=Path, help="Path to the input JSON file.")
    parser.add_argument("results", type=Path, help="Path for the output JSON file.")
    args = parser.parse_args()

    questions = json.loads(args.questions.read_text(encoding="utf-8"))
    checkpoint = args.results.with_suffix(args.results.suffix + ".partial")
    pending = checkpoint.with_suffix(checkpoint.suffix + ".tmp")
    results = []

    if checkpoint.exists():
        results = json.loads(checkpoint.read_text(encoding="utf-8"))

        completed = [(row["id"], row["question"]) for row in results]
        expected = [
            (item["id"], item["question"])
            for item in questions[:len(results)]
        ]
        if completed != expected:
            parser.error(f"The checkpoint does not match the questions: {checkpoint}")

        print(f"Resuming from {len(results)}/{len(questions)} completed questions.")

    for item in questions[len(results):]:
        question = item["question"]

        try:
            result = ask(question)
        except ServerError as exc:
            if exc.code != 503:
                raise

            print(
                f"Gemini is unavailable at {item['id']}. "
                f"Completed {len(results)}/{len(questions)}. "
                "Rerun the same command to resume.",
                file=sys.stderr,
            )
            raise SystemExit(1) from None

        results.append({
            "id": item["id"],
            "question": question,
            **result,
        })

        pending.write_text(
            json.dumps(results, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        pending.replace(checkpoint)
        print(f"Completed {item['id']} ({len(results)}/{len(questions)})")

    if checkpoint.exists():
        checkpoint.replace(args.results)
    else:
        args.results.write_text("[]\n", encoding="utf-8")

    print(f"Wrote {len(results)} results to {args.results}")


if __name__ == "__main__":
    main()
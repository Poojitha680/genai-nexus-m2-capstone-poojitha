import argparse
import json
import sys

from google.genai.errors import ServerError

from helpdesk.pipeline import ask


def print_answer(result: dict, as_json: bool = False) -> None:
    if as_json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return

    print(f"Answer: {result['answer']}")

    if result["sources"]:
        print("\nSources")
        for source in result["sources"]:
            print(f"- {source['doc']}, page {source['page']}")


def answer_question(question: str, as_json: bool = False) -> int:
    try:
        result = ask(question)
    except ServerError as exc:
        if exc.code != 503:
            raise

        print(
            "Gemini is temporarily unavailable. Please try again shortly.",
            file=sys.stderr,
        )
        return 1

    print_answer(result, as_json)
    return 0


def interactive_session() -> None:
    print("Campus Student Help Desk. Type 'exit' to leave.")

    while True:
        try:
            question = input("\nQuestion> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return

        if question.lower() == "exit":
            return

        if question:
            answer_question(question)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Ask a question about NFIT campus policies."
    )
    parser.add_argument("question", nargs="?", help="The question you want to ask.")
    parser.add_argument("--json", action="store_true", help="Print the raw JSON result.")
    parser.add_argument(
        "--interactive",
        action="store_true",
        help="Ask several questions in one session.",
    )
    args = parser.parse_args()

    if args.interactive:
        if args.question is not None or args.json:
            parser.error("--interactive is used on its own.")
        interactive_session()
        return 0

    if not args.question or not args.question.strip():
        parser.error("Enter a question or use --interactive.")

    return answer_question(args.question.strip(), args.json)


if __name__ == "__main__":
    raise SystemExit(main())
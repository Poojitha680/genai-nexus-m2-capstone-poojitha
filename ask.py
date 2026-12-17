import argparse
import json

from helpdesk.pipeline import ask


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Ask a question about NFIT campus policies."
    )
    parser.add_argument("question", help="The question you want to ask.")
    args = parser.parse_args()

    result = ask(args.question)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
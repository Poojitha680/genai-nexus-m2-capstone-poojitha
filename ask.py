import argparse
import json

from helpdesk.pipeline import ask


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Ask a question about NFIT campus policies."
    )
    parser.add_argument("question", help="The question you want to ask.")
    parser.add_argument("--json", action="store_true", help="Print the raw JSON result.")
    args = parser.parse_args()

    result = ask(args.question)

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return

    print(f"Answer: {result['answer']}")

    if result["sources"]:
        print("\nSources")
        for source in result["sources"]:
            print(f"- {source['doc']}, page {source['page']}")


if __name__ == "__main__":
    main()
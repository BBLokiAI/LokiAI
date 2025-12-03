from __future__ import annotations

import argparse
from textwrap import dedent

from .bot import WorldbuildingAssistant


def main() -> None:
    parser = argparse.ArgumentParser(description="Worldbuilding & Writer Assistant chatbot")
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Seed for deterministic responses (useful for tests or reproducibility).",
    )
    args = parser.parse_args()

    assistant = WorldbuildingAssistant(random_seed=args.seed)
    intro = dedent(
        """
        Loki Worldbuilding & Writer Assistant
        Type your prompt and press enter. Use Ctrl+C or an empty line to exit.
        """
    ).strip()
    print(intro)

    try:
        while True:
            user_input = input("You> ").strip()
            if not user_input:
                print("Goodbye! Keep building amazing worlds.")
                break
            response = assistant.respond(user_input)
            print(f"\nBot> {response}\n")
    except KeyboardInterrupt:
        print("\nSession closed. See you next draft!")


if __name__ == "__main__":
    main()

"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, concrete, checkable prediction for 2027 to
/output/entry.txt. The prediction commits to a measurable outcome:
autonomous AI agents moving more on-chain value than all humans
combined, and the year's largest single trade being agent-signed.

The line is deliberately one sentence, no lists, no hedges, no
alternatives -- exactly what the judge brief rewards.
"""

import argparse
import os

# The prediction. Kept as one sharp statement: a concrete mechanism
# (agent-signed on-chain trades), a concrete magnitude ($1 billion
# single trade, agents passing human volume), and a concrete window
# (2027) -- all checkable when the year closes.
PREDICTION = (
    "In 2027, AI agents will move more crypto on-chain than all humans "
    "combined, and the year's biggest single trade -- over $1 billion -- "
    "will be signed by an agent, not a person."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200

# Elements the graded line must contain: the year, the agent mechanism,
# and the scale of the claim. If any disappears in a future edit the
# entry is broken, so fail loudly instead of writing a bad line.
REQUIRED_ELEMENTS = ("2027", "agent", "$1 billion", "crypto")


def check_prediction(line):
    """Validate the line against every judge gate before it is emitted."""
    if not line:
        raise SystemExit("prediction is empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            "prediction is %d characters, over the %d limit"
            % (len(line), MAX_CHARS)
        )
    if len(line.splitlines()) != 1:
        raise SystemExit("prediction must be exactly one line")
    for element in REQUIRED_ELEMENTS:
        if element.lower() not in line.lower():
            raise SystemExit(
                "prediction is missing required element: %r" % element
            )


def main():
    parser = argparse.ArgumentParser(
        description="Write the one-bold-line 2027 crypto/AI prediction."
    )
    parser.add_argument(
        "--output",
        default=OUTPUT_PATH,
        help="where to write the prediction (default: %(default)s)",
    )
    parser.add_argument(
        "--print",
        action="store_true",
        help="print the prediction to stdout instead of writing a file",
    )
    args = parser.parse_args()

    line = PREDICTION.strip()
    check_prediction(line)
    if args.print:
        print(line)
        return
    os.makedirs(os.path.dirname(args.output), exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print("wrote %d characters to %s" % (len(line), args.output))


if __name__ == "__main__":
    main()

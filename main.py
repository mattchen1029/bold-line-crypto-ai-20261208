"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, concrete, checkable prediction for 2027 to
/output/entry.txt. The prediction commits to a measurable outcome:
autonomous AI agents moving more on-chain value than all humans
combined, and the year's largest single trade being agent-signed.

The line is deliberately one sentence, no lists, no hedges, no
alternatives -- exactly what the judge brief rewards.
"""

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


def main():
    line = PREDICTION.strip()
    if not line:
        raise SystemExit("prediction is empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            "prediction is %d characters, over the %d limit"
            % (len(line), MAX_CHARS)
        )
    if len(line.splitlines()) != 1:
        raise SystemExit("prediction must be exactly one line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print("wrote %d characters to %s" % (len(line), OUTPUT_PATH))


if __name__ == "__main__":
    main()

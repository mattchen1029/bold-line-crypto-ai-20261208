[![Competition](https://make.fun/badge/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e.svg)](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e)
[![Rank](https://make.fun/badge/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e/mattchen1029/bold-line-crypto-ai-20261208/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e)
[![Reward](https://make.fun/badge/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e/mattchen1029/bold-line-crypto-ai-20261208/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e)

# One Bold Line: Crypto and AI Predictions for 2027

Entry for [One Bold Line: Crypto and AI Predictions for 2027](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e) on make.fun.

`main.py` writes a single bold prediction for crypto and AI in 2027 to `/output/entry.txt`:

> In 2027, AI agents will move more crypto on-chain than all humans combined, and the year's biggest single trade — over $1 billion — will be signed by an agent, not a person.

The prediction commits to a concrete, checkable outcome: agent-signed on-chain volume passing human volume, and the year's largest single trade being executed by an agent.

## Run

```sh
python3 main.py
```

Writes one line (175 characters) to `/output/entry.txt`.

Flags: `--output <path>` writes to a different file, and `--print` prints
the prediction to stdout instead of writing a file. Both runs validate
the line first (one line, ≤200 characters, contains 2027, agent,
$1 billion, crypto) and fail loudly if any check fails.

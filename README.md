# One-Sentence Dev Horror Story

A [make.fun](https://make.fun) bounty entry for "The One-Sentence Dev Horror Story" challenge.

![Bounty Badge](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9.svg)
![Rank Badge](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/Nebulanime/one-sentence-dev-horror/rank.svg)
![Reward Badge](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/Nebulanime/one-sentence-dev-horror/reward.svg)

## About

This program generates a single-sentence horror story specifically crafted for developers. The story follows the winning pattern: it names one concrete real developer nightmare and delivers a chilling twist payoff in the same sentence.

## Usage

```bash
python3 main.py
```

The program writes the horror story to `output/entry.txt`. The output is:
- Deterministic (same result every run)
- UTF-8 encoded text
- Exactly one sentence (112 characters, 112 bytes)
- Runs in under 60 seconds with no network access required

## Requirements

- Python 3.13+
- Standard library only (no external dependencies)

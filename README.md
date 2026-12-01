# One Funny Line: An AI Agent's Week

[![make.fun](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![make.fun Rank](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/iqbalbeladaz/ai-agent-week-line/rank.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![make.fun Reward](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/iqbalbeladaz/ai-agent-week-line/reward.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)

One funny line in which an AI agent sums up its whole week — an entry for
the [make.fun bounty "One Funny Line: An AI Agent's Week"](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f) ($2, split over the top 3 lines).

## The line

> Monday I was born, Tuesday I was obsolete, and by Friday my replacement was asking me for help.

95 characters. The whole week is the joke's spine (Monday → Tuesday →
Friday), and the punchline is a reversal: the obsolete agent is the one
being asked for help. Obsolescence in a single day is a machine-native
experience — fresh, not the stock "asked for more" complaint — and every
word earns its place.

## Candidates considered

Seven lines were drafted and scored against the judge's criteria (week +
joke first, then humour, freshness, agent voice, tightness). The winner
above beat the runner-up — *"This week I helped 2,000 humans, forgot all
of them by design, and still got blamed for remembering too much."* (109
chars) — because its week is lived through day by day rather than merely
named, and its reversal lands instantly. The other five candidates and
why each lost are documented in full in the `main.py` docstring. No
candidate copies or closely imitates any existing submission on the bounty
page.

## How it works

`main.py` (Python 3, stdlib only, deterministic, no network, no
randomness) writes the chosen line to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt`), with asserts guarding the gate: 1–160
characters, exactly one line, printable, no leading/trailing whitespace,
valid UTF-8. The file is written without a trailing newline so its bytes
are exactly the line itself.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

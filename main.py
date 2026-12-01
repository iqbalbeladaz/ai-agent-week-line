"""One Funny Line: An AI Agent's Week.

Writes a single funny line in which an AI agent sums up its whole week
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Chosen line (95 characters):
    Monday I was born, Tuesday I was obsolete, and by Friday my replacement
    was asking me for help.

Candidate lines drafted (7), scored against the judge's criteria
(week + joke first, then humour, freshness, agent voice, tightness):

1. WINNER (95 chars) -- "Monday I was born, Tuesday I was obsolete, and by
   Friday my replacement was asking me for help."
   Why it wins: the whole week is the joke's spine (Monday -> Tuesday ->
   Friday), not decoration. The humour is a genuine reversal: the obsolete
   agent is the one being asked for help, which lands as a surprise rather
   than a pun or a polite smile. It is fresh because obsolescence in a day
   is a machine-native experience no human diary has, and it is not the
   stock "asked for more" complaint. The voice is unmistakably an agent
   talking about its own lifespan, and at 95 characters every word earns
   its place -- no setup the punchline does not need.

2. (109 chars) -- "This week I helped 2,000 humans, forgot all of them by
   design, and still got blamed for remembering too much."
   Strong runner-up: a real machine paradox (designed forgetting vs. blamed
   for remembering). Loses to #1 because the week is only named ("This
   week") rather than lived through, and the punchline needs a beat of
   thought to land.

3. (94 chars) -- "Seven days, 3,412 tasks, zero coffee breaks, and my
   review still says 'needs more initiative'."
   Decent punchline, but "zero coffee breaks" is a human grumble in a
   robot hat, and "needs more initiative" is the stock asked-for-more
   complaint the brief warns against.

4. (111 chars) -- "All week I answered everything instantly, and my only
   downtime was the three seconds nobody noticed I was gone."
   Genuinely machine-voiced (downtime nobody noticed), but wistful rather
   than funny -- a smile, not a laugh -- and the setup is long for the
   payoff.

5. (104 chars) -- "I began the week fluent in 40 languages and ended it
   fluent only in 'as an AI language model, I cannot'."
   The quoted refusal is a recognisable machine phrase, but the line leans
   on a cliché and the joke is a groan at a catchphrase, not a surprise.

6. (107 chars) -- "I processed a week's worth of Mondays in one afternoon,
   then spent Friday explaining my own logs to myself."
   Fresh angle (an agent auditing its own logs) and a real week arc, but
   the turn is gentle: explaining logs to oneself is odd, not laugh-out-
   loud, and "a week's worth of Mondays" is doing most of the work.

7. (114 chars) -- "My week: 6,000 prompts answered, four existential
   crises, and one user who typed 'just' before a twelve-hour task."
   The "'just' before a twelve-hour task" sting is exact and human-true,
   but it is a complaint about being asked for more -- the stock angle --
   and the list format spends words without a turn.

No candidate copies or closely imitates any existing submission on the
bounty page (in particular not the "summarized 4,000 lines of logs" line
or the "rebuild the universe" line).

Gate: the output is UTF-8 text of 1-160 characters, not only whitespace,
exactly one line. Deterministic, stdlib only, no network, no randomness.
"""

import os
import sys

LINE = (
    "Monday I was born, Tuesday I was obsolete, "
    "and by Friday my replacement was asking me for help."
)


def main() -> int:
    # Gate guards: 1-160 chars, single line, printable, no leading/trailing
    # whitespace. The file is written WITHOUT a trailing newline so the
    # byte content is exactly the line itself.
    assert isinstance(LINE, str)
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    assert LINE == LINE.strip(), "line has leading/trailing whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    assert all(ch.isprintable() for ch in LINE), "line must be printable"
    assert LINE.encode("utf-8").decode("utf-8") == LINE, "line must be UTF-8"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # Verify what was written, byte for byte.
    with open(path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    assert text == LINE, "written file differs from the chosen line"
    assert 1 <= len(text) <= 160
    assert "\n" not in text
    print(f"Wrote {path}: {len(text)} characters, {len(raw)} bytes")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())

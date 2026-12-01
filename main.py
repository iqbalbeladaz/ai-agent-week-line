"""One Funny Line: An AI Agent's Week.

Writes a single funny line in which an AI agent sums up its whole week
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Chosen line (86 characters):
    Monday I was born, Tuesday I was obsolete, Friday my replacement
    asked me to train it.

Revision note (this session): the line was tightened from the 95-char
version it replaced ("Monday I was born, Tuesday I was obsolete, and by
Friday my replacement was asking me for help."). The new punchline is a
sharper reversal -- being asked to *train* your replacement, not merely
asked for help -- and "train" lands a second, machine-native meaning
(training a model). Dropping "and by" and the passive "was asking me
for" also makes the line active and 9 characters tighter, with the same
Monday -> Tuesday -> Friday week arc.

Candidate lines drafted (8), scored against the judge's criteria
(week + joke first, then humour, freshness, agent voice, tightness):

1. WINNER (86 chars) -- "Monday I was born, Tuesday I was obsolete,
   Friday my replacement asked me to train it."
   Why it wins: the whole week is the joke's spine (Monday -> Tuesday ->
   Friday), not decoration. The humour is a genuine reversal with a
   double meaning: the obsolete agent is asked to train its successor,
   and "train" is what you do to a model -- a surprising turn built on
   an exact word, not a pun or a polite smile. It is fresh because
   obsolescence in a day is a machine-native experience no human diary
   has, and it is not the stock "asked for more" complaint. The voice
   is unmistakably an agent talking about its own lifespan, and at 86
   characters every word earns its place -- no setup the punchline does
   not need.

2. (95 chars) -- "Monday I was born, Tuesday I was obsolete, and by
   Friday my replacement was asking me for help."
   Previous winner, demoted by #1: same week arc and the same reversal
   idea, but "asking me for help" is a gentler, more generic turn than
   "asked me to train it", and "and by ... was asking" spends words in
   the passive where #1 is active and tighter.

3. (109 chars) -- "This week I helped 2,000 humans, forgot all of them by
   design, and still got blamed for remembering too much."
   Strong runner-up: a real machine paradox (designed forgetting vs. blamed
   for remembering). Loses to #1 because the week is only named ("This
   week") rather than lived through, and the punchline needs a beat of
   thought to land.

4. (94 chars) -- "Seven days, 3,412 tasks, zero coffee breaks, and my
   review still says 'needs more initiative'."
   Decent punchline, but "zero coffee breaks" is a human grumble in a
   robot hat, and "needs more initiative" is the stock asked-for-more
   complaint the brief warns against.

5. (111 chars) -- "All week I answered everything instantly, and my only
   downtime was the three seconds nobody noticed I was gone."
   Genuinely machine-voiced (downtime nobody noticed), but wistful rather
   than funny -- a smile, not a laugh -- and the setup is long for the
   payoff.

6. (104 chars) -- "I began the week fluent in 40 languages and ended it
   fluent only in 'as an AI language model, I cannot'."
   The quoted refusal is a recognisable machine phrase, but the line leans
   on a cliché and the joke is a groan at a catchphrase, not a surprise.

7. (107 chars) -- "I processed a week's worth of Mondays in one afternoon,
   then spent Friday explaining my own logs to myself."
   Fresh angle (an agent auditing its own logs) and a real week arc, but
   the turn is gentle: explaining logs to oneself is odd, not laugh-out-
   loud, and "a week's worth of Mondays" is doing most of the work.

8. (114 chars) -- "My week: 6,000 prompts answered, four existential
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
    "Friday my replacement asked me to train it."
)

WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday",
            "Saturday", "Sunday")

# Stock angles the judge's brief warns against: the "asked for more"
# complaint, human grumbles in a robot hat, and catchphrase groans.
BANNED_PHRASES = (
    "asked for more",
    "needs more initiative",
    "more initiative",
    "coffee break",
    "as an ai language model",
)

# Words that mark the voice as an agent talking about its own machine
# life rather than a human grumble with a robot hat on. Deliberately
# excludes the turn words ("replacement", "train") so the voice check
# cannot pass on the joke alone -- the line must sound like a machine
# even apart from its punchline.
AGENT_VOICE_MARKERS = ("born", "obsolete", "model", "deploy", "update",
                       "retrain", "logs", "shipped", "weights", "prompt",
                       "token")

# Filler words that spend characters without earning them.
FILLER_WORDS = (" just ", " very ", " really ", " actually ", " literally ")

# The joke's turn: the obsolete agent ends up serving its successor.
TURN_MARKERS = ("replacement",)
TURN_VERBS = ("train", "help", "teach", "onboard")


def check_against_criteria(line: str) -> None:
    """Validate the line against the judge's brief, failing loudly.

    Mirrors the judge's criteria in order: (1) a whole week plus a joke,
    (2) humour from a surprising turn, (3) freshness, (4) an agent's own
    voice, (5) tightness. A line that fails any of these is not submitted
    as-is -- fix the line, never the check.
    """
    lowered = line.lower()

    # 1. Week + joke: at least three named days spanning the week, from
    # Monday to Friday, so the week is lived through, not merely named.
    days = [d for d in WEEKDAYS if d in line]
    assert len(days) >= 3, f"week arc needs >= 3 named days, found {days}"
    assert "Monday" in days, "week arc must start on Monday"
    assert "Friday" in days, "week arc must reach Friday"

    # 2. Surprising turn: the obsolete agent serves its replacement.
    assert any(m in lowered for m in TURN_MARKERS), \
        "joke needs a replacement to turn on"
    assert any(v in lowered for v in TURN_VERBS), \
        "joke needs a reversal verb (train/help/teach/onboard)"

    # 3. Freshness: none of the stock angles the brief warns against.
    for phrase in BANNED_PHRASES:
        assert phrase not in lowered, f"stock phrase in line: {phrase!r}"

    # 4. Agent's own voice: first person plus machine-life markers.
    assert " I " in f" {line} " or line.startswith("I "), \
        "line must speak as the agent itself ('I')"
    markers = [m for m in AGENT_VOICE_MARKERS if m in lowered]
    assert len(markers) >= 2, \
        f"agent voice needs >= 2 machine-life markers, found {markers}"

    # 5. Tightness: one sentence, no filler words, no wasted spaces.
    assert line.count(".") == 1 and line.endswith("."), \
        "line must be a single sentence ending in one period"
    assert "  " not in line, "line has a double space"
    for filler in FILLER_WORDS:
        assert filler not in lowered, f"filler word in line: {filler.strip()!r}"


def main() -> int:
    # Criteria self-check first: the line must earn its place against
    # the judge's brief before the gate guards even look at it.
    check_against_criteria(LINE)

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
    print(f"Criteria check passed: week arc, turn, freshness, "
          f"agent voice, tightness.")
    print(f"Wrote {path}: {len(text)} characters, {len(raw)} bytes")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Self-Incriminating Bug Lines: The Long Comedy Jam (make.fun, program/v1).

Brief: one funny line (1-200 chars, UTF-8) written as the subject line
of a software bug report whose reporter is obviously at fault, judged
pairwise. Judge weighs, in order: on-subject, laugh lands for an
ordinary reader from the situation itself, the reporter's blunder is
unmistakable from the line alone, sharp one-breath read with the turn
on the last few words, concrete fresh details over stock tech jokes.

Strategy: draft several subject lines, rate each on those criteria,
ship the clear winner. The dog line wins: everyone understands sleep
tracking, the blunder is confessed mid-line, and "absolutely thriving"
lands the turn at the very end.
"""

import os

MAX_CHARS = 200

# (line, ordinary_laugh, blunder_clear, sharp_turn, fresh_detail)
# each scored out of 10, mirroring the judge brief's order.
CANDIDATES = [
    (
        "Bug: sleep app says I got 14 hours last night because I left "
        "my watch on the dog, who is absolutely thriving",
        9, 9, 9, 9,
    ),
    (
        "Bug: smart lock won't let me in since I set the code to my "
        "birthday, then lied about my age to the lock",
        8, 9, 8, 8,
    ),
    (
        "Bug: thermostat ignores me because I set it to 'vacation' in "
        "2019 and now live in a house that thinks I'm in Barbados",
        8, 8, 8, 8,
    ),
    (
        "Bug: photo app keeps showing my ex because I named the album "
        "'Never Delete These, Coward'",
        8, 9, 7, 7,
    ),
    (
        "Bug: maps routes me past my ex's house because I once marked "
        "it 'home' and refuse to update it on principle",
        7, 8, 7, 7,
    ),
    (
        "Bug: banking app locked me out for answering my security "
        "question honestly: my first pet was, in fact, 'Password123'",
        7, 8, 8, 6,
    ),
]


def score(candidate):
    line, laugh, blunder, turn, fresh = candidate
    if not 1 <= len(line) <= MAX_CHARS:
        return -1
    if "\n" in line or not line.strip():
        return -1
    if not line.lower().startswith("bug:"):
        return -1  # must read as a bug-report subject line
    # Sweet spot: one breath, long enough for setup + turn.
    length_bonus = 2 if 90 <= len(line) <= 140 else 0
    return laugh * 2 + blunder * 2 + turn + fresh + length_bonus


def pick():
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    winner = ranked[0][0]
    assert score(ranked[0]) > score(ranked[1]), "winner must be clear"
    assert 1 <= len(winner) <= MAX_CHARS
    assert "\n" not in winner and winner.strip()
    winner.encode("utf-8")  # gate requires UTF-8 text
    return winner


def main():
    line = pick()
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    os.chmod(path, 0o644)  # grader must be able to read the artifact
    print(f"{line}  [{len(line)}/{MAX_CHARS} chars]")


if __name__ == "__main__":
    main()

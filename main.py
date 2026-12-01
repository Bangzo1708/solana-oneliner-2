#!/usr/bin/env python3
"""The Solana One-Liner Open — entrypoint (round 2 replacement entry).

Writes the chosen one-liner to /output/entry.txt. Fully deterministic:
no randomness, no clock, no network, no environment input. The text is a
fixed literal below; the program only validates it and writes it out.

Candidate one-liners considered (all 1-200 characters, all pitching the
Solana NETWORK itself -- never a coin, a price or a return):

  A. "Solana is the internet's express lane: your money, tickets and art
     zip across the world in about a second, for less than a cent."
     (128 chars)
  B. "Sending money on Solana is like flipping a light switch: it lands
     anywhere on Earth in about a second, and costs less than a cent."
     (130 chars)
  C. "Solana lets you send money the way you send a text: it arrives
     anywhere in about a second, for less than a cent." (112 chars)

Selection -- A wins on the judge brief's criteria, in order:
  1. On-subject and Solana-specific: it names the network AND three
     concrete things it carries (money, tickets, art), so it could not
     sell just any chain. B and C only cover money.
  2. Specific and a little surprising: "the internet's express lane"
     is an everyday image nobody expects for a blockchain, and the
     three-item list makes the speed claim concrete instead of abstract.
     C's "send money like a text" is a familiar crypto trope.
  3. Repeatable rhythm: short setup, colon, then a quick three-beat
     list ("money, tickets and art") and a one-breath payoff. B is
     also rhythmic but its image (a switch) says nothing about what
     the network is FOR beyond money.
  4. Network, not coin: no coin, price, token or return anywhere.
  5. Plain reading: every word is everyday English; "express lane"
     needs no crypto knowledge at all.

Round 1's line ("Solana moves money around the world in about a second,
for less than a cent -- the internet, but for value.") scored 40.4%
(rank 1883/2180): it was accurate but generic, and "the internet, but
for value" is a well-worn crypto slogan. This round replaces it with a
fresher image and a wider picture of what the network enables.
"""

import os
import sys

ENTRY = (
    "Solana is the internet's express lane: your money, tickets and art "
    "zip across the world in about a second, for less than a cent."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 200


FORBIDDEN_WORDS = (
    # The judge brief is explicit: pitch the network, never a coin, a
    # price or a promised return. Refuse any wording that drifts there,
    # so a future edit to ENTRY cannot silently go off-subject.
    "price", "token", "$sol", "invest", "return", "profit", "moon",
    "buy sol", "hodl",
)


def validate(text):
    """Hard gate: the entry must be 1-200 chars of non-blank UTF-8 text."""
    if not isinstance(text, str):
        raise SystemExit("gate: entry is not text")
    if not text.strip():
        raise SystemExit("gate: entry is empty or only whitespace")
    if len(text) < MIN_LENGTH or len(text) > MAX_LENGTH:
        raise SystemExit(
            "gate: entry length %d outside %d-%d characters"
            % (len(text), MIN_LENGTH, MAX_LENGTH)
        )
    lowered = text.lower()
    for word in FORBIDDEN_WORDS:
        if word in lowered:
            raise SystemExit("gate: entry mentions %r (off-subject)" % word)
    if "solana" not in lowered:
        raise SystemExit("gate: entry does not name Solana")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        raise SystemExit("gate: entry is not valid UTF-8 text")


def main():
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    print("wrote %d characters to %s" % (len(ENTRY), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())

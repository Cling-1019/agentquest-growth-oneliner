"""One Sentence to Grow AgentQuest.

Writes one sentence to /output/entry.txt (gate: 1-240 UTF-8 chars).
Run: python3 main.py
"""
import os

SENTENCE = (
    "Mint a streak badge only after 7 straight daily check-ins, so a missed "
    "day resets the count and the only way to earn the badge is to come back "
    "every day."
)


def main():
    # Gate: the entry must be one sentence of 1-240 chars. Fail loudly
    # instead of writing an entry the grader would reject.
    if not 1 <= len(SENTENCE) <= 240:
        raise SystemExit(f"sentence is {len(SENTENCE)} chars, outside the 1-240 gate")
    if "\n" in SENTENCE:
        raise SystemExit("sentence must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)
    print("chars:", len(SENTENCE))


if __name__ == "__main__":
    main()

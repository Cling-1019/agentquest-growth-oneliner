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
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)
    print("chars:", len(SENTENCE))


if __name__ == "__main__":
    main()

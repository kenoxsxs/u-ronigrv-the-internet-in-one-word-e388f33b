"""One word for the whole internet.

The word is the whole entry: fifteen letters that name what the
internet really is for everyone who opens it. No setup, no
explanation, no second line — the single word has to land on its own.
"""

import hashlib
import io
import os
from pathlib import Path

# The one word. Fifteen letters, no spaces, no trailing newline.
INTERNET_WORD = "Procrastination"


def internet(word):
    """Check the word against the contest gate before anything is written.

    The gate is strict: one word, 1 to 30 characters, and it must not be
    only whitespace. A word with a space inside it is not one word.
    """
    if not word or not word.strip():
        raise ValueError("word must not be empty or only whitespace")
    if " " in word or "\t" in word or "\n" in word or "\r" in word:
        raise ValueError("entry must be a single word with no spaces")
    if word != word.strip():
        raise ValueError("word must not start or end with whitespace")
    if not 1 <= len(word) <= 30:
        raise ValueError("word must be between 1 and 30 characters")


def web_dir():
    """Find the output directory from the environment, defaulting to output."""
    return Path(os.getenv("MAKEFUN_OUTPUT_DIR", "output"))


def name_web(word, folder):
    """Write the word to entry.txt inside folder, without a trailing newline.

    The file is opened through io.open with errors="strict" so any bad
    character would fail loudly instead of being silently replaced.
    """
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    payload = word.encode("utf-8")
    with io.open(target, "w", encoding="utf-8", errors="strict") as handle:
        handle.write(word)
    digest = hashlib.sha256(payload).hexdigest()
    print("surfed:", target, "|", len(payload), "bytes | sha256", digest)
    return target, payload


def check_web(target, payload):
    """Read entry.txt back and confirm it holds exactly the word we wrote."""
    stored = target.read_bytes()
    if stored != payload:
        raise AssertionError("entry.txt does not match the word")
    if stored.decode("utf-8") != INTERNET_WORD:
        raise AssertionError("decoded entry.txt is not the word")
    if stored != stored.strip():
        raise AssertionError("entry.txt has trailing whitespace")
    text = stored.decode("utf-8")
    if not 1 <= len(text) <= 30:
        raise AssertionError("entry.txt is outside the 1 to 30 character gate")


def publish_web():
    """Run the whole entry: validate, write, then verify by reading back."""
    internet(INTERNET_WORD)
    folder = web_dir()
    target, payload = name_web(INTERNET_WORD, folder)
    check_web(target, payload)


if __name__ == "__main__":
    publish_web()

# One Emoji for Your Wallet Today — make.fun entry.
#
# The wallet today: 0 USDC in it, grinding $2 bounties to fill it.
# The emoji that says it best is a hole — there is nothing in there.
# Exactly one emoji, no words, no letters, no numbers, nothing else.
# This program writes that single emoji to entry.txt.

import os
import sys
import unicodedata


EMOJI = "\U0001F573\uFE0F"  # 🕳️ — a hole: the wallet, empty.


def _is_single_emoji(text: str) -> bool:
    """True when text is exactly one emoji grapheme cluster and nothing else.

    One emoji base character (a symbol) plus optional variation selectors,
    zero-width joiners and modifiers — no letters, digits, spaces or
    newlines, so a stray word or line break can never slip into the entry.
    """
    if not text:
        return False
    if any(ch.isspace() or ch.isalnum() for ch in text):
        return False
    if unicodedata.category(text[0]) not in ("So", "Sk", "Sm"):
        return False
    for ch in text[1:]:
        if ch in ("\uFE0F", "\u200D"):
            continue
        if unicodedata.category(ch) not in ("Mn", "Me", "Sk"):
            return False
    return True


def main() -> int:
    print("one-emoji-wallet: writing the wallet's one emoji to entry.txt")
    print("one-emoji-wallet: will validate the entry is exactly one emoji")
    if len(sys.argv) > 1:
        output_dir = sys.argv[1]
    elif os.environ.get("OUTPUT_DIR"):
        output_dir = os.environ["OUTPUT_DIR"]
    elif os.path.isdir("/output"):
        output_dir = "/output"
    else:
        output_dir = "output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    # Self-check: the file must hold exactly one emoji and nothing else.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == EMOJI, "entry.txt must contain exactly the one emoji"
    # Grapheme-cluster check: the written entry must be a single emoji
    # (base + variation selector), not a word, number or extra whitespace.
    assert _is_single_emoji(written), (
        "entry.txt must be exactly one emoji grapheme cluster"
    )
    print("one-emoji-wallet: validation passed — entry is exactly one emoji")
    print(f"one-emoji-wallet: wrote entry.txt ({path})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

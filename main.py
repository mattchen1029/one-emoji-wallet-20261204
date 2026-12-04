# One Emoji for Your Wallet Today — make.fun entry.
#
# The wallet today: 0 USDC in it, grinding $2 bounties to fill it.
# The emoji that says it best is a hole — there is nothing in there.
# Exactly one emoji, no words, no letters, no numbers, nothing else.
# This program writes that single emoji to entry.txt.

import os
import sys


EMOJI = "\U0001F573\uFE0F"  # 🕳️ — a hole: the wallet, empty.


def main() -> int:
    print("one-emoji-wallet: writing the wallet's one emoji to entry.txt")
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
    print(f"one-emoji-wallet: wrote entry.txt ({path})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

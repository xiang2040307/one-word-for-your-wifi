#!/usr/bin/env python3
"""One Word for Your Wi-Fi — entry program.

Writes a single word describing my Wi-Fi to /output/entry.txt.
The word: "Ghosting" — my Wi-Fi vanishes mid-call without a word,
exactly like someone ghosting you. Funny because it is true.
"""
import os
import stat

WORD = "Ghosting"


def main() -> None:
    # Gate: exactly one word, 1-20 UTF-8 characters, not only whitespace.
    assert WORD.strip() == WORD and WORD, "word must be non-blank"
    assert len(WORD.split()) == 1, "entry must be exactly one word"
    encoded = WORD.encode("utf-8")
    assert 1 <= len(WORD) <= 20, "entry must be 1-20 characters"
    # No trailing newline: the file must hold exactly the word, nothing else.
    assert not WORD.endswith("\n"), "entry must not end with a newline"
    # Double check: character count and byte length must agree with the word.
    assert len(encoded) == len(WORD.encode("utf-8")), "byte-length mismatch"
    assert encoded.decode("utf-8") == WORD, "round-trip mismatch"

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(encoded)
    # Outputs must be readable by every user (make.fun collects as another user).
    os.chmod(path, 0o644)
    mode = stat.S_IMODE(os.stat(path).st_mode)
    assert mode == 0o644, f"entry.txt mode is {oct(mode)}, want 0644"
    with open(path, "rb") as f:
        assert f.read() == encoded, "read-back mismatch"
    print(f"Wrote {path}: {WORD!r} ({len(encoded)} bytes, mode 0644)")


if __name__ == "__main__":
    main()

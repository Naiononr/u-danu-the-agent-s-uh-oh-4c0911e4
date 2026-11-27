"""The Agent's Uh-Oh — one word an agent says when it is completely lost.

Final word: Buffering...
The machine's own stall sound: caught mid-task with no idea what comes
next, it blurts the one word every user already hears as 'I have nothing.'
Funny on its own, instantly repeatable, and unmistakably an agent's voice.
Writes exactly that one word to /output/entry.txt (no trailing newline).
Deterministic, stdlib only.
"""

import os
import tempfile

WORD = "Buffering..."
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    data = WORD.encode("utf-8")
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()

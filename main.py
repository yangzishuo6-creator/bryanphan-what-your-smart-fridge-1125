# The fridge's 2 AM group chat message.
import os
from pathlib import Path

TEXT = "Dad just opened me a fourth time at 2 AM and shushed my light."

if __name__ == "__main__":
    output = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT + "\n", encoding="utf-8")
    print(len(TEXT))

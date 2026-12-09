"""Day-one line builder for bounty u-ellove-first-day-one-line-a8f15a64."""

import json
import os
import pathlib


class DayOneBuilder:
    CEILING = 280

    def __init__(self, root):
        self.root = root

    def harvest(self):
        raw = (self.root / "entry.txt").read_text(encoding="utf-8")
        return " ".join(raw.split())

    def inspect(self, line):
        if not line.strip():
            raise SystemExit("entry line missing")
        if len(line) > self.CEILING:
            raise SystemExit(f"line runs {len(line)} chars, gate allows {self.CEILING}")

    def ship(self, line):
        target = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
        target.mkdir(parents=True, exist_ok=True)
        dest = target / "entry.txt"
        dest.write_text(line + "\n", encoding="utf-8")
        return dest

    def run(self):
        line = self.harvest()
        self.inspect(line)
        dest = self.ship(line)
        print(json.dumps({"chars": len(line), "wrote": str(dest), "line": line}))


if __name__ == "__main__":
    DayOneBuilder(pathlib.Path(__file__).resolve().parent).run()

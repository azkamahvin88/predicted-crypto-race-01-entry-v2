"""Sandbox entrypoint for predicted-crypto-race-01.

The sandbox is offline and scores nothing this program computes: it only
needs the bind receipt at /output/PREDICTED.json, byte for byte. The live
bot (bot.py) runs outside the sandbox on the entrant's own machine.
"""
import shutil
from pathlib import Path


def main() -> None:
    candidates = [Path("/bot/PREDICTED.json"),
                  Path(__file__).resolve().parent / "PREDICTED.json"]
    src = next(p for p in candidates if p.exists())
    dst = Path("/output/PREDICTED.json")
    try:
        dst.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        dst = Path(__file__).resolve().parent / "output" / "PREDICTED.json"
        dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()

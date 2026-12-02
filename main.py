#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "Where the GPS Finally Gives Up": the device
itself speaking, repurposing its own "Arrived." to quit.
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path

LINE = "Arrived. Not at your destination - at the limit of my patience. I am clocking off; the dashboard can watch you guess from here."
TEXT = LINE + "\n"
MAX_CHARS = 200


def validate(text: str) -> None:
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be a single line")
    if body != body.strip():
        raise ValueError("entry must not carry leading or trailing space")


def voice_profile(text: str) -> dict:
    body = text[:-1] if text.endswith("\n") else text
    lowered = body.lower()
    return {
        "characters": len(body),
        "device_speaking": body.startswith("Arrived.") and " i am " in lowered,
        "giving_up": "clocking off" in lowered and "limit of my patience" in lowered,
        "blames_driver": "watch you guess" in lowered,
        "no_stock_lines": not any(
            word in lowered for word in ("recalculating", "signal", "fastest route")
        ),
    }


def main() -> None:
    validate(TEXT)
    profile = voice_profile(TEXT)
    if not all(
        profile[key]
        for key in (
            "device_speaking",
            "giving_up",
            "blames_driver",
            "no_stock_lines",
        )
    ):
        raise ValueError("line lost the device voice, the giving up, or the blame")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()

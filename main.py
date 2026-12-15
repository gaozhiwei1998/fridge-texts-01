"""The Fridge Texts at 3AM — make.fun entry.

Writes the entry line to /output/entry.txt (gate: 160 characters).

The fridge as an accomplice, not an appliance: it relays the cake's message, quotes your own resolution back at you, and joins the laughter. 'We both did' is the betrayal that lands the joke.
"""
import os

LINE = "It's 3 a.m. again. The leftover cake is asking about you. I told it you said you'd 'be good this week.' It laughed. We both did."
# Gate from the competition rules: entry.txt, 1-160 characters, UTF-8.
GATE = 160


def write_entry(line, out_dir):
    """Validate the fridge's text against the gate, then write entry.txt."""
    text = line.strip()
    if not text:
        raise ValueError("line is empty")
    if len(text) > GATE:
        raise ValueError("line is over the 160-character gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as stream:
        stream.write(text)
    return path


def main():
    write_entry(LINE, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()

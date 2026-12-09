"""make.fun entry: The Funniest Lazy One-Liner.

Writes a single original lazy one-liner to /output/entry.txt, the exact
file the bounty judge reads. The line is a joke about laziness with a
twist: the narrator frames doing nothing as saving energy, then upgrades
themselves to a "renewable resource" — a status that sounds impressive
while meaning they never actually do anything.

Standard library only, deterministic, no network, no randomness.
"""

from pathlib import Path

ENTRY = "I conserve energy by never starting anything. I'm basically a renewable resource."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise SystemExit("entry line is empty")
    if len(line) > 200:
        raise SystemExit(f"entry line is {len(line)} chars, over the 200-char limit")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    # Read back and verify: a partial or failed write in the grader
    # sandbox must fail loudly instead of submitting a wrong entry.
    if OUTPUT_PATH.read_text(encoding="utf-8") != line + "\n":
        raise SystemExit("verification failed: /output/entry.txt does not match the intended entry")


if __name__ == "__main__":
    main()

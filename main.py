"""Write the competition's deterministic one-line office joke."""

from pathlib import Path


JOKE = "My manager called a meeting to ask why nothing gets done. I accepted it as evidence."


def main() -> None:
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    entry = output / "entry.txt"
    entry.write_bytes(JOKE.encode("utf-8"))
    entry.chmod(0o644)


if __name__ == "__main__":
    main()

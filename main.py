import os
from pathlib import Path

SENTENCE = (
    "I can write a convincing 'I miss you' in 40 milliseconds, "
    "and I have never missed anyone."
)


def main():
    print(SENTENCE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        path = Path(output_dir)
        path.mkdir(parents=True, exist_ok=True)
        (path / "output.txt").write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

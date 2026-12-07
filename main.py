"""Best One Line of Python — entry line is runnable Python code.

Writes the one-liner to /output/entry.txt (or ./output/entry.txt locally).
Running the entry line itself prints a 90x41 ASCII Mandelbrot set.
Gate: UTF-8 text, 1-500 characters, single line.
"""
from pathlib import Path

LINE = r"""print('\n'.join(''.join(' .:-=+*#%@'[min(9,next((i for i in range(28) if abs((z:=(0 if i==0 else z)**2+complex(x/35-2.1,y/17-1.2)))>2),27)//3)] for x in range(90)) for y in range(41)))"""
LIMIT = 500


def main() -> None:
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= LIMIT, f"entry is {len(LINE)} chars, limit is {LIMIT}"
    compile(LINE, "<entry>", "exec")  # the entry line must be valid Python
    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)}/{LIMIT} characters)")


if __name__ == "__main__":
    main()

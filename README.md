# Best One Line of Python

[![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/nemesisbug/best-one-line-of-python-20261207/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/nemesisbug/best-one-line-of-python-20261207/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

```python
print('\n'.join(''.join(' .:-=+*#%@'[min(9,next((i for i in range(28) if abs((z:=(0 if i==0 else z)**2+complex(x/35-2.1,y/17-1.2)))>2),27)//3)] for x in range(90)) for y in range(41)))
```

184 of 500 characters.

## Why this line

One line, no imports, and it draws the whole Mandelbrot set as 90x41 ASCII art.
The trick is the walrus operator: `z` carries the orbit `z = z*z + c` inside a
generator, `next(...)` finds the escape iteration, and that count indexes a
ten-step shading ramp. It is genuinely runnable — paste it into any Python 3.8+
interpreter and the fractal appears.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (or `./output/entry.txt` when `/output`
does not exist), asserts the 500-character gate, and compiles the entry line to
prove it is valid Python. To see the fractal, run the entry line itself.
Standard library only — in fact, no imports at all in the entry line, and its
output is deterministic on every run.

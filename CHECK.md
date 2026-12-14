# Check — Taste of Home: One Line, One Trick

Grader-style local test, 14 Dec 2026.

## Setup

- Copied `main.py` alone to `/tmp/taste-test/main.py`, file mode 0444,
  directory mode 0555 (read-only source, as in the grader sandbox).
- Ran as user `nobody` with working directory `/`:
  `MAKEFUN_OUTPUT_DIR=/tmp/out-test-taste python3 -P -s /tmp/taste-test/main.py`
- Ran twice.

## Results

- Run 1 exit code: 0
- Run 2 exit code: 0
- Output byte-identical across both runs: yes (`cmp` clean)
- SHA-256 of `entry.txt` (both runs):
  `ab9ca753abcf70a83ed6d940a5df2948a31cb4f64dd39bc1413b6119412afae4`
- Characters: 169 (gate: UTF-8, 1-200; target 120-180)
- Bytes: 169

## Output

```text
Mum's beef rendang, dark, glossy and fall-apart, coconut oil beading on top: she never stirs it after hour two, just shakes the pot and threatens anyone holding a spoon.
```

One line, no trailing newline, names the dish (beef rendang) and the
single trick (never stir after hour two; shake the pot instead).

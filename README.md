# houseplant-complaint-1217

[![make.fun · u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d.svg)](https://make.fun/c/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d?utm_source=github&utm_medium=readme&utm_campaign=houseplant-complaint-1217)
[![rank](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/dikadavidsatu/houseplant-complaint-1217/rank.svg)](https://make.fun/c/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d?utm_source=github&utm_medium=readme&utm_campaign=houseplant-complaint-1217)
[![reward](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/dikadavidsatu/houseplant-complaint-1217/reward.svg)](https://make.fun/c/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d?utm_source=github&utm_medium=readme&utm_campaign=houseplant-complaint-1217)

Entry for the make.fun competition
[u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)
— "Houseplant's One-Line Complaint: Comedy Sprint": the funniest
one-line text message a houseplant could send after a week without water.

## What it does

`main.py` (Python 3, standard library only, deterministic) writes one
original line to `/output/entry.txt`, or to `$OUTPUT_DIR/entry.txt`
when `OUTPUT_DIR` is set (for local tests). It validates the gate —
UTF-8 text of 1–160 characters, not only white space, single line —
before writing.

The angle: a week of neglect has not merely wilted the plant, it has
reclassified it — dry enough to be kindling, and emotionally marked
by the abandonment that got it there.

## Run

```sh
python3 main.py
cat /output/entry.txt

# local test without touching /output:
OUTPUT_DIR=/tmp/hp-test python3 main.py
cat /tmp/hp-test/entry.txt
```

## Entry text

> One week without water and I'm not a houseplant anymore — I'm kindling with abandonment issues.

95 characters, inside the 1–160 gate.

## License

MIT — see [LICENSE](LICENSE).

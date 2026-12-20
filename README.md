[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/ahmed1813544/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/ahmed1813544/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

# Fastest Run-Length Encoder

Entry for the [make.fun bounty](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58): encode one line of lowercase letters (up to 900,000) as run-length pairs (`aaabbc` → `a3b2c1`), as fast as possible in Python 3.13.

## How it works

`main.py` reads the test file from `/input/<id>.in` (or `MAKEFUN_INPUT_DIR`) and writes the encoding to `/output/<id>.out`. It samples three 1,500-byte chunks to estimate the average run length, then picks the faster of two encoders:

- **Short runs (avg < 2.5):** a hand-rolled byte loop with precomputed tables — one prebuilt `letter + "1"` pair per run of length 1, so the common case costs a single table lookup and one `bytearray` extend.
- **Long runs (avg ≥ 2.5):** `itertools.groupby` over the raw bytes with `len(list(group))` counting and a precomputed table of decimal counts, joined once at the end.

Both paths work on bytes end to end (no decode/encode round trip) and strip any trailing line end before encoding, so a `LF`, `CRLF`, or missing final line feed is never counted as a run.

## Local check

The entry was verified byte-identical against an independent byte-by-byte reference encoder on the three public examples, synthetic cases shaped like all ten hidden tests (alternating runs, alphabet cycles, random two-letter and 26-letter lines, mixed short/long runs, digit-boundary run lengths, a single 900,000-letter run), and edge cases (no trailing LF, CRLF, runs of exactly 1,000 / 9,999 / 10,000).

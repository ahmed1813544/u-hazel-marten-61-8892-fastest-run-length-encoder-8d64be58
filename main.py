import os
from itertools import groupby

_NUM = [str(i).encode() for i in range(1000)]
_LET = [bytes((97 + i,)) for i in range(26)]
_PAIR = [bytes((97 + i,)) + b"1" for i in range(26)]


def _avg_run(b):
    n = len(b)
    runs = 0
    chars = 0
    for start in (0, n // 2, n - 1500 if n > 1500 else 0):
        chunk = b[start:start + 1500]
        if not chunk:
            continue
        chars += len(chunk)
        prev = chunk[0]
        r = 1
        for ch in chunk[1:]:
            if ch != prev:
                r += 1
                prev = ch
        runs += r
    return chars / runs if runs else 1.0


def _encode_short_runs(b, _PAIR=_PAIR, _LET=_LET, _NUM=_NUM):
    n = len(b)
    out = bytearray()
    i = 0
    while i < n:
        c = b[i]
        j = i + 1
        while j < n and b[j] == c:
            j += 1
        r = j - i
        if r == 1:
            out += _PAIR[c - 97]
        else:
            out += _LET[c - 97]
            out += _NUM[r] if r < 1000 else str(r).encode()
        i = j
    return bytes(out)


def _encode_groupby(b, _LET=_LET, _NUM=_NUM):
    out = []
    ap = out.append
    for k, g in groupby(b):
        n = len(list(g))
        ap(_LET[k - 97])
        ap(_NUM[n] if n < 1000 else str(n).encode())
    return b"".join(out)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [x for x in os.listdir(in_dir) if x.endswith(".in")]
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    data = data.rstrip(b"\r\n")
    if not data:
        out = b""
    elif _avg_run(data) < 2.5:
        out = _encode_short_runs(data)
    else:
        out = _encode_groupby(data)
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(out_dir, stem + ".out"), "wb") as f:
        f.write(out)


main()

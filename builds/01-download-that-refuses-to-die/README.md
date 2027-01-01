# ⬇️ Build #1 — The Download That Refuses to Die

**Series:** YOUR MOVE (CipherCompile) · **Language:** Python · **Status:** v0.1 — Move 1 open

Everyone has lost a download at 97%. This build is the fix, written one community Move at a time: a downloader that streams, shows its progress, survives a dropped connection, and proves the file it fetched is the file you wanted.

## The starter (v0.1)

[`download.py`](download.py) — the naive download:

- Reads the **whole file into memory** before writing anything
- Shows **no progress**
- If the connection drops at 97%… **you start from zero**

```python
import urllib.request

URL = "https://github.com/buya25/your-move-builds/releases/download/test-assets/test-file-10mb.bin"

data = urllib.request.urlopen(URL).read()

with open("test-file-10mb.bin", "wb") as f:
    f.write(data)
```

## ▶ Try it now

A real 10 MB test file lives on this repo's Releases page, so you can run every version against the exact same file:

1. Download the test file once: https://github.com/buya25/your-move-builds/releases/download/test-assets/test-file-10mb.bin
2. Or just run `download.py` as-is — v0.1 already points at that URL.
3. SHA-256 of the test file: `79c1a8bdf05fd0a8328c82fbcac92c994eb0af7f182cbce7d2370ff17de1b3ed` (you will need this at Move 4).

Run v0.1 and watch it load the whole file into memory with no progress. Then make Move 1 beat it.

## 🎯 CURRENT GAP — MOVE 1

**Stream it in chunks. Show the progress.**

Read and write the file a chunk at a time (so memory stays flat no matter how big the file is), and print the live progress — percent and/or bytes — as it downloads. Keep it in `download.py`, standard library only.

Contribute by comment under the launch post, by Issue, or by PR (see the repo's [CONTRIBUTING.md](../../CONTRIBUTING.md)). Best version becomes **v0.2**, author credited and tagged.

## The version ladder

| Version | Move | Status |
|---|---|---|
| v0.1 | Naive download — whole file in memory, no progress, no mercy | ✅ Starter |
| v0.2 | **Move 1:** chunked streaming + live progress | 🎯 OPEN NOW |
| v0.3 | Move 2: resume after failure (HTTP Range requests) | 🔒 Locked |
| v0.4 | Move 3: parallel chunks for speed | 🔒 Locked |
| v0.5 | Move 4: checksum verify — re-fetch only the corrupt chunk | 🔒 Locked |
| v1.0 | Finale: tidy library + showcase post | 🔒 Locked |

## Contributors

| Version | Contributor |
|---|---|
| v0.1 | @buya25 (starter) |

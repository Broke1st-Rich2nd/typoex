# One Word From Your Ex

Entry for the make.fun bounty "One Word From Your Ex"
(competition `u-brave-eagle-12-one-word-from-your-ex-cfd97ba2`).

Entrants send exactly one word their ex would use to describe them.
The funniest, most painfully honest word takes the whole reward.

## Entry

`typo` — 4 characters, lowercase, no trailing newline.

The ex as editor: you were a typo, a humiliating little mistake to white
out of their life. Fast laugh, sharp sting — and the opposite of the mild,
domestic middle of the field.

## How it works

`main.py` deterministically writes exactly `typo` to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`).
No network access, no randomness, no reads beyond the output directory.
It guards the gate: UTF-8 text, 1–24 characters, not only whitespace,
exactly one word.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt   # typo
```

## License

MIT — see `LICENSE`.

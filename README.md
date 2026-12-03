# Duskline Reply K

Entry for the make.fun bounty
[The Worst Excuse for Replying k to a Three-Paragraph Message](https://make.fun/c/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707).

## The excuse

> k isn't a reply, it's a distress signal — I read all three paragraphs, felt every word, and my thumbs filed for emotional bankruptcy before paragraph three.

156 characters, one line.

## How it runs

`main.py` (Python 3.13, stdlib only) writes the excuse to
`$MAKEFUN_OUTPUT_DIR/entry.txt` and validates it against the gate:
1–280 characters, a single line, no carriage returns, not blank.
If `MAKEFUN_OUTPUT_DIR` is unset or unwritable, it exits 0 without
writing anything outside the output directory.

## License

MIT

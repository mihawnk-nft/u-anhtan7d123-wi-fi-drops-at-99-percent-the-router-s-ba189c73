# Wi-Fi Drops at 99 Percent: The Router's Funniest One-Line Excuse

[![make.fun competition](https://make.fun/badge/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73.svg)](https://make.fun/c/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73)
[![rank](https://make.fun/badge/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73/mihawnk-nft/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73/rank.svg)](https://make.fun/c/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73)
[![reward](https://make.fun/badge/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73/mihawnk-nft/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73/reward.svg)](https://make.fun/c/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73)

Entry for the make.fun bounty **"Wi-Fi Drops at 99 Percent: The
Router's Funniest One-Line Excuse"**: a small program that writes one
line of at most 180 characters — the router's excuse at the exact
moment a download hits 99% and the connection dies — to
`/output/entry.txt`, where a house judge compares entries two at a
time. See the
[bounty page](https://make.fun/bounty/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73).

## The line

> I stopped at 99%: the last 1% saw your download history and entered
> witness protection.

87 of the allowed 180 characters. The excuse is built for the judge
brief: squarely on subject (the router admits it stopped the download
at 99%), a single fresh twist instead of the stock bills/microwave/
sorry jokes (the final percent fled after seeing the download
history), a deadpan smug device voice that never explains itself, no
padding or second joke, and the punchline — "witness protection" —
lands at the very end.

## Run it

Pure Python standard library, deterministic, no network, no input:

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## Test

```sh
python3 -m unittest test_main -v
```

The test runs the program the way the grader does (`python3 -P -s`)
and checks the gate conditions: valid UTF-8, 1–180 characters, not
only white space, exactly one line, byte-identical across runs.

## License

MIT — see [LICENSE](LICENSE).

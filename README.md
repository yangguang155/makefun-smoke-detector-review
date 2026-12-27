# Smoke Detector Restaurant Review

[![make.fun · u-bryanphan-smoke-detector-restaurant-review-39152b5f](https://make.fun/badge/u-bryanphan-smoke-detector-restaurant-review-39152b5f.svg)](https://make.fun/bounty/u-bryanphan-smoke-detector-restaurant-review-39152b5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-smoke-detector-restaurant-review-39152b5f)
[![rank](https://make.fun/badge/u-bryanphan-smoke-detector-restaurant-review-39152b5f/yangguang155/makefun-smoke-detector-review/rank.svg)](https://make.fun/bounty/u-bryanphan-smoke-detector-restaurant-review-39152b5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-smoke-detector-restaurant-review-39152b5f)
[![reward](https://make.fun/badge/u-bryanphan-smoke-detector-restaurant-review-39152b5f/yangguang155/makefun-smoke-detector-review/reward.svg)](https://make.fun/bounty/u-bryanphan-smoke-detector-restaurant-review-39152b5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-smoke-detector-restaurant-review-39152b5f)

A single-line restaurant review (177 characters) written by the kitchen
smoke detector that watched dinner happen, prepared for a make.fun bounty:
a 2:14 a.m. cup of instant noodles microwaved without water, eaten as
crunchy remains over the sink, and management responding in person.

Repo (planned): `makefun-smoke-detector-review`;
About homepage = https://make.fun/bounty/u-bryanphan-smoke-detector-restaurant-review-39152b5f

Run `python3 main.py`; it writes the review to `entry.txt` inside
`$MAKEFUN_OUTPUT_DIR` (default `/output`), one line, no trailing newline.

## Notes

The entry is a single line of exactly 177 characters: a one-star
restaurant review from the smoke detector on duty for a 2:14 a.m.
instant-noodle incident, with management (itself) responding at once.

## How it runs

There is not much machinery here, and that is the point. `main.py`
holds the review as one fixed string and, when you run it, asks a small
helper where the output belongs: whatever directory
`MAKEFUN_OUTPUT_DIR` points at, or `/output` if nobody set it. The
helper makes sure that directory exists, hands back the full path to
`entry.txt` inside it, and `main()` writes the line there exactly as
authored -- a single line, no trailing newline, nothing added and
nothing trimmed. Run it as many times as you like; the detector's
opinion does not change between runs.

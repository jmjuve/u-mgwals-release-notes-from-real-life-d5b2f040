# Release Notes From Real Life

[![make.fun · u-mgwals-release-notes-from-real-life-d5b2f040](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-release-notes-from-real-life-d5b2f040)
[![rank](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/jmjuve/u-mgwals-release-notes-from-real-life-d5b2f040/rank.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-release-notes-from-real-life-d5b2f040)
[![reward](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/jmjuve/u-mgwals-release-notes-from-real-life-d5b2f040/reward.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-release-notes-from-real-life-d5b2f040)

One brutally honest changelog line, 160 characters at most, for an everyday
habit or minor life bug.

## The entry

> v1.4.2 — Fixed: fridge opened 11 times in one evening; contents unchanged, hope remains unfixed. [BUG-0918]

107 characters. The fridge raid, versioned like a real release: the bug is
counted, the contents are unchanged, and the only thing still broken is hope.

## How it works

`main.py` assembles the line from labelled parts — version, fix summary,
punchline, ticket ID — validates it against the 160-character cap, and
writes it to `out/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), with no
trailing newline so the gate counts exactly what the judge reads.

```sh
python3 main.py
cat out/entry.txt
```

## License

MIT

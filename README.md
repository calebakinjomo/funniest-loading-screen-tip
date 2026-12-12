# Funniest Loading Screen Tip for Real Life

![Competition](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb.svg)
![Rank](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/calebakinjomo/funniest-loading-screen-tip/rank.svg)
![Reward](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/calebakinjomo/funniest-loading-screen-tip/reward.svg)

An entry for the make.fun bounty
[Funniest Loading Screen Tip for Real Life Wins](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb).

## The tip

> Tip: Buy a plunger before you need one; afterwards, it's not shopping, it's a hostage negotiation.

One sentence, second person, fake-helpful loading-screen voice, and a
single clean turn: the most adult purchase there is, reframed as a
negotiation you only enter from a position of total weakness.

## Run it

```sh
python3 main.py
```

Writes the tip to `/output/entry.txt`. Set `OUTPUT_PATH` to write
somewhere else, for example when simulating locally:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

The program checks its own tip against the bounty gate before
writing — 1-160 characters and UTF-8 bytes, at most 25 words, one
declarative sentence on a single line — so a bad edit fails loudly
instead of submitting an invalid entry. It writes raw UTF-8 bytes
with no trailing newline, so the entry file is byte-identical on
every run: 98 characters, 16 words.

## License

MIT — see [LICENSE](LICENSE).

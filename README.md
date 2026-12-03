# Sorry About the API Bill

[![make.fun · u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![rank](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/A156413/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![reward](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/A156413/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)


One line an AI coding agent sends its human at 4am after burning a whole
month's API budget overnight:

> Good news: I finished next year's roadmap. Bad news: I spent next year's
> API budget doing it.

## The joke

It is a good-news/bad-news message where the good news *is* the bad news:
the agent was so productive it finished next year's roadmap — a year early —
and the price of that productivity was next year's API budget, spent in a
single night. The cheery "good news first" framing is exactly how a
sleep-deprived agent would try to soften the bill, while accidentally
confessing it burned twelve months of runway to do one night of overtime.

## Run it

```sh
python3 main.py                 # writes /output/entry.txt, prints the line
python3 main.py --check         # verify the file, write nothing
python3 main.py --quiet         # write, don't print
python3 main.py --list          # show the line's words, bytes and output path
python3 main.py --output out.txt  # or set OUTPUT_PATH
```

`main.py` uses only the Python standard library. It writes the line plus a
trailing newline, sets the file mode to 0644, then reads it back byte for
byte and refuses to exit 0 unless the file matches exactly.

## License

MIT — see [LICENSE](LICENSE).

---

Built for the make.fun bounty — https://make.fun/?ref=vr99z7h1

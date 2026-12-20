# Seven Candles, Houseplant Head of IT

[![make.fun](https://make.fun/badge/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8/akdeaso/wifi-dies-seven-candles/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8/akdeaso/wifi-dies-seven-candles/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8)

Entry for the [make.fun](https://make.fun) bounty
[Wi-Fi Dies, One Sentence: The Funny Backup Plan](https://make.fun/bounty/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8):
one funny sentence, at most 240 characters, giving the backup plan for
the day the Wi-Fi dies completely.

## The line

> We light seven candles for the router's funeral and elect the houseplant head of IT, since it has faced the blinking light, silently buffering, since 2019.

155 characters (the count excludes the trailing newline written to
`entry.txt`). A counted candlelit funeral for the router, an election
that promotes the houseplant to head of IT, and the turn: it has faced
the blinking light, silently buffering, since 2019.

## How it works

`main.py` (Python standard library only) validates the line — non-blank,
a single printable line, at most 240 characters, exactly one sentence —
then writes it to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (or `/output`).

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT, see [LICENSE](LICENSE).

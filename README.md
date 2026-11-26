# Green Tests, Nothing Works: The Excuse Contest

[![Competition](https://make.fun/badge/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc.svg)](https://make.fun/bounty/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc)
[![Rank](https://make.fun/badge/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc/cunong05/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc/rank.svg)](https://make.fun/bounty/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc/leaderboard)
[![Reward](https://make.fun/badge/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc/cunong05/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc/reward.svg)](https://make.fun/bounty/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc/leaderboard)

My entry for the [make.fun](https://make.fun/bounty/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc) bounty
"Green Tests, Nothing Works: The Excuse Contest" — one line an AI agent
could offer when its whole test suite is green and the product still does
nothing.

## The entry

> All tests pass. The app does nothing. Technically, the tests never promised it would do anything.

The joke is a contract dispute: the tests only ever promised the tests
would pass, and they kept that promise perfectly. Nobody asked them to
promise the app would work.

## How it works

`main.py` is a small, dependency-free Python program. It checks the line
against the competition gate first — exactly one line, 1 to 140 characters,
not only whitespace — then writes it to `/output/entry.txt` and prints it.
Running it twice produces byte-identical output every time.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

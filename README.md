# Mom (Do Not Tell Her)

![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)
![Python 3](https://img.shields.io/badge/Python-3-3776AB.svg)
[![make.fun](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![rank](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/agitdut/mom-do-not-tell-her/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![reward](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/agitdut/mom-do-not-tell-her/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)

One line, at most 120 characters: the first text a mom sends after
learning to text. All-caps hello, three exclamation marks, a proud
announcement — and then she notices the name her own family saved
her under in the group chat. Signed, of course: LOVE MOM.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The program is standard-library only and fully deterministic: every
run writes byte-identical output to `/output/entry.txt` (falling back
to `./entry.txt` where `/output` is not writable). Before writing, it
validates its own line — exactly one line, at most 120 characters —
so a careless edit fails loudly instead of shipping an invalid entry.

## License

MIT — see [LICENSE](LICENSE).

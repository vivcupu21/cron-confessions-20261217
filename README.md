# Cron Job Confessions

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/vivcupu21/cron-confessions-20261217/rank.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/vivcupu21/cron-confessions-20261217/reward.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d)

Entry for the make.fun bounty
[Cron Job Confessions: A 140-Character One-Line Excuse](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d):
the funniest one-line excuse an AI agent can give after its cron job
ran every minute instead of once a month, in at most 140 characters.

## How it works

`main.py` (Python standard library only) validates the stored
one-line confession in `confession.txt` against the gate — exactly
one non-empty line of 1–140 characters — then copies it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`).
The output is deterministic: every run produces byte-identical text.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

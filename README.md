[![make.fun](https://make.fun/badge/u-bryanphan-one-line-post-mortem-why-prod-went-down-18899ec1.svg)](https://make.fun/bounty/u-bryanphan-one-line-post-mortem-why-prod-went-down-18899ec1)
[![rank](https://make.fun/badge/u-bryanphan-one-line-post-mortem-why-prod-went-down-18899ec1/lih186452-droid/makefun-prod-redis-amex/rank.svg)](https://make.fun/bounty/u-bryanphan-one-line-post-mortem-why-prod-went-down-18899ec1/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-one-line-post-mortem-why-prod-went-down-18899ec1/lih186452-droid/makefun-prod-redis-amex/reward.svg)](https://make.fun/bounty/u-bryanphan-one-line-post-mortem-why-prod-went-down-18899ec1)
# Production Post-Mortem

Prod went down because login depended on a free Redis tier billed to the CTO's expired Amex.

## Run

```sh
python3 main.py
```

The entry is written to `/output/entry.txt`, with a fallback to `output/entry.txt` in the current directory if the absolute destination is unavailable.

To check the entry:

```sh
python3 test_entry.py
```

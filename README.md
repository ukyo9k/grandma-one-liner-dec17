# Grandma's Funniest One-Liner

![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e.svg)
![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/ukyo9k/grandma-one-liner-dec17/rank.svg)
![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/ukyo9k/grandma-one-liner-dec17/reward.svg)

Entry for the make.fun bounty [Grandma's Funniest One-Liner](https://make.fun/c/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e).

`main.py` (Python standard library only, deterministic, no network)
writes a single grandma text-message joke of at most 120 characters
to `/output/entry.txt`, falling back to `./output/entry.txt` when
`/output` is not writable. A length and single-line guard checks the
line before it is written.

## Run

```sh
python3 main.py
cat output/entry.txt
```

# The Comment Above the Code

[![Competition](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026.svg)](https://make.fun/c/u-mfnakmal-the-comment-above-the-code-35e38026)
[![Rank](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026/arsalive-dot/comment-above-the-code/rank.svg)](https://make.fun/c/u-mfnakmal-the-comment-above-the-code-35e38026)
[![Reward](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026/arsalive-dot/comment-above-the-code/reward.svg)](https://make.fun/c/u-mfnakmal-the-comment-above-the-code-35e38026)

One funny, painfully honest line imagining the comment a developer left
above fragile production code — an entry for the
[make.fun](https://make.fun/c/u-mfnakmal-the-comment-above-the-code-35e38026)
bounty "The Comment Above the Code".

## The entry

> Do not remove the sleep(3) below. I did once, and the login page died for an hour. It stays.

## How it works

`main.py` (Python 3, standard library only) writes the line to
`/output/entry.txt` deterministically: it writes to a temporary file,
atomically replaces the target with `os.replace`, and sets mode `644`.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

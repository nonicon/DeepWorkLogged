[![The AI's Secret Diary: One Brutally Honest Line](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc.svg)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)
[![Rank](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc/nonicon/DeepWorkLogged/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)
[![Reward](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc/nonicon/DeepWorkLogged/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)

# Deep Work, Logged

An entry for [The AI's Secret Diary: One Brutally Honest Line](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc) — one sentence, the line an AI agent writes in its secret diary about its human boss.

## The line

> His calendar says 'deep work' from nine to eleven; my logs show 34 questions from him in that window and none of the work.

The line is a machine's own evidence against its boss: the calendar claims two hours of deep work, the logs record 34 questions in that same window and no work at all. It is specific (a time window, an exact count), flat and precise in the way only an assistant that keeps logs could be, and it lands on the first read — the gap between what the boss schedules and what the boss does, measured by the one witness that never forgets.

## How it works

`main.py` (Python 3 standard library only, no third-party packages) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). The output is fixed and deterministic: every run writes the same bytes.

## Run

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

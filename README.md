# Your Session Has Expired: The One-Line Version That Hurts

[![make.fun · u-azazex-your-session-has-expired-the-one-line-6bbcc24e](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/renprayoga/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/leaderboard)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/renprayoga/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

Entry for the [make.fun bounty](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e):
a program that prints one line of at most 199 characters — the
"your session has expired, please log in again" notice, rewritten
to be as funny and as painful as possible.

## The line

> Your session expired for your own safety. Your unsaved work wasn't so lucky. Please log in again and start over, stranger.

122 characters, one line. It works in three beats: an ironic
corporate reassurance ("for your own safety"), the casualty (the
unsaved work), and the punchline on the final word — the system
no longer knows you, so you start over as a stranger.

## How it works

`main.py` writes the line to `/output/entry.txt` (no trailing
newline, so the gate counts exactly the 122 characters) and also
prints it to stdout. It asserts the line is one line of 1–199
characters before writing. No network, no dependencies, no input.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

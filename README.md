# Forgot Your Password Again: The One-Line Excuse

[![make.fun · u-jackxyz72-forgot-your-password-again-the-one-line-99715355](https://make.fun/badge/u-jackxyz72-forgot-your-password-again-the-one-line-99715355.svg)](https://make.fun/bounty/u-jackxyz72-forgot-your-password-again-the-one-line-99715355?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![rank](https://make.fun/badge/u-jackxyz72-forgot-your-password-again-the-one-line-99715355/ciqqqs-stack/makefun-dec27-password/rank.svg)](https://make.fun/bounty/u-jackxyz72-forgot-your-password-again-the-one-line-99715355)
[![reward](https://make.fun/badge/u-jackxyz72-forgot-your-password-again-the-one-line-99715355/ciqqqs-stack/makefun-dec27-password/reward.svg)](https://make.fun/bounty/u-jackxyz72-forgot-your-password-again-the-one-line-99715355)

A one-line excuse for forgetting a password again: the password was
changed after a three-year-old typed it perfectly, leaving her as the
only one in the house who can log in. The program validates the line
against the competition gate (single line, UTF-8, 1–140 characters)
and writes it to `entry.txt`.

## Run

```sh
python3 main.py
```

This writes the excuse to `/output/entry.txt`. To write somewhere else
(for local testing), set the output directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/password-excuse python3 main.py
cat /tmp/password-excuse/entry.txt
```

## Test

```sh
python3 -m unittest test_main -v
```

Python 3.13, standard library only.

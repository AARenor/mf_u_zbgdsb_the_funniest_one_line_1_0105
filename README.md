# Wi-Fi excuse entry

This repository contains a small Python 3.13 program that writes the selected one-line Wi-Fi excuse to `entry.txt`.

## Run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`MAKEFUN_OUTPUT_DIR` selects the output directory. When it is unset, `OUTPUT_DIR` is used; if neither is set, the program uses `/output`. The directory is created automatically, and the character count is printed to stderr.

The resulting `out/entry.txt` contains the single line encoded as UTF-8 bytes, with no trailing newline. The program asserts that the text length is between 1 and 280 characters.

[![make.fun · u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221/AARenor/mf_u_zbgdsb_the_funniest_one_line_1_0105/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221/leaderboard)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221/AARenor/mf_u_zbgdsb_the_funniest_one_line_1_0105/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)

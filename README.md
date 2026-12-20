# Emergency Contact

![make.fun competition](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82.svg)
![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/jinan86/immune-system-emergency-contact-dec20/rank.svg)
![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/jinan86/immune-system-emergency-contact-dec20/reward.svg)

Entry for the make.fun competition
[One Line: The Funniest Excuse for Calling in Sick](https://make.fun/c/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82):
one funny excuse for calling in sick to work, at most 160 characters.

`main.py` (Python 3, standard library only, no network) validates the
line (single line, 1 to 160 characters, not only whitespace) and writes
it to `entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR`,
default `/output`). The output is byte-identical on every run.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

## License

MIT, see [LICENSE](LICENSE).

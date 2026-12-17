# The Funniest 2030 Prediction in One Line

A tiny Python program that writes one funny, realistic, family-friendly
prediction about ordinary life in 2030 to `entry.txt` in the output
directory (`MAKEFUN_OUTPUT_DIR`, default `/output`). The line is capped at
160 characters, validated before writing, and read back afterwards to
confirm the file matches exactly. Running it twice produces identical bytes.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

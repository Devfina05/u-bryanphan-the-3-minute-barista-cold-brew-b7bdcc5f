# Verify

Run the entry program:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 -P -s main.py
cat /tmp/entry.txt
```

Expected: it prints `wrote 179 characters to /tmp/entry.txt` and the
file holds the single-line recipe — 100g coarse coffee, 800g cold
water (1:8), 16h room-temperature steep in a jar, filtered twice,
chilled, diluted 1:2, with the never-squeeze-the-grounds secret.
The program asserts the 180-character cap and every required part
before writing, and the output is a fixed string, so repeated runs
are byte-identical.

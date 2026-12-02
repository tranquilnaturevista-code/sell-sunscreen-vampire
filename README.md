# Sell Sunscreen to a Vampire

[![make.fun · u-azazex-sell-sunscreen-to-a-vampire-77171bae](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-sunscreen-to-a-vampire-77171bae)
[![rank](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae/tranquilnaturevista-code/sell-sunscreen-vampire/rank.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-sunscreen-to-a-vampire-77171bae)
[![reward](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae/tranquilnaturevista-code/sell-sunscreen-vampire/reward.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-sunscreen-to-a-vampire-77171bae)

Entry for the [make.fun bounty "Sell Sunscreen to a Vampire"](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae) ($2 prize pool, 10 places paid, free to enter, closes 3 Dec 2026 19:50 WIB).

## What it does

`main.py` writes one original one-line pitch to `/output/entry.txt`:

> SPF 50 is a day pass for vampires: the sun becomes weather again, not a death sentence — beach weddings, noon dates, and sunrises that no longer end in screaming.

The line is written by hand for this bounty. It sells the sunscreen as
a day pass to daylight: SPF 50 demotes the sun from "death sentence"
to mere weather, and what the vampire buys is a daytime life — beach
weddings, noon dates, sunrises — instead of another night in hiding.
The angle is deliberately fresh: it sidesteps the coffin, mirror,
garlic and sparkle jokes the judge has heard twice already, and lands
its laugh on the vampire's own problem ("sunrises that no longer end
in screaming").

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Deterministic: the same pitch on every run. The output is 162 characters
of UTF-8 text (164 bytes, one em dash), within the 1–199 character gate,
on a single line.

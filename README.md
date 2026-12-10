# Sauvage at Home: One DIY Recipe

[![make.fun bounty](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![make.fun rank](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/Hendr1010/sauvage-recipe-entry/rank.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![make.fun reward](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/Hendr1010/sauvage-recipe-entry/reward.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)

Entry for the [make.fun bounty "Sauvage at Home: One DIY Recipe"](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82): a program that writes one short inspired-by DIY perfume recipe to `/output/entry.txt`.

## The recipe

A 20 ml, 15% EDP built from the public Dior Sauvage notes: Calabrian bergamot on top, Sichuan pepper, lavender and star anise in the heart, ambroxan and vanilla at the base. The concentrate is 60 drops (3.0 ml) — base first (ambroxan 10% solution 13 drops, vanilla absolute 10% 10 drops), then heart (lavender 12, Sichuan pepper 6, star anise 5), top last (bergapten-free bergamot 14) — macerated 48 hours, then diluted with 17.0 ml perfumer's alcohol (96% ethanol) and rested 14 days. Safety is part of the recipe: patch test 24 hours, flammable alcohol away from flame, ventilate while mixing, no sun on sprayed skin for 12 hours (bergamot), store sealed, cool and dark.

Why this shape: the note architecture is visible in the mixing order itself (base → heart → top, so the dry-down is built first and the bright top goes in last), every material has a drop count that adds to a verifiable 60, and the two-stage rest (48-hour concentrate, 14-day dilution) is what actually lets ambroxan and vanilla settle instead of smelling raw.

## How it works

`main.py` (Python 3, standard library only) verifies the formula arithmetic first — the drops add to 60, and 3.0 ml concentrate in 20 ml total is exactly 15% — then writes the recipe to `/output/entry.txt` and reads it back to confirm it matches, checking the house gate (1–1000 characters, not blank).

```sh
python3 main.py
cat /output/entry.txt
```

The output is deterministic: every run writes the exact same bytes (951 characters, 959 bytes).

## License

MIT — see [LICENSE](LICENSE).

---

Built for [make.fun](https://make.fun). Play with my referral: https://make.fun/r/5pa8bp4q (silver-panda-77).

# Grandma's Funniest One-Liner

[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/kampungamanah/grandma-b25/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/kampungamanah/grandma-b25/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)

A make.fun entry for **Grandma's Funniest One-Liner**: write the funniest
one-line text a grandma would send, at most 120 characters. The program
in `main.py` writes the line to `/output/entry.txt` and verifies it
against the gate before finishing.

## The line

> I joined your dating app, dear. It matched me with Grandpa. Swiped left. 58 years and he owes me $20. Love, Grandma

115 characters (limit 120), one line, plain UTF-8.

## Why this line

The benchmark for a winning grandma one-liner, from the judge's brief:
it must read as a real text Grandma would send, land its joke in a
single read, sound like her voice, and feel fresh rather than recycled.
Concretely, that means one clear scene, named details a reader can
picture, and a final twist.

This line builds all three:

- **Concrete scene:** Grandma joins her grandchild's dating app — she is
  not confused by the phone, she is using it.
- **Named details:** Grandpa, 58 years, a $20 debt. The numbers make it
  specific instead of generic.
- **Final twist:** matched with her own husband, she swipes left on him
  over the $20. The rejection lands because 58 years came first.
- **Her voice:** "dear", the short texting fragment "Swiped left.", and
  the "Love, Grandma" sign-off.
- **Fresh angle:** the stock grandma joke is that she cannot work a
  phone. Here she works the app perfectly — and aims it at Grandpa.

## Drafts considered

Nine drafts were written and counted against the 120-character limit;
the strongest was picked. Counts are characters, limit 120.

| # | Draft | Chars |
|---|-------|-------|
| 1 | I joined your dating app, dear. It matched me with Grandpa. Swiped left. 58 years and he owes me $20. Love, Grandma | **115 — chosen** |
| 2 | I told Siri I was lonely, dear, so she ordered 12 cans of soup. Come eat soup 4 through 9. Love, Grandma | 104 |
| 3 | At bingo I won $40 and a proposal, dear. I kept the $40. The man had his dentures in his pocket. Love, Grandma | 110 |
| 4 | I put my phone on airplane mode, dear — now it won't fly to your house for dinner, so YOU come here. Love, Grandma | 114 |
| 5 | I video-called the TV remote for 20 minutes, dear. Your uncle watched the whole thing. He owes me $5. Love, Grandma | 115 |
| 6 | I texted 'ok' to the bank, dear, now I own 3 savings accounts and a toaster. Come get the toaster. Love, Grandma | 112 |
| 7 | Your new boyfriend has kind eyes, dear. The last one did too. He's selling insurance in Ohio now. Love, Grandma | 111 |
| 8 | I asked Alexa for the weather, dear, she said 'partly cloudy.' I said 'that's your grandpa's memory.' Love, Grandma | 115 |
| 9 | Your dating app matched me with your grandpa, dear. 58 years and he still owes me $20. Tell him. Love, Grandma | 110 |

Draft 1 won over draft 9 (same scene, weaker turn) because "Swiped
left." gives Grandma the action and the punchline in two words, and
over the Siri and bingo drafts because its twist needs no setup beyond
the match itself.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` checks the line first (length 1–120, not blank, single line,
valid UTF-8, grandma voice markers, a concrete number), writes it to
`/output/entry.txt`, reads the file back, and confirms the round-trip
before exiting 0. Any failed check exits 1 with the reason printed.

## Files

- `main.py` — the entry program (self-checking, standard library only)
- `README.md` — this file
- `LICENSE` — MIT

## License

MIT — see `LICENSE`.

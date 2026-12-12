---
name: cost-calc
description: >
  Estimate Kolbo credits for a shot plan before generating: per-shot cost by model, resolution and
  takes, SFX/TTS items, a retake reserve, the balance after, and a side-by-side with a cheaper model
  (e.g. MAGI-2 vs Seedance 2.5). Use whenever credits are about to be spent ("כמה זה יעלה",
  "תעשה תקציב", before asking the user to approve a batch), when planning a project budget, and
  after generating to compare the estimate with the real cost.
---

# cost-calc

The user approves every credit spend. Give them a number they can trust, per item, before asking.

## Run

Write the plan (one line per item) to `exports/<slug>/plan.txt`:
```
Shot 1 hook    | seedance-2-5   | 8  | 480p-draft | 1
Shot 2 chase   | seedance-2-5   | 10 | 480p-draft | 2
Ending         | magi-2         | 4  | 1080p      | 1
SFX            | elevenlabs-sfx | 8
VO lines       | tts-eleven-v4  | 6
```
```bash
python3 -I .claude/skills/cost-calc/cost.py exports/<slug>/plan.txt --balance <check_credits> --retake 0.3 --compare magi-2:1080p
python3 -I .claude/skills/cost-calc/cost.py --list      # the price table
```

Billing rules built in: video is per output second, fractions over 0.15 s round up; flat items
(SFX, TTS lines) per call. `--retake 0.3` reserves 30% of video cost for regenerations (use 0.3
for new characters or hard action, 0.1 for simple shots). Always get the real balance with
`check_credits` first.

## Prices

`prices.json` holds the rates checked on the date in `_checked`. Before a large budget, or when a
model is missing ("unknown model"), call Kolbo `list_models(model=...)` and update the file:
- Seedance 2.5: 49/s at 720p; 480p-draft ≈ 23/s; 1080p ≈ 110/s; with an input video 29.2/s ×
  the same tier factor.
- MAGI-2 15/s at 1080p (best value, strong for Elements); Topview T1 33/s; Kling O3 Pro 18/s.
- ElevenLabs SFX 7 each (SFX v3 0.43, Mirelo 3.2); ElevenLabs V4 TTS 5 per line.

## Show the user (Hebrew)

The table, the total, the reserve, the balance after, and one cheaper alternative with its
trade-off (e.g. "MAGI-2 חוסך 240 קרדיטים, פחות חזק באקשן"). Then ask for approval. Never start
generating on an estimate the user has not approved.

## After generating

Compare the actual cost (from each result) with the estimate, write it in the bible's cost log,
and update `prices.json` if a rate changed.

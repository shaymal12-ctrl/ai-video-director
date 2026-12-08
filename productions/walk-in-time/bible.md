# הליכה בזמן – Walk in Time

- **Slug:** walk-in-time
- **Kolbo project:** 6b180d2ac9c7e4b2963a1b7e ("הליכה בזמן – VisionGen")
- **Started:** 2026-12-08
- **Status:** stopped by the user ("תעצור חבל על הקרדיטים"), v4 rejected, 631 credits spent
- **Final file:** draft only (exports/walk_in_time/Walk_In_Time_v4_916_20261208.mp4)

## Logline

Shay walks down Rothschild Boulevard; every few steps a foreground wipe changes the era around
him (1909 dunes → 1930s → 1980s → today → 2077), only he stays the same, and one last step loops
back to 1909. "The city changes, the vision stays."

## Brief

| Field | Value |
|---|---|
| Platform / aspect | 9:16 Reels + TikTok |
| Length | ~22 s, loops |
| Audience / language | VisionGen.AI followers, Israeli; no dialogue |
| Goal | Showcase: Shay starring + a cinematic wow only AI can do |
| Client / brand rules | VisionGen logo at the end (optional) |
| Deadline | none |
| Credit budget | ~615 (estimate), approved per batch |

## Look bible

Photoreal cinematic, late-afternoon golden sun from the left, 35mm, eye-level camera walking
backwards in front of Shay at 3 m, Shay centered head-to-knees, boulevard to a center vanishing
point. Each era gets a light film-tone shift (1930s clean white, 1980s faded warm, 2077 soft
haze). No readable text anywhere.

## Characters

| Name | Description | Visual DNA | Voice |
|---|---|---|---|
| Shay | 42, lean, angular face, short dark buzz cut, stubble; black open zip jacket, heather-grey tee, black trousers, black sneakers | shay 6aee449416258e05c38efd7d | none |

## Locations

| Name | Description | Visual DNA | Light state |
|---|---|---|---|
| Rothschild promenade × 5 eras | 1909 dunes + survey stakes; 1930s young trees + new Bauhaus; 1980s kiosk + boxy cars; today ficus + scooters; 2077 garden towers + drones | from the user's ChatGPT frames | golden hour |

## Continuity rules

- **v4 rejected (user):** "גרוע הקאטים וההחלפות לא טובים ההליכה של הדמות מוזרה אין הבעות פנים זה לא קולנועי אין תנועות מצלמה". Fix: varied shots and real camera moves, a performance with expressions, match-cut / in-camera transitions; prove one transition first.

- Camera height, distance, lens, angle and walking pace identical in every era.
- Shay's clothes, pose and size never change; only the world changes.
- No anachronisms (no modern cars before today), no readable signs, no real historical figures.
- Era changes only behind a foreground wipe (trunk, bus, pole, passer-by), never a visible morph.
- Footsteps continuous across cuts: the audio glue.

## Shot list

| # | Time | What we see | Sound | Keeper | Trim | Status |
|---|---|---|---|---|---|---|
| 1 | 0-5.0 | 1909 dunes (opens wide, he walks into standard size), camel-fur wipe | wind, sand, distant camel bell | 6b180dffc8a27803204b86a7 | 0-5.0 | keeper |
| 2 | 5.0-9.6 | 1930s, cart wipe | cart, bicycle bell, vendors | 6b180e01841ee5bd1e35277a | 0-4.6 | keeper |
| 3 | 9.6-14.1 | 1980s, bus wipe | radio (original), car horn | 6b180e00f40ef8197ec571ad | 0-4.55 | keeper |
| 4 | 14.1-19.1 | today, ficus-trunk wipe | scooters, café | 6b180e0074176e3be939e50f | 0-4.92 | keeper |
| 5 | 19.1-23.7 | 2077, stops and looks at the lens | soft hum, clean air | 6b180e005245a388f31df1f9 | 0-5.05 | keeper |
| 6 | — | loop back to 1909 happens on replay (shot 1 opens wide, so no extra cut) | wind returns | | | |

Key-frame prompts: [image_prompts.txt](image_prompts.txt). Frames received 2026-12-08 (Walk_In_Time_01-05.zip, 941x1671, in exports/walk_in_time/frames, gitignored). QC: 50% overlay vs TODAY shows Shay pixel-identical in all 5 (size, pose, clothes); era details correct, no readable text.

## Edit timeline

**v4 (current):** cut to the music grid, 104 BPM, every era = 2 bars = 4.615 s: 1909 0-4.615 (clip 0.385-5.0), 1930s -9.23 (0-4.615), 1980s -13.85 (0-4.615), today -18.46 (0.305-4.92), 2077 -23.04 (0-4.58). The music's big impact landed at 18.46 (start of the 2077 section, not mid-section as planned) = on the reveal of the future; kept. Sound: music (ElevenLabs Music v2.5, Kolbo-licensed) + one SFX bed per era normalised to -25 LUFS (Seedance audio dropped) + soft whoosh 0.45 s before each cut. deliver → -14.4 LUFS, -2.6 dBTP, QC PASS.

v3 (superseded): 
Draft v3: each clip ends on its full-frame occluder; that last frame slides out to the right over 0.25 s on top of the next clip (completes the wipe). Upscale lanczos 1080x1920. Seedance audio is thin and uneven (-21.6 to -34.3 LUFS per clip) → rebuild the sound bed; continuous footstep track; era ambience
crossfades under the wipe; SFX CC0 / Kolbo-licensed only; -14 LUFS.

## Approvals

| Date | What | User's words |
|---|---|---|
| 2026-12-08 | 5 clips, 575 credits | "כן" |
| 2026-12-08 | Music option B (era beat) + SFX, ~43 quoted | "מוזיקה ב" → "מוזיקה על הביט" |
| 2026-12-08 | Write the 5 image prompts | "כן" |

## Cost log

| Date | What | Model | Credits |
|---|---|---|---|
| 2026-12-08 | 5 × 5 s image-to-video | Seedance 2.5 draft 480p | 575 |
| 2026-12-08 | era-switch beat, composition plan 5 × 4615 ms (id 6b1810c310afd69bf4b4247e) | ElevenLabs Music v2.5 | 40 |
| 2026-12-08 | 5 era SFX beds (3 each, not 0.43 as listed) + whoosh (1) | ElevenLabs SFX v3 | 16 |

**Total:** 631

## QC log

| Date | File | Result | Fixed |
|---|---|---|---|
| 2026-12-08 | draft v1 | FAIL -21.4 LUFS; cart/bus wipes held ~1 s | trimmed ends to the first full-cover frame; deliver loudness → v3 PASS (-14.3 LUFS, -2.1 dBTP; WARN = 0.29 s wipe shot, intended) |

## Open items

- Stopped. If revived: v5 plan = varied shots + camera moves + performance + match cuts, 720p, one-transition test first (~392 cr).
- Finals: draft_quote for the 5 takes. VisionGen logo end card.

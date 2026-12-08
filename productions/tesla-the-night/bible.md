# הלילה – FOOH Tesla billboard

- **Slug:** tesla-the-night
- **Kolbo project:** 6b16adf9de270a6173cd997c ("השלט המתחלף – VisionGen")
- **Started:** 2026-12-07 (bible created 2026-12-08)
- **Status:** review (draft 10.8 s delivered)
- **Final file:** draft only (Tesla_The_Night_draft_v2.mp4, exports/billboard_shay/, loudness fixed)

## Logline

Night in Tel Aviv: a giant corner billboard shows a frozen luxury car ad of Shay and his Tesla;
Shay comes alive, presses the key, and the headlight beams pour out of the screen onto the real
wet street.

## Brief

| Field | Value |
|---|---|
| Platform / aspect | 9:16 Reels + TikTok |
| Length | ~10-14 s |
| Audience / language | VisionGen.AI followers, no dialogue |
| Goal | Showcase FOOH billboard ads with the user's own character and car |
| Client / brand rules | No Tesla logo or text added; VisionGen logo at the end |
| Deadline | none |
| Credit budget | approved per shot |

## Look bible

Photoreal phone-camera night footage, Ibn Gabirol corner, Azrieli towers in the distance, wet
asphalt with long reflections, giant curved corner LED billboard with thin black frame and pixel
sheen. Inside the ad: dark premium studio, black glossy floor, strip light, light mist. 24 mm feel,
slight handheld. No text anywhere.

## Characters

| Name | Description | Visual DNA | Voice |
|---|---|---|---|
| Shay | 42, lean, angular face, short dark buzz cut, stubble, black zip jacket, grey tee, black trousers | shay 6aee449416258e05c38efd7d; shay_tesla 6aee44eb89c13f8231706b1f | none |
| Tesla | mid-size crossover, Midnight Silver, full-width LED light bar, panoramic roof, black wheels | from the user's car photo | — |

Other Shay DNAs: shay_toon 6af0e983639c2511f2cfd78f, shay_raincoat 6afc8b4b89a9c3a07232f7e8.

## Locations

| Name | Description | Visual DNA | Light state |
|---|---|---|---|
| Ibn Gabirol corner | billboard building, wet street, palms, taxi, pedestrians | from the user's ChatGPT frames (Tesla_The_Night_New.zip) | night |

## Continuity rules

- **Frozen-ad opening:** 0-1.5 s Shay and the car are completely frozen inside the screen like a
  printed photo, nothing crosses the frame; only the street moves. Then he comes alive. Never trim
  this beat. (User: "רואים את הדמות דוממת לחלוטין... ואחרי זה היא מתעוררת".)
- The billboard frame stays fixed and sharp while light crosses it.
- Headlights OFF in the frozen beat, ON only after he presses the key.

## Shot list

| # | What we see | Keeper (Kolbo media id) | Trim | Status |
|---|---|---|---|---|
| 1 | frozen ad → wakes → key → beams leave the screen (first-last frame) | 6b16b55f1d6286a17c5a6ff7 | 1.2-8.0 | keeper |
| 2 | wide ending, crowd, beams on the street | 6b16b5653c45d0e8f666c695 | 0-4 | keeper |

Rejected takes:
- "השלט המתחלף" rotating billboard idea: user said "לא פרסומת טובה"; replaced by this idea.

## Edit timeline

Shot 1 (6.8 s) → shot 2 (4 s) = 10.8 s. Upscale lanczos 1080x1920, loudnorm -14 LUFS.

## Approvals

| Date | What | User's words |
|---|---|---|
| 2026-12-07 | Generate the Tesla shots | "מאשר" |

## Cost log

| Date | What | Model | Credits |
|---|---|---|---|
| 2026-12-07 | rotating-billboard test shot (rejected idea) | Seedance 2.5 draft 4 s | 92 |
| 2026-12-07 | Tesla shots | Seedance 2.5 draft | 297 |

**Total:** 389

## QC log

| Date | File | Result | Fixed |
|---|---|---|---|
| 2026-12-08 | Tesla_The_Night_draft.mp4 | FAIL: -17.4 LUFS | gain +4 dB + limiter → Tesla_The_Night_draft_v2.mp4 PASS (-14.8 LUFS, -1.9 dBTP) |

## Open items

- User feedback on the draft.
- VisionGen logo file from the user for the ending (≤1.5 s card).
- Finals: get a `draft_quote` for the two Seedance takes (re-render at 720p/1080p, same motion) instead of a plain upscale; ask with the quoted cost.
- Music + SFX pass (CC0 / Kolbo-licensed only).

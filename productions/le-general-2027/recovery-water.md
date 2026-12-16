# "רק להשקות עציצים": recovery plan with the Kolbo filmmaking method (16.12.2026)

Source: `.claude/skills/kolbo` v0.9.53, the files `filmmaking/directing-document.md`, `acting-direction.md`, `blocking-continuity.md`, `seedance25-craft.md`, `models/happy-wan.md`, `models/seedance25.md` and `workflows/production-planning.md`.

## Why we are stuck: our pipeline compared with the method

| # | What we did | What the method says | What it cost us |
|---|---|---|---|
| 1 | A start frame for every shot (and often an end frame), then i2v / first-last | For scenes with characters: Visual DNAs (character + location) and the shots written in the prompt, on Elements. Do not make scene stills | 3 frames for the office (34.5 cr), the key that "looks AI", sizes and backgrounds that read as pasted in |
| 2 | Prompts of about 1.5–2.5k characters | A directing document of 6–11k characters for a 15–30 s scene: ACTING TASK, EYELINES, BLOCKING, a count law, per-scene FORBIDDEN, START STATE | Duplicated people, gaze to the wrong side, a missing handoff |
| 3 | Extras described as "people in the office" | Every extra has a name or role, an exact place and a small task of their own. "Only these N people are in the scene" | The duplicated "Dana" in the office |
| 4 | Seedance for everything | Happy Wan Elements is the first choice for people, dialogue and vertical social clips (won 8/14 tests). At 480p it costs **8 cr/s**, against 23 for Seedance Draft | About 3× the cost per take |
| 5 | Hebrew: Seedance clip, then Sync-3 on segments spliced back in | Happy Wan Elements with the ElevenLabs recordings attached as `@Audio1..N`, one per speaker. "Lip sync excellent, Hebrew included" | 66–87 cr per segment, plus splicing |
| 6 | No DNAs for Amit, Noa, the concierge, the props or the renders | DNA from the sheet (the user makes the sheets in ChatGPT, as before) plus a location DNA from each official render | Identity and clothing drift (the chinos turned into jeans) |

## What we keep
- Everything already approved: `preview_to_lobby_v3.mp4` (opening → balcony → door → note → lobby). It is not reshot.
- The locked voices and keepers (ElevenLabs), the captions, the post-production VO, and the rule that crowd and room audio comes from ElevenLabs and not from the model.
- The location rule: official renders only. Now they go in as **location DNAs** made from the render itself (no invented architecture).

## The new pipeline from the office onwards
1. **Assets (no video):**
   - Character DNAs: `amit_w` (sheet 01_Amit), `noa_w` (02_Noa), `concierge_w` (05).
   - Prop DNA: `props_w` (sunglasses and basil, sheet 03), single identity only.
   - Location DNAs, one per render: `office_06`, `gym_09`, `spa_12`, `pool_16`, `aptA_balcony`.
   - DNA from existing images; check the price before creating.
2. **One master per scene**, on `happy-wan-elements`, 9:16, 480p (8 cr/s). The prompt is a directing document (template below). The test runs at 480p; finals at 720p (16 cr/s) only for approved scenes and only with approval.
3. **Dialogue:** the ElevenLabs keepers go in as `@Audio`, one per speaker. The lines are not written in the prompt; the prompt says who owns each `@AudioN`.
4. **QC on every take:** cuts, a contact sheet, a head count in every shot, and listening for music (Happy Wan can add music, which is muted in the edit anyway).
5. **One take per prompt.** A defect means diagnose, then change one thing and run again.

## Estimate (480p, Happy Wan, 8 cr/s)
| Scene | Length | Credits |
|---|---|---|
| Office (pilot) | 12 s | 96 |
| Gym | 6 s | 48 |
| Spa (therapist off-screen, `@Audio` therapist) | 10 s | 80 |
| Pool: arrival, sunglasses, phone call, floating | 25 s | 200 |
| Balcony days later | 10 s | 80 |
| **Total** | 63 s | **about 504** |
DNAs: price to be checked (expected to be low). The same scenes on Seedance Draft would cost about 1,450.

## Pilot: office, the prompt (planned DNA names; the `@` tags are filled in after the DNAs are created)
```
4 connected cinematic shots, 12s total, 9:16, Multishot ON
Total: 12s / 4 shots / 9:16

[FILM STYLE — LOCKED]
Identity first: @amit_w is the same man as his reference in every shot: face, curly dark hair, build, age about 32. If any instruction would pull his face away, drop that instruction.
Filmed footage, not a render: a real camera operator walking with a light shoulder rig, small natural drift and breathing, one motivated move per shot. Spherical lenses, soft warm rendering, gentle grain added later. No star or ray flares.
Every change of shot size is a HARD CUT to another real camera position; never push, pull or zoom inside a shot.
Light law: only the daylight from the sea windows and the ceiling light lines of the location; soft, warm, midday; underexpose rather than over; no studio fill.
Colour: warm whites, oak floor, sisal runner, pale sea blue; one white balance for the whole take.
Acting law: do not act an emotion, act the task. The gaze always does a job, never a blank stare; natural blinks; small pauses before reactions. Deadpan, charming, never mugging. No wide eyes, no gasp, no head snap, no playing to camera.
Physics: the paper cup has weight and liquid in it; the charger cable hangs with gravity; feet carry weight on the oak floor; correct contact shadows.
Sound law: diegetic only: soft keyboard clicks, a distant muffled phone voice with no intelligible words, footsteps on oak and sisal, air conditioning hush. ABSOLUTELY NO MUSIC. NO SCORE. NO DRONE. No dialogue anywhere; every mouth stays closed. No subtitles, no text, no watermark.

[REFERENCES — BY PRIORITY]
@amit_w — the man: curly dark hair, light-blue linen shirt open over a white tee, beige chinos, white sneakers, black watch on the left wrist. Same outfit in every shot. Beige chinos, never jeans.
@office_06 — the location ONLY: the open office facing the sea exactly as in the reference: two rows of black desks with monitors, beige swivel chairs, the long sisal runner on the oak floor down the middle, the tall windows and the white balcony railing with the sea behind. Do not invent new furniture or rooms.

[SCENE]
Amit has just come up from the lobby with a coffee and a small kraft parcel with Noa's white charger on top. Noa asked him to drop the charger at her colleague's desk. He does it on the way, and the sea steals him.

[START STATE]
Frame one: Amit stands at the near end of the sisal runner, in the aisle between the two rows of desks, lowering a white paper coffee cup with a kraft sleeve from his mouth (right hand). His left hand holds the small kraft parcel against his hip, the coiled white charger cable lying on top of it.

[BLOCKING — ONLY THESE 4 PEOPLE ARE IN THE OFFICE]
1. @amit_w — moves along the sisal runner toward the windows.
2. DANA — the woman of the location reference at the LEFT row (screen-left): long straight dark hair, dark sweater, grey trousers, a beige blazer over the back of her chair. She types at the left desk the whole scene, and she is the ONLY woman at a desk. She sits at the left row only, never at the right row.
3. THE MAN ON THE PHONE — the man of the location reference at the RIGHT row (screen-right): grey hair, light-blue shirt, dark trousers, phone at his right ear, back mostly to camera. He sits alone at the right row; nobody sits next to him.
4. THE WOMAN AT THE WINDOW — the woman of the location reference standing at the white railing in the centre, beige sweater, dark trousers, a mug in both hands, looking at the sea.
Nobody else, no extra chairs filled, no one walking in the background. No mirrors, no reflections of people in the glass. Each person appears once.

[ACTING TASK]
@amit_w —
WANT: drop off the charger fast and get back to Noa's plants; he is on an errand, not on a visit.
OBSTACLE: the room keeps offering him the sea, and nobody here is in a hurry.
TACTIC: be efficient. Find the right desk, set the charger down, go. Then, without deciding to, he lets the window win.
Truth: he came to run an errand and is being quietly recruited by the view.
Moment to moment: the eyes search the desks to find which one is hers → check that she noticed the charger → slide past her monitor to the window before his body follows → measure the distance to the railing → stay on the horizon. The change happens in the breath at the railing: the errand plan drops out of his shoulders; he is in no hurry anymore.
DANA — WANT: finish the paragraph she is typing. TACTIC: acknowledge him without stopping. Listener task: a quick look to check what was put down, then back to her screen.
THE MAN ON THE PHONE and THE WOMAN AT THE WINDOW — each keeps doing their own task (the call; looking at the sea and sipping); neither reacts to Amit.

[EYELINES]
① Amit looks across the room at the left row of desks, never into the lens. ② Amit looks at the desk where he puts the charger, then past the monitor at the window; Dana looks at the charger, then at her screen. ③ (from behind) Amit looks at the windows. ④ Amit looks at the horizon, never at the woman, never into the lens.

SHOT 1 — 0:00–0:03 — Waist-up, camera on the runner facing Amit, the office behind him
Amit lowers the paper cup from his lips (the match from the previous scene) and swallows; his eyes go hunting across the left row for her desk and find it. He steps forward and turns his body LEFT toward her row, the parcel coming up in his left hand. Dana types in the soft background left; the man on the phone right, his back to us.

SHOT 2 — 0:03–0:06 — Over Dana's right shoulder (three-quarter back, her face barely seen), Amit approaching from screen-right
Amit stops beside her desk, lifts the coiled white charger off the parcel and sets it on the desk next to her keyboard. Dana does not stop typing; one quick look at what he put down, a small nod, back to her screen. Amit's eyes have already left the desk and are on the window behind her monitor. Lips closed.

SHOT 3 — 0:06–0:09 — Medium from behind Amit, walking down the sisal runner toward the windows, the operator two steps behind
He walks down the runner, cup in hand, the parcel now under his arm; his pace slows on its own. The windows grow; the sea fills the glass. Dana stays at the left row typing; the man on the phone stays at the right row talking with his back turned. The woman at the window stays at the railing in the centre.

SHOT 4 — 0:09–0:12 — Medium-wide from the side, Amit at the white railing beside the woman with the mug, the sea filling the frame behind them
He arrives at the railing an arm's length from the woman, both looking out. A long breath out through the nose; the errand drops out of his shoulders. He raises the cup for one small sip, his eyes on the horizon. Hold the stillness. Final image: two backs at the railing, the bright sea, the cup lowering.

[FORBIDDEN — THIS SCENE]
A second dark-haired woman anywhere; anyone sitting next to the man on the phone; Amit turning right toward the man on the phone; Amit handing anything to the woman at the window; jeans; a second coffee cup; anyone speaking; any music; anyone looking into the lens; slow motion; zooms.

POSITIVE LOCKS: exactly 4 people, each once; Dana only at the left row; the charger ends on Dana's desk; Amit ends at the railing with the cup; the sea fills the windows; beige chinos throughout.
Total: 12s / 4 shots / 9:16
```
Pilot cost: 12 s × 8 = **96 credits** (480p). Plus the DNAs for Amit and the office.

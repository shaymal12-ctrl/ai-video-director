# Nana Banana — production log

## 20.12.2026 — the user's assets (Fruit_Market_Part_01/02.zip → exports/fruit_market/incoming/)
- Characters C01–C05: turnarounds + expressions. Good and consistent.
- Locations L01–L07, props P01, P02, P05 (P03 and P04 not made; optional).
- Review:
  - L02 (Nana's stand) and L04 (side by side): Nana's bananas are clean yellow, NOT spotted → the plot and the contrast with Big Mel break. Must fix: heavy brown sugar spots (leopard-ripe).
  - L05 clock reads ~12:00 rather than 11:58 → fix, or rely on the caption.
  - L03: Big Mel's pyramid is good; it could be a little cooler/whiter to separate from Nana.
  - L01, L06, L07, P01, P02, P05: approved as-is.

## 20.12.2026 — updates (Fruit_Market_L4_L5_Updates.zip → incoming/upd1/)
- L4_Spotted_Bananas: approved. Nana's crates are now clearly spotted; Big Mel's pyramid stays clean yellow; the contrast reads.
- L5_Clock_1158_Final: hands at 11:58 ✓. But the numerals are garbled from III to VIII (e.g. "IIII" at 3, broken forms at 4–8). X, XI, XII and I are fine. Plan: frame shot 6 tight on the upper half of the dial (push-in toward XII), so the broken numerals stay out of frame. Costs nothing.
- L2 (Nana's stand, used in 6 shots) is still the unspotted version → still needs the same fix.

## 20.12.2026 — shot frames v1 (3 zips → exports/fruit_market/frames_v1/)
All 15 files reviewed (L2 fixed + F01–F12; F07 a/b/c):
- L2_Fixed ✓ spotted. F01 ✓ selfie POV, Nana waving behind. F02 ✓ thumb on a spot, glasses low. F03 ✓ Big Mel shouting, apple/kiwi/peach shoppers, Nana alone. F04 ✓ coffee + cardboard + Pineapple filming. F05 ✓ blank sign. F06 = L5 source, crop in edit. F07a/b/c ✓ (pear's three fingers are correct). F08 ✓ queue readable; Big Mel not identifiable (fine for the crane move). F09 ✓ phone to ear, smile gone. F10 ✓ empty crates, one banana. F11 ✓ hands clean, both of Nana's hands close his fingers. F12 ✓ green screen + Lemon's first smile.
- Character consistency across frames: good (Nana's scarf, glasses chain, cardigan; Pineapple's sunglasses and mint shirt; Lemon's apron).
- Approved for video.

## 20.12.2026 — Part A video
- Kolbo project 6b27b89f7c8fecd9b618cac6; refs uploaded (urls in exports/fruit_market/up/urls.txt).
- partA_t1.mp4 — gen 6b27b9b64825137958004861, Seedance 2.5 elements, 480p-draft, 18s, 5 shots, 414 cr (approved ~415).
- STT: all 5 lines spoken in English and on time (0.2 / 4.0 / 7.5 / 12.4 / 13.9 s).
- Look: characters match the sheets, a whip pan between shots 1 and 2 works. Notes: shot 4 is wider than F04 (Pineapple small at frame right); shot 5 holds on the sign and does not tilt up (Nana visible top right); the spots on the close-up bananas in shot 2 are lighter than in the frame.

## 20.12.2026 — Part B video + clock
- The clock was taken out of Seedance (the model would redraw the broken numerals). It is built in the edit instead: an upper-dial crop of F06 (finial, XI, XII, hands at 11:58) with a 3 s slow push + ElevenLabs SFX sfx/clock_tick.mp3 (STT: tags only, no words) → video/clock_edit.mp4. Costs 0 Kolbo credits.
- partB_t1.mp4 — gen 6b27bf2dc893cbc4c29e8d09, Seedance 2.5 elements 480p-draft, 10 s / 4 shots, 230 cr (approved ~300; shorter because the clock moved to the edit).
- STT: "Got spotty ones" 0.3 s, "For banana bread" 2.2 s, "Save me three" 4.0 s ✓. Pear holds up exactly 3 fingers ✓. Aerial: the line of grandmas moves toward the terracotta stand.
- Preview A + clock + B: edit/partAB_phone.mp4 (31.2 s).

## 20.12.2026 — Part C video + rough cut v1
- partC_t1.mp4 — gen 6b27c058c893cbc4c29e9677, Seedance 2.5 elements 480p-draft, 19 s / 4 shots, 437 cr (approved ~440).
- STT: mom "Did you get the bananas... Spotty ones only, you hear me?" 1.2 s; "How much?" 6.6 s; Nana "On the house. The spots, honey, that's where the sweet is." 10.7 s ✓. Lemon's first smile at the end of shot 4 ✓. Green screen clean (bbox x164–295, y306–587 from 15.3 s).
- Issue: Seedance added soft instrumental music in shots 2–3 despite "No music" (STT tag). Fine for now; when the score goes in, separate the stems or keep it under the score.
- Story screens (Inter, PIL): "the most ROTTEN stand in the market" until 16.6 s, a white flash, then "the SWEETEST stand in town", keyed into the phone → partC_keyed.mp4.
- Rough cut v1 = A + clock + B + C_keyed → edit/roughcut_v1_phone.mp4 (50.3 s, -14 LUFS). No captions, music or end card yet.
- Kolbo spend for the episode so far: 414 + 230 + 437 = 1,081 cr.

## 20.12.2026 — clock second hand + Nana's reaction note
- Clock rebuilt (0 cr): F06 region x365–821 y20–831 (9:16, finial to hub), pivot (593,762). An oxblood second hand with a counterweight and a soft shadow ticks 54→57 s at 0.3/1.3/2.3 s, with a small overshoot. Eased push-in 1.0→1.12. Each tick has `sfx/tick1.mp3` laid on the beat → video/clock_edit_v2.mp4. Rough cut v3 = A_sign + clock_v2 + B + C_keyed (50.3 s) → edit/roughcut_v3_phone.mp4.
- User note: at the start of Part A, Nana waves politely (shot 1) and smiles warmly at "Thank you, sweetie" (shot 2), which doesn't fit being called rotten. Fix plan: in shot 1, at "ROTTEN", she narrows her eyes and raises one spotted banana upright at him. The user said no real middle finger. In shot 2: no smile, a cold look over her glasses, the line said through her teeth. Edit F01+F02 (~18 cr), then rerun shots 1–2 only (~7 s, ~165 cr). Waiting for approval.

## 20.12.2026 — Part A opening v2 (Nana's reaction)
- Frames: F01_v2 (gen 6b27c5247399132c0ca4abf5, 9 cr) — Nana in the background raises one upright spotted banana with a stern look, no wave. F02_v2 (gen 6b27c693c893cbc4c29ed14c, 8.5 cr) — no smile, a cold sideways look over her glasses. Files in exports/fruit_market/frames_v2/.
- Video: partA_open_v2.mp4 — gen 6b27c7b83ff7bd510e0fce74, Seedance 2.5 elements 480p-draft, 7 s, 2 shots, 161 cr (approved ~165). STT: both lines word-perfect. Nana raises the banana right after "ROTTEN" (~1.9 s) and holds it. In shot 2 she says the line cold, with no smile.
- Spliced: new 0–7.04 s + old partA_sign from 7.0417 s (shot 3 cut) → video/partA_v2.mp4 (18.08 s, same length, so the subtitle timings hold). Rough cut v4 → edit/roughcut_v4_phone.mp4.

## 20.12.2026 — v5: Hebrew subs, score, end card, grade
- Subtitles: Hebrew only, per the user (English is heard in the dialogue). Heebo clean, size 0.036, y 0.66. The sign and story-screen translations are in brackets. The three new opening lines were retimed (4.05 / 5.15 / 5.95).
- Score (the user's ElevenLabs plan, music_v1): a single 54 s composition plan did not keep its section timings, so I used 4 separate cues: A sly pizzicato+marimba (0–18.08, fades out before the clock, so the clock has ticks only), B accordion/mandolin build (21.10–31.18), C sneaky pizzicato+clarinet (31.18–37.8), then silence through "How much?", D warm piano+strings (41.6 to the end, carrying the end card). STT on every cue: "[instrumental music]", no words. Mix: music ×0.42 with sidechain ducking under the dialogue. Files in exports/fruit_market/music/.
- End card 4 s: last frame of C blurred and darkened. "NEXT WEEK" / "The Onion" / "everyone cries around" (Permanent Marker), Hebrew line (Heebo), "NANA BANANA · EPISODE 1", VisionGen.AI.
- Grade: contrast 1.05, saturation 1.04, soft vignette, light grain.
- v5 → video/nana_ep1_v5.mp4, phone version edit/nana_ep1_v5_phone.mp4 (54.2 s, -14.4 LUFS, peak -0.9). The STT dialogue check passed in full.
- Open: upscale to 1080p (get a Kolbo draft quote first, ask before spending); final master TP ≤ -1.

## 20.12.2026 — v6: funnier, faster score + upscale quote
- The user asked for background music that is "more rhythmic and funny". New cues (cue2_*, 120 BPM, F major): A = oompah tuba + muted trumpet + ukulele + claps + xylophone; B = full brass band + slide whistle + snare rolls (the grannies' stampede); C = sneaky bassoon/pizzicato/woodblock; D = ukulele + whistling + glockenspiel, ending in a "ta-da" brass button around the end card (D starts at 41.2). STT on every cue: music tags only. "How much?" stays silent. → video/nana_ep1_v6.mp4, edit/nana_ep1_v6_phone.mp4 (-13.7 LUFS); dialogue STT passed in full.
- Upscale quote, Seedance Draft Render to 1080p (110 cr/s): A t1 18 s = 1980, A open v2 7 s = 770, B 10 s = 1100, C 19 s = 2090 → 5940 cr total. Drafts expire on 27.12. Caveat: a Draft Render renders the shots again, so performances, the tracked sign and the green screen may change.
- Cheaper option: Bytedance Upscaler (aigc preset) on the finished clean cut, 1080p at about 1 cr/s → ~55 cr for 54 s, with no change to the picture. Then re-burn the subtitles and the end card at 1080.

## 20.12.2026 — 1080 master
- Upscale: Bytedance Upscaler (aigc, standard, 1080p/24) on the clean 480 cut (no subs, grade or end card), gen 6b27d6eada88928563be7710, **104 cr**. The quote was ~55 cr, so this came in about 49 cr over; the user was told.
- Master assembly: upscaled picture scaled to 1080x1920, the clock (frames 433–504) replaced by the native 1080 render clock_edit_v2, grade, then the 1080 end card, then Hebrew subs (Heebo), audio from v6 (new score) at -14/TP -1.5.
- edit/NanaBanana_Ep1_master_1080.mp4 — 1080x1920, 24 fps, 54.17 s, -13.5 LUFS, peak -1.4. Phone version: edit/NanaBanana_Ep1_master_phone.mp4.
- Next: Instagram Reel on visiongen.ai, waiting for approval of the caption and the time.

## 20.12.2026 — Kolbo showcase page (the user's choice for the portfolio)
- Master uploaded to the project (media 6b27dc13a94192a0c41865c4) and set as the page hero.
- Published: https://app.kolbo.ai/project-link/nana-banana-the-fruit-market-90c33ed1f69eeaa76929b5711cedeb01b7fb39a0c3f3005b
- allow_fork=false (viewers cannot copy the project). The "About" text is in English and covers the logline and how it was made. Not submitted to the public catalog (that needs separate approval).
- Note: the page also shows the project's media library (character sheets, frames, drafts). story_only would hide it if the user prefers.

## 20.12.2026 — Published on Instagram (by the user)
- The user posted the Reel himself on visiongen.ai on 20.12 at 13:39 UTC, with the caption I suggested: https://www.instagram.com/reel/DhLB9UWPtpN/ (post id 18120039479025167). The link Dg-D6MWKf15 is a different reel, not this one.
- The planned Kolbo post is cancelled (not needed). Next: check its results in about 24–48 hours.

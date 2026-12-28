# Writing prompts that models can't misread

## 1. Video prompt template (one shot = one prompt)

```
[Shot size + angle], [camera body/format], [lens + focal length + aperture].
SUBJECT: [who/what, exact look - use the reference tags], [what they do, in order, with timing].
CAMERA: [one movement, direction, speed] (+ rack focus / speed ramp if needed).
LIGHT: [style + direction + practicals + atmosphere].
COLOUR: [palette / grade / film stock].
COMPOSITION: [where the subject sits, negative space for text, aspect ratio].
SOUND (if the model makes audio): [ambience, foley, dialogue]; or "no music, no voices".
KEEP: [what must not change - faces, product, logo, background].
AVOID: [known failure modes for this shot].
```

Rules:
- Present tense, concrete verbs, one main action per shot; give the order ("first..., then...").
- Duration-aware: 5 s fits one action; 10 s fits two beats. Say when the key moment happens
  ("the glasses clink at about one second").
- Name what stays still ("the plate and food stay exactly as shown", "no new objects, no hands").
- Negative instructions for known problems: "no text, no logos, no extra people, no dust from the
  mouth, no grey studio background".
- For image-to-video, describe the MOTION, not the picture - the picture is already given.

## 2. Image prompt template

```
[Genre/purpose: premium food commercial photography / film still / character sheet],
[aspect ratio], [subject with exact details], [action/pose], [setting + props],
[camera + lens + aperture], [lighting], [colour palette/grade], [composition + negative space],
[texture/detail words: glistening, crisp, fine grain], [what to keep from the source images],
"no text, no logos" (unless text is required, then quote it exactly).
```

- **Character sheet:** full body front + 3/4 + close-up face, neutral grey background, even
  light, the exact outfit; name every accessory (one nose stud, not two). This sheet is the DNA.
- **Product/food cut-out:** keep the real item as the source image; ask the model to keep it
  "exactly as in the source" and only change light/background.
- **Image edit:** say what to keep first, then the single change ("Keep everything exactly the
  same. Only make the pizza sliced into 6 slices").

## 3. Model notes (Kolbo)

| Model | Best for | Watch out |
|---|---|---|
| Seedance 2.5 | multi-shot scenes, character consistency with Visual DNA, native English dialogue | no Hebrew script in prompts (transliterate dialogue in Latin letters); can leak the reference sheet's grey background on solo close-ups - include environment in frame; invents props |
| Kling 2.5 Turbo Pro / 2.6 | single clean image-to-video shots, food, product, people at 1080p, cheap | one action per clip; may start mid-action (check frame 0) |
| Gemini Omni / Veo 3.1 Lite | native Hebrew speech, including a believable child voice (Le Général "18", 28.12: Omni 1.2 360p-draft, 28 cr for 6 s, word-perfect) | short clips |
| Nano Banana 2.1 (edit) | start frames, compositing real products into new scenes, removing text/people, background swaps | check flags/symbols and small text after edits |
| Video watermark remover | burned-in captions/text in real footage | crop UI first |
| Bytedance upscaler | 480p/phone footage to 1080p (preset aigc / ugc) | billed per started 30 fps |

Cost discipline: quote the cost, generate a draft or one test, then the batch. Batch independent
shots in one call.

## 4. Consistency
- Same Visual DNA/reference on every shot of a character; same look-bible sentence in every prompt.
- Generate start frames as stills first (cheap), approve them, then animate.
- Keep wardrobe, props and time of day in a continuity table.

## 5. Hebrew
- Video models: dialogue in Latin transliteration in quotes; on-screen Hebrew text is added in the
  edit, never generated.
- Voice (ElevenLabs eleven_v3): add niqqud to words that are misread; for brand/person names that
  still fail, record the user saying them and convert with speech-to-speech into the narrator's
  voice, then splice.
- Fonts for overlays: Heebo / Frank Ruhl Libre / Assistant / Rubik (fontsource), RTL with RAQM.

## 6. Kolbo official rules (imported from the Kolbo skill v0.9.42, 2026-12-08)

The Kolbo MCP ships its own skill at `kolbo://skill/SKILL.md` with a routing index of
`kolbo://skill/references/...` files. Read the matching file (ReadMcpResourceTool, server
`kolbo_Ai`) before prompting a model we have not used recently. The rules that change our output:

**Seedance 2.5 prompt contract (Elements / text-to-video / multi-shot)**
- First two lines: `N connected cinematic shots, Xs total, 9:16, Multishot ON` and
  `Total: Xs / N shots / 9:16`. Last line repeats the Total line + short positive locks.
  UGC: "N connected phone shots" and "9:16 vertical phone frame" in every shot, never "cinematic".
- Locked Intro blocks, in order: `[GLOBAL LOOK – LOCKED]`, `[CAST – IDENTICAL IN EVERY SHOT]`,
  `[LOCATION]`, `[LOCATION MAP]`, `[CONTINUITY – LOCKED ACROSS EVERY CUT]`, `[PHYSICS]`, then
  `SHOT 1 — 0:00–0:03 — frame size / camera position` ... Timecodes must sum to X and equal the
  `duration` parameter; N must equal the number of SHOT lines.
- Write at full depth: a 25-30 s scene under ~6,000 characters is too thin (winning films
  6k-11k; cap 30,000). Every shot: rig, lens, move, action beat by beat, performance for the
  speaker AND the listeners, prop and hand state, light, atmosphere, sound.
- 3-9 cuts in 25-30 s beat many 1-2 s fragments; a "long hold" is ≥3 s.
- `No music. No musical score.` in every prompt unless music is wanted (keep SFX, ambience,
  dialogue).
- No celebrity, artist, director, franchise, campaign or studio names; describe the traits.
- Every `@Name` in a shot is declared in CAST / LOCATION; every attached file is tagged
  `@ImageN` / `@VideoN` / `@AudioN` with one role line ("@Image1 defines X's appearance. Do not
  use the image background.").
- Frames / first-last-frame mode: plain motion and camera prose grounded in the supplied frames,
  no Locked Intro blocks; the start frame is `@Image1`, the end frame `@Image2`.
- Live action default: handheld with operator breathing and micro-shake, one motivated move per
  shot, atmosphere in depth, something alive from frame one; never "static/locked-off" unless
  asked; no extreme macro of skin or eyes.
- Known drifts and their counter-lines: dialogue delivered into the lens → `[EYELINES]` "looks
  at X, frame-right of the lens, never into the lens"; state resets between calls →
  `[START STATE]` block; prop design drift → one identical descriptor per prop or a prop DNA;
  mirrors behind a lead → clones (avoid); crowds speaking real words → "wordless crowd roar".
- `enhance_prompt` stays OFF.

**Draft and finals**
- Draft = `draft: true` on `seedance-2-5` (forced 480p Draft, ~23 credits/s). One take per
  prompt: if it fails, diagnose and rewrite before the next take; never re-roll an unchanged
  prompt.
- Finalize a picked Draft with `video_tools` `operation: "draft_quote"` (exact credits) then,
  after the user's yes, `"draft_enhance"` at the quoted resolution. This re-renders the same take
  at full quality; it is not an upscale and not a new generation.

**Hebrew**
- Seedance does not speak Hebrew: never Hebrew script in its prompt; Latin transliteration in
  quotes only when a word must be heard. Hebrew talking person → audio first, then Wan 3.0
  Elements with `@Audio1`. Full routes: voice-direction skill.
- Hebrew TTS: Cartesia Sonic (`he-IL`) default, ElevenLabs V4 for directed reads; not DeepDub,
  not eleven_multilingual_v2.

**Review**
- After a finished cut, offer Kolbo Review (`create_review_asset`: timestamped notes, versions);
  after a batch of takes or images, a Review album (`create_review_album`: Good/Bad + stars).

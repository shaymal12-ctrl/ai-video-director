---
name: voice-direction
description: >
  Cast and direct every voice in a video like an actor: voice brief per character, the right route
  for the language (Hebrew vs English), ElevenLabs V4 / Cartesia / Gemini delivery tags, takes and
  listening, voice-to-voice from the user's own performance, lip-sync routes (Wan 3.0 with real
  audio, Seedance 2.5 + Sync-3, seedance-2-5-lipsync), and timing to the cut. Use for any
  dialogue, VO, narration or talking character ("קול", "קריינות", "דיבוב", "שהדמות תדבר",
  "voice-over", "lip sync").
---

# voice-direction

Standing rule: no flat, neutral or "reading" voices. Every line is a performance.

## 1. Voice brief (before any generation)

One line per character, in the bible's characters table:

`Name: age, origin/accent, the emotion in THIS scene, how it changes, pace and breath`
e.g. `Linda: 50, US Midwest, groggy → terrified → relieved; breath catches before "Jake?"`

Pick the emotional colour first, the voice second. Each character gets a distinct timbre AND a
distinct emotional colour.

## 2. Choose the route by language and shot

| Need | Route |
|---|---|
| English dialogue in a Seedance 2.5 scene | Write the lines in quotes inside each SHOT beat; Seedance performs them with lip sync and room tone. No TTS. |
| Hebrew talking person (UGC, host, avatar) | Make the Hebrew audio first (below), pad to whole seconds, then `generate_elements` on `wan3.0-elements` with the DNA + real face photos and the audio as `@Audio1` (≤15 s per take). Lips follow the real audio. |
| Hebrew dialogue in a cinematic scene | A: Wan 3.0 Elements with each character's clips as `@AudioN` and who-says-what-when in the prompt. B: Seedance 2.5 with the lines written in English as emotion/intent, then Sync-3 `generate_lipsync` per speaker. C: if `list_models` shows `seedance-2-5-lipsync`, use it with the recordings in spoken order (prompt = direction only). Offer C first when it exists. |
| Narrator / VO over picture | `generate_speech`, then place it in the edit. |
| Acting really matters | The user records the lines (quiet room, phone close, one line per take); voice-to-voice converts each take into the character's voice (in-app Audio Studio → Speech to Speech, or `change_voice` when available). Split by script lines, never by transcriber speaker labels. |

Never put Hebrew script inside a Seedance prompt; Latin transliteration in quotes only when a
word must be heard.

## 3. Pick and direct the voice

- **Hebrew:** Cartesia Sonic (`cartesia_sonic_3_5`, `he-IL`) is the most natural default;
  ElevenLabs V4 when the delivery needs directing; Gemini (`google_tts`) with
  `style_instructions` is also good. Never `eleven_multilingual_v2` (fails on Hebrew); DeepDub is
  no longer a Hebrew pick. Use minimal niqqud only where a word is ambiguous.
- **English US:** ElevenLabs V4 or Gemini; warm and natural, not a radio announcer.
- `list_voices` (filter language/gender), audition 2-4 voices on the same key line, let the
  user pick, then lock the voice id in the bible.

ElevenLabs V4 tags (always English, inside the text, describe the VOICE):
- emotion/delivery `[excited] [sarcastic] [nervously] [whispers] [shouting] [softly] [deadpan]`
- reactions `[laughs] [chuckles] [sighs] [clears throat] [inhales deeply]`
- pacing `[pause] [short pause] [long pause]`, `...`, CAPS for emphasis
- free-form direction works best: `[Low, steady voice, restrained urgency]`
- SSML breaks are ignored. A tag that reads like a sound cue (`[door slams]`) becomes a sound.
- Choose emotion and loudness separately: `[angry]` can stay quiet; `[angry] [shouting]` projects.
- `turbo: true` = half the credits, a bit less expressive: fine for drafts.

Gemini: `style_instructions` up to 500 chars ("whisper conspiratorially, slightly amused").

## 4. Takes and listening

- 2-3 takes of every key line (ask before spending; TTS is ~5 credits per 100 characters).
- Listen for: right words, pronunciation, intensity, life in the breath, no artifacts. A take
  that sounds flat, rushed or like an announcer is a failed take.
- The user hears and approves the voices before any paid video uses them.
- Never "check" a take by transcribing it; listening is the check.

## 5. Fit to the cut

- Measure each line (`ffprobe`), pad to whole seconds for Wan 3.0 / lip-sync takes.
- Place VO on the music grid; leave a breath (0.2-0.4 s) before punchlines.
- Duck music under dialogue (-8 to -12 dB), keep dialogue the loudest element, then run deliver
  for -14 LUFS.
- Captions for every spoken line (captions skill).

## 6. Record it

Bible: voice id + model per character, the brief, approved takes (Kolbo media ids), costs.

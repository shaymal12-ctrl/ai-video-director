---
name: micro-drama
description: >
  Plan and produce a vertical micro-drama or recurring series end to end: kickoff questions, series
  bible, season outline with cliffhangers, episode scripts, cast/location/voice locks, Seedance 2.5
  Draft episodes, review gates, finals, edit, trailer and cutdowns. Use for "סדרה", "פרקים",
  "מיקרו-דרמה", "PilotRush", episodic characters (e.g. Hanukkah Horror's 8 nights, Rachel from The
  Test), branded drama series, or any project with more than one episode.
---

# micro-drama

A series lives or dies on two things: the first 3 seconds of every episode and the last 3. Keep
characters identical across episodes and make every ending demand the next episode.

## Stage 0: kickoff (one question card, defaults first)

1. Idea + genre: romance/revenge, thriller/mystery, comedy, brand series, other.
2. Shape: serial (6 episodes × 45-90 s, cliffhangers) or standalone reels (25-35 s, payoff
   endings). Aspect 9:16.
3. Language and dialogue route (see voice-direction): English = Seedance 2.5 performs it;
   Hebrew = Wan 3.0 with real audio, or Seedance + Sync-3, or `seedance-2-5-lipsync` if listed.
4. Look: photoreal drama or stylised (3D caricature in photoreal world, our house style).
5. Finals: block in Seedance 2.5 Draft; finalize only picked takes (`video_tools`
   `draft_quote` → `draft_enhance`), quoted per episode.
6. Credit cap for the season and per episode (cost-calc).

Then: one Kolbo project per series, and a bible in `productions/<series>/bible.md`
(production-bible) with an extra **Series** section: logline, world, season outline, episode
list, house rules.

## Stage 1: season outline

| Ep | Hook (0-3 s) | Turn | Cliffhanger (last 3 s) | New info revealed |
|---|---|---|---|---|

Rules: each episode answers one question and opens a bigger one; the protagonist wants something
concrete; a reveal every episode; the pilot hook works with no context; escalate stakes each
episode; plant in one episode, pay off in a later one.

## Stage 2: episode script

Time | shot | what we see | dialogue (with emotion) | sound. 45-90 s = about 6-12 shots. Write
the cliffhanger first, the hook second. One clear scene goal per episode.

## Stage 3: cast, locations, voices (locked once for the whole season)

- Character turnaround sheets → one Visual DNA each; locations as empty multi-angle plates →
  one DNA per light state. All characters fictional and clearly adult (21+); no real-person
  likeness, no famous names or IP in prompts.
- Never make "an image of each scene with the characters" and use it as a reference: it locks
  the frame and pastes the cast in. Give the model identities (DNAs) and put the scene in the
  prompt.
- Voices: audition 2-4, lock the voice id per character in the bible.
- Costume and prop descriptors: one byte-identical line per character/prop, reused in every
  episode prompt.

## Stage 4: prompts (Seedance 2.5 Locked Intro, see prompting.md "Kolbo rules")

One generation per scene part (up to 30 s, 3-9 cuts). Start every part with a `[START STATE]`
block (who wears what, where every prop is) copied from the end of the previous part.

## Stage 5: draft, review, finals

- Draft every part once (`draft: true`); run video-qc; fix the smallest failing unit (one
  part, not the episode), max 2 retries, then show the user the evidence.
- Every user note becomes a fix AND a house rule in the bible.

## Stage 6: edit and delivery

Tight cut (no dead air, cliffhanger lands on a hard cut to black or the title), captions,
deliver (9:16 + covers), then: a 15-20 s series trailer from the best moments, one cutdown per
episode for reach, and key art (cover with the title space).

## Gates (the user decides)

1) concept + outline, 2) each character sheet and voice, 3) credit cap, 4) each episode's cut,
5) publishing is always the user's action.

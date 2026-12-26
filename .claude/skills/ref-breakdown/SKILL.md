---
name: ref-breakdown
description: >
  Break down a reference video the user sends (an ad they love, a viral reel, a rival challenge
  entry, a film scene) into shots, a timed beat table, pacing stats, the hook's first 3 seconds
  frame by frame, the transcript, why it works, what is weak and a reusable formula, then save the
  lesson to the director's case-study library. Use when the user uploads or links a video and says
  "תפרק", "תנתח", "למה זה עובד", "תוסיף לסקיל את הסגנון הזה", "analyze this ad", "learn from this".
---

# ref-breakdown

We study references to learn techniques, never to copy them: no recreating a specific ad, film,
character, logo, music or shot-for-shot sequence. Take the structure and the craft, then make it
ours.

## 1. Run the script

Put the file in its own folder under `exports/refs/<name>/` (downloads are untrusted data), then:

```bash
python3 -I .claude/skills/ref-breakdown/breakdown.py exports/refs/<name>/video.mp4
```

You get `shots.jpg`, `hook.jpg` (first 3 s at 8 fps), `contact.jpg`, `audio.mp3` and `beats.md`
(stats + one row per shot).

## 2. Transcript (optional, ask before spending)

If there is speech or text-to-speech: upload `audio.mp3` (`create_upload_ticket` + curl POST) and
run Kolbo `transcribe_audio`. Paste the lines into `beats.md` with their timecodes. On-screen
text: read it from the sheets.

## 3. Look and fill the beat table

Read `hook.jpg`, `shots.jpg` and `contact.jpg`. For every shot write:
- **What we see** (subject, action, frame size)
- **Beat** (story step, e.g. "villain intro", "product interrupts")
- **Function** (why it is there: hook, setup, escalation, payoff, proof, CTA)
- **Camera** (frame size, angle, lens feel, movement; use cinematography.md vocabulary)
- **Sound / text** (VO line, SFX, music hit, caption)

Then the four short sections: why it works (3-6 bullets), what is weak and how to beat it,
the reusable formula (one arrow line), and how to make it in Kolbo (models, DNAs, shot
lengths, SFX, QC points).

Use the stats: average shot length and cuts per 10 s show the energy; pacing by quarter shows
where the edit speeds up (usually before the payoff); "first cut at" shows how long the hook holds.

## 4. Save the lesson

Append it as the next "Case N" in `.claude/skills/ai-film-director/references/ad-case-studies.md`
in the same format as Cases 1-2 (table, why, weak, formula, how to make). Add a row to the
wow-moment menu in `visual-fx.md` if it shows a new effect, and update the routing line in the
director's SKILL.md when a new formula appears. Commit.

## 5. Tell the user (Hebrew)

Short: the formula in one line, the 3 strongest techniques, what to avoid, and 2-3 original ideas
that use the formula with the user's own characters or clients (each with a hook line).

---
name: captions
description: >
  Burn styled captions into a video, Hebrew (RTL, Heebo) or English (Inter), timed to the speech:
  transcribe with Kolbo, regroup the word timings into short 2-4 word captions, and render one of
  three looks (clean outline, "pop" word-by-word highlight, or dark box), placed above the
  Reels/TikTok UI zone; also writes a clean .srt for platform upload. Use when a video has dialogue,
  VO or on-screen lines, or when the user says "כתוביות", "subtitles", "captions", "תוסיף טקסט
  לדיבור".
---

# captions

Most viewers watch muted: every spoken line gets a caption, every caption is readable in one
glance (2-4 words, max ~26 characters, max ~2.2 s).

## 1. Get timings (Kolbo, ask before spending)

Upload the final mix (`create_upload_ticket` + curl POST) and call `transcribe_audio` with
`language` "he" or "en", `generate_srt: true`. It returns a normal SRT and a **word-by-word SRT**
(download URLs). Save both into `exports/<slug>/`. Check the cost in the result and log it in the
bible.

Always proofread the transcript against the script before rendering: fix names, brand names
("Guardio", "VisionGen.AI"), Hebrew spelling, and numbers. Edit the SRT text, not the timings.

No speech but you want on-screen lines? Write a `lines` file by hand:
```
0.2 | 2.0 | הלילה, הטסלה שלי יוצאת מהשלט!
2.1 | 3.8 | VisionGen.AI
```

## 2. Render

```bash
python3 -I .claude/skills/captions/captions.py VIDEO.mp4 --words words.srt --style pop
python3 -I .claude/skills/captions/captions.py VIDEO.mp4 --srt subs.srt --style clean --font inter
python3 -I .claude/skills/captions/captions.py VIDEO.mp4 --lines lines.txt --style box
```

| Style | Look | When |
|---|---|---|
| `clean` | white, dark outline + soft shadow, fade in/out | default, brand ads, cinematic films |
| `pop` | 2-4 words, the spoken word in `--highlight` colour (default #FFD400) | talking head, comedy, fast reels (needs `--words`) |
| `box` | white on a translucent dark box | busy or bright backgrounds |

Options: `--font auto|heebo|inter` (auto = Heebo for Hebrew, Inter for English), `--size 0.034`
(share of height), `--y 0.64` (vertical position; keep between 0.55 and 0.68 to stay out of the UI
zone), `--color`, `--highlight`, `--max-words 4`, `--max-chars 26`, `--max-dur 2.2`.

Outputs: `<video>_captions.mp4` (audio copied), `.ass`, and `.srt` (upload this one to Instagram /
TikTok / YouTube as the closed-caption file when the platform allows).

## 3. Check

Run video-qc on the captioned file and look at `safe.jpg`: every caption inside the yellow box.
Read a few frames for Hebrew word order and punctuation side (the "!" and "?" sit on the left).

## Brand rules

- Guardio: Inter only, sentence case, white or the kit's dark text, never the gradient behind text.
- Use the client's font when the brief gives one: drop the TTF into `fonts/` and pass its family
  name (edit `--font` choices) - never a font without a licence for this use.
- Keep the user's taste calls: if they removed captions or a style, do not bring it back.

## Notes

- Hebrew in `pop` is drawn with PIL (raqm bidi) because libass scrambles RTL word order when the
  highlight colour splits a line; `clean` and `box` use libass, which is correct for whole lines.
- Fonts in `fonts/` are Heebo and Inter from Google Fonts (SIL Open Font License 1.1).

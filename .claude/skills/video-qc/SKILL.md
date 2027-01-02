---
name: video-qc
description: >
  Automatic quality check for any AI video before it is shown or delivered: detects every cut
  (also in dark night scenes), builds a one-frame-per-shot sheet, a full contact sheet and a
  Reels/TikTok safe-zone sheet, measures loudness (-14 LUFS) and true peak, checks resolution,
  fps, codecs, length against the brief, and flags black frames, frozen picture, silence and flash
  frames with timecodes. Use after every generation batch, after every edit render, before sending
  a draft or a final, or when the user says "check the video", "QC", "בדיקת איכות", "תבדוק את
  הסרטון".
---

# video-qc

One command turns a video into a report you can act on. Run it on every draft and every final,
then look at the images yourself - the script finds technical faults, your eyes find AI faults.

## Run

```bash
python3 -I .claude/skills/video-qc/qc.py VIDEO.mp4 --min 25 --max 55 --expect 1080x1920
```

Options:
- `--min / --max` the length window from the brief (e.g. Guardio 25-55 s).
- `--expect WxH` the delivery size; without it, 1080x1920 or 1920x1080 is expected.
- `--lufs -14` loudness target (default -14, true peak max -1 dBTP).
- `--allow-freeze 0-2` intended still ranges, e.g. the frozen-ad opening of a FOOH billboard,
  so they are not reported.
- `--scene 3` cut sensitivity (lower = more cuts). Default works for day and night footage.
- `--fps 2` contact-sheet density (capped at 120 frames).
- `--out DIR` output folder (default `<video>_qc/` next to the video).

Outputs: `report.md`, `report.json`, `shots.jpg`, `contact.jpg`, `safe.jpg`. About 40 s for a
55 s 1080p film.

## Then look (Read the images)

1. `shots.jpg` - one frame per shot. Compare every face with the bible's DNA refs: same person,
   same age, same costume. Check hands, props, extra limbs, invented text, foreign logos.
2. Walk the bible's **continuity rules** shot by shot (production-bible skill). Any break =
   regenerate that shot, not the film.
3. `contact.jpg` - flow: does the hook move in frame 1, does every shot change something, any
   flash frame, does the ending card hold ≤1.5 s?
4. `safe.jpg` - text, captions, logo and faces must sit inside the yellow box. Red = covered by
   Reels/TikTok UI (approximate: top 14%, bottom 30%, right 14%, left 6%).
5. Read `report.md` issues: fix every FAIL; explain or fix every WARN.

## Common fixes (free, no credits)

- **Too quiet / too loud:** single-pass `loudnorm` often lands 1-2 LU short on short films. Use
  gain + limiter, then re-run QC: `-c:v copy -af "volume=<target - measured>dB,alimiter=limit=0.72:level=false,aresample=48000" -c:a aac -b:a 192k`.
  AAC encoding adds ~1 dB of peak overshoot, so limit at about -3 dBFS (0.72) to stay under -1 dBTP.
- **Opens on black:** trim the head so frame 1 shows the hook.
- **Flash frame / short shot:** re-trim the cut by a few frames in the edit.

## Report to the user (Hebrew)

A short table: check → result, then the shots that failed the eye check with timecode and the
fix (and its credit cost). Never say "passed QC" without having looked at the sheets.

## Log it

Append one line to the bible's QC log: date, file, overall result, what was fixed.

## Limits

- Cut detection misses slow dissolves and very small cuts inside the same set-up; the contact
  sheet still shows them.
- Safe zones are approximate; Instagram and TikTok move their UI. When in doubt, keep text in
  the middle 60% of the height.
- Faces, hands and continuity are judged by eye; the script does not do face recognition.

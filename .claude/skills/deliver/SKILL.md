---
name: deliver
description: >
  Finish and package a master video for posting: loudness to -14 LUFS with true peak under -1 dBTP
  (measured after AAC encoding), exports for every platform size (9:16 Reels/TikTok/Shorts, 4:5
  feed, 1:1, 16:9 YouTube with blurred-background fit), cover images for the reel and the 3:4
  profile grid, clean file names, and an automatic QC pass on every file. Use when a video is
  approved and ready to send or post, when the user asks for "גרסה סופית", "תכין להעלאה",
  "export", "גרסה לטיקטוק/יוטיוב", or before uploading to a challenge or a client.
---

# deliver

The last step before anything leaves: the user approves the cut, then this skill makes the files.

## Run

```bash
python3 -I .claude/skills/deliver/deliver.py exports/<slug>/master.mp4 --name The_Night \
        --formats 916,45 --cover 2.4 --out exports/<slug>/deliver
```

- `--formats` any of `916` (1080x1920, default), `45` (1080x1350), `11` (1080x1080), `169`
  (1920x1080; from 9:16 it puts the vertical video over a blurred copy of itself).
- `--cover T` grabs the frame at T seconds as `cover_916.jpg` (the reel cover) and `cover_34.jpg`
  (the profile-grid crop). Pick a frame with a face and readable action; no motion blur.
- `--lufs -14` loudness target. The script builds one AAC track, measures it after encoding,
  corrects gain and limiter until it is within ±0.6 LU and under -1.1 dBTP, and muxes that same
  track into every format.
- Output names: `<Name>_<format>_<yyyymmdd>.mp4`, H.264 High, CRF 17, max 20 Mb/s, AAC 192k
  48 kHz, faststart. Each file gets a `_qc/` folder from video-qc.

## Before running

- The master is the approved edit at its best resolution (no re-encodes in between).
- A source under 1080 wide is upscaled with lanczos + light sharpen and flagged. For real detail
  (480p drafts going final), use a Kolbo video upscaler on the master first: price it with
  cost-calc and ask.
- Crops (4:5, 1:1) cut the top/bottom of a 9:16 film: check text, captions, logos and faces in the
  QC `safe.jpg` / `shots.jpg` of that format. If anything important is cut, make that format
  from the edit project with its own layout instead.

## After running

1. Read each `_qc/report.md`; every file must be PASS (or WARN with a reason).
2. Look at the covers.
3. Send the files with SendUserFile and log the delivery in the bible (file names, date, QC).
4. Upload to Kolbo media (create_upload_ticket) only when the user wants the file kept there.
5. Never publish or post anything without the user's explicit approval of the final file.

## Platform notes

- Reels / TikTok / Shorts: 9:16, keep text in the safe zone, first frame = hook (the cover is
  chosen separately). Brand challenges: check the brief's length window and tags.
- Feed 4:5 is a re-cut, not just a crop, when text sits in the top or bottom 15%.
- YouTube 16:9 from vertical: the blurred fit is fine for a teaser; for a real horizontal film,
  re-edit from 16:9 generations.

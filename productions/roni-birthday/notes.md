# Birthday video: edit notes (27.12.2026)
User's own 18 s vertical video. Request: fireworks at the right moment, and "אני לא מאמין !!!" on the front and rear plates.
- plate_text.js renders the text, build.py tracks both plates (bills pass in front of the text), mix.sh adds the sound.
- Ending: dusk falls from 15.5 s, bursts on the music beats 16.32 / 16.82 / 17.32 behind the roof and tree, finale on black from 18.32. Length 18.0 -> 20.5 s.
- Fireworks: real footage, Pexels 9085317 (David Tedesco). Sounds: Kolbo stock sfx2_fireworks__recreational__016 and __023. No Kolbo credits quoted for the imports.
- Output: exports/roni/roni_birthday_v2.mp4 (gitignored).

## Fix round (27.12.2026)
User: the door opens from the wrong side, and the car must drive along the road, not at the shop. Two stills approved and made (10 cr), session door 6b30de9b9c56bf6eee7d4f04, drive 6b30e07d9c56bf6eee7d5005:
- still_door_v1: hinge side is right, but it is the FRONT door (the next shot has him in the back), the side mirror is gone and the chauffeur got dark glasses. Needs a v2 (5 cr, ask first).
- still_drive_v1: good. Car in the right lane, seen from behind, open sky for the fireworks, blank plate.
Next, after approval: door video 6 s (about 300 cr), drive video 4 s (about 200 cr), then redo plate text and fireworks on the new drive shot.
- still_door_v2 (5 cr): failed the same way; v1 was attached as a reference and its mistakes were copied. Lesson: never attach a faulty still as a reference.
- still_door_v3 (5 cr, id 6b30e514460e3f74d83f7133): new angle from behind the car. Rear door, hinge at the centre pillar, both men correct. Waiting for user approval.
- drive_v1 (200 cr, id 6b30e3a3cbbf27821a594a2e, 97 frames 24 fps): good. Locked camera, right lane, blank plate shrinking, clear sky.
- still_door_v4 without the chauffeur (5 cr, id 6b30e5d3cbbf27821a596166): made, then the user decided to keep the chauffeur. Not used.
- door_v1 (300 cr, id 6b30e609d955067a4b161f3c): good. Door closes around its front hinge, click at 5.55 s. Small flaw: the kerb far ahead bends in the last half second.
- v3 cut: build.py frames 0-144 and 288-366, door_v1 first 144 frames, ending.py 366-492 (new drive shot, no black tail, fireworks in the open sky). mix.sh + door click at 11.55 s. 20.5 s, -14.8 LUFS, peak -1.5. Total Kolbo: 525 cr.
- Logo request (NEUHAUS image from the user): sign.py makes a free mock-up of A) a shop sign with the logo in the door and drive shots, B) the full poster (says 2023). Waiting for the user's choice. Before the final: attach the bracket to the wall in the door shot, remove one leftover sparkle dot from the logo.
- User chose B (full poster), asked for 7 instead of 3 (2027) and "maybe in the sky". poster_2027.py redraws only the last digit (hand-drawn 7, metal colours measured on the old 3); needs the result as workdir/poster.jpg.
- v5_street: lit poster box on the pavement, tracked to the camera drift. v5_sky: POSTER=sky, poster in the night sky with the title moved below it. Both 20.5 s, sound copied from v3. Waiting for his choice. No credits.
- v6 (street and sky): the bakery in the opening shot (frames 0-47) is now a NEUHAUS shop. seg.py makes person masks (isnet onnx), shop.py tracks the shop front, erases the bakery name, puts symbol + wordmark side by side on the awning behind Roni, the 2027 poster in the window over the pastries, and cools the other pastries. No credits. Lesson: an edge cleanup by colour must never work inside the face mask (one try cut into the nose).
- User chose the SKY ending. Final file: exports/roni/roni_birthday_FINAL.mp4 (same as v6_sky; -14.8 LUFS, peak -1.5 dBFS).
- 27.12 evening, user: the NEUHAUS poster in the sky "looks stuck on", remove it. exports/roni/roni_birthday_FINAL_v2.mp4 = FINAL frames 0-365 + v3 frames 366-491 (clean sky, title in its original place). Sound unchanged. The NEUHAUS shop in the opening stays. Lesson: never float a flat poster in a real sky; put it on a real surface or leave it out.

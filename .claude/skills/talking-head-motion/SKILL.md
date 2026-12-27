---
name: talking-head-motion
description: Edit a video of a person talking to camera into a finished reel or YouTube intro with motion graphics - big titles behind the person, real posts and app screens as cards, timelines, chats, cut-outs and paper-collage scenes, captions in Hebrew or English. Use when the user brings footage of someone speaking (himself, a client, a host) and asks to edit it, add motion, titles, cards or B-roll, or says an edit feels empty, slow, jumpy or cheap ("תערוך לי את הסרטון", "תוסיף מושן", "כותרת מאחורי הראש", "כמו Kareema").
---

# talking-head-motion

Our own working method for talking-head edits, written for our tools (ffmpeg, Python, HTML in
Playwright, RobustVideoMatting). Inspired by the approach of Kareema (@kaye.creatives): learn from
the craft, never copy her art, her look one-to-one, or her reel. If the user has her original
`motion-skill` installed in this session, it can be read alongside this file. It is her property:
never push it to this public repo.

Priority when things clash: the user's request, then sync to the voice, then a clear face, then style.

## 1. Before editing

1. Watch the footage: size, fps, length, sound, light. Look at every reference and note one thing to take from it.
2. Get word times from the audio that will be in the film (ElevenLabs or Kolbo STT; ask before Kolbo credits). Check where the sound really starts, because recognisers glue pauses to words.
3. Trim long pauses and stumbles; keep breaths and about a tenth of a second around every cut.
4. Grade flat footage once, for the whole film. Skin must look like skin.
5. Write a plan table: time, words said, what we see, the word it lands on, why the next scene follows. Walk the user through it before rendering.
6. Show one still per scene, then a 5-8 s sample. Full render only after approval.

## 2. What to put on screen

- Draw the meaning of the sentence, not a label repeating it. Test: is it understandable without sound?
- One main thing in each frame, clearly bigger than everything else.
- Real material first: the user's real clips, posts, apps. Never invent a post, comment, number, review or logo.
- Alternate graphics with the plain face. Honest lines and the call to action belong to the face alone.
- One scene is the peak, usually after the middle. Keep the scene before it quiet.

Scene ideas that suit us:
| Idea | How we build it |
|---|---|
| Huge word behind the head | RVM matte per frame (see `productions/pentera-2027/launch_room_screens.py`), room darkened, word layered between room and person |
| A real post or message as a large tilted card | screenshot in HTML with CSS perspective, key line highlighted as it is spoken |
| The shot turns into a clip on an editing timeline | shrink the live video into an HTML timeline with a waveform made from the real voice |
| Typing a prompt, then the result fills the screen | real tool screenshot or a simple redraw (say so), then our AI clip |
| Wall of our own work | several real clips playing in a curved row behind the person |
| Paper collage | our own cut-outs and textures, few colours, props moving in slightly stepped motion |

## 3. Timing and movement

- An element is fully in place on its spoken word or a frame or two before, never late. Start its move about 10 frames earlier.
- Fast start, soft landing. No bounce, no random shake, no fades between scenes.
- While something is held, the picture stays alive: slow camera push, playing footage, a small action inside it.
- Every cut needs a reason: an object becomes the next scene, something wipes the frame, we go through a window or screen, a matching shape, or a plain return to the face.
- Do not use the same entrance twice in a row.
- Person size: either one slow push over the shot, or a clearly different size on a cut. Small jumps look like mistakes.
- Vertical: change something every 2-4 s. First graphic within the first second.

## 4. Type, face, sound

- Never cover eyes or mouth. Check hair, hands and letters hidden by the head at full zoom.
- One font family: Heebo for Hebrew (RTL), Inter for English. One accent colour.
- Readable on a phone: about 96 px and up for headlines, 48 px and up for the rest, at 1080 wide.
- Safe zone and captions: follow the `captions` skill. Short phrases, chest height, not on the chin.
- Voice leads. Music and SFX follow our licence rules (STT check on every sound, TV or ad use needs a confirmed licence).

## 5. Check before sending

- [ ] Accents land on their words at the start, middle and end
- [ ] No text cut off, too small, misspelled or gone too fast
- [ ] No frozen, black or stray frames; no jump in the person's size
- [ ] Cut-out edges clean on moving frames, not only stills
- [ ] Nothing on screen is made up
- [ ] `video-qc` passed, then `viral-hook` checklist for a reel

## 6. Reading the user's notes

| He says | Usually means | Do |
|---|---|---|
| ריק | nothing real to look at | add a real clip, photo or cut-out |
| קופץ | moves too short | lengthen and overlap them |
| איטי | nothing changes | add one accent on a strong word |
| זול | too many effects or bold text | remove things first |
| לא מחובר | cuts without a reason | fix the order and the links |

Change only what he named, and keep the earlier version.

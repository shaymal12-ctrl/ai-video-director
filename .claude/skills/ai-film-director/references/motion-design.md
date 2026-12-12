# Motion design in code (graphics, titles, explainers, end cards)

Use when Claude builds the animation itself (Python/cv2 frames, HyperFrames/HTML+GSAP, Remotion):
news-flash graphics, kinetic titles, BTS reels, end cards, UI/phone demos, charts. Source: the
user's guide "אנימציה עם קלוד" (prompt-gallery lessons) + our own production notes.

## 1. Name the motion type (never "make it nice")

| Type | What it is | Use it for |
|---|---|---|
| **STROKE DRAW** | A line, icon or handwriting draws itself on screen | Logos, signatures, arrows that point at a detail, map routes |
| **MORPH** | One element changes size, colour and shape with NO cut | Transformations (sheet → scene), button → card, circle → logo |
| **KINETIC TYPE** | The words themselves move, build and swap on the beat | Hooks, slogans, narration captions, news headlines |
| **3D PARTICLES** | Hundreds of points that build a shape in depth | Reveals, magic moments, logo assembly, sugar/dust/sparks |
| **STAGGER** | Elements enter one after another, never all at once | Lists, chips, grids, UI cards, credits |

Pick one main type per beat, at most two. Name it explicitly in every brief and plan.

## 2. Anatomy of a good motion brief (write all 8 before building)

| Field | Example |
|---|---|
| **Level** | "UI at Dribbble level", "broadcast news graphics like a national channel" |
| **One rule** | The principle of the motion: "one element transforms, never cuts" |
| **Design** | Background colour, element colours (max 3), ONE font family (Heebo for Hebrew) |
| **Motion** | Easing and amount: "back.out(1.6) on entries, expo.inOut on morphs, 0.35-0.6s" |
| **Camera** | When it pushes in / pans and why ("push in on the price as the VO says it") |
| **Length & format** | Seconds, 9:16 or 16:9, fps, safe zones |
| **Ending** | e.g. "last frame = first frame, so it loops", or end card + CTA |
| **Forbidden** | The don't-list. This saves the most revisions: no bounce on text, no more than 2 fonts, no text in the bottom 380 px, no beeps/whooshes, no glyphs Heebo lacks (✓ ↓) |

## 3. Process (the user's rule: a good video takes rounds)

1. Start from the user's own idea (what it says, to whom, in what style). Only then look for a
   reference that is close.
2. Take the STRUCTURE from references (how style, colour, font, motion, camera, forbidden are
   written), replace the content with ours. Never copy a prompt as-is: you get someone else's video.
3. Ask for a reference: a screenshot or a link to a reel they liked is worth 100 words. Ask
   what exactly to take from it (pace, colours, how text enters).
4. First draft is a starting point, not the final.
5. Ask for time-coded notes from a phone viewing ("at 4s the text is hidden", "at 9s the
   transition is slow"). An exact note = an exact fix.
6. All notes in one message, one round at a time. Expect several rounds (the user's own reel
   took 10 versions).

## 4. Where to find references

- Prompt galleries (prompt + result side by side): prompt-motion.com, youmind.com/opus-5-5-prompts,
  aiidelist.com/blog/opus-5-5-motion-design (24 templates: launch, kinetic text, logo reveal,
  charts, explainers, vertical reel), carat.im/prompt-gallery/claude-opus-5-5.
- Motion inspiration: dribbble.com/search/motion (UI micro-animations), codepen.io (see how it
  is built), gsap.com/showcase (top-level web motion), lottiefiles.com (small animations),
  awwwards.com (best-designed sites), and Instagram reels the user saves.
- These sites may be blocked from this environment; ask the user for screenshots/links instead.

## 5. Implementation notes (from our productions)

- Hebrew text: PIL with direction="rtl", Heebo 700/900; stroke for readability on video.
- Sync every motion beat to a word timestamp (ElevenLabs scribe) or a music beat.
- Easing in Python: smoothstep / easeOutBack implemented by hand; in GSAP use named eases.
- Cache static text layers; render frames to ffmpeg rawvideo; 30 fps for graphics.
- Before/after wipes, gold highlight boxes walking over a grid, chips cycling then locking,
  waveform from the real audio envelope: proven patterns from the BTS reel.
- Sound on motion: soft musical cues (small bell "gling"), never beeps, whooshes or plastic clicks.

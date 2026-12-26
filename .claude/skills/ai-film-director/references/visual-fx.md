# Visual effects, wow moments and creative transitions

Use when the idea needs a "wow" (the user asks for effects) and in the edit. Every film should
have at least ONE moment the viewer wants to rewatch.

## 1. The wow-moment menu

| Effect | How to make it (AI + edit) | Fits |
|---|---|---|
| **Raining objects** | Generate the objects as cut-outs (or a few hero shots); composite many copies with gravity, spin, bounce and motion blur in code (numpy/cv2) over a real or stock plate; add impact SFX | Products, holidays (spinning-top rain) |
| **Portal / time rift** | Seedance: glowing ring opens in the scene, wind, debris pulled in; add light flicker on faces in edit | Time travel, entrances (Maccabee) |
| **Giant scale** | Prompt the object building-sized in a real city, low angle, people looking up; atmospheric haze for scale | Food, products, kaiju comedy |
| **Tiny world** | Macro lens, shallow focus, tilt-shift; tiny characters on a big product | Food, toys, craft |
| **Object comes alive** | Image-to-video from the product photo: eyes, a blink, a jump; keep the product shape locked | Brand mascots |
| **Freeze + camera move** | "Time freezes, the camera orbits around the frozen moment" (bullet time) | Action, sport, splash |
| **Speed ramp** | Edit: normal → 20% slow at the impact → fast; add a whoosh-free "thump" | Action beats, falls, pours |
| **Morph/transformation** | First/last frame generation: the sheet becomes the scene, the dough becomes the cake | BTS, before/after, products |
| **Kaleidoscope / hypno** | Mirror and rotate in code, colour cycling, on-beat | Abstract product reels (tops) |
| **Particle magic** | Sparks, sugar dust, embers, confetti in the prompt + overlay in edit | Holidays, reveals |
| **Light switch / blackout** | Cut to black on a click, the room changes in the dark | Scene changes, gags |
| **Screen break** | The character pushes/breaks the frame or the UI (caption, border) | Social-native surprise |
| **Telekinesis lift & throw** | One Seedance shot, 3-4 s: the car's suspension compresses, then it rises slowly, tilts, flips and flies out of frame / becomes a speck in the sky; cut to the calm hero's raised hand. Physics words: "wheels leave the asphalt one by one, dust falls from the underside" (seen in the magnetic-villain fan reel, 23.12.2026) | Power reveals, comedy of scale |
| **Crush into a sphere** | First/last frame: frame 1 = the intact car, last frame = a dense metal ball on the same spot; Seedance/Kling fills the crumple; add metal-crunch SFX and a speed ramp; then a 2nd shot throws the ball | Power reveals, product "compression" gags |
| **Stop mid-air (bullets, a leaping dog)** | Generate the action up to the peak, then in edit: freeze frame + a slow 3 % push-in + tiny drift/jitter so it is "held", hero's hand in frame; or prompt "hangs motionless in mid-air, slowly rotating". Bullets: show glowing tracers / brass casings frozen, never gore; models may refuse firearms, so use stylised projectiles if blocked | Action gags, pets, superpowers |
| **Whip-pan transition** | Edit: last 4 frames of shot A + first 4 of shot B with a strong horizontal motion blur (ffmpeg tmix/boxblur) and a whoosh; hides cuts between AI clips | Montage pace, music videos |
| **FOOH billboard break-out** | Real-looking street + giant curved corner LED billboard; the character's legs/hands cross the screen edge, the product is thrown out and a real hand catches it near the lens (full recipe: ad-case-studies.md, Case 2) | Product launches, app promos, character teasers |
| **Split screen / before-after wipe** | A gold line wipes the "before" away to reveal the "after" | BTS, renovations, products |
| **Protection shield wrap** | The character closes her eyes; a translucent blue holographic dome of lock/shield icons builds around her from the floor up (Seedance: "glowing holographic security shield forms around her, floating lock icons, soft blue light on her face"); add a soft glow and a low swell, no beeps (from the Guardio rival entry) | Security, insurance, health, finance: the moment the product starts protecting |
| **AR threat panels** | Glass UI cards float around the character in a real street (Scam text, Suspicious email, Fake store…), each with an icon and a warning badge; make the panels in code/HTML and composite with a slight parallax and a red flash as each is blocked | Apps and services with several features: show them in the world, not on a phone |

## 2. Prompting effects in video models

- Name the physics: "heavy", "bounces twice", "dust explodes on impact", "slow motion 120fps".
- Name the camera relative to the effect: "low angle, the camera tilts up as it falls".
- One big effect per shot. Two effects fight; the model does both badly.
- Keep characters out of the effect when possible (faces warp in chaos); composite them later.
- For many objects, generate a few great hero clips and multiply them in the edit, instead of
  asking the model for 100 objects.
- Use first/last frame mode for exact transformations (start image → end image).

## 3. Creative transitions (better than a cut when they mean something)

| Transition | How |
|---|---|
| **Match cut** | Same shape/motion in both shots (a round sufganiya → a round full moon) |
| **Whip pan** | Fast pan blur out of shot A, into shot B in the same direction |
| **Object wipe** | Something crosses the lens (a cape, a door, a hand) and the next shot starts behind it |
| **Push-in through** | Zoom into an eye, a window, a screen, a portal → land in the next scene |
| **Light flash** | White/gold flash on a cut (portal, camera flash, explosion) |
| **Morph** | First/last-frame clip between two images |
| **Graphic wipe** | A brand-colour line or shape reveals the next shot (BTS gold wipe) |
| **Sound bridge** | The next scene's sound starts 0.5 s before the picture |

Sound on transitions: prefer soft and musical (a small bell "gling", a low thump, a reverse
cymbal) over generic whooshes/beeps; this user rejected beeps, whooshes and plastic mouse clicks.

## 4. Doing effects in code (cheap and controllable)

When the effect is graphic (raining objects, wipes, kaleidoscope, particles, split screens),
build it in Python (cv2 + numpy frames piped to ffmpeg) or HyperFrames (HTML + GSAP), not in the
video model:
- Rain/particles: per-object position, velocity, gravity, rotation, scale, motion blur (average
  2-3 sub-frames), shadow on the ground, bounce on impact.
- Wipes/reveals: compose "before" and "after" frames, move a mask edge with an eased curve
  (smoothstep), draw the brand-colour line on the edge.
- Kaleidoscope: polar mirror of a source clip, rotation on the beat, hue cycling.
- Always sync the effect to the narration word or the music beat (use word timestamps from
  scribe and the beat grid).

## 5. Effect QC

- Pull frames at the effect peak: faces intact? Hands? Product shape and logo correct?
- Is the effect readable on a phone at full speed (not too fast, not too busy)?
- Does it serve the story (the payoff) or is it decoration? Cut decoration.
- Does every effect have a sound? (impact, shimmer, swell). Silent effects feel fake.

## Motion-driven generation: a reference video drives the motion (seen 23.12.2026, fal.ai tutorial short)
Pipeline shown: photo of a person in A-pose → 3D model (Tripo H3.5) → auto-rig + a stock animation (Meshy Rigging, e.g. "Run") → render the grey clay character on a plain floor → Seedance 2.5 with that render as @Video1: "Match the run in @Video1. Place him on a city lawn between stone buildings. Make the scene photoreal." Cost there ≈ $11.50 for 10 s.
For us in Kolbo: Seedance 2.5 `generate_elements` accepts `reference_videos` (@Video1). Use it when a precise body move or camera move must be exact (a stunt, a dance, the hand-raise timing in the bullet stop): feed a rough guide clip (the user filming himself on the phone, a stock clip, a grey 3D render) + the character sheet as @Image1, and say what to copy ("copy only the body motion and timing of @Video1, not its look"). Never feed someone else's film as the motion source of a recreation.

### Facial performance transfer (user's own acting drives the character's face) – 23.12.2026
Seedance @Video1 copies body motion and timing well but face detail only loosely. For an exact facial performance (micro-expressions, eye moves, a look, a reaction, even mouth shapes of a line) use a performance-transfer model: the user films his own face (phone, eye level, even light, head and shoulders, 3-10 s, same framing as the planned shot) and the character still/sheet frame is driven by it.
Kolbo video_to_video options (check list_models before use, prices per output second as of 23.12):
- `wan/v2.2-14b/animate/move` (Wan Animate Move, ~10 cr/s): character image + reference video, replicates facial expressions and movement. First choice for a face test.
- `kling-video/v3/standard/motion-control` (Kling Motion Control V3, ~21 cr/s; Pro ~27): best for body + face together.
- `bytedance/dreamactor/v2` (~10 cr/s), `prunaai/p-video-animate` (~6.8 cr/s): cheap motion transfer, test quality first.
- `minimax/h3-max/recast` (~51 cr/s): recasts people in a filmed scene while keeping the performances, cuts and audio (needs 5-30 s source).
Rules: the actor's face angle must match the character still; one clean performance per clip; human-like faces transfer best (fruit/animal characters only loosely, test 3-4 s first); STT the output if the source had speech; the user's own face/voice only (no other real people).
Tested 23.12.2026 (Pentera brass cook): sheet front view → Tripo H3.1 (51 cr, clean model, invented a plausible back) → three.js turntable 5 s rendered here for free (scratchpad r3d/index.html + rec.js, needs the fal media host allowed) → Seedance 2.5 draft with @Video1 = turntable + sheet + location (137 cr = 5 s in + 5 s out at the combined-second rate). Result: design held from every angle and the hall matched; the walk was weak (the dolly-back ate it), and a small prop detail (the flag) moved onto the chest clock. Lesson: the turntable locks the LOOK, not the motion; for a precise move add a motion source (user's phone video) and keep small props in a separate line with their exact place.

## Split-screen in one generation (seen 23.12.2026, tutorial reel by a previz studio)
Two parallel scenes stacked in one 9:16 frame (top: a woman at a rainy bus stop; bottom: a man on the bus), generated together in ONE Seedance 2.5 call instead of two clips joined in the edit.
Recipe: 1) Previz the layout in 3D (blocky grey/colour dummies in Blender, or our three.js renderer here): the frame split exactly at half height by a thin black line, each half its own camera and set. Render a few seconds as @Video1. 2) Character sheets as @Image1/@Image2. 3) Prompt: "Follow the split screen of @Video1 exactly. The frame always holds two different wide pictures stacked one above the other, each exactly half the height of the frame, divided by one thin straight black line that never moves." Then time-coded beats written per half: "[0:05-0:07.5] Top picture: no cut, the camera stays still on @Image1's chest, rain running down the glass behind her. Bottom picture: hard cut to @Image2's legs on the right, seated. Only one leg moves: that heel taps the floor lightly."
Why use it: parallel action (two people waiting for each other, before/after, two sides of a call) with matched light and grade, cuts in one half while the other holds. Same 3D-previz idea as our turntable test: a rough 3D video locks layout and staging, the prompt adds look and acting.
Tested 23.12.2026 (Pentera, "tasting in two eras", 8 s, 219 cr = 8 s previz in + 8 s out): previz built here in three.js (two scenes, two cameras, scissor viewports, a 6 px black line; scratchpad r3d/split.html + rec2.js). Seedance kept the split, the line, both cameras' push-in and the beat timing; both Marens look up on the same beat and the orange monitor flash landed. Same face in both eras held. Leak: a modern white mug appeared on the 1520 table (props from one half bleed into the other). Fix next time: give each half its own NO list ("top picture: no mug, no modern objects").

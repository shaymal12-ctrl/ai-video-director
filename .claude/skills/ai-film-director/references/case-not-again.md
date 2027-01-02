# Case study: "Not Again" (Kolbo showcase film, Seedance 2.5)

Source: the public Kolbo project link "last-call-seedance-2-5-showcase-film" (author Zohar Vanunu, Kolbo founder).
Studied 16.12.2026: the story, the 13 DNAs, 71 video takes with their prompts, and the final film.

## What it is
- A 73 s realistic short, 21:9, 35mm look, 1280x558 at 24 fps. About 19 detected cuts, plus more in the dark shots.
- A bar, then the back lot of a strip mall: a fight, ending on her smile.
- **Numbers:** 6 rounds, 57 takes in the main session, 13 finals in the film. 204 media items; 94 images, 71 videos and 39 audio files.

## Pipeline
1. **Cast.** First looks from Midjourney or Soul, then a sheet on Nano Banana, then a Visual DNA. 13 DNAs in total:
   - 5 people;
   - 3 locations: the club bar, the underground club and the back lot;
   - props: the bike and 2 helmets;
   - a second DNA version for any changed wardrobe state, e.g. `eli_coat_v3` and `anastasia_lc`.
2. **Locations.** Plates on Seedream 5 Pro, **4 angles of the same place**, then a location DNA.
3. **Takes.** Seedance 2.5 Draft at 480p. The chosen takes are finalized natively. In one final pass the approved rough cut went in as `@Video 1` ("match its camera, blocking, cut timing, pacing and performance. Faces come from the DNAs").
4. **Pickups.** Single-shot repairs: `4s total, Multishot OFF, 1 shot`, 2.6–4.4k characters, the same FILM STYLE block, 12 pickups in one day.
5. **Sound.** Room tones generated separately as continuous beds (bar and outside). Fight music on Suno, 8 cues tested. Dialogue is performed natively by Seedance in English.
6. **Edit and grade.** DaVinci Resolve.

## The lesson that matters most for us
**Nov 1 round:** 13 drafts with prompts of about 1.9–2.5k characters. The format was GLOBAL LOOK / CAST / LOCATION / CONTINUITY / 2 shots / AVOID, which is our format. **None of them reached the film.**

**Nov 2–7 rounds:** directing documents of 6–10.5k characters. These are the takes in the film. The difference is the blocks:
- FILM STYLE: a byte-identical law in every call;
- START STATE;
- BLOCKING in screen directions;
- numbered shots ①–⑩ with HARD CUT;
- EYELINES per shot;
- an ACTING TASK per character: WANT / OBSTACLE / TACTIC;
- timed DIALOGUE;
- a SOUND list in order;
- PHYSICAL LOCKS;
- FORBIDDEN for this scene;
- POSITIVE LOCKS.

## Craft details worth copying
- Every prop mention repeats its full descriptor in brackets: "@helmet_black (the worn matte black open-face helmet with brown leather trim and chrome snaps)".
- A location DNA line says what it controls: "Controls architecture, crowd and light only."
- "Every character does one simple task a real person would do, never a stack of busy actions."
- "Every reply comes after a short beat of thought, never instantly."
- "Each shot ends the moment its action is done."
- "Only @anastasia_lc is behind the bar, and she stays there" is the count/zone law that stops duplicates and wrong sides.
- The scene goal is stated in one line under [SCENE], with what changes in it.

## The early (rejected) prompt shape: do not write like this
```
2 connected cinematic shots, 8s total, 21:9, Multishot ON
[GLOBAL LOOK] Inside a small dive club in Los Angeles, 1994, 2 a.m., closing time: the house lights half up over thin haze, the dance floor empty, disco balls still, red neon tubes, warm amber light over a long wooden bar. 35mm film, anamorphic look: oval bokeh, no lens flares, no horizontal streaks. Kodak 5219 grain, deep blacks. Natural matte skin. Real-time speed, no slow motion. No readable text, no logos.
[CAST] @kolya: Kolya, 24, scrawny; shiny purple satin shell suit, white t-shirt, gold chains, slicked-back hair, sunglasses on his head; loud, cocky, chews gum with his mouth open. Speaks in his own voice, light Russian accent, spoiled. @eddie: Eddie, Kolya's heavy-set friend; black leather jacket over a maroon shirt; empty hands. @tyler: Tyler, Kolya's friend; bleached spiky hair, bright Hawaiian shirt. Speaks in his own voice, SoCal surfer. @anastasia_bar: Anastasia, the bartender, early 20s, long straight espresso-brown hair with a center part, black tank top. Speaks dry, tired English in her own voice with a light Russian accent.
[LOCATION] @loc_club_bar at closing time: the long wooden bar with its stools, the glowing back bar of bottles, a small brass bell above the register. Only background life: an older couple finishing drinks at a corner table and a barback putting chairs up on tables; they never speak.
[CONTINUITY] @kolya, @eddie and @tyler at the bar in front of @anastasia_bar; three empty shot glasses.
SHOT 1 — 0:00–0:04 — Medium shot across the bar, 40 mm. @anastasia_bar reaches to take the empty glasses; @kolya grabs her wrist and pins it to the bar: "Where you going? Stay. Talk to me."
HARD CUT
SHOT 2 — 0:04–0:08 — Close-up of @anastasia_bar, 85 mm. She pulls back against his grip; it holds. "Let go."
[AUDIO] A glass knocked over, a hand slapping the bar. Only @kolya and @anastasia_bar speak. No music.
AVOID: music, subtitles, on-screen text, slow motion, anyone looking into the lens, a camcorder or any camera in anyone's hands, extras or crowd saying words, ad-libbed lines, the couple or the barback speaking.
Total: 8s / 2 shots / 21:9
```

## The winning prompt shape (round 4 final, 10,567 characters, 28 s, 10 shots)
```
28s total, 21:9, Multishot ON, 10 shots.
[FILM STYLE — identical in every call of Last Call]
Identity first: every face must be the same person as its DNA — bone structure, eye spacing, nose bridge, jaw, skin, age, hair. If any instruction below would pull a face away from its DNA, drop that instruction and keep the face.
Photoreal live-action feature film, 35mm Kodak Vision3 500T, anamorphic primes: vertical-oval bokeh, soft halation around practicals, fine grain, soft highlight roll-off. No lens flares, no star or ray flares, no horizontal streaks.
Every change of shot size is a HARD CUT to another real camera position. The camera never pushes in, pulls out, zooms or tracks; shoulder-mounted handheld with a breathing drift only; faces on a medium portrait lens.
Light law: practical sources only — warm tungsten bulbs over the bar, the bottle-shelf glow, one red exit sign by the stairs. Underexpose rather than over; detail in the blacks, never lifted; no fill light, no studio key, no light that follows a person.
Colour law 60:30:10 — 60% deep warm shadow and dark wood, 30% skin and amber bottle glow, 10% the red of the exit sign. Muted, low saturation, natural contrast, white balance 3200K.
Materials: real dry matte skin with pores, no shine, no sweat sheen; real fabric; wet surfaces only where stated. Exaggeration only in rhythm, never in materials.
Acting law: nobody acts an emotion — everyone carries out a tactic; the drama is in the eyes; the gaze is always doing a task (reading someone, checking a hand, measuring a distance); natural blinks; visible breath. Every character does one simple task a real person would do, never a stack of busy actions. Mouths stay neutral and closed when not speaking. Every reply comes after a short beat of thought, never instantly.
Physics: bodies and objects have real weight and contact; correct contact shadows; every object rests on a surface or in a hand; a hit's reaction matches its force; nothing breaks, bends or crushes unless something hits it hard enough; people who are knocked down stay down.
Composition: every person is already in place and moving in frame one; each shot ends the moment its action is done.
Sound law: diegetic only — heavy club bass through walls and floor, a loud wordless crowd roar with no intelligible words in any language, glass and ice. The crowd moves loosely, each dancer to their own rhythm, nobody in sync. No music, no melody, no score, no riser, no stinger, no impact hit, no whoosh, no drone, no bass drop, no subtitles, no voiceover. Only the quoted lines are spoken, by the named character, exactly as written; extras make wordless sound only.
FORBIDDEN (whole film): music, disco ball, bell, neon tubes, mirrors or reflections of people, slow motion, speed ramps, smear frames, cartoon proportions, plastic or oily skin, face swap, identity drift, text, logos, readable signs, watermarks.

[REFERENCES — by priority]
1. @anastasia_lc — Anastasia, the bartender, 24, long straight espresso-brown center-parted hair, black halter-neck crop top, low-rise black flared trousers, thin gold chain; dry matte skin with no shine; dry, tired, quick; light Russian accent. Highest priority face.
2. @eli_coat_v3 — Eli, early 30s, lean, short dark textured hair, trimmed dark beard, worn black leather car coat over a black t-shirt; calm, tired, awake eyes; low, unhurried English with an Italian accent. His face is the man in the DNA's real photos, exactly. Highest priority face.
3. @kolya — Kolya, 24, scrawny, shiny purple satin shell suit, white t-shirt, gold chains, slicked-back hair, sunglasses pushed up on his head, chews gum with his mouth open; loud, spoiled, light Russian accent.
4. @eddie — Eddie, Kolya's heavy-set friend, black leather jacket over a maroon shirt, dark trousers.
5. @tyler — Tyler, Kolya's friend, bleached spiky hair, bright Hawaiian shirt, khaki cargo shorts; laughs a lot.
6. @loc_club_underground — the basement club: low concrete ceiling, bare tungsten bulbs, the bar along the left wall, shelves of bottles behind it (no mirror), concrete stairs down from the street at the far right under one red exit sign, a packed mixed crowd. Controls architecture, crowd and light only.
7. @helmet_black — Eli's helmet: worn matte black open-face, brown leather trim, chrome snaps. Never changes colour.
8. @helmet_red — Anastasia's helmet: small matte red open-face, cream piping, chrome snaps, black leather strap. Never changes colour.
9. @Video 1 — the approved rough cut of this exact scene: match its camera, blocking, cut timing, pacing and performance. Faces come from the DNAs.

[SCENE]
Continues from the stairs. @kolya crosses the room to the bar and wants @anastasia_lc's number. She refuses him twice; he grabs her wrist; @eli_coat_v3 speaks once; @kolya takes it out on Eli's helmet and calls him outside; she warns Eli; Eli weighs it, then decides.

[START STATE]
@anastasia_lc behind the bar at her station by the taps. @eli_coat_v3 on the stool across from her, one beer in front of him, @helmet_black (the worn matte black open-face helmet with brown leather trim and chrome snaps) and @helmet_red (the small matte red open-face helmet with cream piping and chrome snaps) on the bar beside his right hand, his black leather coat on. @kolya, @eddie and @tyler are at the bottom of the stairs across the room.

[BLOCKING — screen directions]
@kolya ends up leaning on the bar at @eli_coat_v3's right elbow, on the customer side; @eddie and @tyler stand right behind @kolya. Only @anastasia_lc is behind the bar, and she stays there; @kolya, @eddie, @tyler and every customer stay on the customer side. Everything at the bar happens within arm's length of @eli_coat_v3's stool.

[ACTION + CAMERA — 10 shots, all handheld]
① (0:00–0:03) Medium from behind @anastasia_lc's shoulder across the bar: @kolya pushes through the crowd toward the bar, @eddie and @tyler behind him; he arrives at @eli_coat_v3's right elbow, leans both forearms on the bar and looks her up and down, chewing. No words yet.
HARD CUT
② (0:03–0:05.5) Medium on @kolya at the bar: "Hey. What time you finish?"
HARD CUT
③ (0:05.5–0:08) Over-the-shoulder from behind @eli_coat_v3 (his shoulder and the back of his head soft in the near frame) onto @anastasia_lc's face behind the bar: she keeps drying a glass, a beat, then: "Late."
HARD CUT
④ (0:08–0:10.5) Medium on @kolya, grinning back at @eddie and @tyler, then at her: "Give me your number."
HARD CUT
⑤ (0:10.5–0:13.5) Medium on @anastasia_lc: she turns away to the taps without answering; @kolya reaches across the bar and grabs her wrist: "I'm talking to you." She stops and looks at his hand.
HARD CUT
⑥ (0:13.5–0:16) Close medium on @eli_coat_v3, not looking up from his beer, low: "She heard you."
HARD CUT
⑦ (0:16–0:19) Medium on @kolya: he lets go of her wrist, turns to @eli_coat_v3, looks at the two helmets: "You her boyfriend?" @eli_coat_v3 drinks and says nothing.
HARD CUT
⑧ (0:19–0:22.5) Medium two-shot, low enough to see the floor: @kolya smiles and pushes @helmet_black (the worn matte black open-face helmet with brown leather trim and chrome snaps) off the bar with two fingers; it drops to the concrete floor with a hard knock and rolls a little; @helmet_red (the small matte red open-face helmet with cream piping and chrome snaps) stays on the bar. @kolya leans close to @eli_coat_v3 and tilts his head toward the back door: "Outside."
HARD CUT
⑨ (0:22.5–0:25) Over-the-shoulder from behind @eli_coat_v3 onto @anastasia_lc, low, only to him: "Eli. Not again."
HARD CUT
⑩ (0:25–0:28) Three-shot, @anastasia_lc behind the bar in the middle of the frame: @eli_coat_v3 holds still for a beat, looks at her, looks down at the helmet on the floor, breathes out once — then stands, bends, picks the black helmet up off the floor, takes the red helmet from the bar, and says to @kolya: "After you." 

[EYELINES]
① Kolya looks at Anastasia. ② Kolya looks at Anastasia, frame-left, never into the lens. ③ Anastasia looks at the glass, then at Kolya off-frame right; never into the lens. ④ Kolya looks at his friends, then at Anastasia. ⑤ Anastasia looks at the taps, then at Kolya's hand on her wrist. ⑥ Eli looks down at his beer; never into the lens. ⑦ Kolya looks at Eli, then at the helmets. ⑧ Kolya looks at Eli; Eli looks at the helmet on the floor. ⑨ Anastasia looks at Eli's eyes, past the lens, never into it. ⑩ Eli looks at Anastasia, then at the helmet, then at Kolya.

[ACTING TASK]
Kolya — WANT: her number, in front of his friends. OBSTACLE: she ignores him. TACTIC: ask, ask again, then grab; when Eli speaks, he turns the humiliation on Eli: the helmet, then the challenge.
Anastasia — WANT: no scene, finish the shift. TACTIC: one word, then nothing; a flat look at the hand on her wrist. With Eli: she knows exactly what happens next and asks him not to.
Eli — WANT: stay out of it, then end it outside, not in her bar. TACTIC: three quiet words; then patience; after her warning he weighs it for one beat and decides to go.

[DIALOGUE]
KOLYA @0:03.5: "Hey. What time you finish?"
ANASTASIA @0:06.5: "Late."
KOLYA @0:09: "Give me your number."
KOLYA @0:11.5: "I'm talking to you."
ELI @0:14.5: "She heard you."
KOLYA @0:17: "You her boyfriend?"
KOLYA @0:21: "Outside."
ANASTASIA @0:23: "Eli. Not again."
ELI @0:27: "After you."
Only these lines, exactly as written, light accents. Nobody else speaks.

[SOUND — in order]
Club bass, the crowd parting as Kolya pushes through, the wordless crowd dropping lower near them, the glass she dries, the grab, the helmet's hard knock on the concrete floor and its short roll, Eli's breath out, his stool scraping as he stands.

[PHYSICAL LOCKS]
Only the black helmet falls; the red one stays on the bar until Eli takes it. The black helmet stays black and the red helmet stays red in every shot. Eli holds both helmets at the end. Nobody touches Anastasia after Kolya lets go. No banknotes, no extra glasses.

[FORBIDDEN — this scene]
Punches in this scene; Kolya, Eddie or Tyler behind the bar; Eli speaking loudly; Eli standing before shot ⑩; Anastasia leaving the bar; extra lines.

[POSITIVE LOCKS]
1. Kolya crosses to the bar before he speaks. 2. Asked twice, refused twice; her face over Eli's shoulder. 3. The grab and "I'm talking to you." 4. "She heard you." 5. The helmet hits the floor; "Outside." 6. "Eli. Not again." 7. A beat, then Eli stands with both helmets: "After you."
AVOID: music, score hits, extras speaking words, added or changed lines, oily skin, mirrors, text, logos.
Total: 28s / 10 shots / 21:9
```

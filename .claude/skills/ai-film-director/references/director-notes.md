# Director notes: the user's corrections (read before writing any video prompt)

Each line is a correction the user gave on a real shot. Apply all of them by default, so he does
not have to repeat them. Add new ones the same day, with the film and date.

## Physical truth (stunts, props, bodies)
- **Real-world physics, not "AI soft".** A stunt fall lands on an inflatable airbag that
  compresses and springs back a little. Never a body sinking into a hole in foam, never foam
  chunks flying, never debris that would not happen on a real set. (Stunt Coordinator, 26.12)
- **A stunt performer falls the way pros fall:** backward, back first, arms spread wide from the
  jump and still spread after the landing. No head-first dive, nothing in the hands. (26.12)
- **Ask "what would really be in her hands?"** Do not give a character a prop in a moment where a
  real person would not hold it (no clipboard during a fall). Fewer props, cleaner beat. (26.12)
- **Landings are BACK FIRST:** the back and shoulder blades take the hit, chin tucked, head
  lifted; the head never strikes first (a head hit means she would not get up). Spell it out at the
  frame of contact and in the NO list. (26.12)
- **After an impact the character is clean** unless the story needs mess. (26.12)

## Props that carry the genre
- **Iconic props must look classic, as the viewer pictures them.** A film slate = two hinged sticks
  with diagonal black-and-white stripes, metal hinge, slightly worn matte black slate. Always make
  a dedicated reference image for a hero prop and tag it; tell the model to ignore the same prop
  on older sheets. (26.12)
- **Text on props is added in post, in the style of the world** (handwritten white chalk in English
  on a slate), never generated. Ask the user for the text style. (26.12)

## Sound
- **Sync sound to the action on the exact frame:** "Action!" lands on the clapper CLACK; the
  landing sound lands on the frame of contact. (26.12)
- **One impact = one sound.** Say "ONE single sound, heard once only, the bounce is silent". (26.12)
- **The user wants to HEAR key physical moments** (the landing thud). Name them as the loudest SFX.
- Plan to re-record lines that matter in post (ElevenLabs) when the model may change a word
  ("with fire" came out "with power"). Run STT on every take. (26.12)

## Camera on the punchline
- **When a character speaks or reacts, the face must be big enough to read.** A graphic wide (top
  shot) is fine to open, then push in to a close-up before the line. (26.12)
- **Off-screen voice + stay on the listener's face** is the comic engine: hold the close-up while
  the other character shouts off-screen. (26.12)
- **The reaction comes AFTER the other line ends** (tiny pause, then the eye-roll), not on a word
  in the middle. (26.12)
- **Expressions at medium strength:** clear but natural, never exaggerated or cartoonish, unless he
  asks for big. (26.12)
- Show the star properly: a medium shot, not a tiny figure in a wide. (26.12)

## Dialogue
- A deadpan hero gets a short, flat line that shows character ("Okay. What's next?"); ask the user
  for the exact wording and keep his words. (26.12)
- Retime the clip (add a second) rather than squeeze a beat. Tell him the new cost. (26.12)

## Process
- Before running, walk the user through what he will SEE and HEAR, shot by shot, second by second.
  He catches problems there for free.
- Every reference attached must be tagged and described; check old sheets for things that
  contradict the new direction (a prop, a foam mat) and override them in words.
- Quote before every paid run, including small image fixes (5 cr).
- **A stunt must look dangerous.** A fall from a low balcony onto a nearby mat reads as a "small
  jump". Make the height obvious: a tall building, the whole drop in one locked wide frame, the
  landing target small far below, a fall long enough to feel. (Stunt Coordinator, 26.12)
- **Never describe a referenced thing differently from its reference.** If @ImageN shows it, say
  "use it exactly as in @ImageN" and list its details; never add words that remove or simplify
  details ("a long empty wall" erased the windows of the referenced building). (26.12)
- **Seedance flips long single falls** (3 tries, head-down every time). Build a fall from two cuts:
  tip-back on the ledge (cut before rotation) + enter frame already flat on the back and land. (26.12)
- **No blur boxes / patches in post.** A visible blurred square looks worse than the problem it hides; fix it at generation or leave it. (26.12)
- **Check that the prop is readable from the chosen angle.** A ring filmed exactly side-on is a line: the fire hoop looked like a burning pole. Use a 3/4 angle so the circle is visible. (26.12)
- **Choreograph every stunt in exact detail** (pose, hands, direction, path, timing, what the body must not do) before running; he asked for this explicitly. It worked: no flips in clip B. (26.12)
- **Every second must be defined for every person in frame:** what moves, which hand or finger, what stays still, where they look. Whatever is not written, the model invents. Include composition, angle and camera movement per shot, to the last detail. (26.12)
- **Small actions must look real:** a key press shows the finger lift, the key travel and one click. (26.12)
- **Every character needs a reason the viewer understands at once;** if not, cut them and give the time to other scenes. (26.12)
- **Dialogue must be answered by the next picture.** After "Again, with fire!" the very next shot has to be the fire stunt. Check every line against the shot that follows it. (26.12)
- One character = one voice in the whole film. If one line is re-recorded, re-record every other line of that character in the same voice before showing the cut (user, 26.12).
- Give the exact pronunciation of every brand name in the FIRST prompt (syllables, stress, what it must not sound like), and pass the character's earlier line as a voice reference, so the native voice stays the same in every clip (user, 26.12).
- A reaction after the last line (smile, look) needs at least 1 full second of its own in the clip: Seedance lands lines late and eats the ending. End the last line by total minus 1.2 s.
- Product characters in a payoff shot stand CLOSE and in one straight line, logo fully visible (arms crossed low, below it). Small background extras kill both the gag and the branding. The gag gesture comes AFTER the line and the smile, never before. (Pentera ending, 26.12)
- Never point at one of several identical characters by number or by "his right / frame-left" in the same sentence: the model picked the wrong one and moved him first. Name him by what he touches ("the one next to Max") and give an END-FRAME still that shows who does the gesture. (Pentera D2, 26.12)

- **Crossed arms on a row of identical people give extra hands.** Use hands clasped behind the back, so no hand is in frame. Zoom into every arm of the still before animating it: the video copies the mistake. (Pentera, 26.12)
- **A gesture by a background person needs both arms planned.** If it does not add to the story, drop it: a still row plus one line and a smile was the stronger ending. (Pentera, 26.12)
- **The payoff must be clear in one second and prove the product's own promise.** "A button is slightly bluer" did not read as a joke or as app testing. Pay off something the film set up (Payment is flagged, fixed, then a real payment works). (Pentera Go for Launch, 27.12)
- **Never attach a faulty still as a reference for its own fix:** the model copies the mistake (front door open twice). Go back to the clean source, or change the angle so the mistake is impossible. (Birthday video, 27.12)

## Go for Launch, clips D, E, B (27.12.2026)
- Character sheet on a plain backdrop leaks into close-ups: the model may keep the grey studio wall. Describe the background again inside EVERY close-up shot and add "not a studio backdrop".
- When a line comes from off camera, the person in frame tends to mouth it. Write "lips pressed closed until the voice has finished" in that shot, and keep a spare closed-mouth beat for the edit.
- Exact camera roll or end pose: first/last frame with a composited end frame works on the first try.
- Never slow clouds or smoke with motion interpolation, it tears; repeat clean frames instead.
- Cause before effect: news first, then the reaction. Before approving a timeline, ask of every reaction "how do they know?" (the room celebrated before Hal announced the payment).
- Hand on the chest reads as an anthem or ceremony. For someone waiting for news: fingers on the headset, listening; for a serious man's joy: a small fist and a breath out.
- **A flat poster or logo pasted in the sky looks stuck on (Roni birthday, 27.12.2026).** Brand images go on a real surface in the scene (window, sign, screen) with its light and perspective, or stay out. Keep skies clean for the fireworks and the title.
- **A metaphor must be said out loud once, in plain words (Go for Launch, 28.12.2026).** "Every update is a launch" was too abstract; the maker himself did not connect the rocket to the coffee. Name the thing on the first picture ("This is your app update."), then close the pair on the payoff ("And this is you, buying coffee.").
- Big or heavy objects (rocket, car, ship): say in the prompt what carries the weight and show the contact points, with contact shadows. Without it the object floats (Pentera rocket, 28.12). Check a real reference first.
- **Holding a breath is not puffed cheeks (Le Général "18", 28.12).** Real air goes to the lungs: chest and shoulders rise, lips close, cheeks stay normal; under water a few bubbles leave the nose. Write it in the prompt and add "no puffed cheeks".
- **A swimmer, runner or car must visibly ADVANCE through the world (Le Général "18", 28.12).** The same framing in the first and last frame made him swim in place. Give fixed landmarks that he passes (rock, seagrass, wall, tile lines), use a side three-quarter tracking camera, make the end frame a different place on the route, and let the normal movement run for a few seconds BEFORE any transformation starts.
- **Default workflow (user, 28.12): character sheets and clean location images FIRST, then elements video.** Give the model the character and the location as tagged references and describe the action in the prompt. Do not lock a shot with start and end frames unless he asks: it freezes the movement.

- **Hebrew words with two readings need niqqud in the first prompt** (user, 28.12.2026, "18"): Omni read תספרי as "tesapri" (tell) instead of תִּסְפְּרִי "tisperi" (count). STT cannot catch this, because both are spelled the same. Before every Hebrew speech run, look for such words, write them with niqqud, and add a phonetic line with the stressed syllable.
- **Niqqud in an Omni prompt can come back as a burned subtitle** even with "NO subtitles" (28.12.2026). Rescue: keep the clean picture and use only the new audio when the word has the same length. Check pronunciation by running STT with a Latin-script language (ita): it writes the sounds, so a wrong vowel shows.
- **Check Hebrew stress (milra / mil'el), not only the vowels** (user, 28.12.2026). STT and level measurements do not settle it. For a one-word line, play the user several takes and let him choose BEFORE paying for the video; or prefer a two-word line that is hard to mispronounce.
- **Omni drops items from a long spoken list** (14 numbers in 11 s: 5 were skipped, Le Général "18", 28.12.2026). Max 5-6 list items per clip. A reference VIDEO of a child failed twice at the provider; character sheet + location image with the same voice description gave the same voice.

## Narration for ads: no breaths, no whisper (28.12, "18")
"Very emotional" from the user does NOT mean soft/breathy tags. `[softly] [gentle inhale] [relieved]` plus long pauses on eleven_v4 sounded like moaning and was rejected. For a brand line use a confident, warm commercial read: one tag `[confident, warm, premium commercial voice-over]`, stability about 0.75, normal pace (about 6.5 s for 12 words), pauses under 0.7 s. The emotion comes from the picture and the music.
- **Cloth and hands: define the physics and it works first time ("18" towel, 28.12, "יצא מעולה").** What worked: towel size and weight, start position, palms flat on the OUTSIDE, stroke length in cm and count, which edge is pinched and where it goes, what the hands never do, and a cut hidden on full-frame fabric. File: productions/le-general-2027/prompt-18-kitchen.txt.
- **Check arm reach before writing a hug.** One arm cannot go around two people sitting side by side: the hugger sits in the middle, one arm for each (user, 28.12).

- **Eating on camera (28.12.2026):** a whole strawberry with its leaves went into the mouth. Write the bite in the prompt: "she bites off the lower half; the green leaves and the rest stay in the girl's fingers". Or cut away at the bite.
- **Music under narration (28.12.2026):** measure the song second by second in the final file (a filter can drop it silently). It goes down about 9 dB just before the narrator speaks and up again when the line ends.

- 29.12 (Le General 18): a small detail on a face (sand, a scratch, a tear) must be checked at phone size (about 390 px wide), not only zoomed in. If it cannot be seen there, make it bigger. In the prompt ask for "scattered fine beige sand grains", never "a patch of sand": the model paints a white plaster.
- 29.12: Gemini Omni ignores word stress written in capitals. Record once and move the stress with productions/le-general-2027/stress-18.py (free).
- 29.12: "her father stands just outside the frame" made Omni put an elbow and a white shirt on the frame edge. Write "nobody else is visible, not even an arm or cloth at the edge of the frame".
- 29.12: a still with the detail already in it (sand on the cheek and forehead) as @Image1 kept that detail stable through the whole speaking shot; words alone did not.
- 29.12: niqqud + a syllable table give the right vowels and words, but Omni still puts the stress where it wants (תספרי came out tis-pe-RI). Always measure, then fix with PSOLA; keep the edit gentle and run STT after it, a strong edit blurs the word.
- 29.12 (user): the shortened stress edit of תספרי sounded "distorted and cut off". Never shorten a syllable to move the stress; raise the pitch and level of the stressed one, lengthen it, and flatten the rest. Send the untouched take next to the edits.
- 29.12: engines (Omni, eleven_v4) always say תספרי with the stress at the end, whatever the spelling, niqqud or instruction. If the user wants another stress and one try fails, propose a line without that word instead of a third edit.
- 29.12: run the word check on a preview BEFORE sending it, never in the same step (a silent dad was sent).

- 29.12 lip-sync skill, `takes.mjs quiet`: it removed the final T of "babayit" and the final K of "chibuk" as "clicks". Hebrew words that end in a stop (ת, ק, ט, פ) lose their ending. Do not use `quiet` on them; check every removed time against the word ends first.
- 29.12 Happy Wan + recorded voice: correct words and lips, but its own timing. Do not lay the clean voice at the original time: find the shift per phrase (spectral match, both phrases separately), move the voice, then compare again. Hands "low at the bottom of the frame" get cut by the edge: ask for hands fully in or fully out of frame.
- 29.12 (user, Pentera): "every time the same narrator lines, why?" Before writing narration for another film of the same brand, list the lines of the earlier films and ban them. Prefer a new storyteller (a character in the film) over a narrator who explains.
- 29.12 (The Squirrel): a change to a prop that is not in its reference sheet (a round hole in the box) came out as a flat black disc over the latch and label. Put the changed state in the prop sheet, or build the gag from parts the prop already has (lid, latch, hinge: these worked first time).
- 29.12 (The Squirrel): a comparison in one shot ("the lid rests on his head like a flat hat") became a real hat in the NEXT shot. No similes with objects in video prompts; describe only what is there, and in the next shot state "bare head, both ears visible, table empty".

## Lessons from "The Squirrel" (29.12.2026)
- Double door: only ONE leaf has a handle and a latch. Write it in the location sheet and the prompt ("handle on the left leaf only; the right leaf is plain wood").
- A door needs someone to open it. If the character's hands are full, start the shot with the door already open.
- Discovery gag: the object must be completely hidden at the start ("nothing on the table; it is seen only after the lift").
- A speaking shot gets its own clip: in a mixed clip the model may move the line to another shot.

- 30.12 (duel): a bullet filmed from straight behind is a round disc, so the model drew a cannonball. Film a bullet from the side or three-quarter front so the nose shape is seen, give it its own reference sheet, and state its size against the frame. Also: a location picture with a poster in the foreground puts the poster in every shot; make a clean version of the street for shots where it must be hidden.
- 30.12 (duel, user): a tense close-up must say what the eyelids do for the whole shot ("stay open in every frame, narrow slowly, stop before closing"), or the actor blinks and looks relaxed. Give the body tension too (shoulders, neck tendons, jaw muscle) and one slow physical detail to watch, such as a drop of sweat from the temple down the cheek; frame wide enough to hold its whole path.
- 30.12 (duel, user): fast cuts in a short film, "people lose interest otherwise": in a tension opening most shots are 0.4-0.9 s, each cut on a sound; only one face stays over a second. The model drops the last or a middle shot when a 4-5 s clip has many: at most two or three shots per clip, and a missing shot can often be told with sound alone.
- 30.12 (duel, user): sweat under the inner corner of an eye reads as a tear: only one character gets the sweat, and at the temple. People lying down who "slide back out of frame" look pulled by a rope: have them duck their heads behind the edge or roll aside, pushing with their own arms.
- 30.12 (duel, user): a slam is ONE short sharp hit placed on the frame where the thing closes: no creak before, no echo hits after, no heartbeat right behind it. A heartbeat bed is slow and quiet (about 1.1-1.2 s between beats) and starts only after the previous sound has ended.
- 30.12 (duel): "three-quarter view, fires to the right" gave an arm raised into the sky. For a gunshot write "forearm and barrel horizontal, parallel to the ground, muzzle at the height of the other man's chest", and prefer a close-up of the gun for the shot itself. "Blue-grey lead" comes out bright blue: write "dark grey lead".
- 30.12 (duel, user): fast cuts before the shots, but the one spectacular slow-motion moment (two bullets passing) must be held longer, about 2 s; it builds the tension.
- 30.12 (duel): a bullet passing a hat in "extreme slow motion" rolls on the brim like a ball, and "eyelids half closed" becomes closed eyes. Write "eyes open and narrow in every frame" and let the bullet cross in 0.3 s at speed, with slow motion only after the hole is torn. Free rescue: average 6 frames into 1 for motion blur, and paste the open-eye band from an earlier frame.
- 30.12 (duel, user): a bullet through an object needs the exact entry point, exit point and line of flight ("into the front of the crown, two fingers above the band, out at the back, hidden inside in between") and a pure side view. A frontal view makes it slide across the surface.
- 30.12 (duel, user): the reference image of an impact must show the moment BEFORE it, with the object still whole; the damage is written in the video prompt in order: whole, touch, goes in, only then the hole.
- ElevenLabs music allows only 2 requests at once (speech and SFX allow 3): run them in pairs.
- 30.12 (duel): an orbit around flying bullets works in one Seedance clip when the arc is about 130 degrees on ONE side of the line, with a different landmark at each end (old man, young man) and a side-view still as the exact middle of the shot.
- 30.12 (user): when he picks a song, it runs under the WHOLE film from the first second to the last, with the volume riding up and down; not only on one part. Choose the start point so the sung lines land on their pictures.
- 30.12 (user): the film ends exactly with the picture: no black seconds under the last note. Slow motion is made in ONE interpolation pass with an eased speed curve (end speed = 1/8 so every step is equal); joining two speeds shows as a jump. Measure frame-to-frame difference before sending.
- 31.12 (user, from The Bullet's numbers: 3,312 views, 0 comments): a closed story gives people nothing to say. When comments are the goal, the film ends on an open decision that only the comments can close: two sides that are both right, one word to answer, cut BEFORE the result. The question is in the picture, and the caption repeats it.
- 31.12 (The Bullet 2): "his left hand / his right hand" in an image prompt came out swapped. Say it by picture side too ("the gun side, the LEFT SIDE OF THE PICTURE") and tie each arm to an object: fixed on the first retake.
- 31.12 (user, The Bullet 2): before writing an action check who can see it and why it happens: a man cannot look at a window behind him, raised hands need a sound he heard, a hat on the chest is invisible from behind.
- 31.12 (user, The Bullet 2): never draw damage (hole, burn, tear) with code: it looks pasted. Take it from a real or generated picture of the same prop and blend by the ratio to the cloth colour, or let the image model make it.
- 31.12 (user, The Bullet 2): a gun must point at its target from EVERY angle, also in the wide shot. Fix one map before the first picture (who stands where, one aiming line) and write in each prompt where the muzzle points and what is at the end of the line.
- 31.12 (The Bullet 2, clip A): a start picture that already shows the RESULT (barrels out) makes the clip start there; for "it comes out" send the picture of the moment BEFORE. A sight that must climb: when the gun is still, move the background down behind a gun mask, free. "Eyes narrow" often returns as a full blink: check each frame, cut the closed ones.
- 31.12 (user, The Bullet 2): a picture I retouched by pasting makes a pasted looking video: the model copies the flaw. A gun coming out of a window alone looks fake; show the person who holds it. Reference pictures for video are made in one generation, not composited.
- 31.12 (user, The Bullet 2): before a picture that starts an action, check that the clothes allow the action in one move: a coat that must be swept aside has no closed button. A reveal is full body with a locked camera when he asks for it, the movement of the man is the reveal, not the camera.
- 31.12 (The Bullet 2): Seedance starts a described action early. When a stillness must come before an action, write "his hands do not move until X s" with the start time, and keep a retime plan: 96 fps interpolation, then slow the still part and trim the tail.
- 31.12 (The Bullet 2, user): before planting a prop in a place the audience has already seen, check the earlier film: if that place was shown empty, the prop appears from nowhere. Plant it where nobody has looked yet.
- 31.12: paper that unfolds: one hinge only per shot. Hide the other folds in the cut, and give a picture of the half folded state and one of the open state.
- 31.12 (The Bullet 2): when two shots of one clip share a prop in different sizes (folded packet / half folded sheet), the model leaked the second reference into the first shot as an extra object. With a locked camera this is fixable free (clean plate from a later frame), so lock the camera on prop shots and check every frame of the exit.
- 31.12 (The Bullet 2, user): when a small prop action looks unnatural (paper leaving a pocket, unfolding), do not repair it: show it before, cut, show it after. The viewer fills the gap. Plan it this way from the start and save the clip.
- 31.12 (The Bullet 2): asking an image edit to raise the gun also blew the man up to twice his size. When a figure must look bigger, crop the approved frame first (everything grows together), then edit the crop, with "head no bigger than <object in frame>". Measure the figure against the old frame before showing it.
- 31.12 (The Bullet 2, user caught it, I did not): check that straight things ARE straight (gun barrels, poles, walls): lay a ruler from end to end on every image. A barrel seen from behind has two straight edge lines. In video prompts: "the barrels are perfectly straight steel tubes and stay rigid".
- 31.12 (The Bullet 2, user): a part 2 must stand alone: 1-1.5 s recap of part 1 in faded colour, "PART 2", and one line that says who the new person is. The last text asks for the action in words ("Comment"). Foley with no clear source reads as noise: if the viewer cannot point at what makes the sound, leave it out. Check every bed for a constant hum (spectrum) before looping it.
- 31.12 (user): a song that returns after silence must not jump: swell it in over 1.5-2 s before the cut, and keep it clearly under the level of the hook.
- 31.12 (user): a heartbeat may not run through the whole film. Give it a stop (another sound takes over) and bring it back only for the peak.
- 2.1.2027 (user): a location picture for video needs room to move and every part the action uses: a room with no door cannot be entered, "if the model has to guess it is a catastrophe". Make the wide view first, approve the size, then the side, the reverse (with the door) and the close view from it, and only then the video.
- 2.1.2027: a door with a glass strip: the model put the actor's hand THROUGH the door onto our side's handle. Start the shot with the door already half open and his hand on the door edge, and check the first 10 frames. Write "bare fingers, no ring, no jewellery": the model adds a wedding ring by itself.
- 2.1.2027 (user): do not linger on a man looking at the prop he is about to take: he walks in, then cut straight to the action.
- 2.1.2027: Hebrew SINGING on Seedance 2.6 works in one take: isolated vocal inside a black video (@Video1 = sound carrier, same length as the shot) + Latin syllables with times + mouth shapes. Voice timing came back within 20-60 ms, M/B lips closed on time. Cost 60 cr/s (the black video is billed too). Passing the last frame of the previous shot as a look reference made the new shot start almost identically, so the two joined into one continuous take with a short optical-flow morph.
- 2.1.2027: Seedance 2.6 put a wedding ring on the actor again even with "no ring" in the prompt. Frame the hand out, or plan a free clean-up: track the ring as a line per frame and fill it by interpolating the skin from both sides of it along the finger, covering its shadow too (better than inpainting).
- 2.1.2027 (user): when a cutaway illustrates a lyric, time the action to the word (the phone touches the ear exactly when the sung quote starts) and add NO sound effect over the vocal. A ringing phone is shown by light only.

- **Small body "acting" reads as odd (2.1.2027).** A visible deep breath that lifts the shoulders from behind, and a trembling hand, were both rejected, even though the lyric said "trembling hands". Do not illustrate a word literally with the body. Show it with stillness: a hand that stops for a moment before the handle. Ask for "shoulders stay low and still" in shots from behind.

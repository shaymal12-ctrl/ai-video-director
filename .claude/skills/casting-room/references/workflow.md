# Our workflow: Soul first, then other engines

This is the order that gave us the most real-looking people and still kept them the same from shot to shot. Use it for a photorealistic film, series or ad, unless the user has another way. Every arrow is a change of engine.

**1. Create in Soul.** People in Soul V2 or Soul Cinema, places in Soul Location, ordinary objects in Soul V2. Each one alone, from text, several options. Choose with the voting page.

**→ 2. Lock with an editing model.** Nano Banana or GPT Image makes the character sheet from the chosen Soul photo. The Soul photo is the **only** reference. We once attached an older sheet of another actor "only for the clothes", and the face moved towards that actor. For a lead, run the hard-angles test from step 8 of the main file here, before you build frames.

**→ 3. Build the frame.** Two ways:

- **Assemble:** give the editing model one picture for each part (the sheet, the empty place, the object), and say what each one is for. Best when the exact person, place and object must all stay.
- **Hybrid:** let Soul make the whole frame from text, for its light and grain. Then the editing model changes only what must be exact: the face, the product, the costume. "Change only the car. Everything else stays." Best when the look matters most.

**→ 4. Move it.** Seedance 2.5 in `480p-draft`. Start with one short shot and few references. One of our tests had four shots and seven mixed references in one 15-second prompt, and it came out inconsistent.

**→ 5. The next shots learn from the approved video.** From the second shot, attach up to 15 seconds of video that is already approved, as well as the sheet. It carries the light, the camera style, the people and their voices better than any description. Say in the prompt what to take from it.

**→ 6. Finish.** Only an approved draft goes to high quality. On Kolbo a Seedance 2.5 draft can be turned into 1080p within seven days, and it keeps the same take.

## Which way to go at step 3

| What matters most | Way |
|---|---|
| A returning character | Assemble |
| A real product or a car | Hybrid or assemble, always with the maker's real photos |
| One beautiful picture, no continuity | Soul alone |
| Readable text or a logo | GPT Image for the last edit |
| A shot for a clip that already exists | Skip stills. Use video and frames from the clip as references |

## Before every expensive step

Show the user what goes in: which picture defines what, the prompt, the price. Then wait for a yes.

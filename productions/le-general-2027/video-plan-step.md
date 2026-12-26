# צעד ראשון: video plan v1 (19 Dec 2026)

Model: Happy Wan image-to-video (`happy-wan-image-to-video`). Draft at 480p (8 credits/s). Kolbo lists it as the first choice for people and acting.
Fallback: Seedance 2.5 at 480p (about 23 credits/s), only for 07 or 08, and only if Happy Wan misses the staging.
Workflow: one run at a time. Show each take before the next run. Upscale only the approved takes.
Every prompt ends with: "No music. No text, no logos." Happy Wan adds music on its own unless told not to. All sound is made in the edit.
Balance at planning: 3,970.8 credits.

## Shots

| # | Start frame | Length | Model | Credits | Content |
|---|---|---|---|---|---|
| 03 | 03_base_phone.jpg | 5 s | Happy Wan 480p | 40 | Base at night, his face lit by the phone. "יום 74" caption in the edit |
| 02 | H/02_phone_video.png | 5 s | Happy Wan 480p | 40 | Phone footage: two steps, she sits down, laughs |
| 04 | H/04_terrace_sunset.png | 3 s | Happy Wan 480p | 24 | Empty terrace, slow push. Arrival of the transition from the screen |
| 05 | H/05_boots.png | 3 s | Happy Wan 480p | 24 | Boots step onto the stone, the bag drops |
| 06 | H/06_mom_baby.png | 5 s | Happy Wan 480p | 40 | Mom sees him, whispers into the baby's ear |
| 07 | H/07_ots.png | 6 s | Happy Wan 480p | 48 | Behind dad: she walks to him, the camera follows her |
| 07R | H/07_reverse.jpg | 4 s | Happy Wan 480p | 32 | Reverse: push in on his smile (fixed in the prompt) |
| 08 | H/08_catch.jpg | 6 s | Happy Wan 480p | 48 | The lift, hair grab, mom joins |
| 09 | H/09_text_bg.jpg | 4 s | Happy Wan 480p | 32 | Background for the text |
| 10 | (edit) | 4 s | free | 0 | End card: logo, legeneral.co.il, legal line |

Film length: about 45 s. First pass total: **328 credits**.

### The 03 → 02 → 04 transition (free, in the edit)
02 plays inside the phone screen of 03. The camera then pushes into the screen (scale in ffmpeg), and on a bright frame it cuts to 04.
04 is the same terrace as 02, but at sunset: the place stays the same and the time jumps.

## Prompts

**03 base (5 s)**
Night inside an army tent, the only light is the blue glow of the cracked phone in his hands. Very slow handheld push-in toward his face. ACTING TASK: he is watching his daughter's first steps; he presses his lips together to hide a smile from the sleeping soldiers around him, glances once to the side to check nobody sees, then drags his thumb back across the screen to watch it again. No dialogue, lips closed. Other soldiers stay asleep, motionless. No music. No text, no logos.

**02 phone video (5 s)**
Amateur smartphone footage held by the mother, kneeling, handheld with small shakes and a slight tilt. The baby girl wobbles toward the lens with her arms up for balance: one step, a second step, then she sits down hard on her bottom on the stone tiles, bursts out laughing, looks up at the phone and opens and closes her little hand in a clumsy wave. The mother's hand stays reaching toward her in the lower corner. Bright midday light, the jacuzzi water sparkles behind her. Natural baby proportions and gait, no extra limbs. No music. No text, no UI, no logos.

**04 empty terrace (3 s)**
Static wide shot of the empty terrace at sunset, a very slow dolly-in toward the railing. The jacuzzi water ripples slightly, the sun shimmers on the sea, the olive tree leaves move in a light breeze. No people. Architecture stays exactly the same. No music. No text, no logos.

**05 boots (3 s)**
Camera on the floor, static. The dusty boot finishes its step and lands on the warm stone; the second boot steps past toward the terrace; the duffel bag slumps over and settles, dust drifting in the low sunbeam. Long shadows. Only legs, no faces. No music. No text, no logos.

**06 mom and baby (5 s)**
Handheld medium shot. The mother is kneeling by the railing, holding the baby who stands between her hands. ACTING TASK for the mother: she looks up past the camera and sees someone arriving; her breath catches, her hand goes to her lips, then she leans in and whispers into the baby's ear, her mouth hidden behind the baby's head. ACTING TASK for the baby: she turns her head toward where mom is looking. Sunset behind them. No music. No text, no logos.
(Line "תראי מי בא." from ElevenLabs in the edit, a whisper. Her mouth is hidden, so no lip sync is needed.)

**07 walk, behind dad (6 s)**
Over-the-shoulder from behind the kneeling father: his back and shoulder fill the left of the frame, out of focus. The camera slowly moves forward and slightly lower along his shoulder. The baby girl lets go of her mother's hands and toddles toward him across the stone, about two meters, three or four unsteady steps, arms raised, the low sun and the sea behind her. She looks straight at his face the whole time, and he keeps looking at her. On the last step she tips forward and falls into his open hands. The mother stays kneeling far behind, hands at her mouth. Natural baby gait, no extra limbs, the baby keeps the same face and pink outfit. No music. No text, no logos.

**07R reverse, dad's smile (4 s), with the fix**
Slow handheld push-in from medium to a close-up on the father's face, so that the background behind his head gets tighter and the woman in the background leaves the frame within the first second (she must not appear behind him, the mother is behind the baby). Warm sunset light from the camera side falls on his face and turns more golden and orange during the shot; the sky behind him warms to late sunset. The baby's head and hand stay soft in the foreground. ACTING TASK: as she comes to him his smile breaks wide, his eyes crease and fill, he laughs silently through his nose, his hands stay low and open, not grabbing early. No dialogue. No music. No text, no logos.
(In the edit: warm grade on the sky, and a crop if one frame of mom is still left.)

**08 catch (6 s)**
Medium handheld at chest height. The father holds the baby up at his face; she pulls his curls with both fists, he pushes his forehead into her tummy and laughs; the mother wraps her arm around him and leans her head on his shoulder. Small natural movements, a slight sway, the camera drifts a little to the side. The sun sinks into the sea behind them. Natural hands, no extra fingers. No music. No text, no logos.
(Baby laugh: ElevenLabs SFX.)

**09 text background (4 s)**
Locked-off, almost still. The afterglow fades slowly, the jacuzzi lights glow, the first city lights flicker on below. No people. No music. No text, no logos.

## Sound (ElevenLabs, the user's plan, no Kolbo credits)
- Base: generator hum, a distant radio. Phone: thin phone audio, a laugh, mom off screen: "תגידי שלום לאבא!".
- Home: sea, breeze, a door. Bare feet on stone. Whisper "תראי מי בא.". Baby laugh.
- Music: a piano from the walk onward, swelling into the catch. Source to be decided (Kolbo music or the user's ElevenLabs).
- End card VO: the line to be decided with the user.

## Background sound per shot (approx. times)
| # | Time | Room tone | Spot sounds |
|---|---|---|---|
| 03 | 0-5 | Tent at night: generator hum, wind on the canvas, crickets, a far-off radio | A soldier breathing in his sleep, a sleeping bag zipper, thumb on glass |
| 02 | 5-10 | Thin, compressed phone audio, a little wind on the mic | Mom off screen, laughing: "תגידי שלום לאבא!", bare feet slapping stone, a soft thud as she sits, baby giggle |
| 03→04 | 10-11 | The generator and phone audio drop out into a short "whoosh" | Low air swell |
| 04 | 11-14 | Terrace: soft sea far below, a light breeze, jacuzzi water bubbling | Distant gulls, faint city hum |
| 05 | 14-17 | Same terrace | Glass door slides, boot on stone x2, heavy bag thump, buckle rattle |
| 06 | 17-22 | Same terrace, quieter | Mom's breath catches, whisper "תראי מי בא.", baby "אה?" |
| 07 | 22-28 | Terrace, the sea lower; piano enters | Small bare steps on stone, baby breathing and babbling "בָּה... בָּה", his breath as she nears |
| 07R | 28-32 | Piano | His silent laugh through the nose, cloth rustle |
| 08 | 32-38 | Piano swells, sea | Baby squeal-laugh, his laugh, mom sniffling and laughing, a kiss |
| 09 | 38-42 | Music only, sea very faint | None |
| 10 | 42-46 | Music ending | Brand VO (line to be decided) |

## Budget
| Item | Credits |
|---|---|
| First pass, 9 clips (Happy Wan 480p) | 328 |
| Retake reserve (about 30%) | 100 |
| Upscale to 1080p of the approved takes (estimate; exact price checked before) | about 70–100 |
| **Total** | **about 500–530** |
| Optional: Seedance 2.5 for 07 and/or 08 if Happy Wan misses the staging | +138 per 6 s shot |

Balance after: about 3,440.

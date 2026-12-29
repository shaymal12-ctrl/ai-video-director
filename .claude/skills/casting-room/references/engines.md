# Which engine for which step

What we saw in our own castings, October to December 2026. Prices are Kolbo credits at 24 December 2026. Models and prices change every month, so check the current list if you can. If you can't, name the model and say that the price is from that date. If the user works on another platform, look for the same model there.

| Step | Use | What we saw |
|---|---|---|
| Casting photo from text | **Higgsfield Soul V2** (2.1) or **Soul Cinema** (4) | The most natural people, like somebody really took the photo. Soul Cinema gives more of a film look. Cheap enough for six candidates and a second round. |
| The same, when Soul isn't available | GPT Image 2.6, Nano Banana | Also realistic, a little more posed. |
| **Keep a face from a picture** | **Nano Banana 3 edit** (11 at 2K) or Nano Banana 2.1 edit | Same woman in a new place, new clothes and new light, three out of three. Also hair-only changes. |
| Keep a face, and there is text or a product in the frame | **GPT Image 2.6 Sunburst edit** (about 12 to 17) | Kept the face and wrote clean text. An older version, GPT Image 2, made half-closed eyes heavier, so choose a photo with open eyes. |
| Character sheet | Nano Banana edit from the chosen photo | Front, three quarters, profile, full body and back, all the same woman. |
| Hard-angles test | Nano Banana 3 edit (about 12 a still at 2K), then GPT Image edit if it fails | Two rounds, one woman. Round one came out too soft. With the stronger prompts the light was hard, though not black, and she kept her face in all three. One still came back with a white border: crop it. Not tested: the "only the light" prompt, and the head turn in video. |
| A face for dozens of pictures | **Soul ID, trained inside Higgsfield** | Trained on 13 to 20 pictures of one face. Kept it in most of six hard scenes; glasses disappeared in profile and at night. |
| Screen test in motion | **Seedance 2.5**, `480p-draft` (about 23 a second) | Followed three timed actions and kept the face. A draft is enough to choose an actor. |
| One performance, another candidate | **Seedance 2.5 video edit**, `480p-draft` | About 28 a second. Another woman did the same three actions at the same seconds, in the same clothes and light, and kept her own face. |
| Empty places | **Higgsfield Soul Location** (4) | Four really different garages from four descriptions. Text only, takes no references. |
| Ordinary objects | **Soul V2** (2.1) | Real, used, worn. For an exact product use the maker's photos and an editing model. |
| Animals and vehicles | **Soul V2** (2.1), then an editing model for the sheet | Not tested by us as a casting round yet. Make one picture first and look at it. |
| Person, place and object in one frame | **Nano Banana 3 edit** (12) | One picture for each part. The same woman, the same tiled garage and the same dented tin, on the first try. |
| Voices | ElevenLabs, or a voice designer inside the platform | Same two lines for every voice. |

## The mistake that costs the most

**Soul models do not keep a face from a reference picture.** On Kolbo we tried it with Soul V2 and Soul Cinema, in three projects, and got a different person every time. In the last test the reference was a woman with long black hair and a grey streak, and the result was a woman with cropped hair and another skin tone. The picture is only a hint about style there.

So: **Soul creates the person. An editing model keeps the person.** Never swap the two. A trained Soul ID inside Higgsfield is the exception.

## Words that Soul takes literally

| You write | You may get | Write instead |
|---|---|---|
| burly, stocky | a very heavy person | athletic, medium build, strong shoulders, narrow waist |
| uneven teeth | an open mouth and a grimace | "mouth closed", and choose another feature |
| scar | a fresh wound | nothing, or "an old, pale, healed scar" |
| breathtaking, movie star | jewellery, make-up, one shiny model face | one ordinary trait |
| something outside the frame ("knocks on the door") | the thing itself appears | leave it out |
| no origin or skin tone | the model chooses | always say it |

## Video engines: small things that ruin a test

- Say the picture shape. Our 4:5 still came back as a wide 16:9 video, and the hoodie in her hand was cut out of the frame.
- One face speaks in each shot. With two faces, the lines may go to the wrong mouth.
- Never write about light in the eyes. "Catchlight" gave us glowing eyes.
- Write that nobody looks into the camera.
- A reference with text, logos or interface gets copied. Use clean ones.
- A face that is small in a wide shot goes soft. Fix it on an enlarged crop of the face and put it back; editing the whole picture hardly changes it.
- Skin enhancers can change the face. Don't use them on a cast character.

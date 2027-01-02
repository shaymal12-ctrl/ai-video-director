# Casting from a picture or a video

First find out what the picture is **for**. People say "here is a reference" and mean four different things. If the message doesn't make it clear, ask this one question: "Should it be this same person, or only this type?"

| The user means | Route |
|---|---|
| "This is the character. Keep them." | A. Same person |
| "Somebody like this." | B. Only the type |
| "This one, but with short hair / older." | C. One change |
| "I need her son / her sister." | D. Family |

**Rights first.** A real person: only the user, or somebody who agreed. A photo of an actor, a celebrity or a stranger can only go to route B, without the picture and without the name. A clip from a film or series belongs to its owner, and some engines block it.

## A. Same person

1. Choose the picture: face large and sharp, eyes open, nothing covering it, soft light. For a real person use three **separate** photos: front, three quarters left, three quarters right. A collage brings its own background along.
2. Use an editing model that keeps faces (`engines.md`), never a Soul reference.
3. Describe only what is new: place, clothes, light, action. Don't describe the face again. Your words compete with the picture.
4. Make the character sheet, and compare it with the original side by side: nose, distance between the eyes, hairline, ears.
5. Then the screen test. You can still cast against them: put two new candidates from text next to this person. Sometimes the first face isn't the best one.

## B. Only the type

1. Look at the picture and write two short lists. **Taking:** age, energy, style of hair, class, how they hold themselves. **Not taking:** the exact face, name, tattoos, birthmarks, clothes with a logo.
2. Show the lists in two lines, so the user can correct you.
3. Turn "taking" into the role brief and cast six different people from text.
4. **Don't attach the picture** to the casting prompts. An editing model will copy the person, and other models will copy the clothes and the light.

## C. One change

One change in each round, with an editing model:

```
The exact same person as in the attached photo: same face, eyes, nose, lips, skin and build. Change only [the hair: a short bob to the jaw, same colour]. The same clothes, wall, light, frame and expression. Real photograph.
```

If the first result is wrong, say what it is **not**: "a hanging ponytail, NOT a bun".

## D. Family

An editing model, with the parent or sibling attached. Say that this is a new person, and divide the features: two that are shared, three that are different.

```
Casting photo of a new person: the [age]-year-old [son] of the [woman] in the attached photo. [He] is not [her] and not a copy of [her] face. [He] has [her thick eyebrows and her nose shape], but [a rounder face, lighter eyes, short messy brown hair, a slim build]. Plain dark grey t-shirt, the same wall and light, calm neutral expression, mouth closed. Natural skin with visible pores. Framed from the waist up. Real photograph. No text.
```

## From a video

You can't watch a video or hear it. You can look at frames:

```
python scripts/video_frames.py clip.mp4 --out frames
```

It saves the sharpest frames with their times in the names, and one overview picture, `overview.jpg`. Add `--count 20` for more. It needs Pillow and ffmpeg. If you can't run it, or the video can't be uploaded, ask the user for three screenshots: front, three quarters, profile.

**1. Keep the person from the video.** Choose three frames: front, three quarters, profile. If an angle never appears, use the sharpest frames you have, say which angle is missing, and check it carefully on the sheet, because the model invents it. Crop to head and shoulders. Then route A with all three pictures attached. Good for a character you made earlier and never made a sheet for.

**2. Only the type.** Look at the overview and describe what makes this person interesting **in motion**: slow or fast, still hands or busy ones, looks away or stares. Ask the user what the voice is like. Then route B.

**3. One performance, all the finalists.** The fairest screen test: every candidate does exactly the same thing at the same second, so you choose the face and not the lucky take.

- Source: a good screen test of one candidate. The user can also act the moment in front of a phone (we tested only the first way). 4 to 10 seconds, one shot, one person, locked camera.
- An engine that edits video from a reference, such as Seedance 2.5 video edit, at the lowest draft resolution. Video attached as the source, the casting photo as the image.

```
Replace only the person. The [woman] in @Video1 becomes the [woman] in @Image1: [her] face, [hair in a few words] and [build in a few words] come from @Image1. [She] performs exactly the same actions as in @Video1, with the same timing: [list the actions in order]. Everything else stays exactly as in @Video1: the clothes, the objects, the place, the light, the framing and the camera. Do not copy the grey wall or the t-shirt from @Image1. No text.
```

**4. A new actor for a scene that already exists.** Take one real frame of the scene and put each finalist into it with an editing model. Vote on those pictures, because now the light and the partner are the real ones. After the choice, use the prompt above on the whole clip.

In our test this worked on the first try. One thing leaked: the t-shirt from the casting photo showed under the overalls, although the prompt said not to copy it. If clothes matter, attach a photo of the person already in costume.

After every result check the face at the start, the middle and the end. Faces slip when the head turns away or something covers it.

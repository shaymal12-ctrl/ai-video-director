# Prompt templates

## Casting photo (step 2)

For a model that creates realistic people, such as Higgsfield Soul V2. Shape 3:4. Replace only the brackets, and keep the rest identical for the whole round.

```
Casting photo of a [origin or skin tone] [woman or man] aged [exact age] with a [face shape] face, [two or three features], [hair colour, length, texture], [build], wearing a plain dark grey t-shirt, standing against a plain light grey wall, looking into the camera with a calm neutral expression, mouth closed. Soft daylight from the left is the only light. A real, slightly asymmetrical face, natural skin with visible pores[, one ordinary trait]. Framed from the waist up.
```

**Words that really change a face:** broad square, long narrow, round soft, triangular with a pointed chin, heart-shaped, oval; deep-set eyes, heavy eyelids, wide-set eyes; long straight nose, small upturned nose, slightly crooked nose; thin lips, wide mouth; full cheeks, high cheekbones, strong jaw, double chin.

**Build is taken literally.** "Stocky, wide shoulders" may come out much heavier than you meant. If it does, write "medium build, strong shoulders".

**Six candidates for one role** (garage owner, mother of a teenager, 40 to 52, light skin):

| | Face | Features | Hair | Build | Age |
|---|---|---|---|---|---|
| 1 expected | broad square | strong jaw, deep-set eyes | short, salt and pepper | medium build, strong shoulders | 47 |
| 2 | long narrow | high cheekbones, freckles | red, tied back | tall, thin | 44 |
| 3 | round soft | upturned nose, red cheeks | blonde, grey roots, fringe | heavy | 50 |
| 4 | triangular | thick dark eyebrows, crooked nose | long black, grey streak | wiry | 45 |
| 5 surprise | oval | heavy eyelids, smile lines | long silver braid | medium | 52 |
| 6 against type | heart-shaped | large eyes, thin neck | short, curly, light brown | small, delicate | 42 |

## Screen test (step 5)

An editing model that keeps faces. Attach one casting photo. Send the same text for every finalist.

```
Film still. The [woman or man] in the attached photo, with exactly the same face, hair and build, is [role], wearing [clothes from the film]. [She or he] is in [place and time], [holding or doing something, hands low, away from the face]. [What just happened], and [two or three visible signs: holds her breath, jaw tight, eyes on the money and not on the camera]. [One light and its direction] is the only light, the background falls into darkness. Medium close-up, the face large in the frame, 50mm lens, natural skin, fine film grain. Do not copy the grey wall or the t-shirt from the photo. No text, no logos.
```

Some tools want a tag instead of "the attached photo", such as `@Image1`.

## The group (step 6)

Attach one casting photo per person, in order.

```
Full-body line-up photo of [number] people standing side by side against a plain light grey wall, from left to right: the person in the first photo, the person in the second photo, [and so on]. Keep each face, hair and build exactly as in their own photo. Their real heights differ: [first is the tallest, second is a head shorter]. Each wears [their own simple costume]. Soft even daylight, everybody fully visible from head to feet, neutral expressions. No text.
```

## Motion test (step 5)

The approved screen test is the first frame. Lowest draft resolution, five seconds, the same picture shape as the still. Three actions with times are enough.

```
[She or he] looks at [object] and holds [her or his] breath. At second 2 [a small action with the hand] and swallows. At second 3 [she or he] raises [her or his] eyes to somebody standing just off camera on the left, starts to say something, and stops with the lips slightly open. Nobody speaks. The camera is locked and does not move. [She or he] never looks into the camera. The face, hair and clothes stay the same. Quiet room tone, no music.
```

## Character sheet (step 8)

An editing model that keeps faces, with the chosen casting photo attached. Shape 16:9.

```
Character reference sheet of the exact same [woman] as in the attached photo (or photos, all of the same [woman]): same face, eyes, nose, lips, skin, hair and build. Five separate photos in one row on a plain light grey background, evenly spaced, nothing overlapping: 1. head and shoulders from the front, 2. head and shoulders turned three quarters to the left, 3. head and shoulders in full left profile, 4. full body from the front, standing, 5. full body from the back. [She] wears [exact clothes and shoes] in all five. Neutral expression, mouth closed. The same soft even daylight in all five. Real photographs, natural skin with visible pores. No text, no labels, no props.
```

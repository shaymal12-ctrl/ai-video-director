# Pentera Apps "Old Habits" — production log

## 21.12.2026
- Script v1 approved by the user ("נזרום עם זה").
- Logo card: exports/pentera/edit/logo_card.png + logo_card_1s.mp4 (25 frames). Official white@4x logo, unaltered, 900 px wide, centred on #FF6500 (sampled from the official outro).
- VO takes (ElevenLabs, user's plan, premade voices only, no clones; eleven_multilingual_v2, stab 0.45, sim 0.8, style 0.25): exports/pentera/vo/vo_{chris,eric,roger,sarah}.mp3. STT clean on all four ("AppSec", "Pentera Apps", "pentera.io" correct). User picked **Chris** (iP95p4xoKVk53GoZ742B).
- Next: the user makes the Dana / Walt / Biscuit / house / office sheets (prompts in script.md); then key frames (ask before spending).
- Kolbo credits spent so far: 0.
- Reference sheets from the user (made in ChatGPT, the user's plan; record it in the tool log for the 5 Jan records): exports/pentera/refs/01_Dana, 02_Walt, 03_Biscuit, 04_House_Morning_and_Golden_Hour, 05_Office (1672x941 each). Reviewed: all match the script. The house's left-side window is the "kitchen window" (side path below it); Walt's yellow house is on the left behind the hedge; the office wall screen and the laptop are blank white (good for post comps).
- Key frames F01–F10 from the user (ChatGPT), exports/pentera/frames/. Reviewed, all approved for video. Notes: F01/F08 framing match well; F07 is a two-storey "app house" (fine, it's the metaphor) and its lights are yellow-warm, so push them to brand orange in the grade; F09 door already ajar, so in clip D she pulls the key out and steps in; F08 Dana seen from the back.
- Kolbo pricing check 21.12: Seedance 2.5 = 23 cr/s 480p-draft, 49 cr/s 720p, 110 cr/s 1080p. Balance 2,104.3 cr.
- User review of frames: fix F01/F08 scale (Walt too big vs Dana), F08 giant key, F06 unnatural hand, F09 wrong door-opening motion, F10 Walt's arms too long. Shot 7 changed at the user's idea: orange 3D wireframe house → points check every door/window → it materialises into the real dollhouse (new start frame F07a). Fix prompts in gpt-prompts.md Part 3; the user remakes them in GPT.
- Kolbo project created: "Pentera Apps – Old Habits" 6b28f1c52cc43f488970f074. Uploaded refs + frames (URLs in scratchpad kolbo_urls.txt).
- Midjourney v8.2 F01 test (gen 6b28f228b69733f4e04c47e1): **charged 16 cr, not the 4 quoted** (it bills per image, 4 images). All 4 unusable: MJ read the character sheets as layout (split panels, white blocks), Walt lost the bathrobe/hose and wore Dana's cardigan, no scale fix. Stopped after F01 and asked the user. Lesson: Midjourney in Kolbo = 16 cr/request, and it does not hold characters from sheet refs.
- Frames remade in Nano Banana 3 (2K, edit route with sheets as refs), Kolbo session 6b28f3aaa94192a0c418d6a8, files in exports/pentera/frames_nb/ (+ contact_sheet.jpg):
  F01 6b28f3ac63d977ea218fa1dc (12) · F02 6b28f42fbb9602bc08d30618 (11.5) · F03 6b28f46763d977ea218fa74e (11.5) · F04 6b28f4a863d977ea218fa90e (11.5) · F05 6b28f70b2ab0ba2039bf81e2 (11.5) · F06 6b28f7b42dbd90da2a84d05d (11.5) · F07 6b28f83a63d977ea218fc79f (11) · F07a 6b28f87263d977ea218fc9c7 (11) · F08 6b28f8d42ab0ba2039bf922f (12) · F09 6b28f90abb9602bc08d32f53 (11.5) · F10 6b28f96d2ab0ba2039bf96af (11.5).
  Nano Banana total 126 cr (quoted ~121); with the Midjourney test, 142 cr today. All user notes fixed (Walt scale, normal keyring, natural Enter hand, closed door + key, Walt's arms, wireframe→house). Golden hour in F08/F09/F10 is soft: warm it in the grade.
- Clip A (morning, 4 shots, 10 s) Seedance 2.5 480p-draft, gen 6b28fa6063d977ea218fd65b, session 6b28fa5fa94192a0c418da9c, **230 cr** (as quoted). exports/pentera/video/clipA_v1.mp4 (854x480, 24 fps). STT: "Morning, Walt. Just checking." word-perfect (3.14–4.6 s). Shot 1 came out slightly tighter than F01 (the wide is cropped in). Sent phone preview.
- User rejected clip A v1: "לא טוב לא קולנועי". Opening rewritten as a hook (1a legs kicking out of window, 1b Walt reaction MCU, 2 Dana pops out with her line), then garage, dog. Rule added to ai-film-director SKILL.md (step 3) and creative-ideation §7. Needs 2 new frames (F01h legs, F01r Walt reaction), then clip A v2.
- User: choreograph the window move precisely; models do weird cringe motion. Plan: 1a ends with her finishing the climb IN (hips slide over the sill, legs fold and disappear); cut to Walt; shot 2 starts on the EMPTY window (new frame F02e) and she leans out into frame with her forearms on the sill (end pose = F02). Body-move rule added to SKILL.md.

## 21.12 – Clip A v2 notes (user)
- Mug removed from the opening (user: "תוריד את הכוס"). Nothing on the sill in F01h/F01r/F02e.
- Walt reaction (1b): dirty single with rack focus so the viewer sees he is looking at her. Whole face visible, full facial acting (puzzled/confused) written as physical beats, not an eye close-up.

## 21.12 – Route change (user)
- No per-shot frames. Seedance 2.5 gets the character/location sheets as refs plus a precise per-second director prompt. The 3 planned frames (F01h, F01r, F02e) are cancelled (saved ~35 cr). Rule added to the ai-film-director skill.

## 21.12 – Mug back, no start frame (user)
- No start frame for the hook; trust Seedance with sheets + prompt.
- Mug returns (wobble in shot 1, she takes it after her line in shot 3). It gets its own prop sheet as @Image5 so it stays identical.

## 21.12 – VO v2 (user asked to say she checks every opening at home)
- New line: "Dana is an AppSec engineer. She checks every way in… at home, and at work. But her team ships forty-seven updates a day." Replaces "She breaks into her company's apps before anyone else can."
- Recorded with Chris (ElevenLabs, user's plan): exports/pentera/vo/vo_chris_v2.mp3, 23.7 s raw with pauses (cut to fit in the edit, as v1). STT word-perfect.
- 21.12: full VO timeline v2 locked by the user (clip A trimmed to 9.4 s; final VO line is only "Visit pentera.io.").

## 21.12 – Clip A v2 generated
- Seedance 2.5 480p-draft, 10 s, 6 shots, refs = 4 sheets only, no start frames. Gen 6b29071669b5af85fa3a4d75. Cost 230 cr (= quote).
- exports/pentera/video/clipA_v2.mp4 (+ _phone). Cuts at 1.50, 2.88, 4.04, 6.50, 8.04 (6 shots as planned).
- STT: "Morning, Walt. Just checking." word-perfect at 5.00–6.2 s.
- QC: mug stays still, legs don't touch it; Walt reads puzzled (frown, head); legs rest horizontally on the sill rather than kicking out and are not drawn in before the cut; insert water hits the grass next to the slippers (trousers wet, slippers barely); garage lift is small; dog-door arm reaches the floor (slightly long); Biscuit lifts his head, stays lying.

## 21.12 – Hook retake (user: legs must stick OUT of the window, not lie along the sill)
- Seedance 2.5 480p-draft, 4 s, 1 shot, refs Dana + house sheets. Gen 6b290973bba665b6664694b7. Cost 92 cr (= quote). (First submit was refused for a stray @Image4 tag; no charge.)
- exports/pentera/video/hook_v3.mp4. Legs stick out perpendicular to the wall, kick, then slide in; mug untouched. Light is hazier/more backlit than clip A: match in the grade.
- Day spend on Pentera clips: 230 + 92.
- 21.12: rough cut of the opening (logo + hook_v3 + clip A v2 shots + VO v2): exports/pentera/edit/clipA_cut_v1_phone.mp4, 11.4 s. VO 'at home,' runs ~0.6 s past the dog shot (lands on the office cut in the full edit).

## 21.12 – Story pivot
- User watched the opening cut: "nice, but I lose interest… what is she checking? doesn't make sense, not that funny." Picked the burglar direction. Concept v2 pitched in chat; nothing generated yet. v1 opening clips kept on disk (some shots may be reused).

## 21.12 – Concept switch: "The Royal Taster" chosen
- User picked the castle concept from the first pitch (IDEAS.md). Script v1 in royal-taster.md. Dana's face and the office are reused; new sheets: Dana 1520, King, brass cook, great hall.
- 21.12: hero is a NEW character, Maren (not Dana), face from the GPT look test. Brass cooks redesigned away from a famous film robot (pot head, clock chest, light slot).

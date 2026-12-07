# Asset prompt templates

Generate asset images in an image model (GPT Image or similar), then turn each approved image into a Seedance element (`@name`).

## Contents
1. Character from the user's photo (identity anchor)
2. Wardrobe variant from the anchor
3. Supporting character (no photo)
4. Product sheet
5. Locations
6. Likeness checklist

---

## 1. Character from the user's photo (identity anchor)

**Rule: the photo drives the likeness; the text only reinforces what is visible in it.** Never add features the photo doesn't show — no scars, bracelets, tattoos, piercings, "messy hair", invented moles. The user rejected this explicitly: they want the sheet as close to the real person as possible. Small invented anchors help consistency with a made-up character; with a real person they only pull the face away from reality.

Describe from the photo: approximate age, skin tone, face-level features (eyebrows, facial hair exactly as it grows), hairstyle and volume, glasses or other accessories actually worn, the clothing actually visible. If the reference is a low-angle or wide-angle selfie, add the distortion-correction line. If part of the body or outfit isn't visible, fill it in and tell the user it's your choice.

If the photo already shows a complete outfit, make it the anchor sheet and derive other outfits from it.

```
Create a professional character reference turnaround sheet of this same [young man / woman / etc.] (shown in the attached image — same facial features, same [hair: color, length, how it's styled, volume], same [skin tone], same [eyebrows], same [facial hair exactly as in the photo], same [glasses / accessories actually visible], same [clothing visible in the photo]). Complete the outfit with [items not visible in the photo]. Show ONLY this character against a plain seamless light-gray studio background with even neutral lighting. Full body in frame, neutral A-pose, orthographic framing. Present several views in one image: front view, left profile, right profile, and back view. Keep the SAME character identity, proportions, [glasses], facial hair and clothing consistent across every panel. Correct the low-angle selfie distortion of the reference and show his true proportions at eye level, without changing any facial feature. No scene, no props, no other people.
```

Drop the distortion sentence if the photo is straight-on at eye level.

## 2. Wardrobe variant from the anchor

Attach the anchor sheet **and** the original photo.

```
Create a professional character reference turnaround sheet of this same [young man] (shown in the attached images — same facial features, same [hair], same [skin tone], same [eyebrows], same [facial hair], same [glasses]). Change ONLY his clothing to [new outfit, described with fabric, fit and wear: e.g. a faded charcoal oversized cotton crew-neck tee with a slightly stretched collar, grey cotton drawstring track pants bunching at the ankles, barefoot]. Show ONLY this character against a plain seamless light-gray studio background with even neutral lighting. Full body in frame, neutral A-pose, orthographic framing. Present several views in one image: front view, left profile, right profile, and back view. Keep the SAME character identity, proportions, [glasses], facial hair and clothing consistent across every panel. No scene, no props, no other people.
```

Typical set: an "out" outfit (office, diner, leaving home) and a "home" outfit (bed, couch, late night). The outfit change tells the viewer days have passed without on-screen text.

## 3. Supporting character (no photo)

Cast for the market and the role. A supporting character is usually the skeptic who turns (Jake at the diner), so give him an open, slightly comic face.

```
Create a professional character reference turnaround sheet of a [age, market-appropriate description, e.g. young American man in his mid-20s, white], with a [face quality: friendly, slightly goofy face], [hair], [facial hair], and a [build]. He wears [outfit with fabric and wear]. Show ONLY this character against a plain seamless light-gray studio background with even neutral lighting. Full body in frame, neutral A-pose, orthographic framing. Present several views in one image: front view, left profile, right profile, and back view. Keep the SAME character identity, proportions and clothing consistent across every panel. Photographed not rendered: real skin texture, natural asymmetry, no beauty filter. No scene, no props, no other people.
```

## 4. Product sheet

**First choice: photograph the real product** on a plain grey backdrop from front, side and back, in even light. Generated labels come out garbled, and the product is the one thing that must be exact. If the hero packshot in the final video warps the label, replace those seconds with a real phone-shot packshot graded to match.

Only when the product doesn't physically exist yet:

```
A three-panel product sheet of the same [product] photographed against a seamless pale grey studio backdrop, identical lighting and scale across panels so it reads as one turntable pass. The product: [size in cm, shape, material, finish, colour, key details]. Panel one: front view [in its default state]. Panel two: three-quarter view [in its active/"speaking" state if it has one — e.g. light window glowing soft amber]. Panel three: rear three-quarter showing [back details]. Shot on a 90mm macro at f/8, twin soft boxes at 5000K, low-ratio fill, controlled specular highlight along the edges, neutral color science, subtle grain. No screen, no face, no eyes, no text, no logo anywhere.
```

If the product "talks" or has an active state, show that state in one panel — it gives the video model a reference for the speaking cue.

Apps have no product sheet: the phone's screen is never shown in AI footage (see the INSERT SLOT rule in `seedance-format.md`).

## 5. Locations

Generate the first location, then attach it as the reference for the others so every space shares one world (same wall paint, flooring, wood tones).

```
[LOCATION]: A [description of the space, market-specific], wide from [corner/angle] at eye level, 24mm, f/8. [Key furniture and props, including where the product lives]. [Light: neutral daylight — the video prompt relights it]. Empty, no people, no readable text, signs, posters or logos.
```

```
[LOCATION 2]: Same [apartment/world] as the attached reference — same wall paint, flooring and wood tones. [Description]. Empty, no people, no readable text or logos.
```

Keep brand signage out: gas stations, diners, donut boxes and cups stay unbranded.

## 6. Likeness checklist (tell the user)

- Upload 3–4 reference photos if possible: straight-on at eye level, a side profile, a full-body shot, in daylight. One low-angle selfie leaves the model guessing about profile, height and build.
- Compare each sheet with the real face before creating the element. If the nose, jaw or hairline drifts, regenerate. Drift in the sheet gets amplified in the video.
- Keep the strongest identity marker (glasses) on in every scene, including in bed at night.

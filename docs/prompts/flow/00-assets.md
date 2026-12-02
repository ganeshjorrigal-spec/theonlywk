# Flow assets: build these BEFORE any video (Flow image generation)

Generate each asset, keep regenerating until it looks right, then save it as a Flow **ingredient** with the name shown. Recurring characters need a character sheet; one-shot characters need only a reference portrait.

**Shared style line (end every image prompt with it):**
`Photoreal, shot on a cinema camera, natural skin texture with pores and fine imperfections, realistic Indian features, no text, no logos, no watermark, not CGI, not illustration.`

---

## A1 VARUN: character sheet (ingredient: `varun`)
```
Character turnaround sheet on a plain light-grey background, 4 views side by side: front, three-quarter left, profile, three-quarter right, plus one close-up headshot. A 30-year-old Indian man, lean, medium brown skin, tired dark eyes, light stubble, thick black hair sticking up messily, expressive eyebrows. Wearing a rust-orange cotton overshirt open over a plain white crew-neck tee, dark jeans, a black lanyard with a plain white ID card. Consistent face and outfit in every view. Soft even studio light. [shared style line]
```

## A2 SUNNY: character sheet (ingredient: `sunny`)
```
Character turnaround sheet on a plain light-grey background, 4 views: front, three-quarter left, profile, three-quarter right, plus one close-up headshot. A 30-year-old Indian man, slightly fuller build, warm brown skin, short neat beard, calm half-lidded eyes, round thin black-framed glasses, short wavy hair. Wearing a plain heather-grey hoodie and black joggers, holding an unbranded yellow chips packet. Relaxed, unbothered expression. Consistent face and outfit in every view. Soft even studio light. [shared style line]
```

## A3 DHEERAJ: reference portrait (ingredient: `dheeraj`)
Inspiration from Ganesh's photo: **wardrobe and hair vibe only** (curly hair, red-black buffalo check, steel watch, stand-up-comic energy). Do NOT upload the photo to Flow as an ingredient: it shows a real person, and the face must be original. Expression stays deadpan, not smiling.
```
Medium shot of a 26-year-old Indian man, slim build, oval face with soft jawline, heavy-lidded sleepy eyes, thin patchy moustache and chin stubble, voluminous tight black curly hair, deadpan unimpressed expression with mouth closed. Wearing a red-and-black buffalo-check flannel shirt with sleeves rolled to the forearm, a chunky steel wristwatch, a shiny paper party hat perched on his curls, holding a phone to his ear. Plain background. [shared style line]
```

## A4 MAKEUP ARTIST (ingredient: `makeup`)
```
Medium shot of a 35-year-old Indian woman makeup artist, hair in a tight bun, black apron with a brush belt, standing beside a large ring light, neutral matter-of-fact expression. Plain background. [shared style line]
```

## A5 VENUE MANAGER (ingredient: `venue`)
```
Medium shot of a 52-year-old Indian man, balding with a grey moustache, sweaty forehead, half-sleeve checked shirt tucked into trousers, holding an AC remote, mid-shout expression. Plain background. [shared style line]
```

## A6 AI ACTOR for the Paris ad (ingredient: `saanjh_model`)
```
Fashion portrait of an elegant 28-year-old South Asian man, chiselled but natural features, slicked-back black hair, black velvet tuxedo, white shirt, golden-hour light on his face, luxury fragrance campaign look. [shared style line]
```

## A7 SAANJH perfume bottle (ingredient: `saanjh_bottle`)
```
Product shot of a luxury perfume bottle: heavy faceted glass in deep saffron-amber, matte black cap, minimal gold engraved line on the front with no readable text, on a black marble surface, warm rim light. [shared style line]
```
The SAANJH wordmark is added in the edit, never rendered by AI.

## A8 STUDIO plate (ingredient: `studio`)
```
Wide shot of a small rented photo and video shoot studio in Mumbai: white infinity cyclorama wall, two large softboxes, a ring light on a stand, a canvas director's chair, a production table with a closed laptop and coffee cups, cables taped on the floor, one wall of tall windows on the right showing a daytime city view, flat cool work lighting, no people. [shared style line]
```

## A9 DOG PARTY set (ingredient: `dog_party`)
```
A small Indian apartment living room decorated for a dog's birthday: balloons, a paper banner with no readable text, a small cake with one candle, an indie dog with a paper party hat sitting on the sofa. Warm home lighting. [shared style line]
```

## A10 DHEERAJ STANDEE (ingredient: `standee`) — generate AFTER A3 and A7, using `dheeraj` + `saanjh_bottle` as references
```
A life-size printed cardboard standee of a 26-year-old Indian man with voluminous black curly hair and a confident smirk, wearing a black velvet tuxedo and holding a saffron-amber faceted perfume bottle near his chest; glossy printed finish with a visible cardboard edge and a fold-out stand at the back, standing on a white studio floor. Face matches the reference. No text on the standee. [shared style line]
```
It establishes Dheeraj as the star of the SAANJH shoot, so the audience knows who is cancelling.

---

## Voices (ElevenLabs, Voice Design)

| Voice | Description to paste | Lines |
|---|---|---|
| DHEERAJ | Young Indian male actor and stand-up comedian, mid-20s, Hindi-English. Confident and commanding with real authority, like a performer who owns the stage. Laid-back, dry deadpan humour, but expressive and natural: lively rises and falls in pitch, playful drawn-out words, a smirk in the voice, natural breaths and comic timing pauses. Never robotic or monotonous. | Script lines 1 and 17. Add a phone-speaker EQ in the edit. |
| VO | Warm, confident Indian voice (male or female), 30s, friendly smile in the voice, clear Hinglish, measured pace. | Line 20 |
| Fallbacks: VARUN / SUNNY | VARUN: 30-year-old Indian man, fast, high-strung, Mumbai Hinglish, voice cracks when panicking. SUNNY: 30-year-old Indian man, slow, low, dry, unbothered. | Only if Veo lip-sync fails |

**Sound effects (ElevenLabs SFX):** phone speaker crackle; an AC unit shutting down with a sad whirr; a crunchy chip bite; a laptop chime; a perfume spray mist; one small dog bark; a ringtone.
**Music:** an original spoof-tragic shehnai and strings swell (4s); an original confident desi-funk groove (25s) with a stinger hit. Use generated or royalty-free tracks and record the source in the log.

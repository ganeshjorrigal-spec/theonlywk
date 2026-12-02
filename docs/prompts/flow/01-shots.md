# Flow shot prompts: "Kutte Ka Birthday" (Veo 3.1)

## How to use
- **Dialogue rule:** never put "…" inside a quoted line, because Veo turns it into a long pause. Say "in one continuous breath" and "within the first half second" when the line has to start immediately.
- **Model:** Veo 3.1 Fast for test takes, Veo 3.1 Quality for the approved final takes.
- **Mode:** **Ingredients to Video** with the listed ingredients from `00-assets.md`. For shot 10, use Frames to Video, as marked.
- **Length:** use the shortest Veo duration that covers the shot (4, 6 or 8s) and trim in the edit.
- **Audio:** let Veo generate lip-synced dialogue for Varun and Sunny. Lines marked [ElevenLabs] are laid in during the edit, so ask Veo for ambience only on those shots.
- **Paste this style block at the end of every prompt:**
  `Photoreal Indian ad film, cinema camera, natural skin texture, consistent faces and wardrobe with the reference ingredients, no subtitles, no on-screen text, no logos, no watermark.`
- **QC each take for:** face matches the sheet, wardrobe matches, hands are right, no garbled text, the line is spoken correctly and in sync.

---

### S01 HOOK (ingredients: varun, standee, studio)
```
Ultra-wide 14mm lens, low angle, static camera, wide-angle distortion. A white-cyclorama shoot studio set up for a luxury perfume ad: softboxes, a ring light, idle crew on apple boxes, and directly behind the main subject a life-size cardboard standee of a curly-haired actor in a tuxedo holding a perfume bottle. A 30-year-old Indian man in a rust-orange overshirt and lanyard stands in the middle of the set. His phone rings; he answers it on speaker, beaming with excitement and glancing proudly at the standee, and says brightly in Hindi in one quick breath: "Dheeraj sir! Set ready hai!" Then he listens and his smile slowly freezes and drains away over the next three seconds until he looks stunned. Flat cool work light. Audio: studio hum, ringtone, his line, then silence while he listens. [style block]
```
Generate at 6s. Dheeraj's line is laid in from ElevenLabs over the listening part. The caller-ID flash ("DHEERAJ ⭐ calling") is composited in the edit.

### S02 (ingredients: varun, studio)
```
Close-up, 85mm, static. Only one person in frame, no foreground figures or shoulders. The man in the rust-orange overshirt is frozen in disbelief, eyes wide. Within the first half second he blurts in Hindi in ONE fast continuous breath, with no pause between the words, his voice cracking upward on the last word: "Kutte ka birthday?!" Behind him, softly out of focus: the white-cyclorama studio with a softbox and a ring light glowing, matching the wide shot; not a plain grey backdrop. [style block]
```
Generate at 4s. No ellipsis in the line: an ellipsis ("…") in the quoted dialogue makes Veo insert a long pause.

### S03 (ingredients: makeup, studio)
```
Medium shot, 50mm, static. A 35-year-old Indian woman makeup artist in a black apron stands beside a large glowing ring light in a shoot studio and says flatly in Hindi: "Sir, ring light ke pandrah hazaar extra lagenge." Neutral expression, slightly bored. [style block]
```

### S04 (ingredients: venue, studio)
```
Medium shot, 50mm, static. A sweaty 52-year-old Indian man with a grey moustache leans in through a studio doorway, waving an AC remote, and shouts in Hindi: "Do baje ke baad AC band!" [style block]
```

### S05 (ingredients: studio)
```
Insert, static. A wall-mounted split AC unit in a shoot studio: its flap slowly swings shut and its light goes off. In the foreground a crew member fans himself with a sheet of paper. Audio: an AC shutting down with a sad whirr. [style block]
```

### S06 BREAKING POINT (ingredients: varun, studio)
```
Wide shot, 24mm, low angle, slow push-in. In the middle of the white cyclorama, the man in the rust-orange overshirt drops to his knees and throws both arms up toward the studio lights like a tragic Bollywood hero, crying out in Hindi: "Bhagwan utha le mujhe... isse achha Excel bhar leta." Comic melodrama, idle crew watching. Audio: his voice only, studio reverb. [style block]
```
Lay the spoof shehnai in during the edit.

### S07 (ingredients: sunny, varun, studio)
```
Medium shot, 35mm, static. The kneeling man in the rust-orange overshirt stays frozen with his arms up. A calm 30-year-old Indian man in a grey hoodie and round glasses strolls into frame from the left, crunching chips from an unbranded yellow packet, stops beside him and asks casually in Hindi with his mouth full: "Bhai, kya hua?" Audio: loud chip crunch. [style block]
```

### S08 (ingredients: varun, studio)
```
Medium close-up, 50mm, static. Still kneeling, the man in the rust-orange overshirt waves his arms frantically around at the ring light, the phone and the AC, making an exasperated noise without words. [style block]
```

### S09 TURN (ingredients: sunny, studio)
```
Close-up, 85mm, static. Background: the same white-cyclorama shoot studio with softboxes, softly blurred; not a home. The calm man in the grey hoodie and round glasses is already chewing as the shot begins. Within the first half second, without any pause, he says slowly and dryly with a small smirk in Hindi: "Tension kyun le raha hai? Main hoon na." Then he pops another chip in. [style block]
```
Generate at 4s. Any silence before the line gets trimmed in the edit.

### S10 TIME-SKIP (Frames to Video; first frame = an approved still of this framing)
Generate a first-frame still from A8 with Varun asleep in the director's chair and Sunny at the production table, then:
```
Locked-off wide shot, 24mm, completely static camera. Time-lapse inside the studio: through the tall windows daylight fades to dusk and then to a night city skyline; a man in a rust-orange overshirt sleeps slumped in a director's chair; a man in a grey hoodie and round glasses types rapidly at the production table, laptop screen facing away from camera; empty chip packets pile up on the table. Lighting shifts from cool day to warm desk-lamp night. Audio: fast keyboard tapping. [style block]
```
If the time-lapse morphs, generate it as 3 separate clips (day, dusk, night) with identical framing and dissolve between them.

### S11 (ingredients: sunny, varun, studio, night)
```
Medium close-up, 50mm, static, night, warm desk lamp. The man in the grey hoodie spins the laptop around toward the man in the rust-orange overshirt, who is waking up groggy in the director's chair; the screen faces away from camera. He says quietly in Hindi: "Dekh." Audio: a soft laptop chime. [style block]
```

### S12a / S12b / S12c PARIS AD (ingredients: saanjh_model, saanjh_bottle)
```
12a: Luxury fragrance commercial. Golden-hour Paris rooftops of Haussmann buildings, no Eiffel Tower. An elegant South Asian man in a black velvet tuxedo steps onto a wrought-iron balcony, warm backlight, slow dolly-in, shallow depth of field. No dialogue. [style block]
12b: Macro product shot: a saffron-amber faceted glass perfume bottle with a matte black cap on black marble, a fine mist sprays upward in slow motion, catching golden backlight. [style block]
12c: Slow-motion medium close-up: the man in the tuxedo turns to camera with a slight confident smile, Paris rooftops glowing behind him at golden hour, lens flare. [style block]
```
Composite these inside the laptop screen in the edit, then go full screen.

### S13 (ingredients: varun, studio, night)
```
Medium close-up, 50mm, static, night, warm lamp light. The man in the rust-orange overshirt stares at an unseen laptop screen, stunned, and says in Hindi: "Bina actor ke? Paris?!" [style block]
```

### S14 (ingredients: sunny, studio, night)
```
Medium close-up, 50mm, static, night. The man in the grey hoodie and round glasses chews a chip and says deadpan in Hindi: "Actor birthday pe gaya. Ad Paris gaya." [style block]
```

### S15 (ingredients: varun, studio, night)
```
Tight medium close-up, 85mm, static, night. The man in the rust-orange overshirt leans toward camera-left and whispers in awe in Hindi: "Bhai tu kaunsa kala jaadu seekh ke aaya hai?" [style block]
```

### S16 BRAND (ingredients: sunny, studio, night)
```
Medium close-up, 50mm, static, night. The man in the grey hoodie and round glasses, deadpan, says clearly in Hindi-English: "Kala jaadu nahi. The Only Workshop. AI Ad Creation. Sunday ko." [style block]
```
Check that "The Only Workshop" is pronounced clearly. If it isn't, re-voice the line with Sunny's ElevenLabs fallback voice.

### S17 (ingredients: varun, studio, night)
```
Medium close-up, 50mm, static, night. The phone on the table lights up and rings; the man in the rust-orange overshirt picks it up and holds it flat on speaker, listening. He does not speak. Audio: ringtone, then phone speaker crackle. [style block]
```
Dheeraj's line is laid in from ElevenLabs.

### S18 (ingredients: dheeraj, dog_party)
```
Medium shot, 35mm, static. In a living room decorated for a dog's birthday, a slim 26-year-old Indian man with voluminous black curly hair, a red-and-black buffalo-check flannel shirt and a paper party hat holds a phone to his ear with a sleepy deadpan face; beside him on the sofa an indie dog in a party hat sits next to a small cake with one candle. The dog barks once. [style block]
```

### S19 (ingredients: varun, studio, night)
```
Medium close-up, 50mm, static, night. The man in the rust-orange overshirt glances at the laptop, breaks into a wide relieved grin, and says into the phone in Hindi: "Rehne de. Kutte ko wish kar dena." [style block]
```

### S20 END CARD
Built in the editor, not Veo: a light background, the real The Only Workshop logo file, and the end-card text from `03-script.md`. VO from ElevenLabs.

---

## Edit assembly notes
- The cut order follows `02-concept.md`. Trim each clip to its listed time.
- **L-cut:** bring Sunny's "Tension kyun le raha hai" in under S08.
- Cut the spoof shehnai dead on the chip crunch in S07.
- Drop the groove on "Main hoon na".
- Colour match: cool and desaturated for S01-S09; warm night for S10-S19; high-gloss for S12.
- Mix to about -14 LUFS.

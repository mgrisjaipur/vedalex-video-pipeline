# Prompt templates

Style reference: Krishna Herbal & Ayurveda YouTube Shorts (problem hook -> relatable family scene -> herbs -> product).
Write our own scripts; never copy theirs. Up to 30 s. Hindi voiceover, Hinglish captions.

**Compliance:** no cure claims (Drugs & Magic Remedies Act / AYUSH ad rules). Use "helps", "supports", "Ayurvedic care for".
Never "cures", "guaranteed", "100%", disease-cure promises, or before/after claims. End card already says
"Ayurvedic proprietary medicine. Read the label before use."

## Shot plan (4 clips + end card = 29.5 s)
| # | Length | Shot | Product visible? |
|---|---|---|---|
| s1 | 5 s | Hook: Indian person at home showing the problem (e.g. coughing at night, tired at work) | No |
| s2 | ~4 s | Problem close-up / daily-life trigger | No |
| s3 | ~4 s | Key herbs on a wooden table, warm light, slow push-in | No |
| s4 | 10 s | Same person + family member with the **real** pack, taking a dose (approved method) | Yes, real PNG only |
| card | ~6 s | Real product PNG end card (made by `edit/make_short.py`) | Yes |

### s1 template (Kling 3.0, 5 s, 9:16)
`Realistic vertical video, Indian <age/gender> at <home location>, <problem action>, natural window light, handheld documentary feel, soft focus background, no text, no logos, no product.`

### s2 template
`Close-up of <body part / situation showing the problem>, same <person> as before, same room, natural light, slow camera, no text.`

### s3 template
`Top-down slow push-in on fresh <herb 1>, <herb 2>, <herb 3>, <herb 4> on a rustic wooden table with a brass bowl, warm morning light, Ayurvedic, cinematic, no text, no bottle.`

### s4 template
See `syrup-shot-approved.md` (Steps 1-3). Swap the dose action for tablets / churan / powder / Mahakashaya.

### Voiceover (Hindi, ~50 words, ElevenLabs v4)
`<Hook question>? <Problem in one line>. Vedalex <Product> mein hai <herb 1>, <herb 2> aur <herb 3>, jo <benefit> mein madad karte hain. <Dose or usage line>. Vedalex <Product>: Ayurveda ka bharosa. Aaj hi order karein Flipkart aur Amazon par.`

### Captions (one per clip, short Hinglish)
1. Hook question  2. `Problem • Problem • Problem`  3. `Herb • Herb • Herb • Herb`  4. Benefit / audience line

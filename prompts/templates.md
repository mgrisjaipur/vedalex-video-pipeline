# Prompt templates

Style reference: Krishna Herbal & Ayurveda YouTube Shorts (problem hook -> relatable family scene -> herbs -> product).
Write our own scripts; never copy theirs. Old videos stay as they are; these rules are for new videos (2026-12-10).

## Style rules (Preety, 2026-12-10)
- **Length: exactly 30 s**, and the voiceover runs the whole video (`make_short.py` fits it; it refuses a VO that is far off).
- **Voiceover language rotates:** Hindi, English or Hinglish. Set `"lang"` in the config. Word counts for 30 s:
  Hindi ~52 words, Hinglish ~55 words, English ~68 words (ElevenLabs v4; 65 Hindi words ran 36 s).
  Captions follow the VO language (Hinglish captions for Hindi VO).
- **Models:** mostly young adults (20-30), bright fair complexion, well groomed, dressed only in **gym wear, office wear
  or smart casual**. No traditional/ethnic costume, no elderly unless the product needs it.
- **Where to buy:** Flipkart and our website only. **No Amazon** name or icon anywhere. End card shows
  "Order Now on Flipkart" + the website URL `risjaipur.in` (`"website"` in the config, default); post captions carry the website link.

**Compliance:** no cure claims (Drugs & Magic Remedies Act / AYUSH ad rules). Use "helps", "supports", "Ayurvedic care for".
Never "cures", "guaranteed", "100%", disease-cure promises, or before/after claims. End card already says
"Ayurvedic proprietary medicine. Read the label before use."

## Shot plan (4 clips + end card = 29.5 s)
**Format from 2026-12-10 (Preety):** the product is never in a model's hand. The person takes the dose with no
pack in frame, and the product gets its own product-only animated clip. Hand-held product shots looked unrealistic
and AI changed the bottle.

| # | Length | Shot | Product visible? |
|---|---|---|---|
| s1 | 5 s | Hook: Indian person at home showing the problem (coughing at night, tired at work...) | No |
| s2 | ~4 s | Key herbs on a wooden table, warm light, slow push-in | No |
| s3 | ~4 s | Same person (start frame = last frame of s1) taking the dose: spoon of syrup / tablets with water / churan in warm water. **No bottle, box or jar in frame**; feeling better at the end | No |
| s4 | 5 s | **Product only**, animated: the real pack, nobody holding it | Yes, real pack only |
| card | ~7 s (to 30 s) | Real product PNG end card (made by `edit/make_short.py`) | Yes |

### s1 template (Kling 3.0, 5 s, 9:16)
`Realistic vertical video, young Indian <man/woman> in their mid-20s, bright fair complexion, well groomed, wearing <gym wear / formal office wear / smart casual>, at <gym / modern office / bright apartment>, <problem action>, natural light, handheld documentary feel, soft focus background, no text, no logos, no product.`

### s2 template
`Top-down slow push-in on fresh <herb 1>, <herb 2>, <herb 3>, <herb 4> on a rustic wooden table with a brass bowl, warm morning light, Ayurvedic, cinematic, no text, no bottle, no packaging.`

### s3 template (Kling 3.0 i2v, start frame = last frame of s1)
`Same person, same room, same clothes and light, one continuous take. <He/She> takes <one spoon of syrup / two tablets with a glass of water / a spoon of churan in warm water>, then relaxes and smiles slightly. The medicine container is not visible anywhere in the frame. No bottle, no box, no jar, no label, no text. Calm, slow, photorealistic.`

### s4 product-only clip: two options
**A. Kling i2v from the real product frame (7.5 credits).**
Make the start frame with `python3 -I edit/make_short.py --frame <product.png> frame.jpg` (real PNG on a soft gradient),
set it as **both** Start and End frame in Kling 3.0 (5 s), prompt:
`Product showcase. The bottle stays completely still and unchanged, exact same label, shape, colours and size. Only the camera moves: very slow push-in. Soft golden light sweep passes across, a few <herb> leaves drift gently in the background, light bokeh. No hands, no people, no text added, no extra bottles.`
Reject the clip if the label text, logo or shape changes at all; regenerate once, then fall back to B.

**B. No-AI animation (0 credits).** Put the product PNG path in the config's `clips` list as the 4th clip
(with an empty caption `""`): `make_short.py` builds a slow push-in of the exact PNG. The pack is always 100% accurate.

### Voiceover (ElevenLabs v4, 30 s; pick the language for the day)
- **Hindi (~52 words):** `<Hook question>? <Problem in one line>. Vedalex <Product> mein hai <herb 1>, <herb 2> aur <herb 3>, jo <benefit> mein madad karte hain. <Usage line>. Vedalex <Product>: Ayurveda ka bharosa. Aaj hi order karein Flipkart par ya hamari website se.`
- **Hinglish (~55 words):** `<Hook>? <Problem>. Try karo Vedalex <Product>, with <herb 1>, <herb 2> aur <herb 3>, jo naturally <benefit> support karta hai. <Usage line>. Order now on Flipkart ya hamari website par.`
- **English (~68 words):** `<Hook question>? <Problem in one line>. Vedalex <Product> brings together <herb 1>, <herb 2> and <herb 3>, traditionally used in Ayurveda to help support <benefit>. <Usage line>. Vedalex <Product>, the trusted Ayurvedic way. Order now on Flipkart or on our website.`

### Captions (one per clip, short Hinglish)
1. Hook question  2. `Herb • Herb • Herb • Herb`  3. Benefit / audience line  4. `""` (empty, keeps the pack clear) or the product name

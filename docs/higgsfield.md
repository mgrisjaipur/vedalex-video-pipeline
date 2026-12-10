# Generating clips in Higgsfield (browser-driven)

Higgsfield has no API we use. Everything runs in Preety's **Chrome** (Claude in Chrome), signed in as `@risjaipur`.
The Claude desktop app's built-in browser is **not** signed in to Higgsfield.

## Costs (measured Dec 2026)
| Step | Tool / settings | Credits |
|---|---|---|
| Scene clip | `/ai/video`, Kling 3.0, 9:16, 5 s, 720p, audio **Off** | 7.5 |
| Product (real bottle) clip | Kling 3.0, 10 s, Start + End frame | 15 |
| Image edit | `/ai/image`, Nano Banana Pro | 2 |
| Voiceover | Audio > TTS, ElevenLabs v4 (only model that accepts Hindi) | ~1.8 |
| Avoid | "Turn to video" (Seedance) | 80 |

One video with the approved method is ~43 credits (~50 with retries). Run `scripts/plan_credits.py` before a batch.
Ask Preety before going over the daily budget she set.

## Per video
1. **Prompts first.** Write the 4 shot prompts + VO script (see `prompts/templates.md`) and show them to Preety for edits *before* generating.
2. **Scene clips s1-s3** in `/ai/video` (Kling 3.0, 9:16, 5 s, 720p, audio off).
   - Clear the prompt box with ctrl+a, BackSpace, then paste with `browser-js/paste_prompt.js` (typing long text freezes the box).
   - No product label in these shots: AI changes the bottle.
3. **Product clip s4 (real bottle, same people and place)**, see `prompts/syrup-shot-approved.md`:
   1. `grab_last_frame.js` on s1 -> frame saved in localStorage.
   2. `/ai/image` Nano Banana Pro: `drop_image_on_prompt.js` (frame = image 1), then `upload_image` the real product PNG (image 2). Prompt = Step 1. Save result.
   3. Nano Banana Pro again from that result with Step 2 prompt (person taking the spoon / tablet). Save as `vedalex_end` in localStorage.
   4. `/ai/video` Kling 3.0, 10 s: `set_kling_frame.js` with `vedalex_frame` (start), then with `vedalex_end` (end). Prompt = Step 3.
   5. Check the result: exactly one bottle, small (~8 cm), label unchanged, no reflections/duplicates. **If the bottle looks AI-altered, regenerate only this clip.**
4. **Voiceover**: Audio > TTS, ElevenLabs v4, Hindi script of ~50 words (65 words ran 36 s, too long). Voices used: Arthur, Faye (female), Grady.
5. **Download** everything: `list_media_urls.js`, then `download_media.js` per file into `C:\Users\hp\Downloads`
   with names `vedalex_<slug>_s1..s4.mp4`, `vedalex_<slug>_vo.mp3`. Then stage them into the container (`device_stage_files`).
   The container can't fetch cloudfront URLs directly (proxy 403).

## Tablets, churan, powders, Mahakashaya
Same flow. In the product shot change the action: tablets = take 1-2 tablets with water; churan/powder = a spoon of
powder with warm water; Mahakashaya = measured dose in a steel cup. Keep the real pack (jar/box/bottle) from the
product PNG, at its real size.

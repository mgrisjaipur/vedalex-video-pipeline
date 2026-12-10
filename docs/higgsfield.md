# Generating clips in Higgsfield (browser-driven)

Higgsfield has no API we use. Everything runs in Preety's **Chrome** (Claude in Chrome), signed in as `@risjaipur`.
The Claude desktop app's built-in browser is **not** signed in to Higgsfield.

## Costs (measured Dec 2026)
| Step | Tool / settings | Credits |
|---|---|---|
| Scene clip | `/ai/video`, Kling 3.0, 9:16, 5 s, 720p, audio **Off** | 7.5 |
| Product-only clip | Kling 3.0 i2v, 5 s, real product frame as start + end | 7.5 (or 0 with the no-AI option) |
| Image edit (rarely needed now) | `/ai/image`, Nano Banana Pro | 2 |
| Voiceover | Audio > TTS, ElevenLabs v4 (only model that accepts Hindi) | ~1.8 |
| Avoid | "Turn to video" (Seedance) | 80 |

One video is ~32 credits (~37 with retries), or ~24 with the free product shot. Run `scripts/plan_credits.py` before a batch.
Ask Preety before going over the daily budget she set.

## Per video
1. **Prompts first.** Write the 4 shot prompts + VO script (see `prompts/templates.md`) and show them to Preety for edits *before* generating.
2. **Scene clips s1 (hook) and s2 (herbs)** in `/ai/video` (Kling 3.0, 9:16, 5 s, 720p, audio off).
   - Clear the prompt box with ctrl+a, BackSpace, then paste with `browser-js/paste_prompt.js` (typing long text freezes the box).
   - No product label in these shots: AI changes the bottle.
3. **Dose clip s3 (no product in frame)**: `grab_last_frame.js` on s1, `set_kling_frame.js` as Start frame, Kling 3.0 5 s with the s3 prompt from `prompts/templates.md`. Reject any take where a bottle/box/jar appears.
4. **Product-only clip s4**: option A (Kling i2v, real product frame as Start **and** End frame) or option B (free, no-AI push-in made by `make_short.py`). See `prompts/templates.md`. Reject A if the label changes at all.
5. **Voiceover**: Audio > TTS, ElevenLabs v4, Hindi script of ~50 words (65 words ran 36 s, too long). Voices used: Arthur, Faye (female), Grady.
6. **Download** everything: `list_media_urls.js`, then `download_media.js` per file into `C:\Users\hp\Downloads`
   with names `vedalex_<slug>_s1..s4.mp4`, `vedalex_<slug>_vo.mp3`. Then stage them into the container (`device_stage_files`).
   The container can't fetch cloudfront URLs directly (proxy 403).

## Tablets, churan, powders, Mahakashaya
Same flow. Only the dose action in s3 changes: tablets = two tablets with a glass of water; churan/powder = a spoon
of powder stirred into warm water; Mahakashaya = measured dose in a small steel cup. The pack never appears in s3.

# Vedalex video pipeline

Makes ~30 s product Shorts/Reels for Vedalex Ayurvedic products (syrups, Mahakashaya, tablets, churan, powders)
in the style of Krishna Herbal & Ayurveda Shorts, and puts them on Drive for posting to YouTube, Instagram and Facebook.

```
products/products.csv        product list (Drive sheet Product_Description); live = Active on Flipkart; last_video date
scripts/plan_credits.py      how many videos a credit budget covers, and which products go first
prompts/templates.md         shot plan, prompt templates, Hindi VO and caption pattern, compliance rules
prompts/syrup-shot-approved.md  old hand-held bottle shot (superseded 2026-12-10)
docs/higgsfield.md           browser-driven Higgsfield steps (Kling 3.0, Nano Banana Pro, TTS) and costs
browser-js/                  page scripts used in Chrome on Higgsfield (paste prompt, frames, downloads)
edit/make_short.py           ffmpeg/Pillow editor: clips + captions + VO + real product PNG end card -> 720x1280 MP4
edit/configs/                per-video configs (2026-12-09 = first batch)
fonts/                       Inter (SIL Open Font License)
docs/drive-upload.md         where and how finished videos go on Drive
docs/posting.md              titles, descriptions and hashtags per platform
docs/daily-rules.md          the daily routine: 3 new videos, 4-5 posts, 3-day winner + report
docs/cloud-run.md            running everything online (no laptop) and what access it needs
styles/styles.csv            theme styles with weights (winner gets used more)
captions/variants.md         caption formats C1-C4 and hashtag sets H1-H4 for trials
tracking/videos.csv          finished video pool; tracking/posts.csv  every post + its stats
scripts/plan_day.py          prints today's plan (new videos + posting slots)
scripts/report.py            3-day report; --apply re-weights styles
```

## Daily run
1. `python3 -I scripts/plan_credits.py --credits <today's budget>` to pick products.
2. Write prompts from `prompts/templates.md`; **Preety reviews them before anything is generated.**
3. Generate clips and VO in Higgsfield following `docs/higgsfield.md`; download to `C:\Users\hp\Downloads`.
4. Copy `edit/configs/TEMPLATE.json` to `edit/configs/<date>/<slug>.json`, fill it, then
   `python3 -I edit/make_short.py edit/configs/<date>/<slug>.json` (needs ffmpeg + Pillow).
5. Check the video: any clip with an AI-altered bottle -> regenerate only that clip and re-run step 4.
6. Upload to Drive (`docs/drive-upload.md`), update `last_video` in `products/products.csv`.
7. After Preety approves, post with `docs/posting.md`.

## Rules
- The product is never in a model's hand. It appears only in its own product-only clip and the end card, and must be the **real** Vedalex pack exactly; no AI-redrawn bottles.
- No cure claims anywhere (DMR Act / AYUSH ad rules): use "helps" / "supports".
- 30 s videos; VO the same length as the video; VO in Hindi, English or Hinglish (rotate).
- Young models, bright complexion, gym / office / casual wear only.
- Sold on Flipkart and our website: no Amazon anywhere; website URL on the end card and in every caption.
- Stay within the credit budget Preety sets for the day.

Paths in `edit/configs/2026-12-09/` are the absolute container paths used for the first batch.

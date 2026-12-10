# Daily rules (Preety, 2026-12-10)

These run every day, fully online (see `cloud-run.md`). `scripts/plan_day.py` prints the day's plan.

1. **Make 3 new shorts a day**: 3 different products that have no video yet (`products/products.csv`, `last_video` empty;
   health-care products first, then personal care), each in a **different theme style and script pattern**
   (`styles/styles.csv`). Follow `prompts/templates.md` (30 s, VO = video length, young models in gym/office/casual wear,
   Flipkart + risjaipur.in, no Amazon, no cure claims). Upload to Drive `Vedalex Shorts/<date>/`, add each to
   `tracking/videos.csv`, set `last_video` in `products/products.csv`.
2. **Post 4-5 existing videos a day** on YouTube Shorts, Instagram Reels and Facebook Reels (each video on all three),
   at different times. Starting slots (IST, typical Indian peak times): **08:45, 12:45, 15:30, 19:15, 21:15**.
   The pool is `tracking/videos.csv` (64 videos on 2026-12-10): least-posted first, mixed styles, no repeat within 3 days.
   Log every post in `tracking/posts.csv`.
3. **Every 3 days the best style gets more use**: `scripts/report.py --apply` raises the weight of the style with the
   highest visibility (avg views at 72 h) and lowers the weakest, so `plan_day.py` picks the winner more for new products.
4. **Caption and hashtag trials**: rotate caption formats C1-C4 and hashtag sets H1-H4 (`captions/variants.md`) until one
   format wins; then make it the default for future videos.
5. **English VO -> English captions on the video** (`"lang": "en"` in the config; `make_short.py` refuses Hindi/Hinglish captions).
   Hindi VO -> Hinglish captions. Hinglish VO -> Hinglish captions.
6. **Every 3 days a report**: `scripts/report.py` writes `reports/<date>.md` (styles working / not working, caption formats,
   hashtag sets, slots, platforms, VO language, top posts). Save it to Drive too and send Preety the summary.

## Stats needed for rules 3, 4 and 6
For each post: views at 24 h and 72 h, likes, comments, shares, saves, average watch %. These come from YouTube Analytics,
Instagram Insights and Facebook Page Insights through the posting connection Preety sets up (`cloud-run.md`).

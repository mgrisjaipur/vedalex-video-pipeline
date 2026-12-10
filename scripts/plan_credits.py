"""Plan a day's batch against a Higgsfield credit budget.

Usage: python3 -I scripts/plan_credits.py --credits 1400 [--category Syrup,Tablets] [--retry 0.15]
Prints how many videos fit and which products to make first (never-made first, then oldest last_video).
Costs are the ones measured on 2026-12-09/10; update COSTS if Higgsfield pricing changes.
"""
import argparse, csv, os

COSTS = {
    "scene_clip_5s": 7.5,      # Kling 3.0, 9:16, 5 s, 720p, audio off
    "product_clip_10s": 15.0,  # Kling 3.0, 10 s, start+end frame (real-bottle shot)
    "nano_banana_edit": 2.0,   # Nano Banana Pro image edit
    "tts": 1.8,                # Audio > TTS, ElevenLabs v4 (Hindi)
}


def per_video(scene_clips=4, retry=0.15):
    # Format from 2026-12-10 (Preety): 3 people/herb clips + 1 product-only clip (Kling i2v from the
    # real product frame), all 5 s. Product never in a model's hand, so no Nano Banana edits needed.
    # With a no-AI product shot (PNG clip in make_short.py) pass scene_clips=3.
    base = scene_clips * COSTS["scene_clip_5s"] + COSTS["tts"]
    return base, base * (1 + retry)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--credits", type=float, required=True)
    ap.add_argument("--category", default="", help="comma list, e.g. Syrup,Mahakashaya,Tablets,Churan,Powder")
    ap.add_argument("--retry", type=float, default=0.15, help="share of credits kept for regenerating bad clips")
    ap.add_argument("--clips", type=int, default=4, help="Kling clips per video (3 if the product shot is the free PNG animation)")
    ap.add_argument("--all", action="store_true", help="include products not live on any marketplace")
    a = ap.parse_args()
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "products", "products.csv")
    rows = list(csv.DictReader(open(path)))
    cats = {c.strip().lower() for c in a.category.split(",") if c.strip()}
    rows = [r for r in rows if (a.all or r["live"] == "yes") and (not cats or r["category"].lower() in cats)]
    rows.sort(key=lambda r: (r["last_video"] != "", r["last_video"], r["category"], r["code"]))
    base, padded = per_video(a.clips, a.retry)
    n = min(len(rows), int(a.credits // padded))
    print(f"Per video: {base:.1f} credits ({padded:.1f} with {a.retry:.0%} retry buffer)")
    print(f"Budget {a.credits:.0f} -> {n} of {len(rows)} eligible products, ~{n * padded:.0f} credits")
    for r in rows[:n]:
        print(f"  {r['code']}  {r['category']:<12} {r['name']}")
    if n < len(rows):
        print(f"Not covered today ({len(rows) - n}): " + ", ".join(r["name"] for r in rows[n:]))


if __name__ == "__main__":
    main()

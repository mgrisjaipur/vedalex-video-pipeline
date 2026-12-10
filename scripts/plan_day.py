"""Daily plan: 3 new videos (3 products without a video, 3 different styles) + 4-5 posts from the pool.

Usage: python3 -I scripts/plan_day.py [--date 2026-12-11] [--posts 5]
Reads products/products.csv, styles/styles.csv, tracking/videos.csv, tracking/posts.csv. Prints a markdown plan.
Style choice: weighted by styles.csv `weight` (the 3-day report raises winners, lowers losers); 3 distinct styles a day,
and at least one of them is the current top style once a winner exists.
"""
import argparse, csv, datetime, os, random

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
# Typical peak times for Indian audiences (IST); tune from our own data in the 3-day report.
# Each video goes to all three platforms in its slot, so videos are compared fairly.
ALL = ["youtube", "instagram", "facebook"]
SLOTS = [("08:45", ALL), ("12:45", ALL), ("15:30", ALL), ("19:15", ALL), ("21:15", ALL)]
CAPS, TAGS = ["C1", "C2", "C3", "C4"], ["H1", "H2", "H3", "H4"]


def load(p):
    p = os.path.join(ROOT, p)
    return list(csv.DictReader(open(p))) if os.path.exists(p) else []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", default=str(datetime.date.today()))
    ap.add_argument("--posts", type=int, default=5)
    a = ap.parse_args()
    rnd = random.Random(a.date)
    products = load("products/products.csv")
    styles = [s for s in load("styles/styles.csv") if s["status"] != "retired"]
    videos, posts = load("tracking/videos.csv"), load("tracking/posts.csv")

    todo = [p for p in products if p["live"] == "yes" and not p["last_video"]]
    todo.sort(key=lambda p: (p.get("health") != "yes", p["code"]))
    new = todo[:3]
    pool = list(styles)
    picks = []
    top = max(pool, key=lambda s: float(s["weight"])) if pool else None
    if top and float(top["weight"]) > 1:
        picks.append(top); pool.remove(top)
    while len(picks) < len(new) and pool:
        s = rnd.choices(pool, weights=[float(x["weight"]) for x in pool])[0]
        picks.append(s); pool.remove(s)
    langs = ["hi", "en", "hinglish"]

    print(f"# Vedalex daily plan {a.date}\n\n## Make 3 new videos")
    if not new:
        print("All live products have a video. Ask Preety which products to remake in the winning style.")
    for i, (p, s) in enumerate(zip(new, picks)):
        print(f"- {p['code']} {p['name']} ({p['category']}): style **{s['style']}** ({s['look']}; {s['script_pattern']}), VO {langs[(i + rnd.randint(0, 2)) % 3]}")

    # posting queue: least-posted first, mix styles, skip anything posted in the last 3 days
    recent = {r["video"] for r in posts if r["date"] >= str(datetime.date.fromisoformat(a.date) - datetime.timedelta(days=3))}
    q = [v for v in videos if v["video"] not in recent]
    q.sort(key=lambda v: (int(v["times_posted"] or 0), v["style"] == "RealLife_Kling", rnd.random()))
    chosen, seen = [], set()
    for v in q:
        if v["style"] in seen and len(seen) < 4:
            continue
        chosen.append(v); seen.add(v["style"])
        if len(chosen) == a.posts:
            break
    n = len(posts)
    print("\n## Post today (IST); each video goes to the platforms listed for its slot")
    print("| Slot | Platforms | Video | Style | Caption | Hashtags |\n|---|---|---|---|---|---|")
    for i, ((t, plats), v) in enumerate(zip(SLOTS, chosen)):
        print(f"| {t} | {', '.join(plats)} | {v['video']} | {v['style']} | {CAPS[(n + i) % 4]} | {TAGS[(n + i // 4 + i) % 4]} |")


if __name__ == "__main__":
    main()

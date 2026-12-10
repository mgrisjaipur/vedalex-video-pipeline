"""3-day performance report: which styles, caption formats, hashtag sets, slots and platforms work.

Usage: python3 -I scripts/report.py [--end 2026-12-13] [--days 3] [--apply]
Visibility score per post = views_72h (falls back to views_24h). Engagement = (likes+comments+shares+saves)/views.
--apply updates styles/styles.csv weights: best style x1.5 (max 4), worst x0.5 (min 0.25); a style that is worst in two
reports in a row is set to `retired` (Preety can bring it back).
Writes reports/<end>.md and prints it.
"""
import argparse, csv, datetime, os
from collections import defaultdict

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return 0.0


def table(rows, key):
    g = defaultdict(list)
    for r in rows:
        g[r[key] or "?"].append(r)
    out = []
    for k, rs in g.items():
        views = sum(r["_v"] for r in rs)
        eng = sum(num(r["likes"]) + num(r["comments"]) + num(r["shares"]) + num(r["saves"]) for r in rs)
        watch = [num(r["avg_watch_pct"]) for r in rs if r["avg_watch_pct"]]
        out.append(dict(k=k, n=len(rs), avg=views / len(rs), eng=eng / views if views else 0,
                        watch=sum(watch) / len(watch) if watch else None))
    return sorted(out, key=lambda x: -x["avg"])


def md(title, rows):
    s = f"\n### {title}\n| {title} | Posts | Avg views | Engagement | Avg watch % |\n|---|---|---|---|---|\n"
    for x in rows:
        w = f"{x['watch']:.0f}%" if x["watch"] is not None else "-"
        s += f"| {x['k']} | {x['n']} | {x['avg']:.0f} | {x['eng']:.1%} | {w} |\n"
    return s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--end", default=str(datetime.date.today()))
    ap.add_argument("--days", type=int, default=3)
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()
    end = datetime.date.fromisoformat(a.end)
    start = str(end - datetime.timedelta(days=a.days - 1))
    posts = [r for r in csv.DictReader(open(os.path.join(ROOT, "tracking/posts.csv"))) if start <= r["date"] <= a.end]
    for r in posts:
        r["_v"] = num(r["views_72h"]) or num(r["views_24h"])
    rep = f"# Vedalex video report {start} to {a.end}\n\n{len(posts)} posts.\n"
    if not posts:
        rep += "\nNo posts with stats in this window.\n"
    else:
        st = table(posts, "style")
        rep += f"\n**Working:** {st[0]['k']} ({st[0]['avg']:.0f} avg views). **Not working:** {st[-1]['k']} ({st[-1]['avg']:.0f}).\n"
        rep += md("Style", st) + md("Caption format", table(posts, "caption_fmt")) + md("Hashtag set", table(posts, "hashtag_set"))
        rep += md("Platform", table(posts, "platform")) + md("Slot (IST)", table(posts, "slot_ist")) + md("VO language", table(posts, "vo_lang"))
        top = sorted(posts, key=lambda r: -r["_v"])[:3]
        rep += "\n### Top posts\n" + "".join(f"- {r['_v']:.0f} views: {r['platform']} {r['video']} ({r['style']}, {r['caption_fmt']}/{r['hashtag_set']}) {r['post_url']}\n" for r in top)
        if a.apply and len(st) > 1:
            path = os.path.join(ROOT, "styles/styles.csv")
            styles = list(csv.DictReader(open(path)))
            for s in styles:
                if s["style"] == st[0]["k"]:
                    s["weight"] = f"{min(4.0, num(s['weight']) * 1.5):g}"; s["status"] = "winner"
                elif s["style"] == st[-1]["k"]:
                    s["status"] = "retired" if s["status"] == "losing" else "losing"
                    s["weight"] = f"{max(0.25, num(s['weight']) * 0.5):g}"
            w = csv.DictWriter(open(path, "w", newline=""), fieldnames=styles[0].keys()); w.writeheader(); w.writerows(styles)
            rep += f"\nStyle weights updated: {st[0]['k']} up, {st[-1]['k']} down.\n"
    os.makedirs(os.path.join(ROOT, "reports"), exist_ok=True)
    open(os.path.join(ROOT, "reports", f"{a.end}.md"), "w").write(rep)
    print(rep)


if __name__ == "__main__":
    main()

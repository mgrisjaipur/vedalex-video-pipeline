"""Build a Vedalex Short: 4 AI clips + real-product end card + captions + voiceover.

Usage: python3 -I make_short.py config.json
config: {name, clips:[paths], vo, product_png, captions:[one per clip], title, subtitle, out,
         optional: bg_top, bg_bottom, trims, stretches, target (30.0), crf (19), cta, website, lang}
The voiceover is fitted to the video so both are the same length (VO must be within -8%/+12%).
A clip may be the product PNG itself: it becomes a no-AI animated product shot (slow push-in).
A clip may also be a 9:16 .jpg still (cheap AI image): it is animated with the same slow push-in.
`make_short.py --frame product.png frame.jpg` writes the product-only start frame for Kling.
Relative paths in the config are resolved against the config file's folder.
Env: VEDALEX_FONTS (default ../fonts), VEDALEX_WORK (default /tmp/vedalex/work).
"""
import json, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 720, 1280
FONT_DIR = os.environ.get("VEDALEX_FONTS", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts"))
BOLD = os.path.join(FONT_DIR, "Inter-Bold.otf")
BLACK = os.path.join(FONT_DIR, "InterDisplay-Bold.otf")
SEMI = os.path.join(FONT_DIR, "Inter-SemiBold.otf")
WORK = os.environ.get("VEDALEX_WORK", "/tmp/vedalex/work")


def run(cmd):
    subprocess.run(cmd, check=True)


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).decode().strip())


def caption_png(text, path):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if not text:  # empty caption = no caption box (e.g. on the product shot)
        img.save(path); return
    size = 46
    font = ImageFont.truetype(BOLD, size)
    while d.textlength(text, font=font) > W - 100 and size > 28:
        size -= 2
        font = ImageFont.truetype(BOLD, size)
    tw = d.textlength(text, font=font)
    x = (W - tw) / 2
    y = int(H * 0.70)
    pad = 18
    d.rounded_rectangle([x - pad, y - pad + 4, x + tw + pad, y + size + pad], radius=18, fill=(0, 0, 0, 165))
    d.text((x, y), text, font=font, fill=(255, 214, 10, 255))
    img.save(path)


def product_frame(png, path, top=(250, 240, 220), bot=(196, 150, 90), height=0.62):
    """Real product PNG centred on a soft gradient with a floor shadow (no text). Used as the
    Kling start/end frame for the product-only clip, or animated directly (zero credits)."""
    S = 2
    img = Image.new("RGB", (W * S, H * S))
    d = ImageDraw.Draw(img)
    for yy in range(H * S):
        t = yy / (H * S)
        d.line([(0, yy), (W * S, yy)], fill=tuple(int(top[i] * (1 - t) + bot[i] * t) for i in range(3)))
    prod = Image.open(png).convert("RGBA")
    bb = prod.getchannel("A").getbbox()
    if bb: prod = prod.crop(bb)
    ph = int(H * S * height); pw = int(prod.width * ph / prod.height)
    if pw > W * S * 0.8:
        pw = int(W * S * 0.8); ph = int(prod.height * pw / prod.width)
    prod = prod.resize((pw, ph), Image.LANCZOS)
    cx, py = W * S // 2, (H * S - ph) // 2
    shadow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(shadow).ellipse([cx - pw * 0.45, py + ph - 30 * S, cx + pw * 0.45, py + ph + 30 * S], fill=(0, 0, 0, 110))
    img = Image.alpha_composite(img.convert("RGBA"), shadow.filter(ImageFilter.GaussianBlur(18 * S)))
    img.alpha_composite(prod, (cx - pw // 2, py))
    img.convert("RGB").resize((W, H), Image.LANCZOS).save(path, quality=95)


def animate_still(still, seconds, path, crf):
    """Slow push-in on a still (no AI, the product stays exactly as photographed)."""
    frames = int(seconds * 30)
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", still, "-vf",
         f"scale={W*2}:{H*2},zoompan=z='min(1+0.0012*on,1.12)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps=30,format=yuv420p",
         "-frames:v", str(frames), "-c:v", "libx264", "-preset", "medium", "-crf", str(crf), path])


def end_card(cfg, path):
    top = tuple(cfg.get("bg_top", [250, 240, 220]))
    bot = tuple(cfg.get("bg_bottom", [196, 150, 90]))
    S = 2  # supersample
    img = Image.new("RGB", (W * S, H * S))
    d = ImageDraw.Draw(img)
    for yy in range(H * S):
        t = yy / (H * S)
        d.line([(0, yy), (W * S, yy)], fill=tuple(int(top[i] * (1 - t) + bot[i] * t) for i in range(3)))
    prod = Image.open(cfg["product_png"]).convert("RGBA")
    bb = prod.getchannel("A").getbbox()
    if bb: prod = prod.crop(bb)
    ph = int(H * S * (0.48 if cfg.get("website") else 0.56))  # leave room for the website line
    pw = int(prod.width * ph / prod.height)
    if pw > W * S * 0.8:
        pw = int(W * S * 0.8); ph = int(prod.height * pw / prod.width)
    prod = prod.resize((pw, ph), Image.LANCZOS)
    shadow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    cx = W * S // 2
    py = int(H * S * (0.22 if cfg.get("website") else 0.25))
    sd.ellipse([cx - pw * 0.45, py + ph - 30 * S, cx + pw * 0.45, py + ph + 30 * S], fill=(0, 0, 0, 110))
    shadow = shadow.filter(ImageFilter.GaussianBlur(18 * S))
    img = Image.alpha_composite(img.convert("RGBA"), shadow)
    img.alpha_composite(prod, (cx - pw // 2, py))
    d = ImageDraw.Draw(img)

    def center(text, font, y, fill):
        tw = d.textlength(text, font=font)
        d.text(((W * S - tw) / 2, y), text, font=font, fill=fill)

    center("VEDALEX", ImageFont.truetype(BLACK, 40 * S), 70 * S, (30, 90, 40))
    tsz = 58
    while d.textlength(cfg["title"], font=ImageFont.truetype(BLACK, tsz * S)) > (W - 60) * S and tsz > 36:
        tsz -= 2
    center(cfg["title"], ImageFont.truetype(BLACK, tsz * S), 120 * S, (25, 25, 25))
    y = py + ph + 50 * S
    center(cfg["subtitle"], ImageFont.truetype(SEMI, 32 * S), y, (40, 30, 20))
    # Order now pill
    f = ImageFont.truetype(BOLD, 36 * S)
    txt = cfg.get("cta", "Order Now on Flipkart")
    tw = d.textlength(txt, font=f)
    by = y + 62 * S
    d.rounded_rectangle([cx - tw / 2 - 26 * S, by, cx + tw / 2 + 26 * S, by + 64 * S], radius=32 * S, fill=(30, 110, 50))
    d.text((cx - tw / 2, by + 12 * S), txt, font=f, fill=(255, 255, 255))
    cfg.setdefault("website", "risjaipur.in")
    if cfg.get("website"):
        center(cfg["website"], ImageFont.truetype(BOLD, 30 * S), by + 84 * S, (30, 90, 40))
    center("Ayurvedic proprietary medicine. Read the label before use.", ImageFont.truetype(SEMI, 18 * S), H * S - 50 * S, (60, 45, 30))
    img.convert("RGB").resize((W, H), Image.LANCZOS).save(path, quality=95)


def main():
    if len(sys.argv) == 4 and sys.argv[1] == "--frame":  # make_short.py --frame product.png out.jpg
        product_frame(sys.argv[2], sys.argv[3]); return
    cfg = json.load(open(sys.argv[1]))
    base = os.path.dirname(os.path.abspath(sys.argv[1]))
    for k in ("vo", "product_png", "out"):
        cfg[k] = os.path.join(base, cfg[k])  # relative paths are relative to the config file
    cfg["clips"] = [os.path.join(base, c) for c in cfg["clips"]]
    n = len(cfg["clips"])
    if cfg.get("lang") == "en":  # rule: English VO -> English on-screen captions
        import re
        hinglish = re.compile(r"\b(hai|hain|ka|ki|ke|mein|aur|nahi|bhi|karo|karein|kya|ko|se|wala|wali)\b", re.I)
        bad = [c for c in cfg["captions"] + [cfg.get("subtitle", "")] if re.search("[\u0900-\u097F]", c) or hinglish.search(c)]
        if bad:
            sys.exit(f"English VO needs English captions; fix: {bad}")
    wd = os.path.join(WORK, cfg["name"])
    os.makedirs(wd, exist_ok=True)
    stretch = cfg.get("stretch", 1.1)
    clip_len = 5.0 * stretch
    total_target = cfg.get("target", 30.0)
    trims = cfg.get("trims", [5.0] * n)
    stretches = cfg.get("stretches", [stretch] * n)
    lens = [round(t * k, 3) for t, k in zip(trims, stretches)]
    card_len = round(total_target - sum(lens), 2)
    if card_len < 3:
        sys.exit(f"End card would be only {card_len}s; shorten trims (clips total {sum(lens):.2f}s, target {total_target}s)")

    parts = []
    for i, (clip, cap) in enumerate(zip(cfg["clips"], cfg["captions"])):
        cp = os.path.join(wd, f"cap{i}.png")
        caption_png(cap, cp)
        out = os.path.join(wd, f"p{i}.mp4")
        if clip.lower().endswith(".png"):  # product-only clip from the real PNG, no credits
            still = os.path.join(wd, f"still{i}.jpg")
            product_frame(clip, still, tuple(cfg.get("bg_top", [250, 240, 220])), tuple(cfg.get("bg_bottom", [196, 150, 90])))
            clip = os.path.join(wd, f"anim{i}.mp4")
            animate_still(still, trims[i], clip, cfg.get("crf", 19))
        elif clip.lower().endswith((".jpg", ".jpeg")):  # 9:16 AI still (e.g. z_image), slow push-in, no video credits
            still = clip
            clip = os.path.join(wd, f"anim{i}.mp4")
            animate_still(still, trims[i], clip, cfg.get("crf", 19))
        fade = "fade=t=in:st=0:d=0.3," if i == 0 else ""
        run(["ffmpeg", "-v", "error", "-y", "-i", clip, "-i", cp, "-filter_complex",
             f"[0:v]scale={W}:{H},setsar=1,trim=0:{trims[i]},setpts={stretches[i]}*(PTS-STARTPTS),fps=30,{fade}format=yuv420p[v];[v][1:v]overlay=0:0:enable='gte(t,0.3)'[o]",
             "-map", "[o]", "-an", "-c:v", "libx264", "-preset", "medium", "-crf", str(cfg.get("crf", 19)), "-t", str(lens[i]), out])
        parts.append(out)

    card = os.path.join(wd, "card.jpg")
    end_card(cfg, card)
    cardv = os.path.join(wd, f"p{n}.mp4")
    frames = int(card_len * 30)
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", card, "-vf",
         f"scale={W*2}:{H*2},zoompan=z='min(1+0.0009*on,1.08)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps=30,fade=t=in:st=0:d=0.4,format=yuv420p",
         "-frames:v", str(frames), "-c:v", "libx264", "-preset", "medium", "-crf", str(cfg.get("crf", 19)), cardv])
    parts.append(cardv)

    lst = os.path.join(wd, "list.txt")
    with open(lst, "w") as fh:
        for p in parts:
            fh.write(f"file '{p}'\n")
    silent = os.path.join(wd, "silent.mp4")
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", silent])
    vlen = dur(silent)

    vo = cfg["vo"]
    # Trim silence at both ends, then stretch/squeeze the VO so it runs from 0.3 s to (end - 0.3 s).
    vo_trim = os.path.join(wd, "vo_trim.wav")
    trim_sil = "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05"
    run(["ffmpeg", "-v", "error", "-y", "-i", vo, "-af",
         f"{trim_sil},areverse,{trim_sil},areverse", vo_trim])
    alen = dur(vo_trim)
    tempo = alen / (vlen - 0.6)
    if not 0.92 <= tempo <= 1.12:
        sys.exit(f"Voiceover is {alen:.1f}s for a {vlen:.1f}s video (tempo {tempo:.2f}). "
                 "Rewrite the script to the word counts in prompts/templates.md and regenerate the VO.")
    af = f"adelay=300|300,atempo={tempo:.3f},loudnorm=I=-14:TP=-1.5:LRA=11,apad"
    vo = vo_trim
    run(["ffmpeg", "-v", "error", "-y", "-i", silent, "-i", vo, "-filter_complex", f"[1:a]{af}[a]",
         "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
         "-t", f"{vlen:.3f}", "-movflags", "+faststart", cfg["out"]])
    mb = os.path.getsize(cfg["out"]) / 1e6
    if mb > 7.5:
        print(f"WARNING: {mb:.1f} MB is over the ~7.5 MB Drive connector limit; re-run with \"crf\": 22 in the config", file=sys.stderr)
    print(json.dumps({"out": cfg["out"], "mb": round(mb, 2), "video_len": vlen, "vo_len": alen, "tempo": round(tempo, 3), "final": dur(cfg["out"])}))


if __name__ == "__main__":
    main()

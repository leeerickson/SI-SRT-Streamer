"""Regenerates assets/splash.png, the startup card shown while the SRT Streamer exe unpacks.

The Windows exe's bootloader shows this image the moment the exe starts; once the app's code runs,
SplashScreen in srt_streamer.py replaces it with the live version of the same card (same layout and
colours, styled like StreamScope's), so the hand-over is seamless at 100% display scaling.
Needs Pillow:
    python packaging/make_splash.py
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "..", "assets")
STEPS = ("Starting up", "Interface", "FFmpeg and SRT support", "Screens and video devices", "Audio devices")
W, H = 400, 92 + len(STEPS) * 24 + 44
# the shared SI plugin palette (same as SplashScreen in srt_streamer.py)
BG, BORDER, TEXT1, TEXT2, DIM, TRACK = "#23213d", "#4a4672", "#ffffff", "#a9a5c4", "#6b6890", "#16152a"
ACCENT, TOOL = "#6fe3ff", "#ff4d6a"
SS = 4  # drawn at 4x and scaled down, for smooth circles and text


def font(names, size):
    for n in names:
        if os.path.exists(os.path.join(ASSETS, n)):
            return ImageFont.truetype(os.path.join(ASSETS, n), size * SS)
        for d in ("C:/Windows/Fonts", "/usr/share/fonts/opentype/inter", "/usr/share/fonts/truetype/dejavu",
                  "/usr/share/fonts/TTF", "/System/Library/Fonts/Supplemental"):
            p = os.path.join(d, n)
            if os.path.exists(p):
                return ImageFont.truetype(p, size * SS)
    return ImageFont.load_default()


def main():
    S = lambda v: round(v * SS)
    img = Image.new("RGB", (W * SS, H * SS), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W * SS - 1, H * SS - 1], outline=BORDER, width=SS)
    title = font(["BaiJamjuree-SemiBold.ttf", "seguisb.ttf", "Inter-SemiBold.otf", "DejaVuSans-Bold.ttf", "Arial Bold.ttf"], 20)
    item = font(["segoeui.ttf", "Inter-Regular.otf", "DejaVuSans.ttf", "Arial.ttf"], 12)
    small = font(["segoeui.ttf", "Inter-Regular.otf", "DejaVuSans.ttf", "Arial.ttf"], 11)
    icon = Image.open(os.path.join(ASSETS, "icon.png")).convert("RGBA").resize((S(28), S(28)), Image.LANCZOS)
    img.paste(icon, (S(26), S(23)), icon)
    d.text((S(62), S(19)), "SI", font=title, fill=TEXT1)
    d.text((S(62) + d.textlength("SI ", font=title), S(19)), "SRT Streamer", font=title, fill=TOOL)
    d.text((S(64), S(46)), "Opening…", font=small, fill=TEXT2)
    y = 84
    for i, label in enumerate(STEPS):
        box = [S(28), S(y + 2), S(41), S(y + 15)]
        if i == 0:  # the first step is under way while the exe unpacks
            d.ellipse(box, outline=DIM, width=S(2))
            d.arc(box, start=-90, end=10, fill=ACCENT, width=S(2))
        else:
            d.ellipse(box, outline=DIM, width=S(1.5))
        d.text((S(50), S(y + 8)), label, font=item, fill=TEXT1 if i == 0 else DIM, anchor="lm")
        y += 24
    by, bw = H - 38, W - 52
    d.rounded_rectangle([S(26), S(by), S(26 + bw), S(by + 4)], radius=S(2), fill=TRACK)
    d.rounded_rectangle([S(26), S(by), S(26 + bw * 0.06), S(by + 4)], radius=S(2), fill=ACCENT)
    d.text((S(26), S(by + 8)), "Unpacking the app…", font=small, fill=TEXT2)
    d.text((S(26 + bw), S(by + 8)), "0%", font=small, fill=TEXT2, anchor="ra")
    img = img.resize((W, H), Image.LANCZOS)
    img.save(os.path.join(ASSETS, "splash.png"), optimize=True)
    print("wrote", os.path.join(ASSETS, "splash.png"))


if __name__ == "__main__":
    main()

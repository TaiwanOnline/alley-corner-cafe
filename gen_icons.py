from PIL import Image, ImageDraw, ImageFilter
import os

CREAM = (246, 237, 225)
AMBER = (214, 154, 86)
S = 1024          # design units
SS = 3            # supersample

def lerp(a, b, t):
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))

def background(w, h):
    top, bot = (62, 46, 30), (13, 11, 9)
    bg = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(bg)
    for y in range(h):
        d.line([(0, y), (w, y)], fill=lerp(top, bot, y / (h - 1)))
    # warm glow near the top
    glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse(
        [-w * 0.25, -h * 0.42, w * 1.25, h * 0.62],
        fill=AMBER + (70,))
    glow = glow.filter(ImageFilter.GaussianBlur(w * 0.06))
    bg = Image.alpha_composite(bg.convert("RGBA"), glow)
    return bg

def art(w):
    """Draw the cup mark on a transparent layer sized w x w."""
    k = w / S
    layer = Image.new("RGBA", (w, w), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)

    def p(*v):
        return [x * k for x in v]

    # thin amber ring framing the mark
    d.ellipse(p(150, 150, 874, 874), outline=AMBER + (58,), width=max(1, int(6 * k)))

    # steam
    for x0 in (452, 572):
        pts = []
        steps = 40
        for i in range(steps + 1):
            t = i / steps
            y = 372 - 92 * t
            x = x0 + 22 * (1 - t) * __import__("math").sin(t * 6.0)
            pts.append((x * k, y * k))
        d.line(pts, fill=AMBER + (185,), width=max(2, int(13 * k)), joint="curve")

    # saucer
    d.ellipse(p(312, 686, 722, 742), fill=CREAM)

    # mug body
    d.rounded_rectangle(p(356, 398, 648, 700), radius=30 * k, fill=CREAM)
    # handle
    d.ellipse(p(596, 444, 748, 596), outline=CREAM, width=max(2, int(28 * k)))
    # re-draw body edge so the handle ring looks attached, not crossing the face
    d.rounded_rectangle(p(356, 398, 648, 700), radius=30 * k, fill=CREAM)
    # coffee surface: amber arc inside the mug
    d.pieslice(p(392, 402, 612, 500), start=0, end=180, fill=AMBER)
    d.rounded_rectangle(p(392, 424, 612, 470), fill=CREAM)
    return layer

def make(size, out, padding=0.0):
    big = size * SS
    bg = background(big, big)
    a = art(big)
    if padding:
        inner = int(big * (1 - 2 * padding))
        a = a.resize((inner, inner), Image.LANCZOS)
        layer = Image.new("RGBA", (big, big), (0, 0, 0, 0))
        off = (big - inner) // 2
        layer.paste(a, (off, off))
        a = layer
    img = Image.alpha_composite(bg, a).convert("RGB")
    img = img.resize((size, size), Image.LANCZOS)
    img.save(out, "PNG", optimize=True)
    print(out, img.size)

os.makedirs("icons", exist_ok=True)
make(512, "icons/icon-512.png")
make(192, "icons/icon-192.png")
make(180, "icons/apple-touch-icon.png")
make(512, "icons/icon-maskable-512.png", padding=0.14)

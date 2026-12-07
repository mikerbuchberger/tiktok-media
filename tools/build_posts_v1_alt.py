"""Baut TikTok-Folienposts (1080x1920) im neuen Muster:
Folie 1 = eigenes Foto + Headline, Mitte = Creme-Folien (optional Grafik), letzte = Foto + Workbook-CTA."""
import json, os, sys, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H = 1080, 1920
CREAM = (250, 243, 233)
DARK = (22, 22, 22)
GREY = (95, 95, 95)
ACC = (176, 58, 46)
import pathlib
HERE = pathlib.Path(__file__).resolve().parent
FD = str(HERE / 'fonts') + '/'
BEBAS = FD + 'BebasNeue-Regular.ttf'
INTER = FD + 'Inter-Medium.otf'
INTERB = FD + 'Inter-Bold.otf'
FR = str(HERE / 'frames') + '/'
GR = str(HERE / 'grafiken') + '/'


def F(p, s):
    return ImageFont.truetype(p, s)


def wrap(d, text, font, maxw):
    out = []
    for para in text.split('\n'):
        words, line = para.split(' '), ''
        for w in words:
            t = (line + ' ' + w).strip()
            if d.textlength(t, font=font) <= maxw:
                line = t
            else:
                out.append(line); line = w
        out.append(line)
    return out


def rich(d, x, y, text, size, maxw, color=GREY, bold=DARK, lh=1.38):
    """Text mit **fett**-Markierung, umbrochen."""
    fr, fb = F(INTER, size), F(INTERB, size)
    for para in text.split('\n'):
        if para == '':
            y += int(size * 0.7); continue
        tokens = []
        for i, part in enumerate(para.split('**')):
            for w in part.split(' '):
                if w: tokens.append((w, i % 2 == 1))
        merged=[]
        for w,b in tokens:
            if merged and w[0] in '.,!?:;)“' :
                pw,pb=merged[-1]; merged[-1]=(pw,pb); merged.append(('\x00'+w,b))
            else: merged.append((w,b))
        tokens=merged
        line, lw = [], 0
        def flush(line, y):
            cx = x
            for w, b in line:
                f = fb if b else fr
                if w.startswith('\x00'):
                    w = w[1:]; cx -= d.textlength(' ', font=f)
                d.text((cx, y), w, font=f, fill=bold if b else color)
                cx += d.textlength(w + ' ', font=f)
            return y + int(size * lh)
        for w, b in tokens:
            f = fb if b else fr
            ww = d.textlength(w.lstrip('\x00') + ' ', font=f)
            if lw + ww > maxw and line:
                y = flush(line, y); line, lw = [], 0
            line.append((w, b)); lw += ww
        if line: y = flush(line, y)
    return y


def cover(photo, title, sub):
    im = Image.open(FR + photo).convert('RGB').resize((W, H))
    im = ImageEnhance.Brightness(im).enhance(0.9)
    grad = Image.new('L', (1, H))
    for yy in range(H):
        grad.putpixel((0, yy), int(max(0, (yy - H * 0.35) / (H * 0.65)) ** 1.2 * 225))
    shade = Image.new('RGB', (W, H), (0, 0, 0))
    im = Image.composite(shade, im, grad.resize((W, H)))
    d = ImageDraw.Draw(im)
    size = 150
    while True:
        f = F(BEBAS, size); lines = wrap(d, title, f, W - 140)
        if len(lines) <= 4 or size < 100: break
        size -= 8
    lh = int(size * 0.98)
    y = int(H * 0.80) - lh * len(lines) - 60
    for l in lines:
        d.text((72, y), l, font=f, fill='white'); y += lh
    rich(d, 74, y + 22, sub, 42, W - 150, color=(235, 235, 235), bold='white')
    d.text((W - 300, H - 230), '@mikebuchberger', font=F(INTER, 30), fill=(220, 220, 220))
    return im


def text_slide(title, body, img=None, img_h=560, note=None):
    def draw(d, y0, im=None):
        y = y0
        f = F(BEBAS, 128)
        for l in wrap(d, title, f, W - 150):
            d.text((72, y), l, font=f, fill=DARK); y += 126
        y += 36
        y = rich(d, 74, y, body, 50, W - 150)
        if img:
            g = Image.open(GR + img).convert('RGB'); g.thumbnail((W - 160, img_h))
            box = Image.new('RGB', (g.width + 24, g.height + 24), 'white'); box.paste(g, (12, 12))
            y += 40
            if im is not None: im.paste(box, ((W - box.width) // 2, y))
            y += box.height
        return y
    tmp = Image.new('RGB', (W, H)); hgt = draw(ImageDraw.Draw(tmp), 0)
    im = Image.new('RGB', (W, H), CREAM); d = ImageDraw.Draw(im)
    y0 = max(200, (1480 - hgt) // 2 + 60)
    draw(d, y0, im)
    if note:
        d.text((72, H - 300), note, font=F(INTER, 24), fill=(140, 140, 140))
    d.text((W - 300, H - 250), '@mikebuchberger', font=F(INTER, 30), fill=(150, 150, 150))
    return im


def cta(photo, line1):
    im = Image.open(FR + photo).convert('RGB').resize((W, H))
    im = im.filter(ImageFilter.GaussianBlur(2)); im = ImageEnhance.Brightness(im).enhance(0.55)
    d = ImageDraw.Draw(im)
    y = 620
    for l in wrap(d, line1, F(BEBAS, 112), W - 150):
        d.text((72, y), l, font=F(BEBAS, 112), fill='white'); y += 110
    y += 40
    y = rich(d, 74, y, 'Mein Workbook **„7 Tage raus aus dem Muster“** gibt\'s gratis.', 46, W - 150, color=(235, 235, 235), bold='white')
    y += 30
    d.rounded_rectangle([72, y, 72 + 640, y + 96], radius=48, fill=(250, 243, 233))
    d.text((112, y + 24), '→ Link in meinem Profil', font=F(INTERB, 42), fill=DARK)
    d.text((74, y + 160), 'Folg mir für mehr über Nervensystem & innere Muster.', font=F(INTER, 34), fill=(225, 225, 225))
    return im


def build(spec, outdir):
    os.makedirs(outdir, exist_ok=True)
    slides = [cover(*spec['cover'])]
    for s in spec['slides']:
        slides.append(text_slide(**s))
    slides.append(cta(*spec['cta']))
    for i, im in enumerate(slides, 1):
        im.save(f'{outdir}/{i:02d}.jpg', quality=92)
    return len(slides)


if __name__ == '__main__':
    specs = json.load(open(sys.argv[1]))
    for k, spec in specs.items():
        print(k, build(spec, str(HERE.parent / f'{sys.argv[2]}_{k}')))

"""Folienposts v2 (ab 07.12.2026) – 1080x1920 für TikTok-Fotomodus + Facebook.

Regeln (Mike):
- Folie 1 = GRAFIK + Hook, nie ein Foto von Mike.
- Jede Inhaltsfolie hat ein kleines Bild/Icon oder eine Grafik, außer der Platz wird
  für Listen, Tabellen oder Gegenüberstellungen gebraucht (die haben dann Icons in den Zeilen).
- Ton: locker, menschlich, ausführlich – als würde Mike es einem Freund erklären.
- Letzte Folie = Foto von Mike + CTA (Workbook/Check, "Link in meinem Profil"). Keine Domain.

Aufruf: python3 tools/build_posts.py tools/specs_X.json <datum>
Spec-Beispiel: tools/specs_v2_beispiel.json
Folientypen: text, liste, vergleich, bewertung (ab 18.12. T7), diagramm, bild
Cover-Grafik ("art"): vs, icons, diagramm, bild, koerper (ab 11.12.: T3 Körper-Cover, Kopie Outlier @danielotmar_official „DER STRESS MUSKEL“; ab 15.12. T5: vorzeile/nachzeile + Zonen kopf/alle, Serien-Label „KÖRPER | 1/3“, Kopie @hokibalance)
Cover „bewertung“ (ab 18.12. T7): Kopie @dr.michael.lorrain „Neurologe bewertet“, Beispiel tools/specs_2026-12-18.json
Diagramme: toleranzfenster, stresskurve, zustaende, balken
Icons: Dateiname ohne .png aus tools/icons (Fluent 3D Emoji, MIT).
"""
import json, os, sys, pathlib, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H = 1080, 1920
BG = (250, 245, 238)
CARD = (255, 255, 255)
DARK = (24, 24, 24)
GREY = (70, 70, 70)
LIGHT = (140, 140, 140)
ACC = (196, 84, 52)      # Terrakotta
GREEN = (86, 150, 110)
BLUE = (88, 128, 186)
ORANGE = (226, 140, 60)
RED = (205, 80, 70)
HERE = pathlib.Path(__file__).resolve().parent
FD = HERE / 'fonts'
P = {k: str(FD / f'Poppins-{k}.ttf') for k in ['Regular', 'Medium', 'SemiBold', 'Bold', 'ExtraBold']}
ICONS, FR, GR = HERE / 'icons', HERE / 'frames', HERE / 'grafiken'
X0 = 80                    # linker Rand
TW = W - 2 * X0            # Textbreite
TOP, BOTTOM = 170, 1560    # sichere Zone (TikTok-UI unten/rechts)


def F(w, s):
    return ImageFont.truetype(P[w], s)


def icon(name, size):
    im = Image.open(ICONS / f'{name}.png').convert('RGBA')
    im.thumbnail((size, size), Image.LANCZOS)
    return im


def paste_icon(base, name, x, y, size, shadow=True):
    ic = icon(name, size)
    if shadow:
        sh = Image.new('RGBA', base.size, (0, 0, 0, 0))
        a = ic.split()[3].point(lambda v: int(v * 0.18))
        blk = Image.new('RGBA', ic.size, (0, 0, 0, 255)); blk.putalpha(a)
        sh.paste(blk, (x + 6, y + 14), blk)
        sh = sh.filter(ImageFilter.GaussianBlur(12))
        base.alpha_composite(sh)
    base.alpha_composite(ic, (x, y))
    return ic.size


# ---------- Text ----------
def tokens(para):
    """(wort, fett, klebt_an_vorherigem)"""
    out, prev = [], ''
    for i, part in enumerate(para.split('**')):
        for j, w in enumerate(part.split(' ')):
            if w:
                glue = j == 0 and i > 0 and out != [] and prev != '' and not prev.endswith(' ')
                out.append((w, i % 2 == 1, glue))
        prev = part if part else prev
    return out


def rich(d, x, y, text, size, maxw, color=GREY, bold=DARK, lh=1.42, dry=False, wb='SemiBold', wr='Regular'):
    fr, fb = F(wr, size), F(wb, size)
    sp = d.textlength(' ', font=fr)
    for para in text.split('\n'):
        if para.strip() == '':
            y += int(size * 0.75); continue
        line, lw = [], 0
        def flush(line, y):
            cx = x
            for k, (w, b, g) in enumerate(line):
                f = fb if b else fr
                if g and k > 0:
                    cx -= sp
                if not dry:
                    d.text((cx, y), w, font=f, fill=bold if b else color)
                cx += d.textlength(w, font=f) + sp
            return y + int(size * lh)
        toks = tokens(para)
        # geklebte Tokens zu Gruppen, damit nicht dazwischen umbrochen wird
        groups = []
        for t in toks:
            if t[2] and groups: groups[-1].append(t)
            else: groups.append([t])
        for g in groups:
            gw = sum(d.textlength(w, font=fb if b else fr) for w, b, _ in g)
            if line and lw + gw > maxw:
                y = flush(line, y); line, lw = [], 0
            if not line:
                g = [(g[0][0], g[0][1], False)] + g[1:]
            line.extend(g); lw += gw + sp
        if line:
            y = flush(line, y)
    return y


def headline(d, x, y, text, size, maxw, color=DARK, weight='Bold', lh=1.15, dry=False):
    """Headline, **Wort** = Akzentfarbe."""
    return rich(d, x, y, text, size, maxw, color=color, bold=ACC, lh=lh, dry=dry, wb=weight, wr=weight)


def fit(d, text, maxw, maxh, sizes, fn, **kw):
    for s in sizes:
        h = fn(d, 0, 0, text, s, maxw, dry=True, **kw)
        if h <= maxh:
            return s, h
    return sizes[-1], fn(d, 0, 0, text, sizes[-1], maxw, dry=True, **kw)


def arrow(d, x, yc, col, L=46):
    d.line([(x, yc), (x + L, yc)], fill=col, width=7)
    d.polygon([(x + L + 6, yc), (x + L - 14, yc - 16), (x + L - 14, yc + 16)], fill=col)


def center(im, lay, y_end):
    """Inhalt (ab TOP gezeichnet) vertikal in der sicheren Zone zentrieren."""
    off = max(0, (BOTTOM - y_end) // 2 - 20)
    im.alpha_composite(lay, (0, off))
    return im


def base():
    return Image.new('RGBA', (W, H), BG + (255,))


def handle(d, light=False):
    d.text((W - 330, H - 300), '@mikebuchberger', font=F('Medium', 30), fill=(230, 230, 230) if light else LIGHT)


def pager(d, i, n):
    d.text((X0, TOP - 70), f'{i}/{n}', font=F('SemiBold', 30), fill=LIGHT)


def card(im, box, r=36, fill=CARD):
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([box[0], box[1] + 10, box[2], box[3] + 10], r, fill=(0, 0, 0, 28))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    ImageDraw.Draw(im).rounded_rectangle(box, r, fill=fill)


# ---------- Diagramme (2x gezeichnet, dann verkleinert) ----------
def diagramm(name, w, h, p=None):
    p = p or {}
    S = 2
    im = Image.new('RGBA', (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = lambda wt, s: F(wt, s * S)
    if name == 'toleranzfenster':
        top, bot = int(h * S * 0.30), int(h * S * 0.68)
        d.rectangle([0, 0, w * S, top], fill=(RED + (40,)))
        d.rectangle([0, top, w * S, bot], fill=(GREEN + (55,)))
        d.rectangle([0, bot, w * S, h * S], fill=(BLUE + (40,)))
        lab = p.get('labels', ['Übererregung: Panik, Wut, Unruhe', 'Dein Toleranzfenster', 'Untererregung: leer, taub, weg'])
        d.text((24 * S, 18 * S), lab[0], font=f('SemiBold', 30), fill=RED)
        d.text((24 * S, top + 14 * S), lab[1], font=f('SemiBold', 30), fill=(50, 110, 70))
        d.text((24 * S, h * S - 58 * S), lab[2], font=f('SemiBold', 30), fill=BLUE)
        mid = (top + bot) / 2; pts = []
        for i in range(0, w * S, 4):
            t = i / (w * S)
            amp = (bot - top) * 0.28 if t < 0.62 else (bot - top) * (0.28 + (t - 0.62) * 3.2)
            pts.append((i, mid - math.sin(t * 16) * amp))
        d.line(pts, fill=DARK, width=7 * S, joint='curve')
    elif name == 'stresskurve':
        ax0, ay0, ax1, ay1 = 30 * S, 30 * S, w * S - 20 * S, h * S - 70 * S
        d.line([(ax0, ay0), (ax0, ay1), (ax1, ay1)], fill=LIGHT, width=4 * S)
        lab = p.get('labels', ['gesunder Stress', 'Dauerstress', 'Zeit'])
        def curve(stay):
            pts = []
            for i in range(0, ax1 - ax0, 4):
                t = i / (ax1 - ax0)
                v = math.exp(-((t - 0.25) / 0.09) ** 2) if not stay else (math.exp(-((t - 0.25) / 0.09) ** 2) if t < 0.25 else 0.82 + 0.1 * math.sin(t * 30))
                pts.append((ax0 + i, ay1 - 12 * S - v * (ay1 - ay0 - 40 * S)))
            return pts
        d.line(curve(False), fill=GREEN, width=8 * S, joint='curve')
        d.line(curve(True), fill=RED, width=8 * S, joint='curve')
        d.text((ax1 - 230 * S, ay1 - 80 * S), lab[0], font=f('SemiBold', 30), fill=GREEN)
        d.text((ax1 - 230 * S, ay0 + 10 * S), lab[1], font=f('SemiBold', 30), fill=RED)
        d.text((ax1 - 90 * S, ay1 + 16 * S), lab[2], font=f('Medium', 28), fill=LIGHT)
    elif name == 'zustaende':
        lab = p.get('labels', [['Sicher & verbunden', 'ruhig, neugierig, offen'], ['Kampf oder Flucht', 'Unruhe, Druck, Gereiztheit'], ['Erstarrung', 'leer, müde, abgeschaltet']])
        cols = [GREEN, ORANGE, BLUE]
        n = len(lab); gap = 22 * S; bh = (h * S - gap * (n - 1)) // n
        for i, (a, b) in enumerate(lab):
            y = i * (bh + gap)
            d.rounded_rectangle([0, y, w * S, y + bh], 28 * S, fill=cols[i] + (45,))
            d.rounded_rectangle([0, y, 18 * S, y + bh], 9 * S, fill=cols[i])
            d.text((44 * S, y + bh // 2 - 54 * S), a, font=f('Bold', 50), fill=DARK)
            d.text((44 * S, y + bh // 2 + 8 * S), b, font=f('Regular', 38), fill=GREY)
    elif name == 'balken':
        items = p['items']  # [[label, wert 0-100], ...]
        n = len(items); bh = 64 * S; gap = (h * S - n * bh) // max(1, n)
        for i, (lab, v) in enumerate(items):
            y = i * (bh + gap) + gap // 2
            d.text((0, y - 44 * S), lab, font=f('SemiBold', 32), fill=DARK)
            d.rounded_rectangle([0, y, w * S, y + bh // 1.4], 20 * S, fill=(0, 0, 0, 18))
            d.rounded_rectangle([0, y, int(w * S * v / 100), y + bh // 1.4], 20 * S, fill=[ACC, GREEN, BLUE, ORANGE][i % 4])
    return im.resize((w, h), Image.LANCZOS)


def grafik(fn, w, h):
    g = Image.open(GR / fn).convert('RGBA'); g.thumbnail((w - 40, h - 40), Image.LANCZOS)
    box = Image.new('RGBA', (g.width + 40, g.height + 40), (255, 255, 255, 255)); box.alpha_composite(g, (20, 20))
    return box


def koerper(zone, w, h):
    """Schematische Körper-Silhouette (vereinfacht, kein Anatomiebild) mit leuchtender Zone."""
    S = 2
    im = Image.new('RGBA', (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx = w * S // 2; u = h * S / 100.0
    body = (226, 214, 200, 255)
    d.ellipse([cx - 9*u, 2*u, cx + 9*u, 21*u], fill=body)                     # Kopf
    d.rectangle([cx - 4*u, 19*u, cx + 4*u, 25*u], fill=body)                  # Hals
    d.polygon([(cx - 19*u, 26*u), (cx + 19*u, 26*u), (cx + 15*u, 58*u), (cx - 15*u, 58*u)], fill=body)  # Rumpf
    d.rounded_rectangle([cx - 19*u, 24*u, cx + 19*u, 32*u], int(4*u), fill=body)
    def limb(pts, wd):
        d.line(pts, fill=body, width=int(wd), joint='curve')
        for (x, y) in pts:
            d.ellipse([x - wd/2, y - wd/2, x + wd/2, y + wd/2], fill=body)
    for sx in (-1, 1):                                                          # Arme
        limb([(cx + sx*17*u, 29*u), (cx + sx*23*u, 50*u), (cx + sx*25*u, 68*u)], 6.5*u)
    d.polygon([(cx - 15*u, 57*u), (cx + 15*u, 57*u), (cx + 17*u, 66*u), (cx - 17*u, 66*u)], fill=body)  # Becken
    for sx in (-1, 1):                                                          # Beine
        limb([(cx + sx*9*u, 64*u), (cx + sx*10.5*u, 96*u)], 11*u)
    for k in range(13):                                                         # Wirbelsäule
        y = 27*u + k*2.6*u
        d.rounded_rectangle([cx - 1.6*u, y, cx + 1.6*u, y + 1.8*u], int(0.6*u), fill=(196, 180, 164, 255))
    glow = Image.new('RGBA', im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(glow)
    col = ACC + (255,)
    if zone == 'psoas':
        for sx in (-1, 1):
            g.line([(cx + sx*1*u, 46*u), (cx + sx*6*u, 58*u), (cx + sx*10*u, 69*u)], fill=col, width=int(4*u), joint='curve')
    elif zone == 'zwerchfell':
        g.arc([cx - 17*u, 36*u, cx + 17*u, 56*u], 180, 360, fill=col, width=int(3*u))
    elif zone == 'kiefer':
        g.arc([cx - 8*u, 6*u, cx + 8*u, 21*u], 20, 160, fill=col, width=int(2.4*u))
    elif zone == 'nacken':
        g.line([(cx - 10*u, 25*u), (cx, 20*u), (cx + 10*u, 25*u)], fill=col, width=int(3.5*u), joint='curve')
    elif zone == 'kopf':  # T5 (15.12.): Kopf/Gedanken, Ring um den Kopf
        g.ellipse([cx - 12*u, -1*u, cx + 12*u, 24*u], outline=col, width=int(2.4*u))
    elif zone == 'alle':  # T5 (15.12.): Ganzkörper, mehrere Stresszonen gleichzeitig
        g.arc([cx - 8*u, 6*u, cx + 8*u, 21*u], 20, 160, fill=col, width=int(2.4*u))
        for sx in (-1, 1):
            g.line([(cx + sx*6*u, 26*u), (cx + sx*17*u, 28*u)], fill=col, width=int(3*u))
        g.arc([cx - 17*u, 36*u, cx + 17*u, 56*u], 180, 360, fill=col, width=int(3*u))
        for sx in (-1, 1):
            g.line([(cx + sx*1*u, 48*u), (cx + sx*6*u, 58*u), (cx + sx*10*u, 69*u)], fill=col, width=int(3*u), joint='curve')
    im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(3*u)))
    im.alpha_composite(glow)
    if zone in ('kiefer', 'nacken', 'kopf'):
        im = im.crop((int(cx - 30*u), 0, int(cx + 30*u), int(60*u)))
    return im.resize((w, h), Image.LANCZOS)


def cover_koerper(spec):
    """T3 Körper-Cover: Label-Pille, riesiger Titel in Versalien, Unterzeile, Körpergrafik mit Zone."""
    im = base(); d = ImageDraw.Draw(im); art = spec['art']
    lab = art.get('label', 'DEIN KÖRPER'); fl = F('Bold', 34)
    lw = d.textlength(lab, font=fl)
    d.rounded_rectangle([W/2 - lw/2 - 34, 150, W/2 + lw/2 + 34, 214], 32, outline=ACC, width=3)
    d.text((W/2 - lw/2, 160), lab, font=fl, fill=ACC)
    y = 250
    if art.get('vorzeile'):  # T5: „So fühlt sich“ klein über dem Versalien-Titel (Kopie hōki)
        fv = F('Bold', 64); tw = d.textlength(art['vorzeile'], font=fv)
        d.text((W/2 - tw/2, y), art['vorzeile'], font=fv, fill=DARK); y += 84
    for ln in art['titel'].split('\n'):
        ft = F('ExtraBold', 132)
        while d.textlength(ln, font=ft) > W - 120: ft = F('ExtraBold', ft.size - 6)
        tw = d.textlength(ln, font=ft); d.text((W/2 - tw/2, y), ln, font=ft, fill=DARK); y += int(ft.size * 1.08)
    if art.get('nachzeile'):
        fv = F('Bold', 64); tw = d.textlength(art['nachzeile'], font=fv)
        d.text((W/2 - tw/2, y), art['nachzeile'], font=fv, fill=DARK); y += 84
    y += 40
    size, _ = fit(d, spec['hook'], TW, 200, [50, 46, 42], headline, weight='SemiBold')
    y = headline(d, X0, y, spec['hook'], size, TW, color=GREY, weight='SemiBold') + 40
    gh = 1570 - y
    ratio = 1.0 if art['zone'] in ('kiefer', 'nacken', 'kopf') else 0.62
    k = koerper(art['zone'], int(gh * ratio), gh)
    im.alpha_composite(k, ((W - k.width) // 2, y))
    d = ImageDraw.Draw(im)
    if art.get('pfeil'):
        d.text((X0, 1600), art['pfeil'], font=F('SemiBold', 30), fill=LIGHT)
    d.text((W - X0 - 150, 1600), 'swipe', font=F('SemiBold', 36), fill=ACC)
    arrow(d, W - X0 - 30, 1626, ACC, 30)
    return im


# ---------- Folien ----------
def cover(spec):
    if spec.get('art', {}).get('type') == 'koerper':
        return cover_koerper(spec)
    if spec.get('art', {}).get('type') == 'bewertung':
        return cover_bewertung(spec)
    im = base(); d = ImageDraw.Draw(im)
    art = spec.get('art', {'type': 'icons', 'icons': ['brain']})
    gy0, gy1 = 240, 1000
    t = art['type']
    if t == 'vs':
        L, R = art['left'], art['right']
        for k, (side, col) in enumerate([(L, BLUE), (R, ACC)]):
            x = 70 + k * 490
            card(im, (x, gy0 + 40, x + 450, gy1 - 20), 44)
            paste_icon(im, side['icon'], x + 225 - 140, gy0 + 110, 280)
            d = ImageDraw.Draw(im)
            ff = F('Bold', 46)
            for j, ln in enumerate(side['label'].split('\n')):
                tw = d.textlength(ln, font=ff)
                d.text((x + 225 - tw / 2, gy0 + 450 + j * 60), ln, font=ff, fill=col)
        d.ellipse([W / 2 - 70, gy0 + 290, W / 2 + 70, gy0 + 430], fill=DARK)
        tw = d.textlength('vs', font=F('ExtraBold', 60))
        d.text((W / 2 - tw / 2, gy0 + 318), 'vs', font=F('ExtraBold', 60), fill='white')
    elif t == 'icons':
        ics = art['icons']
        if len(ics) == 1:
            paste_icon(im, ics[0], W // 2 - 300, gy0 + 40, 600)
        else:
            sizes = [420, 300, 260][:len(ics)]
            pos = [(W // 2 - 210, gy0 + 120), (90, gy0 + 20), (W - 350, gy0 + 380)]
            for nm, s, (x, y) in list(zip(ics, sizes, pos))[::-1]:
                paste_icon(im, nm, x, y, s)
    elif t == 'diagramm':
        card(im, (60, gy0, W - 60, gy1), 44)
        im.alpha_composite(diagramm(art['name'], W - 200, gy1 - gy0 - 120, art), (100, gy0 + 60))
    elif t == 'bild':
        g = grafik(art['file'], W - 160, gy1 - gy0)
        im.alpha_composite(g, ((W - g.width) // 2, gy0 + (gy1 - gy0 - g.height) // 2))
    d = ImageDraw.Draw(im)
    if art.get('quelle'):
        d.text((X0, gy1 + 10), art['quelle'], font=F('Regular', 22), fill=LIGHT)
    size, hh = fit(d, spec['hook'], TW, 420, [92, 86, 80, 74, 68], headline, weight='ExtraBold')
    y = headline(d, X0, 1060, spec['hook'], size, TW, weight='ExtraBold')
    if spec.get('sub'):
        rich(d, X0, y + 24, spec['sub'], 42, TW, color=GREY, bold=DARK)
    if spec.get('swipe', True):
        d.text((X0, 1600), 'swipe', font=F('SemiBold', 36), fill=ACC)
        arrow(d, X0 + 118, 1626, ACC, 44)
    return im


def _start(i, n):
    im = base(); d = ImageDraw.Draw(im); pager(d, i, n); handle(d)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    return im, lay, ImageDraw.Draw(lay)


def text_slide(s, i, n):
    im, lay, d = _start(i, n)
    y = TOP
    if s.get('icon'):
        paste_icon(lay, s['icon'], X0 - 10, y, 210); y += 250
    d = ImageDraw.Draw(lay)
    hs, _ = fit(d, s['title'], TW, 320, [76, 70, 64, 58], headline)
    y = headline(d, X0, y, s['title'], hs, TW) + 34
    room = BOTTOM - y
    if s.get('diagramm') or s.get('bild'):
        room -= 540
    bs, _ = fit(d, s['body'], TW, room, [54, 52, 50, 48, 46, 44, 42, 40, 38], rich)
    y = rich(d, X0, y, s['body'], bs, TW)
    if s.get('diagramm'):
        lay.alpha_composite(diagramm(s['diagramm'], TW, 460, s), (X0, y + 40)); y += 500
    if s.get('bild'):
        g = grafik(s['bild'], TW, 500); lay.alpha_composite(g, ((W - g.width) // 2, y + 30)); y += g.height + 30
    if s.get('quelle'):
        ImageDraw.Draw(lay).text((X0, y + 20), s['quelle'], font=F('Regular', 24), fill=LIGHT); y += 50
    return center(im, lay, y)


def liste(s, i, n):
    im, lay, d = _start(i, n)
    hs, _ = fit(d, s['title'], TW, 280, [72, 66, 60, 56], headline)
    y = headline(d, X0, TOP, s['title'], hs, TW) + 34
    if s.get('intro'):
        y = rich(d, X0, y, s['intro'], 44, TW) + 20
    items = s['items']  # [[icon, text], ...]
    room = (BOTTOM - y) // len(items) - 28
    ts = min(fit(d, t, TW - 200, room - 60, [46, 44, 42, 40, 38, 36, 34], rich)[0] for _, t in items)
    for ic, txt in items:
        th = rich(d, 0, 0, txt, ts, TW - 200, dry=True)
        ch = max(170, th + 64)
        card(lay, (X0 - 20, y, W - X0 + 20, y + ch), 32)
        paste_icon(lay, ic, X0 + 8, y + (ch - 130) // 2, 130, shadow=False)
        d = ImageDraw.Draw(lay)
        rich(d, X0 + 170, y + (ch - th) // 2 + 6, txt, ts, TW - 200)
        y += ch + 28
    return center(im, lay, y)


def vergleich(s, i, n):
    """Zwei Spalten: links/rechts mit Icon + Überschrift, dann Zeilenpaare."""
    im, lay, d = _start(i, n)
    hs, _ = fit(d, s['title'], TW, 260, [70, 64, 58, 54], headline)
    y = headline(d, X0, TOP, s['title'], hs, TW) + 36
    cw = (W - 2 * 50 - 30) // 2
    cols = [(50, BLUE), (50 + cw + 30, ACC)]
    for (x, col), side in zip(cols, [s['links'], s['rechts']]):
        paste_icon(lay, side['icon'], x + cw // 2 - 80, y, 160, shadow=False)
        d = ImageDraw.Draw(lay); ff = F('Bold', 44)
        tw = d.textlength(side['label'], font=ff)
        d.text((x + cw / 2 - tw / 2, y + 170), side['label'], font=ff, fill=col)
    y += 260
    rows = s['zeilen']  # [[links, rechts], ...]
    room = (BOTTOM - y) // len(rows) - 22
    ts = min(fit(d, t, cw - 64, room - 56, [42, 40, 38, 36, 34, 32, 30], rich)[0] for r in rows for t in r)
    for a, b in rows:
        ha = rich(d, 0, 0, a, ts, cw - 64, dry=True); hb = rich(d, 0, 0, b, ts, cw - 64, dry=True)
        ch = max(ha, hb) + 60
        for (x, col), t in zip(cols, [a, b]):
            card(lay, (x, y, x + cw, y + ch), 28)
            d = ImageDraw.Draw(lay)
            d.rounded_rectangle([x, y, x + 12, y + ch], 6, fill=col)
            rich(d, x + 38, y + 30, t, ts, cw - 64)
        y += ch + 22
    return center(im, lay, y)


def cta(spec):
    photo = spec.get('foto', 'kakao.jpg')
    im = Image.open(FR / photo).convert('RGB').resize((W, H))
    im = ImageEnhance.Brightness(im.filter(ImageFilter.GaussianBlur(2))).enhance(0.5).convert('RGBA')
    d = ImageDraw.Draw(im)
    y = 560
    y = rich(d, X0, y, spec['frage'], 76, TW, color='white', bold=(255, 200, 170), lh=1.15, wb='ExtraBold', wr='ExtraBold') + 40
    txt = spec.get('text', 'Wenn du da tiefer reinwillst: Mein Workbook **„7 Tage raus aus dem Muster“** und der **Nervensystem-Check** sind gratis.')
    y = rich(d, X0, y, txt, 44, TW, color=(235, 235, 235), bold='white') + 40
    d.rounded_rectangle([X0, y, X0 + 650, y + 104], radius=52, fill=BG)
    arrow(d, X0 + 44, y + 52, ACC)
    d.text((X0 + 110, y + 24), 'Link in meinem Profil', font=F('Bold', 44), fill=DARK)
    rich(d, X0, y + 170, spec.get('folg', 'Folg mir, wenn du mehr über Nervensystem und innere Muster willst.'), 36, TW, color=(225, 225, 225), bold='white')
    handle(d, light=True)
    return im


# ---------- T7 (18.12.2026): „Coach bewertet“ – Kopie Outlier @dr.michael.lorrain „Neurologe bewertet: Schlaf“ (533,7 Tsd. = 147x Median) ----------
def score_col(v):
    return RED if v <= 3 else (ORANGE if v <= 6 else GREEN)


def score_ring(v, size, label=None):
    """Kreis mit Bogen v/10 und großer Zahl in der Mitte."""
    u = 4; S = size * u
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); g = ImageDraw.Draw(im)
    w = int(S * 0.085); pad = w
    g.ellipse([pad, pad, S - pad, S - pad], outline=(232, 224, 214), width=w)
    col = score_col(v) if isinstance(v, (int, float)) else ACC
    frac = (v / 10) if isinstance(v, (int, float)) else 0.75
    g.arc([pad, pad, S - pad, S - pad], -90, -90 + 360 * frac, fill=col, width=w)
    txt = str(v) if label is None else label
    ft = ImageFont.truetype(P['ExtraBold'], int(S * 0.34))
    tw = g.textlength(txt, font=ft); bb = g.textbbox((0, 0), txt, font=ft)
    g.text(((S - tw) / 2, S * 0.40 - (bb[3] - bb[1]) / 2 - bb[1]), txt, font=ft, fill=col if label is None else DARK)
    f2 = ImageFont.truetype(P['Bold'], int(S * 0.11))
    t2 = '/10'; tw2 = g.textlength(t2, font=f2)
    g.text(((S - tw2) / 2, S * 0.64), t2, font=f2, fill=LIGHT)
    return im.resize((size, size), Image.LANCZOS)


def cover_bewertung(spec):
    """Label-Pille „NERVENSYSTEM-COACH BEWERTET“, Versalien-Titel, Icon-Reihe mit ?/10-Ring, Hook."""
    im = base(); d = ImageDraw.Draw(im); art = spec['art']
    lab = art.get('label', 'NERVENSYSTEM-COACH BEWERTET'); fl = F('Bold', 34)
    lw = d.textlength(lab, font=fl)
    d.rounded_rectangle([W/2 - lw/2 - 34, 170, W/2 + lw/2 + 34, 234], 32, fill=DARK)
    d.text((W/2 - lw/2, 180), lab, font=fl, fill='white')
    y = 290
    for ln in art['titel'].split('\n'):
        ft = F('ExtraBold', 128)
        while d.textlength(ln, font=ft) > W - 120: ft = F('ExtraBold', ft.size - 6)
        tw = d.textlength(ln, font=ft); d.text((W/2 - tw/2, y), ln, font=ft, fill=DARK); y += int(ft.size * 1.08)
    y += 50
    # Icon-Reihe um den ?/10-Ring
    ring = score_ring(None, 380, label='?')
    ics = art.get('icons', [])[:4]
    im.alpha_composite(ring, ((W - 380) // 2, y))
    pos = [(70, y + 10), (W - 70 - 200, y + 10), (110, y + 220), (W - 110 - 200, y + 220)]
    for nm, (x, yy) in zip(ics, pos):
        paste_icon(im, nm, x, yy, 200)
    d = ImageDraw.Draw(im)
    y += 460
    size, _ = fit(d, spec['hook'], TW, 330, [74, 68, 62, 58], headline, weight='ExtraBold')
    y = headline(d, X0, y, spec['hook'], size, TW, weight='ExtraBold')
    if spec.get('sub'):
        rich(d, X0, y + 20, spec['sub'], 42, TW, color=GREY, bold=DARK)
    d.text((X0, 1600), 'swipe', font=F('SemiBold', 36), fill=ACC)
    arrow(d, X0 + 118, 1626, ACC, 44)
    return im


def bewertung(s, i, n):
    """Eine Gewohnheit pro Folie: Icon + Name, großer Score-Ring, kurze Begründung."""
    im, lay, d = _start(i, n)
    y = TOP
    paste_icon(lay, s['icon'], X0 - 10, y, 190)
    ring = score_ring(s['score'], 300)
    lay.alpha_composite(ring, (W - X0 - 300, y - 20))
    d = ImageDraw.Draw(lay)
    y += 310
    hs, _ = fit(d, s['title'], TW, 260, [78, 72, 66, 60], headline)
    y = headline(d, X0, y, s['title'], hs, TW) + 18
    verdict = s.get('urteil')
    if verdict:
        d.text((X0, y), verdict, font=F('Bold', 46), fill=score_col(s['score'])); y += 80
    bs, _ = fit(d, s['body'], TW, BOTTOM - y, [52, 50, 48, 46, 44, 42, 40], rich)
    y = rich(d, X0, y, s['body'], bs, TW)
    return center(im, lay, y)


TYPES = {'text': text_slide, 'liste': liste, 'vergleich': vergleich, 'bewertung': bewertung}


def build(spec, outdir):
    os.makedirs(outdir, exist_ok=True)
    n = len(spec['slides']) + 2
    slides = [cover(spec['cover'])]
    for k, s in enumerate(spec['slides'], 2):
        slides.append(TYPES[s.get('typ', 'text')](s, k, n))
    slides.append(cta(spec['cta']))
    for k, im in enumerate(slides, 1):
        im.convert('RGB').save(f'{outdir}/{k:02d}.jpg', quality=92)
    return len(slides)


if __name__ == '__main__':
    specs = json.load(open(sys.argv[1]))
    for k, spec in specs.items():
        print(k, build(spec, str(HERE.parent / f'{sys.argv[2]}_{k}')))

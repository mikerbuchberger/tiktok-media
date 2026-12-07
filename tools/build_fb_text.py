"""Facebook-Textpost im X/Twitter-Look als 6-Sekunden-Loop-Video (ab 07.12.2026).

Look wie Mikes Canva-Vorlage „Text Posts neu“: weißer Hintergrund, rundes Profilbild,
„Mike Buchberger“ fett + @mikebuchberger, darunter Text in Poppins, **fett** für Kernsätze.
Ausgabe: 1080x1920 MP4 (Inhalt mittig, für Reels) + PNG-Vorschau.

Aufruf: python3 tools/build_fb_text.py tools/fb_texte.json [id ...]
fb_texte.json: {"posts": [{"id": "FB01", "text": "...", "caption": "...", "status": "bereit"}]}
"""
import json, sys, subprocess, pathlib
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_posts import rich, F, fit

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / 'facebook'
W, H = 1080, 1920
X0, TW = 86, 1080 - 2 * 86


def avatar(size):
    a = Image.open(HERE / 'avatar.png').convert('RGB').resize((size, size), Image.LANCZOS)
    m = Image.new('L', (size * 4, size * 4), 0)
    ImageDraw.Draw(m).ellipse([6, 6, size * 4 - 6, size * 4 - 6], fill=255)
    out = Image.new('RGBA', (size, size)); out.paste(a, (0, 0), m.resize((size, size), Image.LANCZOS))
    return out


def render(text):
    im = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(im)
    size, th = fit(d, text, TW, 1150, [50, 48, 46, 44, 42, 40, 38, 36], rich)
    block = 140 + 50 + th
    y0 = (H - block) // 2
    av = avatar(140); im.paste(av, (X0 - 10, y0), av)
    d.text((X0 + 160, y0 + 22), 'Mike Buchberger', font=F('Bold', 46), fill=(10, 10, 10))
    d.text((X0 + 160, y0 + 78), '@mikebuchberger', font=F('Regular', 40), fill=(40, 40, 40))
    rich(d, X0, y0 + 190, text, size, TW, color=(15, 15, 15), bold=(0, 0, 0), lh=1.45, wb='SemiBold')
    return im


def video(png, mp4, sec=6):
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-loop', '1', '-i', str(png),
                    '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-t', str(sec),
                    '-c:v', 'libx264', '-preset', 'veryfast', '-tune', 'stillimage', '-r', '30',
                    '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-shortest', '-movflags', '+faststart', str(mp4)], check=True)


if __name__ == '__main__':
    data = json.load(open(sys.argv[1]))
    want = set(sys.argv[2:])
    OUT.mkdir(exist_ok=True)
    for p in data['posts']:
        if want and p['id'] not in want:
            continue
        png, mp4 = OUT / f"{p['id']}.png", OUT / f"{p['id']}.mp4"
        render(p['text']).save(png)
        video(png, mp4)
        print(p['id'], mp4)

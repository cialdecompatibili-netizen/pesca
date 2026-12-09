# Logo/favicon pesciolino a tutto campo: sfondo meta' giallo fluo / meta' arancione fluo (galleggianti), niente bordo.
# Uso dalla radice del sito: python automation/genera_logo_pesce.py   (stessi file di genera_logo.py)
import os
from PIL import Image, ImageDraw
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, 'assets', 'images')
Y, O, F = '#fff200', '#ff6a00', '#10303d'
svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="32" fill="%s"/><rect y="32" width="64" height="32" fill="%s"/>'
  '<polygon points="16,18 28,5 40,17" fill="%s"/><polygon points="44,32 63,12 63,52" fill="%s"/><ellipse cx="26" cy="32" rx="25" ry="18" fill="%s"/>'
  '<circle cx="13" cy="27" r="5" fill="#fff"/><circle cx="12" cy="27" r="2.4" fill="%s"/></svg>\n' % (Y, O, F, F, F, F))
open(os.path.join(IMG, 'favicon.svg'), 'w', encoding='utf-8', newline='\n').write(svg)
def render(N):
    S = 8; M = N * S; k = M / 64
    im = Image.new('RGB', (M, M), Y); d = ImageDraw.Draw(im)
    d.rectangle((0, M // 2, M, M), fill=O)
    P = lambda pts: [(x * k, y * k) for x, y in pts]
    d.polygon(P([(16, 18), (28, 5), (40, 17)]), fill=F)
    d.polygon(P([(44, 32), (63, 12), (63, 52)]), fill=F)
    d.ellipse((1 * k, 14 * k, 51 * k, 50 * k), fill=F)
    d.ellipse((8 * k, 22 * k, 18 * k, 32 * k), fill='#fff')
    d.ellipse((9.6 * k, 24.6 * k, 14.4 * k, 29.4 * k), fill=F)
    return im.resize((N, N), Image.LANCZOS)
for n, name in ((32, 'favicon-32.png'), (72, 'logo-72.png'), (192, 'favicon-192.png'), (512, 'favicon-512.png'), (180, 'apple-touch-icon.png')):
    render(n).save(os.path.join(IMG, name))
ico = render(256)
ico.save(os.path.join(IMG, 'favicon.ico'), sizes=[(16, 16), (32, 32), (48, 48)])
ico.save(os.path.join(ROOT, 'favicon.ico'), sizes=[(16, 16), (32, 32), (48, 48)])
print('logo pesce scritto')

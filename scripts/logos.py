import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
S=sys.argv[1].rstrip('/')+'/'; A=sys.argv[2].rstrip('/')+'/'  # source logos dir, output assets dir
# NOTE: Etihad/McLaren were finalised with alpha-aware versions (see README)
# Nabil badge: find the white ring circle, mask outside to transparent
im = Image.open(S+'nabil.png').convert('RGB'); a = np.asarray(im).astype(float)
bright = a.mean(2) > 60
ys, xs = np.nonzero(bright); cx, cy = (xs.min()+xs.max())/2, (ys.min()+ys.max())/2
r = max(xs.max()-xs.min(), ys.max()-ys.min())/2
print('nabil circle', cx, cy, r, im.size)
W, H = im.size; m = Image.new('L', (W*4, H*4), 0)
ImageDraw.Draw(m).ellipse([(cx-r+1)*4, (cy-r+1)*4, (cx+r-1)*4, (cy+r-1)*4], fill=255)
m = m.resize((W, H), Image.LANCZOS)
out = im.convert('RGBA'); out.putalpha(m)
box = (int(cx-r), int(cy-r), int(cx+r), int(cy+r)); out = out.crop(box)
out.resize((900, 900), Image.LANCZOS).save(A+'nabil_badge.png')
# Etihad: gold on white -> gold with alpha
im = Image.open(S+'etihad.png').convert('RGB'); a = np.asarray(im).astype(float)
alpha = np.clip((255 - a.min(2)) / (255 - 0) * 1.0, 0, 1)  # white -> 0
alpha = np.clip((255 - a.mean(2)) / 140, 0, 1)
rgb = np.zeros_like(a); rgb[..., 0], rgb[..., 1], rgb[..., 2] = 214, 170, 60  # brighter gold for dark bg
o = np.dstack([rgb, alpha*255]).astype(np.uint8); img = Image.fromarray(o, 'RGBA')
img = img.crop(img.getbbox()); img.thumbnail((1000, 1000), Image.LANCZOS); img.save(A+'etihad_gold.png')
# McLaren: black text -> white, papaya swoosh kept
im = Image.open(S+'mclaren.webp').convert('RGB'); a = np.asarray(im).astype(float)
sat = a.max(2) - a.min(2); dark = (255 - a.mean(2)) / 255
alpha = np.clip(np.maximum(dark*1.6, sat/120), 0, 1)
rgb = np.where((sat > 60)[..., None], a, 255)
o = np.dstack([rgb, alpha*255]).astype(np.uint8); img = Image.fromarray(o, 'RGBA')
img = img.crop(img.getbbox()); img = img.resize((img.width*3, img.height*3), Image.LANCZOS); img.save(A+'mclaren_white.png')
for f in ['nabil_badge.png','etihad_gold.png','mclaren_white.png']:
    print(f, Image.open(A+f).size)

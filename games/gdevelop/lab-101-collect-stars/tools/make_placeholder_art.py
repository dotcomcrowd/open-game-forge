# Draws the Lab 101 placeholder art (plain shapes) with Pillow.
# Licence: MIT (see LICENSE at the repo root).
import sys, math
from PIL import Image, ImageDraw
# Usage: python3 make_placeholder_art.py <output-folder>
out = sys.argv[1]
S = 4  # supersample
def save(img, name, size):
    img.resize(size, Image.LANCZOS).save(f"{out}/{name}", optimize=True)
# player: blue circle with white eye dot facing right
w=64; im=Image.new("RGBA",(w*S,w*S),(0,0,0,0)); d=ImageDraw.Draw(im)
d.ellipse([4*S,4*S,60*S,60*S],fill=(52,120,246,255),outline=(20,60,150,255),width=3*S)
d.ellipse([38*S,20*S,50*S,32*S],fill=(255,255,255,255)); d.ellipse([42*S,23*S,48*S,29*S],fill=(20,20,40,255))
save(im,"player.png",(w,w))
# star: yellow 5 point star
im=Image.new("RGBA",(w*S,w*S),(0,0,0,0)); d=ImageDraw.Draw(im)
c=32*S; pts=[]
for i in range(10):
    r=(28 if i%2==0 else 12)*S; a=-math.pi/2+i*math.pi/5
    pts.append((c+r*math.cos(a),c+r*math.sin(a)))
d.polygon(pts,fill=(255,205,40,255),outline=(200,140,0,255),width=2*S)
save(im,"star.png",(w,w))
# hazard: red square with dark X (spike block)
im=Image.new("RGBA",(w*S,w*S),(0,0,0,0)); d=ImageDraw.Draw(im)
d.rounded_rectangle([6*S,6*S,58*S,58*S],radius=8*S,fill=(226,62,62,255),outline=(130,20,20,255),width=3*S)
d.line([18*S,18*S,46*S,46*S],fill=(90,10,10,255),width=6*S); d.line([46*S,18*S,18*S,46*S],fill=(90,10,10,255),width=6*S)
save(im,"hazard.png",(w,w))
# background: 800x600 light green with subtle grid (tileable 64px)
bw,bh=800,600; im=Image.new("RGBA",(bw,bh),(196,232,190,255)); d=ImageDraw.Draw(im)
for x in range(0,bw,64): d.line([x,0,x,bh],fill=(180,220,174,255),width=1)
for y in range(0,bh,64): d.line([0,y,bw,y],fill=(180,220,174,255),width=1)
im.save(f"{out}/background.png",optimize=True)

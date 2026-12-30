import json, os
from PIL import Image, ImageDraw
ROOT = 'src/main/resources/assets/neonskins'
COLORS = ['ff2d55','2ee66b','b45cff','ff7a00','9fe8ff','8fe000','4a4a63','ff77c8',
          '2f6bff','ffc928','1fd6c1','eef4ff','a30f1f','fff04a','c8703c','1479a8']

def c(h, f=1.0):
    return tuple(min(255, int(int(h[i:i+2], 16) * f)) for i in (0, 2, 4)) + (255,)

def save(path, data):
    path = f'{ROOT}/{path}'
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if isinstance(data, dict):
        with open(path, 'w') as f:
            json.dump(data, f)
    else:
        data.save(path)

def outline(im):
    out = im.copy()
    for x in range(16):
        for y in range(16):
            near = any(0 <= x+a < 16 and 0 <= y+b < 16 and im.getpixel((x+a, y+b))[3]
                       for a, b in ((1,0), (-1,0), (0,1), (0,-1)))
            if near and not im.getpixel((x, y))[3]:
                out.putpixel((x, y), (20, 12, 32, 255))
    return out

def sword(d, h, n):
    wide = n % 2 == 1
    d.line((5,9,13,1), fill=c(h), width=2 if wide else 1)
    d.line((6,10,14,2), fill=c(h, .6))
    d.line((5,10,13,2), fill=c(h, 1.3))
    d.line((3,8,7,12), fill=c('ffd75e'))
    d.line((2,13,4,11), fill=c('5a2d6e'))

def chest(d, h, n):
    for r in ((2,2,5,5), (10,2,13,5), (4,4,11,13)):
        d.rectangle(r, fill=c(h))
    d.line((4,4,11,4), fill=c(h, 1.3))
    d.rectangle((7,7,8,8), fill=c('ffffff'))

def helmet(d, h, n):
    d.rectangle((3,4,12,8), fill=c(h))
    d.rectangle((2,8,4,11), fill=c(h, .7))
    d.rectangle((11,8,13,11), fill=c(h, .7))

def legs(d, h, n):
    d.rectangle((4,2,11,5), fill=c(h))
    d.rectangle((4,6,6,13), fill=c(h, .8))
    d.rectangle((9,6,11,13), fill=c(h, .8))

def boots(d, h, n):
    for r in ((3,5,6,13), (9,5,12,13), (2,11,6,13), (9,11,13,13)):
        d.rectangle(r, fill=c(h))

def pearl(d, h, n):
    d.ellipse((3,3,12,12), fill=c(h, .65))
    d.ellipse((5,5,10,10), fill=c(h))
    d.rectangle((5,5,6,6), fill=c('ffffff'))

def totem(d, h, n):
    d.rectangle((5,1,10,6), fill=c(h))
    d.rectangle((1,7,14,8), fill=c(h, .7))
    d.rectangle((4,7,11,11), fill=c(h))
    d.rectangle((6,12,9,14), fill=c(h, .6))
    d.point((6,3), fill=c('ffffff'))
    d.point((9,3), fill=c('ffffff'))

def worn(h, leggings):
    im = Image.new('RGBA', (64, 32))
    d = ImageDraw.Draw(im)
    def box(u, v, w, dp, rows):
        x = u
        for fw in (dp, w, dp, w):
            for r in rows:
                for k in range(fw):
                    face = w == 8 and dp == 8 and x == u + dp and r >= 3 and 0 < k < fw - 1
                    if not face:
                        edge = k in (0, fw-1) or r == rows[-1]
                        d.point((x+k, v+dp+r), fill=c(h, .65 if edge else 1.0))
            x += fw
    if leggings:
        box(16, 16, 8, 4, range(7, 12))
        box(0, 16, 4, 4, range(9))
    else:
        box(0, 0, 8, 8, range(8))
        d.rectangle((8, 0, 15, 7), fill=c(h, 1.15))
        box(16, 16, 8, 4, range(12))
        box(40, 16, 4, 4, range(6))
        box(0, 16, 4, 4, range(7, 12))
    return im

SHAPES = {'sword': sword, 'helmet': helmet, 'chestplate': chest, 'leggings': legs,
          'boots': boots, 'pearl': pearl, 'totem': totem}
for n, h in enumerate(COLORS):
    for kind, draw in SHAPES.items():
        name = f'{kind}_{n}'
        im = Image.new('RGBA', (16, 16))
        draw(ImageDraw.Draw(im), h, n)
        save(f'textures/item/{name}.png', outline(im))
        parent = 'item/handheld' if kind == 'sword' else 'item/generated'
        save(f'models/item/{name}.json', {'parent': parent, 'textures': {'layer0': f'neonskins:item/{name}'}})
        save(f'items/{name}.json', {'model': {'type': 'minecraft:model', 'model': f'neonskins:item/{name}'}})
    for layer in ('humanoid', 'humanoid_leggings'):
        save(f'textures/entity/equipment/{layer}/armor_{n}.png', worn(h, layer != 'humanoid'))
    save(f'equipment/armor_{n}.json', {'layers': {l: [{'texture': f'neonskins:armor_{n}'}]
                                                 for l in ('humanoid', 'humanoid_leggings')}})

#!/usr/bin/env python3
"""Render the annotated maps used by docs/WALKTHROUGH.md.

Every map is drawn from assets/world.txt with the game's own tiles, sprites and palettes,
so the maps follow the game when the world changes. Numbered markers are listed in CALLOUTS
below; their meaning is explained in the walkthrough.

Usage: python3 tools/maps.py  -> docs/maps/*.png   (needs Pillow)
"""
import contextlib
import io
import os
import sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import build  # noqa: E402
from preview import rgb, decode  # noqa: E402

OUT = os.path.join(ROOT, 'docs', 'maps')
SW, SH = 256, 176            # one screen, in pixels
GAP = 3                      # gap between screens, in unscaled pixels
VEIL = (255, 79, 216)        # outline for illusory tiles
GOLD = (255, 210, 63)
SAVE = (58, 160, 255)
INK = (14, 14, 18)
ART_ROBE = [0x13, 0x16, 0x17, 0x2A, 0x11]

# names used in the walkthrough (the game itself only names the areas)
NAMES = {
    ('ow', 0, 0): 'Old Wood', ('ow', 1, 0): 'North Glade', ('ow', 2, 0): 'Stone Field',
    ('ow', 3, 0): 'Ember Gate', ('ow', 4, 0): 'North Crags', ('ow', 5, 0): 'Spire Gate',
    ('ow', 0, 1): 'Still Lake', ('ow', 1, 1): 'Crossroads', ('ow', 2, 1): 'The Ruins',
    ('ow', 3, 1): 'Bramble Pass', ('ow', 4, 1): 'East Fork', ('ow', 5, 1): 'East Road',
    ('ow', 0, 2): 'Trial Grove', ('ow', 1, 2): 'The Sanctum', ('ow', 2, 2): 'Meadow',
    ('ow', 3, 2): 'Lake Road', ('ow', 4, 2): 'Three Ponds', ('ow', 5, 2): 'Shore Road',
    ('ow', 0, 3): 'West Marsh', ('ow', 1, 3): 'South Road', ('ow', 2, 3): 'South Shore',
    ('ow', 3, 3): 'Hidden Isle', ('ow', 4, 3): 'East Shore', ('ow', 5, 3): 'Tide Gate',
    ('ember', 1, 2): 'Entrance', ('ember', 0, 2): 'Guard room', ('ember', 0, 1): 'Shade maze',
    ('ember', 0, 0): 'Tome of Fire', ('ember', 1, 1): 'Lava hall', ('ember', 2, 1): 'Bramble court',
    ('ember', 2, 0): 'Brazier vault', ('ember', 2, 2): 'Lava cells', ('ember', 1, 0): 'Gale Warden',
    ('trial', 0, 0): 'Trial Cave',
    ('stone', 1, 2): 'Entrance', ('stone', 2, 2): 'Heart vault', ('stone', 1, 1): 'Pit hall',
    ('stone', 0, 1): 'Eye room', ('stone', 0, 0): 'Tome of Earth', ('stone', 2, 1): 'Cracked gallery',
    ('stone', 2, 0): 'Pit ring', ('stone', 1, 0): 'Mire Serpent',
    ('sky', 1, 2): 'Entrance', ('sky', 1, 1): 'Chasm hall', ('sky', 0, 1): 'Pit gallery',
    ('sky', 0, 0): 'Tome of Wind', ('sky', 2, 1): 'East landing', ('sky', 2, 0): 'Brazier vault',
    ('sky', 1, 0): 'Stone Colossus',
    ('tide', 1, 2): 'Entrance', ('tide', 1, 1): 'Flame hall', ('tide', 0, 1): 'Chasm gallery',
    ('tide', 0, 0): 'Tome of Water', ('tide', 2, 1): 'Flooded hall', ('tide', 2, 0): 'Brazier vault',
    ('tide', 1, 0): 'Cinder Drake',
    ('loom', 1, 2): 'Entrance', ('loom', 1, 1): 'Pillar hall', ('loom', 0, 1): 'West gallery',
    ('loom', 0, 0): 'Veil Mastery', ('loom', 2, 1): 'East gallery', ('loom', 2, 0): 'Brazier vault',
    ('loom', 1, 0): 'The Unweaver',
}

# markers: (label, gx, gy, tile x, tile y); tile coordinates may be fractional
CALLOUTS = {
    'world': [
        ('1', 1, 2, 7, 4.6), ('2', 3, 1, 9.6, 0.6), ('3', 3, 0, 8.6, 1), ('4', 0, 2, 7.6, 3.2),
        ('5', 0, 0, 5.6, 1.2), ('6', 3, 1, 13.6, 5), ('7', 5, 0, 8.6, 0.8), ('8', 5, 3, 9.6, 4),
        ('9', 1, 2, 4.2, 2.2), ('H', 3, 3, 13.4, 7.6),
    ],
    'vale_west': [
        ('1', 1, 2, 9.2, 3.9), ('2', 2, 1, 9.2, 5.3), ('3', 3, 1, 5, 3.1), ('4', 3, 3, 4.2, 2),
        ('5', 3, 3, 9, 5.9), ('6', 3, 3, 13.2, 8), ('7', 3, 1, 9.4, 0.4), ('8', 3, 0, 8.4, 1),
        ('9', 0, 2, 6, 6.2), ('10', 0, 2, 6, 2), ('11', 0, 1, 4.2, 9), ('12', 0, 0, 11.2, 2),
        ('13', 0, 0, 4, 4.2), ('14', 0, 0, 5.3, 0.8), ('15', 3, 1, 13.7, 5), ('16', 1, 2, 4, 3),
    ],
    'vale_east': [
        ('1', 4, 1, 4.2, 3), ('2', 5, 0, 5.2, 8), ('3', 5, 0, 9.4, 2), ('4', 5, 0, 7, 0),
        ('5', 5, 3, 5.2, 9), ('6', 5, 3, 10.5, 1), ('7', 5, 3, 9.3, 4),
    ],
    'ember': [
        ('1', 0, 2, 7.5, 1.3), ('2', 0, 1, 5.3, 7), ('2', 0, 1, 10, 3), ('3', 0, 0, 8.4, 4),
        ('4', 1, 2, 4.2, 2), ('4', 1, 2, 10.8, 2), ('5', 1, 1, 9, 4.1), ('6', 2, 1, 5.9, 1.5),
        ('7', 2, 0, 3.4, 1.6), ('7', 2, 0, 11.6, 1.6), ('7', 2, 0, 7.5, 7), ('8', 1, 1, 7.5, 1.3),
        ('9', 1, 0, 9.6, 4), ('A', 2, 2, 2.3, 5),
    ],
    'trial': [('1', 0, 0, 8.4, 4), ('2', 0, 0, 9.4, 9)],
    'stone': [
        ('1', 1, 2, 4.2, 2), ('1', 1, 2, 10.8, 2), ('2', 2, 2, 8.8, 5), ('3', 0, 1, 7.5, 1.3),
        ('4', 0, 0, 8.4, 4), ('5', 1, 1, 7.9, 4.1), ('6', 2, 1, 7.5, 4.2), ('7', 2, 0, 2.2, 4.1),
        ('8', 1, 0, 9.2, 6),
    ],
    'sky': [
        ('1', 1, 2, 7.5, 1.3), ('2', 1, 1, 1.4, 6.2), ('3', 0, 1, 7.5, 5.3), ('4', 0, 0, 8.4, 4),
        ('5', 1, 1, 5, 5.4), ('6', 1, 1, 13.7, 1.5), ('7', 2, 1, 9.5, 3.6), ('8', 2, 0, 7.5, 2.4),
        ('9', 1, 1, 7.5, 1.4), ('10', 1, 0, 9.2, 6),
    ],
    'tide': [
        ('1', 1, 2, 7.5, 1.3), ('2', 1, 1, 1.4, 6.2), ('3', 0, 1, 7.5, 5.4), ('4', 0, 0, 8.4, 4),
        ('5', 1, 1, 10.8, 5), ('6', 2, 1, 8.5, 3), ('7', 2, 0, 7.5, 3.4), ('8', 1, 1, 7.5, 1.4),
        ('9', 1, 0, 9.2, 6),
    ],
    'loom': [
        ('1', 0, 1, 7.5, 5.4), ('2', 0, 0, 8.4, 4), ('3', 2, 1, 5, 5.4), ('4', 2, 1, 9.4, 1.9),
        ('5', 2, 0, 3.4, 1.6), ('5', 2, 0, 11.7, 1.6), ('5', 2, 0, 8, 7.4), ('6', 1, 1, 7.5, 1.4),
        ('7', 1, 0, 9.2, 6),
    ],
}

MAPS = [
    # file, title, area, first column, columns, first row, rows, scale
    ('world', 'ASHEN VALE: the whole overworld', 'ow', 0, 6, 0, 4, 1),
    ('vale_west', 'ASHEN VALE: west (columns A to D)', 'ow', 0, 4, 0, 4, 2),
    ('vale_east', 'ASHEN VALE: east (columns E and F)', 'ow', 4, 2, 0, 4, 2),
    ('ember', 'EMBER TEMPLE', 'ember', 0, 3, 0, 3, 2),
    ('trial', 'TRIAL CAVE', 'trial', 0, 1, 0, 1, 2),
    ('stone', 'STONE TEMPLE', 'stone', 0, 3, 0, 3, 2),
    ('sky', 'SKY SPIRE', 'sky', 0, 3, 0, 3, 2),
    ('tide', 'TIDE TEMPLE', 'tide', 0, 3, 0, 3, 2),
    ('loom', 'THE LOOM', 'loom', 0, 3, 0, 3, 2),
]

ENEMY_SPR = {'blob': ('SPR_BLOB0', 1), 'stalker': ('SPR_STALK0', 2), 'shade': ('SPR_SHADE0', 2),
             'bat': ('SPR_BAT0', 1), 'eye': ('SPR_EYE0', 2)}
ITEM_SPR = {'tome': ('SPR_TOME', 3), 'sigil': ('SPR_SIGIL', 3), 'heart': ('SPR_HEARTC', 3), 'seal': ('SPR_SEAL', 3),
            'tome_earth': ('SPR_TOME', 2), 'tome_wind': ('SPR_TOME', 1), 'tome_water': ('SPR_TOME', 1),
            'seal_earth': ('SPR_SEAL', 2), 'seal_wind': ('SPR_SEAL', 1), 'seal_water': ('SPR_SEAL', 1),
            'seal_veil': ('SPR_SEAL', 0), 'vsigil': ('SPR_SIGIL', 2)}
BOSSES = ['boss_gale', 'boss_serpent', 'boss_colossus', 'boss_drake', 'boss_unweaver']


def font(size):
    try:
        return ImageFont.load_default(size=size)
    except TypeError:      # Pillow older than 10.1 has only the small bitmap font
        return ImageFont.load_default()


class World:
    def __init__(self):
        with contextlib.redirect_stdout(io.StringIO()):
            chrdata, self.defines, self.mt, self.boss = build.build_chr()
            mt_index = {m[0]: i for i, m in enumerate(self.mt)}
            _, _, self.screens = build.parse_world(os.path.join(ROOT, 'assets', 'world.txt'), mt_index)
        self.bg = [chrdata[i * 16:(i + 1) * 16] for i in range(256)]
        self.sp = [chrdata[4096 + i * 16:4096 + (i + 1) * 16] for i in range(256)]
        self.mt_by_char = {m[0]: m for m in self.mt}
        self.palsets = {n: (bgp, veil) for n, bgp, veil in build.PALSETS}
        for alias in ('EMBER_WALL', 'EMBER_LAVA'):
            self.palsets[alias] = self.palsets[build.PALSETS[build.PALIDX[alias]][0]]
        self.spr_pals = [build.SP0, build.SP1, build.SP2, build.SP3]
        self.ids = build.SCR_IDS
        self._cache = {}

    def tile(self, t, pal, transparent=False):
        img = Image.new('RGBA', (8, 8), (0, 0, 0, 0))
        px = decode(t)
        for y in range(8):
            for x in range(8):
                v = px[y][x]
                if transparent and v == 0:
                    continue
                img.putpixel((x, y), rgb(pal[v]) + (255,))
        return img

    def metatile(self, ch, palname):
        """16x16 image of a map tile. Illusory tiles are drawn as they look with the Veil up."""
        key = (ch, palname)
        if key not in self._cache:
            _, _, idxs, pal, flags = self.mt_by_char[ch]
            bgp, veil = self.palsets[palname]
            colours = veil if flags & 2 else bgp[pal * 4:pal * 4 + 4]
            img = Image.new('RGBA', (16, 16))
            for k, (dx, dy) in enumerate(((0, 0), (8, 0), (0, 8), (8, 8))):
                img.paste(self.tile(self.bg[idxs[k]], colours), (dx, dy))
            self._cache[key] = img
        return self._cache[key]

    def sprite(self, name, pal_index):
        key = ('spr', name, pal_index)
        if key not in self._cache:
            start = self.defines[name]
            img = Image.new('RGBA', (16, 16), (0, 0, 0, 0))
            for k, (dx, dy) in enumerate(((0, 0), (8, 0), (0, 8), (8, 8))):
                img.paste(self.tile(self.sp[start + k], self.spr_pals[pal_index], True), (dx, dy))
            self._cache[key] = img
        return self._cache[key]

    def boss_sprite(self, b):
        pal = list(build.BOSS_PALS[b])
        if b == 4:
            pal[1] = ART_ROBE[1]      # the Unweaver starts out weak to Fire
        img = Image.new('RGBA', (32, 32), (0, 0, 0, 0))
        for k in range(16):
            t = self.boss[(b * 32 + k) * 16:(b * 32 + k + 1) * 16]
            img.paste(self.tile(t, pal, True), ((k % 4) * 8, (k // 4) * 8))
        return img

    def screen(self, sid):
        s = self.screens[sid]
        img = Image.new('RGBA', (SW, SH), (0, 0, 0, 255))
        for y, row in enumerate(s['map']):
            for x, ch in enumerate(row):
                img.paste(self.metatile(ch, s['pal']), (x * 16, y * 16))
        if s['item']:
            t, x, y = s['item']
            spr = self.sprite(*ITEM_SPR[t])
            img.paste(spr, (x * 16, y * 16), spr)
        for t, x, y in s['enemies']:
            spr = self.boss_sprite(BOSSES.index(t)) if t in BOSSES else self.sprite(*ENEMY_SPR[t])
            img.paste(spr, (x * 16, y * 16), spr)
        return img


def badge(d, cx, cy, text, r, fill, fg, f):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=fill, outline=INK, width=max(2, r // 7))
    box = d.textbbox((0, 0), text, font=f)
    d.text((cx - (box[0] + box[2]) / 2, cy - (box[1] + box[3]) / 2), text, fill=fg, font=f)


def render_map(w, name, title, area, x0, nx, y0, ny, scale):
    step_x, step_y = SW + GAP, SH + GAP
    head = 34 if scale > 1 else 26
    width = (nx * step_x + GAP) * scale
    height = (ny * step_y + GAP) * scale + head
    img = Image.new('RGB', (width, height), (24, 24, 30))
    for gy in range(ny):
        for gx in range(nx):
            sid = w.ids.get((area, x0 + gx, y0 + gy))
            if sid is None:
                continue
            scr = w.screen(sid).resize((SW * scale, SH * scale), Image.NEAREST)
            img.paste(scr, ((GAP + gx * step_x) * scale, head + (GAP + gy * step_y) * scale))
    d = ImageDraw.Draw(img)
    big = scale > 1
    d.text((8, 5 if big else 4), title, fill=(240, 240, 240), font=font(22 if big else 15))
    note = 'North is up.  Pink outline = illusory (Veil).  Blue S = save point.'
    f_note = font(15 if big else 11)
    f_title = font(22 if big else 15)
    if d.textlength(title, font=f_title) + d.textlength(note, font=f_note) + 32 <= width:   # skip it on narrow maps
        d.text((width - d.textlength(note, font=f_note) - 8, 9 if big else 7), note, fill=(170, 170, 180), font=f_note)

    def origin(gx, gy):
        return (GAP + (gx - x0) * step_x) * scale, head + (GAP + (gy - y0) * step_y) * scale

    f_lab = font(17 if big else 11)
    for gy in range(y0, y0 + ny):
        for gx in range(x0, x0 + nx):
            sid = w.ids.get((area, gx, gy))
            if sid is None:
                continue
            s = w.screens[sid]
            ox, oy = origin(gx, gy)
            for ty, row in enumerate(s['map']):          # illusory tiles
                for tx, ch in enumerate(row):
                    if w.mt_by_char[ch][4] & 2:
                        d.rectangle((ox + tx * 16 * scale, oy + ty * 16 * scale,
                                     ox + (tx + 1) * 16 * scale - 1, oy + (ty + 1) * 16 * scale - 1),
                                    outline=VEIL, width=2 if big else 1)
            label = NAMES.get((area, gx, gy), '')
            if area == 'ow':
                label = '%s%d %s' % ('ABCDEF'[gx], gy + 1, label)
            if nx * ny > 1:
                tw = d.textlength(label, font=f_lab)
                d.rectangle((ox + 2, oy + 2, ox + tw + 10, oy + (24 if big else 15)), fill=(0, 0, 0))
                d.text((ox + 6, oy + (3 if big else 2)), label, fill=(255, 255, 255), font=f_lab)
            if s['shrine']:
                sx, sy = s['shrine']
                r = 13 if big else 7
                badge(d, ox + (sx + 0.5) * 16 * scale, oy + (sy + 0.5) * 16 * scale, 'S', r, SAVE, (255, 255, 255),
                      font(17 if big else 10))
    f_num = font(19 if big else 12)
    for text, gx, gy, tx, ty in CALLOUTS.get(name, []):
        ox, oy = origin(gx, gy)
        r = (17 if len(text) > 1 else 15) if big else 9
        badge(d, ox + (tx + 0.5) * 16 * scale, oy + (ty + 0.5) * 16 * scale, text, r, GOLD, INK, f_num)
    img.save(os.path.join(OUT, name + '.png'), optimize=True)
    return img.size


def render_legend(w):
    rows = [
        [('tile', 'V', 'OW_ROCK', 'Illusory rock'), ('tile', 'v', 'TEMPLE_WALL', 'Illusory wall'),
         ('tile', '=', 'OW_WATER', 'Illusory bridge'), ('tile', '#', 'OW_ROCK', 'Bramble (Fire)'),
         ('tile', 'B', 'TEMPLE_WALL', 'Brazier (Fire)')],
        [('tile', 'K', 'OW_ROCK', 'Cracked rock (Earth)'), ('tile', 'k', 'STONE', 'Cracked wall (Earth)'),
         ('tile', 'P', 'STONE', 'Pit (Earth or Wind)'), ('tile', 'p', 'SKY', 'Chasm (Wind)'),
         ('tile', 'Z', 'TIDE_FLAME', 'Flame wall (Water)')],
        [('tile', 'D', 'TEMPLE_WALL', 'Shut door'), ('tile', 'O', 'TEMPLE_WALL', 'Open door'),
         ('tile', 'S', 'TEMPLE_WALL', 'Stairs'), ('tile', 'C', 'OW_ROCK', 'Cave'),
         ('tile', 'A', 'OW_ROCK', 'Statue (hint)')],
        [('tile', 'G', 'OW_ROCK', 'Seal stone'), ('spr', 'tome', None, 'Tome (new Art)'),
         ('spr', 'seal', None, 'Seal'), ('spr', 'heart', None, 'Heart vessel'), ('spr', 'sigil', None, 'Mastery sigil')],
        [('en', 'blob', None, 'Blob'), ('en', 'stalker', None, 'Stalker'), ('en', 'shade', None, 'Shade'),
         ('en', 'bat', None, 'Bat'), ('en', 'eye', None, 'Eye turret')],
    ]
    cw, rh, sc = 250, 48, 2
    img = Image.new('RGB', (cw * 5 + 16, rh * (len(rows) + 1) + 12), (24, 24, 30))
    d = ImageDraw.Draw(img)
    f = font(16)
    for r, row in enumerate(rows):
        for c, (kind, a, b, text) in enumerate(row):
            x, y = 12 + c * cw, 10 + r * rh
            if kind == 'tile':
                t = w.metatile(a, b)
            elif kind == 'spr':
                t = w.sprite(*ITEM_SPR[a])
            else:
                t = w.sprite(*ENEMY_SPR[a])
            tile = Image.new('RGBA', (16, 16), (60, 50, 40, 255) if kind != 'tile' else (0, 0, 0, 255))
            tile.paste(t, (0, 0), t)
            img.paste(tile.resize((32, 32), Image.NEAREST), (x, y))
            if kind == 'tile' and w.mt_by_char[a][4] & 2:
                d.rectangle((x, y, x + 31, y + 31), outline=VEIL, width=2)
            d.text((x + 42, y + 7), text, fill=(235, 235, 235), font=f)
    y = 10 + len(rows) * rh + 16
    badge(d, 28, y, '7', 15, GOLD, INK, font(19))
    d.text((54, y - 10), 'Numbered step in the walkthrough', fill=(235, 235, 235), font=f)
    badge(d, 12 + 2 * cw + 16, y, 'S', 13, SAVE, (255, 255, 255), font(17))
    d.text((12 + 2 * cw + 42, y - 10), 'Save point: the game saves when you enter this room', fill=(235, 235, 235), font=f)
    img.save(os.path.join(OUT, 'legend.png'), optimize=True)
    return img.size


def main():
    os.makedirs(OUT, exist_ok=True)
    w = World()
    for m in MAPS:
        print('docs/maps/%s.png %dx%d' % ((m[0],) + render_map(w, *m)))
    print('docs/maps/legend.png %dx%d' % render_legend(w))


if __name__ == '__main__':
    main()

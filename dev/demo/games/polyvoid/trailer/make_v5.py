"""v5: short (~55 s). The intro in ONE continuous take (no jump cuts), then the grid (150 bpm): the camera behind the hero,
slow motion at the big moments, the Weaver, the Supernova."""
import json, os, pathlib
os.chdir(pathlib.Path(__file__).parent)
I = dict(zoom=1.12, ybias=0.35)
def P(shot, a, b, **k): return dict({"shot": shot, "in": a, "dur": round(b - a, 2), "sfx": 1.0}, **k)
def G(shot, a, beats, **k): return dict({"shot": shot, "in": a, "beats": beats, "sfx": 0.35}, **k)
prologue = [P("s01_intro", 6.6, 15.6, fadein=0.8, **I)]   # Rose and the hero, the red eyes, the grab, ECLIPSE - one take
grid = [
  G("s01_intro", 19.6, 8, flash=0.35, sfx=0.6, zoom=2.05, ybias=0.0),        # POLYVOID on the first beat
  G("v5_square", 0.85, 6, flash=0.2, sfx=0.5),                               # HOLLOW SQUARE
  G("v5_square", 5.4, 16, text="DODGE.", tin=1.6),                           # behind the hero
  G("v5_hex", 0.85, 6, flash=0.2, sfx=0.5),                                  # HEX WARDEN
  G("v5_hex", 11.6, 12, text="SURVIVE.", tin=0.8),                           # its beams, from behind
  G("v5_fall", 6.5, 12, flash=0.15, text="FREE THEM.", tin=2.4, sfx=0.5),   # a fall, slow
  G("v5_mice", 16.0, 10, text="CALL THEM.", tin=0.4, sfx=0.45),             # TO ME!
  G("v5_weaver", 0.85, 6, flash=0.2, sfx=0.5),                               # WEAVER
  G("v5_weaver", 5.2, 12, text="IT HUNTS.", tin=2.4),                        # close on its legs
  G("v5_weaver", 24.0, 8, text="LOOK UP.", tin=0.4),                         # it drops
  G("v5_nova", 7.5, 12, flash=0.3, text="UNLEASH.", tin=1.2, sfx=0.6, fadeout=0.25),   # the Supernova, from behind
]
pro = sum(c["dur"] for c in prologue); beats = sum(c["beats"] for c in grid) + 10
v = {"name": "trailer_v5", "bpm": 150, "clips": prologue + grid,
     "beds": [{"file": "b_final", "loop": 12.8, "t0": 1.975, "count": 8, "at": pro, "dur": beats * 0.4 + 0.2, "fout": 3.0, "gain": 1.0}],
     "end": {"text": "POLYVOID", "sub": "WISHLIST NOW ON STEAM", "beats": 10, "shot": "s01_intro", "in": 24.0, "zoom": 2.05, "ybias": 0.0}}
json.dump(v, open(v["name"] + ".json", "w"), indent=1)
print(v["name"], round(pro + beats * 0.4, 1), 's')

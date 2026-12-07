"""THE CINEMATIC CUT: a prologue on the intro's own sound, then everything on the music's grid (final_c, 150 bpm: a beat .4 s,
a bar 1.6 s) - every cut on a bar line, its strong moment on the first beat."""
import json, os, pathlib
os.chdir(pathlib.Path(__file__).parent)
I = dict(zoom=1.12, ybias=0.35)
def P(shot, a, b, **k): return dict({"shot": shot, "in": a, "dur": round(b - a, 2), "sfx": 1.0}, **k)   # prologue: seconds, its own sound
def G(shot, a, beats, **k): return dict({"shot": shot, "in": a, "beats": beats, "sfx": 0.35}, **k)    # on the grid: beats
prologue = [P("s01_intro", 0.6, 3.2, fadein=0.6, **I), P("s01_intro", 5.0, 9.4, text="SOMETHING WATCHES.", tin=1.0, **I), P("s01_intro", 10.6, 15.6, **I)]
grid = [
  G("s01_intro", 19.6, 8, flash=0.35, sfx=0.6, zoom=2.05, ybias=0.0),                         # the name lands on the first beat
  G("c01_square", 0.85, 8, flash=0.2, sfx=0.5),                                # HOLLOW SQUARE, its card
  G("c01_square", 4.4, 16, text="DODGE.", tin=1.6),                            # close, turning round it
  G("c04_hex", 0.85, 8, flash=0.2, sfx=0.5),                                   # HEX WARDEN
  G("c04_hex", 11.6, 8, text="SURVIVE.", tin=0.8),                             # its beams
  G("c02_square_fall", 6.75, 12, flash=0.15, text="FREE THEM.", tin=2.4, sfx=0.5),   # a fall in slow motion, the mice out
  G("c05_mice", 16.6, 12, text="CALL THEM.", tin=0.5, sfx=0.45),              # TO ME! - the camera low among them
  G("c06_weaver", 0.85, 8, flash=0.2, sfx=0.5),                                # WEAVER
  G("c06_weaver", 4.6, 16, text="IT HUNTS.", tin=3.2),                         # close on its legs as it walks
  G("c06_weaver", 19.2, 8),                                                    # its web
  G("c06_weaver", 23.8, 8, text="LOOK UP.", tin=0.4),                          # it climbs, it drops
  G("s09_pentarch", 0.9, 4, flash=0.15), G("s10_triad", 0.9, 4, flash=0.15), G("s11_octave", 0.9, 4, flash=0.15),
  G("c03_nova", 7.6, 16, flash=0.3, text="UNLEASH.", tin=2.0, sfx=0.6),       # the Supernova on the first beat, then close
  G("c03_nova", 17.6, 12, sfx=0.6, fadeout=0.25),                              # the second, the fall
]
pro = sum(c["dur"] for c in prologue); beats = sum(c["beats"] for c in grid) + 12
v = {"name": "trailer_v4_cinematic", "bpm": 150, "clips": prologue + grid,
     "beds": [{"file": "b_final", "loop": 12.8, "after": 0.3, "skip_loops": 1, "count": 8, "at": pro, "dur": beats * 0.4 + 0.2, "fout": 3.0, "gain": 1.0}],
     "end": {"text": "POLYVOID", "sub": "WISHLIST NOW ON STEAM", "beats": 12, "shot": "s01_intro", "in": 24.0, "zoom": 2.05, "ybias": 0.0}}
json.dump(v, open(v["name"] + ".json", "w"), indent=1)
print(v["name"], 'prologue', pro, 's + grid', beats, 'beats =', round(pro + beats * 0.4, 1), 's')

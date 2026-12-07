"""v9 (~39 s): every word in the opening's letters, turned in yaw and coming at the camera, over what it says (a dodge seen,
the mice picked up, the beams slipped); the title screen's turning cubes shaded out; the bosses' names in a quick, hard phrase
(a chord and a hit on each, the music kept up: no dead time)."""
import json, os, pathlib
os.chdir(pathlib.Path(__file__).parent)
I = dict(zoom=1.12, ybias=0.35)
LOGO = dict(zoom=3.0, ybias=0.03, shade=0.78)
def P(shot, a, b, **k): return dict({"shot": shot, "in": a, "dur": round(b - a, 2), "sfx": 1.0}, **k)
def G(shot, a, beats, **k): return dict({"shot": shot, "in": a, "beats": beats, "sfx": 0.35}, **k)
def T(text, yaw, **k): return dict({"text": text, "yaw": yaw}, **k)
prologue = [P("v9_swarm", 4.9, 6.4, sfx=0.6, punch=0.1, hit=True),                                     # the hook: in the swarm, behind a mouse
            P("s01_intro", 9.4, 12.8, flash=0.2, otext=T("THEY TOOK HER.", 18, y="H*0.2", tin=1.1), **I)]   # the grab (cut before the secret name)
names = [("v5_nova", 1.1, 3, 57), ("v5_hex", 0.95, 2, 60), ("s09_pentarch", 0.95, 2, 62), ("s10_triad", 0.95, 2, 64), ("s11_octave", 0.95, 2, 67), ("v5_weaver", 0.95, 3, 69)]
grid = [
  G("s01_intro", 19.6, 6, flash=0.4, sfx=0.6, hit=True, **LOGO),                                       # POLYVOID on the drop (the menu cubes shaded out)
  G("v9_dodge", 7.0, 8, otext=T("DODGE.", 18, tin=0.4)),                                               # close: the yellow swarms slip past, slow
  G("v9_hex", 12.0, 8, sfx=0.4, otext=T("SURVIVE.", -18, tin=0.5)),                                    # the beams, slipped between
  G("v9_save", 7.3, 10, flash=0.15, sfx=0.5, otext=T("SAVE THE MICE.", 16, tin=1.6, size=0.11)),       # the fall, the mice out, picked up
  G("v9_swarm", 5.8, 6, sfx=0.45, otext=T("THEY FIGHT WITH YOU.", -16, tin=0.3, size=0.09)),           # behind a mouse in the swarm
  G("v9_swarm", 15.3, 6, punch=0.08, hit=True, sfx=0.5),                                               # TO ME!
  G("v8_win", 10.4, 10, flash=0.2, sfx=0.8, hit=True),                                                 # the coup de grace: they dance
] + [G(s, a, b, punch=0.12, stab=m, duck=0.8, hit=True, sfx=0.45) for s, a, b, m in names] + [
  G("v9_nova", 7.6, 8, flash=0.35, punch=0.14, hit=True, sfx=0.6, fadeout=0.2, otext=T("UNLEASH.", 20, tin=0.6, size=0.15)),   # the Supernova
]
pro = sum(c["dur"] for c in prologue); beats = sum(c["beats"] for c in grid) + 10
v = {"name": "trailer_v9", "bpm": 150, "hit_gain": 0.8, "stab_gain": 0.75, "clips": prologue + grid,
     "beds": [{"file": "b_final", "loop": 12.8, "t0": 1.975, "count": 8, "at": pro, "dur": beats * 0.4 + 0.2, "fout": 3.0, "gain": 1.0}],
     "end": {"text": "POLYVOID", "sub": "WISHLIST NOW ON STEAM", "beats": 10, "shot": "s01_intro", "in": 24.0, "freeze": True, **LOGO}}
json.dump(v, open(v["name"] + ".json", "w"), indent=1)
print(v["name"], round(pro + beats * 0.4, 1), 's')

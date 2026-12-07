"""v8 (~39 s): opens inside the swarm (third person, behind a mouse), the grab with the game's own typed words, no turning
camera on the Square, the mice fighting / called / dancing, the bosses presented as a musical phrase (a rising chord on each
name, uneven lengths, the bed lowered under them), the Supernova to close."""
import json, os, pathlib
os.chdir(pathlib.Path(__file__).parent)
I = dict(zoom=1.12, ybias=0.35)
def P(shot, a, b, **k): return dict({"shot": shot, "in": a, "dur": round(b - a, 2), "sfx": 1.0}, **k)
def G(shot, a, beats, **k): return dict({"shot": shot, "in": a, "beats": beats, "sfx": 0.35}, **k)
prologue = [P("v8_swarm", 4.9, 6.4, sfx=0.6, punch=0.1, hit=True),                     # the hook: in the swarm, behind a mouse, charging
            P("s01_intro", 9.4, 12.8, flash=0.2, text="THEY TOOK HER.", type=True, tin=1.2, ty="(h*0.18)", tsize=0.11, **I)]                          # the red eyes, the grab - THEY TOOK HER. typed in (the game's)
DUCK = 0.3
names = [("v5_nova", 1.1, 4, 57), ("v5_hex", 0.95, 3, 60), ("s09_pentarch", 0.95, 3, 62), ("s10_triad", 0.95, 2, 64), ("s11_octave", 0.95, 2, 67), ("v5_weaver", 0.95, 4, 69)]
grid = [
  G("s01_intro", 19.6, 6, flash=0.4, sfx=0.6, zoom=2.05, ybias=0.0, hit=True),    # POLYVOID on the drop
  G("v8_square", 5.4, 8),                                                          # close, its view kept still: DODGE.
  G("v8_hex", 11.4, 8, sfx=0.4),                                                   # the beams, from behind: SURVIVE.
  G("v8_swarm", 5.8, 8, sfx=0.45),                                                 # behind a mouse in the swarm: SAVE THE MICE.
  G("v8_swarm", 15.2, 6, punch=0.08, hit=True, sfx=0.5),                           # TO ME! - THEY FIGHT WITH YOU.
  G("v8_win", 10.4, 10, flash=0.2, sfx=0.8, hit=True),                              # the coup de grace: they dance
] + [G(s, a, b, punch=0.1, stab=m, duck=DUCK, sfx=0.45, **({"hit": True} if i in (0, 5) else {})) for i, (s, a, b, m) in enumerate(names)] + [
  G("v8_nova", 7.6, 8, flash=0.35, punch=0.14, hit=True, sfx=0.6, fadeout=0.2),    # the Supernova: UNLEASH.
]
pro = sum(c["dur"] for c in prologue); beats = sum(c["beats"] for c in grid) + 10
v = {"name": "trailer_v8", "bpm": 150, "hit_gain": 0.85, "stab_gain": 0.7, "clips": prologue + grid,
     "beds": [{"file": "b_final", "loop": 12.8, "t0": 1.975, "count": 8, "at": pro, "dur": beats * 0.4 + 0.2, "fout": 3.0, "gain": 1.0}],
     "end": {"text": "POLYVOID", "sub": "WISHLIST NOW ON STEAM", "beats": 10, "shot": "s01_intro", "in": 24.0, "zoom": 2.05, "ybias": 0.0}}
json.dump(v, open(v["name"] + ".json", "w"), indent=1)
print(v["name"], round(pro + beats * 0.4, 1), 's')

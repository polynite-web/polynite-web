"""v6: a professional cut (~48 s). The hook at once (red eyes, the grab), black cards between the acts, punch-ins and low
hits on the strong cuts, cuts quickening to the end; the mice to the fore (they fight with you, they come when called,
they cheer). On the music's grid (150 bpm)."""
import json, os, pathlib
os.chdir(pathlib.Path(__file__).parent)
I = dict(zoom=1.12, ybias=0.35)
def P(shot, a, b, **k): return dict({"shot": shot, "in": a, "dur": round(b - a, 2), "sfx": 1.0}, **k)
def G(shot, a, beats, **k): return dict({"shot": shot, "in": a, "beats": beats, "sfx": 0.35}, **k)
def CARD(text, beats, **k): return dict({"card": text, "beats": beats}, **k)
prologue = [P("s01_intro", 9.4, 15.4, **I),                          # the hook: red eyes, the grab, ECLIPSE - from the first second
            {"card": "THEY TOOK HER.", "dur": 1.8, "hit": True}]
grid = [
  G("s01_intro", 19.6, 6, flash=0.4, sfx=0.6, zoom=2.05, ybias=0.0, hit=True),   # POLYVOID on the drop
  G("v5_nova", 7.75, 4, punch=0.12, hit=True, sfx=0.6),                           # a Supernova, from behind
  CARD("SIX BOSSES.", 2),
  G("v5_square", 0.9, 4, punch=0.1, hit=True, sfx=0.5), G("v5_hex", 0.9, 4, punch=0.1, hit=True, sfx=0.5), G("v6_joy", 0.9, 4, punch=0.1, hit=True, sfx=0.5),
  CARD("ONE RING.", 2),
  G("v5_square", 6.2, 8),                                                          # behind the hero, dodging
  G("v5_hex", 11.6, 8, sfx=0.4),                                                   # its beams
  CARD("SAVE THE MICE.", 2, tsize=0.11),
  G("v6_joy", 4.8, 8, text="THEY FIGHT WITH YOU.", tin=0.6, tsize=0.08, sfx=0.45),   # the swarm on the Weaver
  G("v5_mice", 16.0, 6, punch=0.08, hit=True, sfx=0.5),                            # TO ME!
  G("v5_fall", 6.5, 8, flash=0.15, sfx=0.5),                                       # a fall, slow, the mice out
  G("v6_joy", 9.8, 6, sfx=0.6),                                                    # the Weaver bursts, the mice round the hero
  G("v5_weaver", 5.6, 2, punch=0.08), G("v5_weaver", 24.2, 2, punch=0.08), G("s09_pentarch", 0.95, 2, punch=0.08), G("s10_triad", 0.95, 2, punch=0.08), G("s11_octave", 0.95, 2, punch=0.08),
  G("v5_nova", 7.5, 8, flash=0.35, punch=0.14, hit=True, sfx=0.6, fadeout=0.2),    # the climax
]
pro = sum(c["dur"] for c in prologue); beats = sum(c["beats"] for c in grid) + 10
v = {"name": "trailer_v6", "bpm": 150, "hit_gain": 0.9, "clips": prologue + grid,
     "beds": [{"file": "b_final", "loop": 12.8, "t0": 1.975, "count": 8, "at": pro, "dur": beats * 0.4 + 0.2, "fout": 3.0, "gain": 1.0}],
     "end": {"text": "POLYVOID", "sub": "WISHLIST NOW ON STEAM", "beats": 10, "shot": "s01_intro", "in": 24.0, "zoom": 2.05, "ybias": 0.0}}
json.dump(v, open(v["name"] + ".json", "w"), indent=1)
print(v["name"], round(pro + beats * 0.4, 1), 's')

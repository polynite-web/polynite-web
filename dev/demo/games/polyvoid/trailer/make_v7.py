"""v7 (~40 s): the strongest moment first, the story without the secret boss's name, words over the game (no black
cards), the bosses one after another with their names (liked), the mice: they fight with you, they come, they dance."""
import json, os, pathlib
os.chdir(pathlib.Path(__file__).parent)
I = dict(zoom=1.12, ybias=0.35)
def P(shot, a, b, **k): return dict({"shot": shot, "in": a, "dur": round(b - a, 2), "sfx": 1.0}, **k)
def G(shot, a, beats, **k): return dict({"shot": shot, "in": a, "beats": beats, "sfx": 0.35}, **k)
prologue = [P("v5_nova", 7.7, 9.3, punch=0.14, hit=True, sfx=0.7),                               # the hook: a Supernova, from behind
            P("s01_intro", 9.4, 12.6, text="THEY TOOK HER.", tin=1.6, flash=0.2, **I)]          # the red eyes, the grab (cut before its name)
grid = [
  G("s01_intro", 19.6, 6, flash=0.4, sfx=0.6, zoom=2.05, ybias=0.0, hit=True),                  # POLYVOID on the drop
  G("v5_square", 6.2, 8, text="DODGE.", tin=0.8),                                                # behind the hero
  G("v5_hex", 11.6, 8, text="SURVIVE.", tin=0.4, sfx=0.4),                                       # the Warden's beams
  G("v6_joy", 4.8, 8, text="SAVE THE MICE.", tin=0.4, tsize=0.09, sfx=0.45),                    # the swarm on a boss
  G("v5_mice", 16.0, 6, text="THEY FIGHT WITH YOU.", tin=0.3, tsize=0.08, punch=0.08, hit=True, sfx=0.5),   # TO ME!
  G("v7_win", 11.3, 8, zoom=1.45, ybias=0.8, sfx=0.8, flash=0.2, hit=True),                      # the coup de grace - they dance
  # THE BOSSES, ONE AFTER ANOTHER, BY NAME
  G("v5_nova", 1.1, 3, punch=0.1, hit=True, sfx=0.5), G("v5_hex", 0.95, 3, punch=0.1, hit=True, sfx=0.5),
  G("s09_pentarch", 0.95, 3, punch=0.1, hit=True, sfx=0.5), G("s10_triad", 0.95, 3, punch=0.1, hit=True, sfx=0.5),
  G("s11_octave", 0.95, 3, punch=0.1, hit=True, sfx=0.5), G("v5_weaver", 0.95, 3, punch=0.1, hit=True, sfx=0.5),
  G("v5_nova", 7.5, 8, flash=0.35, punch=0.14, hit=True, text="UNLEASH.", tin=1.2, sfx=0.6, fadeout=0.2),   # the climax
]
pro = sum(c["dur"] for c in prologue); beats = sum(c["beats"] for c in grid) + 10
v = {"name": "trailer_v7", "bpm": 150, "hit_gain": 0.9, "clips": prologue + grid,
     "beds": [{"file": "b_final", "loop": 12.8, "t0": 1.975, "count": 8, "at": pro, "dur": beats * 0.4 + 0.2, "fout": 3.0, "gain": 1.0}],
     "end": {"text": "POLYVOID", "sub": "WISHLIST NOW ON STEAM", "beats": 10, "shot": "s01_intro", "in": 24.0, "zoom": 2.05, "ybias": 0.0}}
json.dump(v, open(v["name"] + ".json", "w"), indent=1)
print(v["name"], round(pro + beats * 0.4, 1), 's')

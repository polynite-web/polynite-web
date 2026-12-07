"""v11 (60 fps): Rose's cry loud with an echo running over the cut; the words on their actions (the dash, the slipped beams, the mice
picked up, colours back); the bosses' names QUICKENING (4 3 2 2 1 beats) then landing on SPIDER on a major chord; a cinematic end
card (the name rushing in, an impact on the beat)."""
import json, os, pathlib
os.chdir(pathlib.Path(__file__).parent)
I = dict(zoom=1.12, ybias=0.35)
LOGO = dict(zoom=3.0, ybias=0.03, shade=0.78)
def P(shot, a, b, **k): return dict({"shot": shot, "in": a, "dur": round(b - a, 2), "sfx": 1.0}, **k)
def G(shot, a, beats, **k): return dict({"shot": shot, "in": a, "beats": beats, "sfx": 0.35}, **k)
def T(text, yaw, **k): return dict({"text": text, "yaw": yaw}, **k)
prologue = [P("w_swarm", 5.6, 7.1, sfx=0.5, punch=0.1, hit=True),
            P("w_intro", 9.4, 12.8, flash=0.2, sfx=0.0, otext=T("THEY TOOK HER.", 18, y="H*0.2", tin=1.1), **I)]   # its sound: the layer below
names = [("w_sqcard", 1.0, 4, 57), ("w_hexcard", 0.95, 3, 60), ("w_pentarch", 0.95, 2, 62), ("w_triad", 0.95, 2, 64), ("w_octave", 0.95, 1, 67), ("w_spider", 0.95, 4, [57, 69, 73, 76])]
grid = [
  G("w_intro", 19.6, 6, flash=0.4, sfx=0.4, hit=True, **LOGO),                                         # POLYVOID on the drop
  G("x_dodge", 7.6, 8, otext=T("DODGE.", 18, tin=0.4)),                                                # close: the dash, the swarms slipping past
  G("x_survive", 12.0, 8, sfx=0.4, otext=T("SURVIVE.", -18, tin=0.3)),                                 # close: the beams slipped between
  G("x_save", 8.6, 10, sfx=0.5, mslow=[0.0, 0.8, 0.6], otext=T("SAVE THE MICE.", 16, tin=1.9, size=0.11)),   # the fall, then the mice picked up
  G("w_swarm", 5.8, 6, sfx=0.45, otext=T("THEY FIGHT WITH YOU.", -16, tin=0.3, size=0.09)),           # behind a mouse in the swarm
  G("w_swarm", 15.3, 6, punch=0.08, hit=True, sfx=0.5),                                                # TO ME!
  G("w_win", 10.4, 10, flash=0.2, sfx=0.8, hit=True, mslow=[1.6, 1.4, 0.5]),                           # the coup de grace - they dance
] + [G(s, a, b, punch=0.12, stab=m, duck=0.85, hit=True, sfx=0.45) for s, a, b, m in names] + [
  G("w_nova", 7.4, 8, flash=0.35, punch=0.14, hit=True, sfx=0.6, fadeout=0.2, mslow=[0.6, 2.2, 0.6], otext=T("UNLEASH.", 20, tin=0.6, size=0.15)),
]
pro = sum(c["dur"] for c in prologue); beats = sum(c["beats"] for c in grid) + 14
v = {"name": "trailer_v11", "bpm": 150, "fps": 60, "hit_gain": 0.85, "stab_gain": 0.75, "clips": prologue + grid,
     "layers": [{"shot": "w_intro", "in": 9.4, "dur": 6.2, "at": 1.5, "gain": 2.2, "echo": True, "tail": 3.0}],   # Rose's cry and its echo, over the cut
     "beds": [{"file": "b_final", "loop": 12.8, "t0": 1.975, "count": 9, "at": pro, "dur": beats * 0.4 + 0.2, "fout": 2.5, "gain": 1.0}],
     "end": {"cine": "E:/genarate/polynite/video/trailer/cinelogo_src.mp4", "beats": 14, "impact_beats": 4}}
json.dump(v, open(v["name"] + ".json", "w"), indent=1)
print(v["name"], round(pro + beats * 0.4, 1), 's')

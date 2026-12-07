"""v12 (60 fps): each word ON its action (scripted moves: the dodge at 8.0, the beams slipped from 12.6, the mice swept up from
10.0 - the words at those very instants); the names quickening 3 2 1 1 1/2 1/2 straight into the Supernova on the bar, then the
name rushing in, alive on the beats, ending on the last one."""
import json, os, pathlib
os.chdir(pathlib.Path(__file__).parent)
I = dict(zoom=1.12, ybias=0.35)
LOGO = dict(zoom=3.0, ybias=0.03, shade=0.78)
def P(shot, a, b, **k): return dict({"shot": shot, "in": a, "dur": round(b - a, 2), "sfx": 1.0}, **k)
def G(shot, a, beats, **k): return dict({"shot": shot, "in": a, "beats": beats, "sfx": 0.35}, **k)
def T(text, yaw, **k): return dict({"text": text, "yaw": yaw}, **k)
def AT(event, clip_in): return round(event - clip_in, 2)   # a word's moment: its event's time in the take, less where the clip begins
prologue = [P("w_swarm", 5.6, 7.1, sfx=0.5, punch=0.1, hit=True),
            P("w_intro", 9.4, 12.8, flash=0.2, sfx=0.0, otext=T("THEY TOOK HER.", 18, y="H*0.2", tin=1.1), **I)]
names = [("w_sqcard", 1.0, 3, 57), ("w_hexcard", 0.95, 2, 60), ("w_pentarch", 0.95, 1, 62), ("w_triad", 0.95, 1, 64), ("w_octave", 0.95, 0.5, 67), ("w_spider", 0.95, 0.5, 69)]
grid = [
  G("w_intro", 19.6, 6, flash=0.4, sfx=0.4, hit=True, **LOGO),
  G("y_dodge", 7.6, 8, otext=T("DODGE.", 18, tin=AT(8.0, 7.6))),                                         # the dash across the ring: at 8.0
  G("y_survive", 12.0, 8, sfx=0.4, otext=T("SURVIVE.", -18, tin=AT(12.6, 12.0)), mslow=[AT(13.65, 12.0), 1.0, 0.6]),   # the first leap between beams: 12.6 (slow at 13.65)
  G("y_save", 9.0, 10, sfx=0.5, otext=T("SAVE THE MICE.", 16, tin=AT(10.0, 9.0), size=0.11)),           # the sweep through the mice: from 10.0
  G("w_swarm", 5.8, 6, sfx=0.45, otext=T("THEY FIGHT WITH YOU.", -16, tin=0.3, size=0.09)),
  G("w_swarm", 15.3, 6, punch=0.08, hit=True, sfx=0.5),
  G("w_win", 10.4, 10, flash=0.2, sfx=0.8, hit=True, mslow=[1.6, 1.4, 0.5]),
] + [G(s, a, b, punch=0.12, stab=m, duck=0.85, hit=True, sfx=0.45) for s, a, b, m in names] + [
  G("w_nova", 7.4, 8, flash=0.35, punch=0.14, hit=True, sfx=0.6, fadeout=0.15, mslow=[0.6, 2.2, 0.6], stab=[57, 64, 69], otext=T("UNLEASH.", 20, tin=0.6, size=0.15)),
]
pro = sum(c["dur"] for c in prologue); beats = sum(c["beats"] for c in grid) + 14
v = {"name": "trailer_v12", "bpm": 150, "fps": 60, "hit_gain": 0.85, "stab_gain": 0.75, "clips": prologue + grid,
     "layers": [{"shot": "w_intro", "in": 9.4, "dur": 6.2, "at": 1.5, "gain": 2.2, "echo": True, "tail": 3.0}],
     "beds": [{"file": "b_final", "loop": 12.8, "t0": 1.975, "count": 9, "at": pro, "dur": beats * 0.4, "fout": 0.25, "gain": 1.0}],
     "end": {"cine": "E:/genarate/polynite/video/trailer/cinelogo_src.mp4", "beats": 14, "impact_beats": 4, "last_beat": True}}
json.dump(v, open(v["name"] + ".json", "w"), indent=1)
print(v["name"], round(pro + beats * 0.4, 1), 's')

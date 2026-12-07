"""v9 shots: no game banners (the words come in the cut); each word over what it says: a DODGE seen (a dash through the shots,
slow), the mice SAVED seen (the hero sweeping up those a fall let go), the beams SURVIVED; no turning view on the Square."""
import json, os, pathlib
os.chdir(pathlib.Path(__file__).parent)
B = {"skill": 0.9, "cinema": 0.9, "beam": 0.0, "dash": 1.0}
P1 = [["Skip", 1.6], ["Pick1", 0.3]]; P2 = [["Skip", 1.6], ["Pick2", 0.3]]
def CAM(t, **k): return [t, {"__ops": [dict({"op": "camera.move", "in": 0.8, "out": 1.0}, **k)]}]
def SLOW(t, sc, d): return [t, {"__ops": [{"op": "fx.slowmo", "scale": sc, "time": d}]}]
def NOVA(t): return [[t, {"__shield": ["player", 8]}], [t + 0.1, {"__ops": [{"op": "input.press", "action": "Fire", "hold": 3.4}]}]]
S = {"wlvl": 3, "nova_aim": 0}
FIX = dict(zoom=0.5, pitch=-14, at="player", lean=0.55)
shots = [
 {"name": "v9_dodge", "secs": 18, "start": P1, "bot": B, "set": dict(S, wlvl=4), "steps": [CAM(4.4, time=13.0, **FIX), SLOW(7.0, 0.45, 2.6), SLOW(11.5, 0.45, 2.4)]},
 {"name": "v9_save", "secs": 18, "start": P1, "bot": dict(B, greed=2.0), "set": S, "steps": [CAM(4.4, time=3.0, **FIX), [6.6, {"__hp": ["boss", 1]}], SLOW(6.8, 0.35, 1.4),
   CAM(8.0, zoom=0.55, pitch=-16, at="player", lean=0.6, time=9.0)]},
 {"name": "v9_hex", "secs": 26, "start": P2, "bot": B, "set": S, "steps": [CAM(4.4, zoom=0.58, pitch=-8, at="player", lean=0.35, behind=True, time=18.0), SLOW(12.4, 0.5, 2.0)]},
 {"name": "v9_swarm", "secs": 26, "start": P2, "bot": B, "set": S, "steps": [[1.0, {"mice_q": 40}],
   CAM(5.0, zoom=0.4, pitch=-3, at="mouse6", lean=0.75, behind=True, time=9.5),
   CAM(15.0, zoom=0.55, pitch=-6, at="player", lean=0.4, behind=True, time=10.0), [15.6, {"__key": "Call"}], SLOW(15.7, 0.5, 1.4)]},
 {"name": "v9_nova", "secs": 18, "start": P1, "bot": B, "set": dict(S, wlvl=4), "steps": NOVA(3.8) + [CAM(8.0, zoom=0.5, pitch=-16, at="boss", lean=0.55, time=5.0), SLOW(8.0, 0.35, 2.2)]},
]
for s in shots: json.dump(dict({"format": "landscape", "fps": 30, "watermark": 0}, **s), open(s["name"] + ".json", "w"), indent=1)
print([s["name"] for s in shots])

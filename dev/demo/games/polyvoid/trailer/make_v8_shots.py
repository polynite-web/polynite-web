"""v8 shots: no turning camera on the Square (a cube reads as spinning), the game's own words typed in 3D, a third-person view
behind a mouse in the swarm, the win with the mice dancing."""
import json, os, pathlib
os.chdir(pathlib.Path(__file__).parent)
B = {"skill": 0.85, "cinema": 0.9, "beam": 0.0}
P1 = [["Skip", 1.6], ["Pick1", 0.3]]; P2 = [["Skip", 1.6], ["Pick2", 0.3]]
def CAM(t, **k): return [t, {"__ops": [dict({"op": "camera.move", "in": 0.8, "out": 1.0}, **k)]}]
def WORD(t, sid): return [t, {"__ops": [{"op": "shape.play", "id": sid, "time": 2.4}]}]
def SLOW(t, sc, d): return [t, {"__ops": [{"op": "fx.slowmo", "scale": sc, "time": d}]}]
def NOVA(t): return [[t, {"__shield": ["player", 8]}], [t + 0.1, {"__ops": [{"op": "input.press", "action": "Fire", "hold": 3.4}]}]]
S = {"wlvl": 3, "nova_aim": 0}
FIX = dict(zoom=0.55, pitch=-14, at="player", lean=0.5)   # close on the hero, the view's turn kept
shots = [
 {"name": "v8_intro", "secs": 16, "start": [], "bot": None, "steps": [WORD(10.9, "tl_took")]},
 {"name": "v8_square", "secs": 20, "start": P1, "bot": B, "set": S, "steps": [CAM(4.4, time=15.0, **FIX), WORD(6.6, "tl_dodge")]},
 {"name": "v8_hex", "secs": 26, "start": P2, "bot": B, "set": S, "steps": [CAM(4.4, zoom=0.58, pitch=-8, at="player", lean=0.35, behind=True, time=18.0), WORD(12.2, "tl_survive")]},
 {"name": "v8_swarm", "secs": 26, "start": P2, "bot": B, "set": S, "steps": [[1.0, {"mice_q": 40}],
   CAM(5.0, zoom=0.4, pitch=-3, at="mouse6", lean=0.75, behind=True, time=9.5), WORD(6.4, "tl_save"),
   CAM(15.0, zoom=0.55, pitch=-6, at="player", lean=0.4, behind=True, time=10.0), [15.6, {"__key": "Call"}], SLOW(15.7, 0.5, 1.4), WORD(16.2, "tl_fight")]},
 {"name": "v8_nova", "secs": 18, "start": P1, "bot": B, "set": dict(S, wlvl=4), "steps": NOVA(3.8) + [CAM(8.0, zoom=0.5, pitch=-16, at="boss", lean=0.55, time=5.0), SLOW(8.0, 0.35, 2.2), WORD(8.6, "tl_unleash")]},
 {"name": "v8_win", "secs": 22, "start": P1, "bot": B, "set": dict(S, wlvl=4, forms=0), "steps": [[1.0, {"mice_q": 30}], CAM(4.4, time=6.0, **FIX)] + NOVA(3.8) + [
   [9.6, {"__hp": ["boss", 1]}], CAM(11.8, zoom=0.42, pitch=-20, at="player", lean=0.85, time=8.0)]},
]
for s in shots: json.dump(dict({"format": "landscape", "fps": 30, "watermark": 0}, **s), open(s["name"] + ".json", "w"), indent=1)
print([s["name"] for s in shots])

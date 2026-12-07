"""v5 shots: the camera BEHIND THE HERO (it turns round with it, the boss before it), no spinning orbits; slow motion at the big
moments; the Supernova fired at a chosen time."""
import json, os, pathlib
os.chdir(pathlib.Path(__file__).parent)
B = {"skill": 0.85, "cinema": 0.9, "beam": 0.0}
P1 = [["Skip", 1.6], ["Pick1", 0.3]]; P2 = [["Skip", 1.6], ["Pick2", 0.3]]; P6 = [["Skip", 1.6], ["DevPick6", 0.3]]
def CAM(**k): return {"op": "camera.move", **k}
def BEHIND(t, dur, zoom=0.55, pitch=-6, lean=0.35): return [t, {"__ops": [CAM(zoom=zoom, pitch=pitch, at="player", lean=lean, behind=True, time=dur, **{"in": 0.8, "out": 1.0})]}]
def SLOW(t, s, d): return [t, {"__ops": [{"op": "fx.slowmo", "scale": s, "time": d}]}]
def NOVA(t): return [[t, {"__shield": ["player", 8]}], [t + 0.1, {"__ops": [{"op": "input.press", "action": "Fire", "hold": 3.4}]}]]
S = {"wlvl": 3, "nova_aim": 0}
shots = [
 {"name": "v5_square", "secs": 24, "start": P1, "bot": B, "set": S, "steps": [[1.0, {"mice_q": 12}], BEHIND(4.4, 18.0)]},
 {"name": "v5_fall", "secs": 18, "start": P1, "bot": B, "set": S, "steps": [BEHIND(4.4, 6.0, zoom=0.6), [6.6, {"__hp": ["boss", 1]}], SLOW(6.8, 0.3, 1.8),
   [7.6, {"__ops": [CAM(zoom=0.5, pitch=-20, at="boss", lean=0.8, time=5.0, **{"in": 0.5, "out": 1.0})]}]]},
 {"name": "v5_nova", "secs": 20, "start": P1, "bot": B, "set": dict(S, wlvl=4), "steps": NOVA(3.8) + [BEHIND(4.0, 3.4, zoom=0.6), BEHIND(7.9, 6.0, zoom=0.5, pitch=-4, lean=0.25), SLOW(8.0, 0.35, 2.2)]},
 {"name": "v5_hex", "secs": 30, "start": P2, "bot": B, "set": S, "steps": [BEHIND(4.4, 13.0, zoom=0.58, pitch=-8), BEHIND(17.2, 12.5, zoom=0.58, pitch=-8)]},
 {"name": "v5_mice", "secs": 28, "start": P2, "bot": B, "set": S, "steps": [[1.0, {"mice_q": 40}], BEHIND(4.4, 11.5, zoom=0.6, pitch=-7), BEHIND(15.8, 12.0, zoom=0.6, pitch=-7), [16.2, {"__key": "Call"}], SLOW(16.3, 0.5, 1.4)]},
 {"name": "v5_weaver", "secs": 30, "start": P6, "bot": B, "set": S, "steps": [
   [4.4, {"__ops": [CAM(zoom=0.38, yaw=-25, pitch=-14, at="spider", lean=0.9, time=8.5, orbit=12, lift=-0.8, **{"in": 0.8, "out": 1.0})]}],
   [13.4, {"__hp": ["spider", 1800]}], BEHIND(14.0, 8.5, zoom=0.62, pitch=-10), [22.4, {"__hp": ["spider", 900]}], BEHIND(23.0, 7.0, zoom=0.62, pitch=-10)]},
]
for s in shots: json.dump(dict({"format": "landscape", "fps": 30, "watermark": 0}, **s), open(s["name"] + ".json", "w"), indent=1)
print([s["name"] for s in shots])

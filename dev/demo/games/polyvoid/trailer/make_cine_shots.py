"""Cinematic shots: film cameras (camera.move), slow motion in the game itself (fx.slowmo), the Supernova at a chosen moment."""
import json, os, pathlib, sys
os.chdir(pathlib.Path(__file__).parent)
sys.path.insert(0, r'D:/dev/wnex/wk/emp/src/mesh/meshopt/tools'); import polyvoid_build as b
MUTE = {e[0]: 0 for e in b.SND_EVENTS}
B = {"skill": 0.85, "cinema": 0.9, "beam": 0.0}   # no beam of its own: the shot fires the Supernova when it wants
P1 = [["Skip", 1.6], ["Pick1", 0.3]]; P2 = [["Skip", 1.6], ["Pick2", 0.3]]; P6 = [["Skip", 1.6], ["DevPick6", 0.3]]
CAM = lambda **k: {"op": "camera.move", **k}
SLOW = lambda s, t: {"op": "fx.slowmo", "scale": s, "time": t}
def nova(t, slow_at=None):   # the tail full, Fire held: the charge to its top, let go - the Supernova
    return [[t, {"__shield": ["player", 8]}], [t + 0.1, {"__ops": [{"op": "input.press", "action": "Fire", "hold": 3.4}]}]]
shots = [
 # THE SQUARE: its card seen close, from low; then the fight, wide
 {"name": "c01_square", "secs": 28, "start": P1, "bot": B, "set": {"wlvl": 3, "nova_aim": 0},
  "steps": [[4.3, {"__ops": [CAM(zoom=0.42, yaw=-18, pitch=-24, at="boss", lean=0.9, **{"in": 0.4, "out": 1.2}, time=4.2, orbit=26)]}]]},
 # A FALL in slow motion, the camera turning round it; the mice burst out
 {"name": "c02_square_fall", "secs": 20, "start": P1, "bot": B, "set": {"wlvl": 3, "nova_aim": 0},
  "steps": [[6.6, {"__hp": ["boss", 1]}], [6.8, {"__ops": [SLOW(0.35, 1.6)]}], [7.6, {"__ops": [CAM(zoom=0.5, yaw=20, pitch=-18, at="boss", lean=0.85, **{"in": 0.3, "out": 1.0}, time=5.0, orbit=-40)]}]]},
 # THE SUPERNOVA: full charge, let go at a chosen moment, slow motion, the camera close on the boss
 {"name": "c03_nova", "secs": 26, "start": P1, "bot": B, "set": {"wlvl": 4, "nova_aim": 0},
  "steps": nova(4.0) + [[8.6, {"__ops": [CAM(zoom=0.5, yaw=-25, pitch=-14, at="boss", lean=0.8, **{"in": 0.25, "out": 1.2}, time=4.5, orbit=30)]}], [7.6, {"__ops": [SLOW(0.4, 1.8)]}]]
           + nova(13.0) + [[16.8, {"__ops": [SLOW(0.4, 2.0)]}], [19.2, {"__hp": ["boss", 1]}]]},
 # THE HEX WARDEN: its card close, its lattice, its beams - a low angle
 {"name": "c04_hex", "secs": 30, "start": P2, "bot": B, "set": {"wlvl": 3, "nova_aim": 0},
  "steps": [[4.3, {"__ops": [CAM(zoom=0.42, yaw=22, pitch=-26, at="hex", lean=0.9, **{"in": 0.4, "out": 1.2}, time=4.2, orbit=-26)]}],
            [19.5, {"__ops": [CAM(zoom=0.62, yaw=-30, pitch=-8, at="hex", lean=0.6, **{"in": 0.8, "out": 1.5}, time=8.0, orbit=40, lift=-1.5)]}]]},
 # THE MICE: forty saved, then CALLED - the camera low behind the hero
 {"name": "c05_mice", "secs": 28, "start": P2, "bot": B, "set": {"wlvl": 3, "nova_aim": 0},
  "steps": [[0.5, {"mice_q": 40}], [16.6, {"__ops": [CAM(zoom=0.55, yaw=0, pitch=-10, at="player", lean=0.7, **{"in": 0.5, "out": 1.2}, time=6.0, orbit=20)]}], [16.2, {"__key": "Call"}], [16.3, {"__ops": [SLOW(0.45, 1.4)]}]]},
 # THE WEAVER: close on its legs as it walks; its web; it climbs, its shadow hunts, it drops
 {"name": "c06_weaver", "secs": 30, "start": P6, "bot": B, "set": {"wlvl": 3, "nova_aim": 0},
  "steps": [[4.4, {"__ops": [CAM(zoom=0.4, yaw=-30, pitch=-30, at="spider", lean=0.9, **{"in": 0.4, "out": 1.0}, time=4.5, orbit=35)]}],
            [9.5, {"__ops": [CAM(zoom=0.38, yaw=40, pitch=-12, at="spider", lean=0.9, **{"in": 0.6, "out": 1.0}, time=6.0, orbit=-50, lift=-1.0)]}],
            [15.8, {"__hp": ["spider", 1800]}],
            [18.5, {"__ops": [CAM(zoom=0.7, yaw=0, pitch=-40, at="spider", lean=0.5, **{"in": 1.0, "out": 1.5}, time=7.0, orbit=25)]}],
            [24.0, {"__hp": ["spider", 900]}]]},
 # THE MUSIC: one track, played once at a known moment (its loop on the bars), nothing else heard
 {"name": "b_final", "secs": 30, "start": P1, "bot": None, "set": MUTE,
  "steps": [[0.5, {"__ops": [{"op": "emitter.stop", "ids": ["player_laser"]}, {"op": "music.play", "id": "final_c", "gain": 0.9}]}]]},
]
for s in shots: json.dump(dict({"format": "landscape", "fps": 30, "watermark": 0}, **s), open(s["name"] + ".json", "w"), indent=1)
print([s['name'] for s in shots])

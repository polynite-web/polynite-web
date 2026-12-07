"""The three versions, second pass: longer takes (immersive), the human hand's shots."""
import json, os, pathlib
os.chdir(pathlib.Path(__file__).parent)
I = dict(zoom=1.12, ybias=0.35)
END = {"text": "POLYVOID", "sub": "WISHLIST NOW ON STEAM", "dur": 5, "shot": "s01_intro", "in": 24.0, "zoom": 2.05, "ybias": 0.0}
def C(shot, a, b, **k): return dict({"shot": shot, "in": a, "dur": round(b - a, 2), "sfx": 0.4}, **k)
def beds(start, total, chain=("m01_rage", "m02_final", "m03_fight")):
    out, t, k = [], start, 0
    while t < total - 0.5:
        d = min(23.5, total - t); out.append({"file": chain[k % len(chain)], "in": 6.1, "at": round(t, 2), "dur": round(d + 0.5, 2), "fin": 0.05 if k == 0 else 0.5, "fout": 0.6 if t + d < total - 0.1 else 2.0})
        t += d; k += 1
    return out
def version(name, clips, music_at, end=END):
    total = sum(c["dur"] for c in clips) + end["dur"]
    return {"name": name, "clips": clips, "beds": beds(music_at, total), "end": end}
intro = [C("s01_intro", 0.6, 3.2, sfx=1.0, fadein=0.5, **I), C("s01_intro", 5.0, 9.4, sfx=1.0, text="SOMETHING WATCHES.", tin=1.0, **I),
         C("s01_intro", 10.6, 15.6, sfx=1.0, **I), C("s01_intro", 18.9, 21.5, sfx=0.8, flash=0.3, **I)]
teases = [C("s09_pentarch", 0.9, 2.3, flash=0.15), C("s10_triad", 0.9, 2.3, flash=0.15), C("s11_octave", 0.9, 2.3, flash=0.15), C("s12_weaver", 0.9, 2.4, flash=0.15),
          C("s12_weaver", 6.0, 9.0, text="AND WORSE.", tin=0.6)]
v1 = intro + [C("s03_square_open", 0.8, 3.0, flash=0.25, sfx=0.5), C("s03_square_open", 3.0, 9.0, text="DODGE.", tin=1.2),
              C("s07_hex", 0.8, 3.0, flash=0.2, sfx=0.5), C("s07_hex", 13.5, 19.5, text="SURVIVE.", tin=1.5), C("s07_hex", 23.5, 28.0),
              C("s05_square_fall", 7.5, 12.5, flash=0.15, text="FREE THEM.", tin=1.2, sfx=0.5), C("s08_mice_swarm", 22.0, 27.5, text="CALL THEM.", tin=2.6)] + teases + [
              C("s06_nova", 12.0, 17.8, flash=0.3, text="UNLEASH.", tin=1.5, sfx=0.6, fadeout=0.3)]
v2 = [C("s06_nova", 13.0, 15.6, sfx=0.6), C("s01_intro", 19.4, 21.4, flash=0.3, sfx=0.3, **I), C("s03_square_open", 3.5, 8.0, flash=0.15), C("s07_hex", 14.0, 19.0),
      C("s07_hex", 24.0, 27.5), C("s05_square_fall", 7.5, 11.0, flash=0.15, sfx=0.5), C("s08_mice_swarm", 23.0, 27.5)] + [dict(t, dur=1.2) for t in teases[:4]] + [
      C("s06_nova", 5.5, 8.5, flash=0.2, sfx=0.6), C("s06_nova", 14.5, 17.8, sfx=0.6, fadeout=0.3)]
v3 = [C("s01_intro", 10.6, 15.6, sfx=1.0, fadein=0.3, text="THEY TOOK HER.", tin=2.6, **I), C("s01_intro", 19.2, 21.4, flash=0.3, sfx=0.6, **I),
      C("s07_hex", 24.0, 27.5), C("s08_mice_swarm", 23.5, 27.0), C("s06_nova", 12.5, 17.6, flash=0.25, text="GET HER BACK.", tin=1.6, sfx=0.6, fadeout=0.3)]
for name, clips, at, end in (("trailer_v1_story", v1, 14.6, END), ("trailer_v2_action", v2, 0.0, END), ("trailer_v3_teaser", v3, 7.2, dict(END, dur=4))):
    v = version(name, clips, at, end); json.dump(v, open(name + ".json", "w"), indent=1)
    print(name, round(sum(c["dur"] for c in clips) + end["dur"], 1), 's', [(b["file"], b["at"]) for b in v["beds"]])

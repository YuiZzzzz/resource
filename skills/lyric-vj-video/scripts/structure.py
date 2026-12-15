"""Draft a song-structure list (Intro / A / B / 副歌 / post-chorus / 间奏 / dancebreak / bridge / Outro).
usage: python structure.py song.wav allin1.json vocals.wav
allin1.json: output of allin1.analyze (segments + downbeats); vocals.wav: demucs vocal stem."""
import sys, json, numpy as np, soundfile as sf
song, aj, vw = sys.argv[1:4]
d = json.load(open(aj)); dur = sf.info(song).duration
y, sr = sf.read(vw); y = y.mean(1) if y.ndim > 1 else y
db = [t for t in d['downbeats'] if t < dur]
# use real bars: if downbeats are < 2s apart the model counted half-time, merge pairs
if np.median(np.diff(db)) < 2.0: db = db[::2]
grid = [0.0] + db + [dur]
def rms(a, b): s = y[int(a * sr):int(b * sr)]; return float(np.sqrt((s ** 2).mean())) if len(s) else 0
e = np.array([rms(a, b) for a, b in zip(grid[:-1], grid[1:])]); thr = max(.02, np.percentile(e, 60) * .25)
voc = e > thr
# smooth: drop on/off runs shorter than 2 bars
for _ in range(2):
    i = 0
    while i < len(voc):
        j = i
        while j < len(voc) and voc[j] == voc[i]: j += 1
        if j - i < 2 and 0 < i and j < len(voc): voc[i:j] = not voc[i]
        i = j
lab_at = lambda t: next((s['label'] for s in d['segments'] if s['start'] <= t < s['end']), 'outro')
segs = []; i = 0
while i < len(voc):
    j = i
    while j < len(voc) and voc[j] == voc[i]: j += 1
    a, b = grid[i], grid[j]
    if voc[i]:
        # split vocal runs at allin1 boundaries that fall inside
        cuts = [a] + [s['start'] for s in d['segments'] if a + 4 < s['start'] < b - 4] + [b]
        for p, q in zip(cuts[:-1], cuts[1:]): segs.append([p, q, lab_at((p + q) / 2)])
    else: segs.append([a, b, 'inst'])
    i = j
# name the parts
out = []; seen_chorus = False
for k, (a, b, l) in enumerate(segs):
    if l == 'inst':
        if k == 0: n = 'Intro'
        elif k == len(segs) - 1: n = 'Outro'
        elif out and out[-1][2] in ('副歌', 'post-chorus') and seen_chorus and any(s[2] == 'chorus' for s in segs[k+1:]) and sum(1 for o in out if o[2] == '副歌') >= 2: n = 'dancebreak'
        else: n = '间奏'
    elif l == 'bridge' or (out and out[-1][2] == 'dancebreak'): n = 'bridge'
    elif l == 'chorus':
        n = 'post-chorus' if out and out[-1][2] == '副歌' else '副歌'; seen_chorus = True
        bars = [t for t in grid if a + 6 < t < b - 6]
        if n == '副歌' and b - a > 20 and bars:      # long chorus block: split at the bar nearest the middle
            m = min(bars, key=lambda t: abs(t - (a + b) / 2)); out.append([a, m, '副歌']); a, n = m, 'post-chorus'
    else: n = 'B段' if out and out[-1][2] in ('A段',) or (out and out[-1][2] == '间奏' and len(out) > 1 and out[-2][2] == 'A段') else 'A段'
    if out and out[-1][2] == n and n not in ('副歌',): out[-1][1] = b
    else: out.append([a, b, n])
f = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
for a, b, n in out: print(f"{f(a)}-{f(b)} {n}")

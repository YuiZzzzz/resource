"""Build a single-file lyric timing check page: black screen, music, karaoke subtitles, tap-to-fix, SRT/JSON export.
usage: python srt_check.py lines.json audio.(mp3|m4a) out.html [title]
lines.json: [{"text": "...", "start": s, "end": s, "times": [per-char s], "emph": [0|1|2 per char]}]   (1=次重点 2=重点)"""
import sys, json, base64, mimetypes
lj, au, out = sys.argv[1:4]; title = sys.argv[4] if len(sys.argv) > 4 else 'lyric check'
lines = json.load(open(lj, encoding='utf-8'))
mime = mimetypes.guess_type(au)[0] or 'audio/mpeg'
src = f'data:{mime};base64,' + base64.b64encode(open(au, 'rb').read()).decode()
import os
html = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'srt_check.html'), encoding='utf-8').read()
html = html.replace('__TITLE__', title).replace('/*LINES*/[]', json.dumps(lines, ensure_ascii=False)).replace('__AUDIO__', src)
open(out, 'w', encoding='utf-8').write(html); print(out, len(html) // 1024, 'KB')

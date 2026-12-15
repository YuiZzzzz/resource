import sys, subprocess, time
from playwright.sync_api import sync_playwright
url, t0, t1, fps, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
warm = float(sys.argv[6]) if len(sys.argv) > 6 else 0
shots = sys.argv[7].split(',') if len(sys.argv) > 7 else None
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--use-gl=swiftshader','--enable-unsafe-swiftshader','--font-render-hinting=none'])
    pg = b.new_page(viewport={'width':1920,'height':1080}, device_scale_factor=1)
    pg.on('pageerror', lambda e: print('ERR', e, flush=True))
    pg.goto(url); pg.evaluate('window.READY')
    # warm-up: run state forward so particles/scenes are continuous
    f = max(0, int(round((t0 - warm) * fps)))
    while f < int(round(t0 * fps)):
        pg.evaluate(f'renderAt({f/fps},{fps})'); f += 1
    if shots:
        for t in map(float, shots):
            while f <= int(round(t*fps)):
                pg.evaluate(f'renderAt({f/fps},{fps})'); f += 1
            pg.screenshot(path=f'{out}_{t}.jpg', type='jpeg', quality=85)
        b.close(); sys.exit()
    ff = subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate',str(fps),'-c:v','mjpeg','-i','-',
        '-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',out], stdin=subprocess.PIPE)
    n_end = int(round(t1 * fps)); st = time.time(); n0 = f
    while f < n_end:
        pg.evaluate(f'renderAt({f/fps},{fps})')
        ff.stdin.write(pg.screenshot(type='jpeg', quality=93)); f += 1
        if (f - n0) % 300 == 0: print(out, f'{f/fps:.1f}s', f'{(f-n0)/(time.time()-st):.1f} fps', flush=True)
    ff.stdin.close(); ff.wait(); b.close()

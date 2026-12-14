import sys
from playwright.sync_api import sync_playwright
url=sys.argv[1]; times=[float(x) for x in sys.argv[2].split(',')]; out=sys.argv[3]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=swiftshader','--enable-unsafe-swiftshader'])
    pg=b.new_page(viewport={'width':1280,'height':720})
    pg.on('console',lambda m:print('console',m.text)); pg.on('pageerror',lambda e:print('ERR',e))
    pg.goto(url); last=0
    for t in times:
        pg.wait_for_timeout((t-last)*1000); last=t
        print(t, pg.evaluate('[performance.now()|0, beatAcc.toFixed(2), scene, flash.toFixed(2)]'))
        pg.screenshot(path=f'{out}_{t}.png')
    b.close()

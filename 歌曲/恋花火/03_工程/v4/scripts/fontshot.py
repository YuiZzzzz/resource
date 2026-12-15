from playwright.sync_api import sync_playwright
opts=[('Ma Shan Zheng','方案A 马善政（毛笔楷书）',1.0,'A'),('ZCOOL QingKe HuangYou','方案B 站酷庆科黄油体（粗壮海报体）',1.0,'B'),('Zhi Mang Xing','方案C 志莽行书（行草）',1.05,'C')]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
    pg=b.new_page(viewport={'width':1920,'height':1080})
    pg.goto('file:///home/user/fontprev/prev.html')
    for fam,label,m,k in opts:
        pg.evaluate(f"draw({fam!r},{label!r},{m})")
        pg.screenshot(path=f'/home/user/fontprev/{k}.jpg',type='jpeg',quality=90)
    b.close()

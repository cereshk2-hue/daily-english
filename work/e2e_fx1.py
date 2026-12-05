import subprocess,time,sys
from playwright.sync_api import sync_playwright
srv=subprocess.Popen([sys.executable,'-m','http.server','8812','-d','/home/claude/proj/dist/github/m1-donga-yoon-L6-my3ip'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1); errs=[]; R=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2); pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8812/?test'); pg.fill('#nm','테스트'); pg.click('#nameform button')
    if not pg.locator('[data-go="39"]').count(): pg.locator('[data-sel="39"]').first.click()
    pg.locator('[data-go="39"]').first.click(); time.sleep(.5)
    rs=pg.evaluate('__dbg()')
    if rs['phase']=='study': pg.click('#gostart'); time.sleep(.4)
    rs=pg.evaluate('__dbg()'); R.append(('cards',len(rs['qs'])))
    pg.screenshot(path='/home/claude/work/fx1_card.png')
    q=rs['qs'][rs['qi']]; it=q['items'][0]
    if it['a'] is None: pg.fill('[data-x="0"]', it['s'].replace('.',' x.'))
    else: pg.click('[data-o="0"]')
    pg.click('#fxchk'); time.sleep(.5); R.append(('retry msg','아직 틀렸어요' in pg.inner_text('#app')))
    pg.screenshot(path='/home/claude/work/fx1_retry.png')
    if it['a'] is None: pg.click('[data-o="0"]')
    else: pg.fill('[data-x="0"]', it['a'][0])
    pg.click('#fxchk'); time.sleep(.5); R.append(('answer shown','2차에 고침' in pg.inner_text('#app'))); R.append(('marked wrong', pg.evaluate('__dbg()')['qs'][0].get('got')==0))
    pg.screenshot(path='/home/claude/work/fx1_done.png',full_page=True)
    b.close()
finally: srv.terminate()
print(R, errs or 'no js errors')

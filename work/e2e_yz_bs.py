import subprocess,time,sys
from playwright.sync_api import sync_playwright
port='8996'; folder='m2-visang-hwang-L7-x1iso'; TID='bsjb-yz'
srv=subprocess.Popen([sys.executable,'-m','http.server',port,'-d','/home/claude/proj/dist/github/'+folder],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
ok=[];bad=[]
def chk(c,m): (ok if c else bad).append(m)
errs=[]; U='http://localhost:%s/?test'%port
def start(b,name):
    pg=b.new_context(viewport={'width':390,'height':844}).new_page(); pg.add_init_script("window.SHEET_URL='http://127.0.0.1:9/x'"); pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U); pg.fill('#nm',name); pg.click('#nameform button'); pg.wait_for_timeout(700); return pg
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); pg=start(b,'검수')
    T=pg.evaluate("PKG.tests.map((t,ti)=>({ti:ti,id:t.id,items:t.items}))"); t=[x for x in T if x['id']==TID][0]; I=t['items']
    chk(sum(i['pts'] for i in I)==100 and len(I)==29,'29/100')
    def go(pg): pg.locator('[data-tab="exam"]').click(); pg.wait_for_timeout(300); pg.locator('[data-tgo2="%d"]'%t['ti']).click(); pg.wait_for_timeout(500)
    def fill(pg,wrong=(),wv={}):
        for k,it in enumerate(I):
            if it.get('kind')=='write':
                for bb,bl in enumerate(it['blanks']): pg.fill('[data-tw="%d_%d"]'%(k,bb), wv.get((k,bb), bl['ans'][0]))
            else: pg.locator('#tq%d .bub'%k).nth((it['ans']+1)%5 if k in wrong else it['ans']).click()
    go(pg); chk(pg.locator('.orow.w input').count()==5,'입력칸 5')
    fill(pg,(2,),{(3,0):'enjoy'}); pg.click('#tsubmit'); pg.wait_for_timeout(800); txt=pg.inner_text('#app')
    chk(pg.locator('#rsubmit').count()==1,'retry'); chk('93점' in txt,'first 93')
    pg.locator('#tq2 .bub').nth(I[2]['ans']).click(); pg.fill('[data-rw]','enjoying'); pg.click('#rsubmit'); pg.wait_for_timeout(800)
    chk(pg.locator('.tres').count()==1 and '93' in pg.inner_text('.donut'),'result 93 stays'); chk('핵심 ▶' in pg.content(),'해설')
    pg=start(b,'검수둘'); go(pg); fill(pg); pg.click('#tsubmit'); pg.wait_for_timeout(800)
    chk(pg.locator('.tres').count()==1 and '100' in pg.inner_text('.donut'),'perfect 100')
    chk(not errs,'js '+str(errs)); b.close()
finally: srv.terminate()
print('OK',len(ok),'BAD',bad)

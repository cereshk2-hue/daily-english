# 12/3 m2dp-7·8: A 전부 정답(서술형 다른 표기 일부) → 100 / B 1번 틀리고 서술형 하나 틀림 → 다시 도전 → 해설
import subprocess,time,sys,json
from playwright.sync_api import sync_playwright
port=sys.argv[1]; folder=[l for l in __import__('os').listdir('/home/claude/proj/dist/github') if l.startswith('h1-mock-2509-')][0]
srv=subprocess.Popen([sys.executable,'-m','http.server',port,'-d','/home/claude/proj/dist/github/'+folder],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
ok=[];bad=[];errs=[]
def chk(c,m): (ok if c else bad).append(m)
def L(a): return a if isinstance(a,list) else [a]
def start(b,name):
    pg=b.new_context(viewport={'width':390,'height':844}).new_page(); pg.add_init_script("window.SHEET_URL='http://127.0.0.1:9/x'"); pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:%s/?test'%port); pg.fill('#nm',name); pg.click('#nameform button'); pg.wait_for_timeout(700); return pg
try:
  with sync_playwright() as p:
    b=p.chromium.launch()
    for TID in ('jsfin-1','jsfin-2'):
        pg=start(b,'검수적중'+('일' if TID[-1]=='1' else '이')); T=pg.evaluate("PKG.tests.map((t,ti)=>({ti:ti,id:t.id,items:t.items,short:t.short}))"); t=[x for x in T if x['id']==TID][0]; I=t['items']
        def go(pg): pg.locator('[data-tab="exam"]').click(); pg.wait_for_timeout(300); pg.locator('[data-tgo2="%d"]'%t['ti']).click(); pg.wait_for_timeout(500)
        def fill(pg,wrong={},wv={}):
            for k,it in enumerate(I):
                if it.get('kind')=='write':
                    for bb,bl in enumerate(it['blanks']): pg.fill('[data-tw="%d_%d"]'%(k,bb), wv.get((k,bb), bl['ans'][-1]))
                else:
                    for a in wrong.get(k, L(it['ans'])): pg.locator('#tq%d .bub'%k).nth(a).click()
        go(pg); chk(pg.locator('.sq').count()==26, TID+' 화면 문제 25 (%d)'%pg.locator('.sq').count()); chk('Roger Payne' in pg.inner_text('#app') or 'Katherine' in pg.inner_text('#app'), TID+' 본문 표시'); fill(pg); pg.click('#tsubmit'); pg.wait_for_timeout(900)
        chk(pg.locator('.tres').count()==1 and '100' in pg.inner_text('.donut'), TID+' A 100')
        rows=json.loads(pg.evaluate("localStorage.getItem('daily:outbox')||'[]'")); chk(any(r['day']=='Wrap-up '+t['short'] for r in rows), TID+' 시트 '+t['short'])
        wk=[k for k,i in enumerate(I) if i.get('kind')=='write' and not any(bl.get('review') for bl in i['blanks'])][0]
        mk=[k for k,i in enumerate(I) if i.get('kind')!='write'][0]
        pg=start(b,'검수둘'+('일' if TID[-1]=='1' else '이')); go(pg); pg.screenshot(path='/tmp/e2eB.png'); fill(pg,{mk:[(I[mk]['ans']+1)%5]},{(wk,0):'zzz'}); pg.click('#tsubmit'); pg.wait_for_timeout(900)
        chk(pg.locator('#rsubmit').count()==1 and '핵심 ▶' not in pg.content(), TID+' B 틀린 번호만')
        pg.locator('#tq%d .bub'%mk).nth(I[mk]['ans']).click(); pg.fill('[data-rw]', I[wk]['blanks'][0]['ans'][0]); pg.click('#rsubmit'); pg.wait_for_timeout(900)
        chk('다시 맞힘' in pg.inner_text('#app') and '핵심 ▶' in pg.content(), TID+' B 다시 맞힘+해설')
    chk(not errs,'js '+str(errs)); b.close()
finally: srv.terminate()
print('OK',len(ok),'BAD',bad)

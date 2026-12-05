# 12/3 중산중1 m1jb-yz: A 서술형 다른 표기(DBAC·Im sorry 대문자 등)로 전부 맞힘 → 100 / B 7번 하나만·28번 틀림 → 다시 도전 → 고침 → 해설
import subprocess,time,sys,json
from playwright.sync_api import sync_playwright
port='8995'; folder='m1-chunjae-L6-2hmac'; TID='m1sjb-yz2'
srv=subprocess.Popen([sys.executable,'-m','http.server',port,'-d','/home/claude/proj/dist/github/'+folder],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
ok=[];bad=[]
def chk(c,m): (ok if c else bad).append(m)
def L(a): return a if isinstance(a,list) else [a]
errs=[]; U='http://localhost:%s/?test'%port
def start(b,name):
    pg=b.new_context(viewport={'width':390,'height':844}).new_page(); pg.add_init_script("window.SHEET_URL='http://127.0.0.1:9/x'"); pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U); pg.fill('#nm',name); pg.click('#nameform button'); pg.wait_for_timeout(700); return pg
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); pg=start(b,'검수')
    T=pg.evaluate("PKG.tests.map((t,ti)=>({ti:ti,id:t.id,items:t.items,short:t.short}))"); t=[x for x in T if x['id']==TID][0]; I=t['items']
    key={1:5,2:4,3:4,4:2,5:1,6:1,7:4,8:4,9:4,10:5,11:3,12:3,14:1,15:5,16:4,17:2,18:5,20:4,21:3,22:3,24:4,25:5,26:[1,3],27:4,29:5}
    chk(len(I)==29 and sum(i['pts'] for i in I)==100,'29문항 100점')
    chk(all([x+1 for x in L(i['ans'])]==L(key[k+1]) for k,i in enumerate(I) if k+1 in key) and all((i.get('kind')=='write')==(k+1 not in key) for k,i in enumerate(I)),'정답 = 족보 정답')
    def go(pg): pg.locator('[data-tab="exam"]').click(); pg.wait_for_timeout(300); pg.locator('[data-tgo2="%d"]'%t['ti']).click(); pg.wait_for_timeout(500)
    def fill(pg,wrong={},wv={}):
        for k,it in enumerate(I):
            if it.get('kind')=='write':
                for bb,bl in enumerate(it['blanks']): pg.fill('[data-tw="%d_%d"]'%(k,bb), wv.get((it['n'],bb), bl['ans'][0]))
            else:
                for a in wrong.get(k+1, L(it['ans'])): pg.locator('#tq%d .bub'%k).nth(a).click()
    go(pg); chk(pg.locator('.orow.w input').count()==6,'서술형 칸 6')
    fill(pg,{},{('서술형 19',0):'e said to',('서술형 19',1):'ⓒ → have',('서술형 23',0):'We should keep an eye on them and their homes.',('서술형 28',1):'e learn'})
    pg.click('#tsubmit'); pg.wait_for_timeout(800); chk(pg.locator('.tres').count()==1 and '100' in pg.inner_text('.donut'),'A 100 (다른 표기 인정)')
    rows=json.loads(pg.evaluate("localStorage.getItem('daily:outbox')||'[]'")); chk(any(r['day']=='Wrap-up '+t['short'] for r in rows),'시트 이름 '+t['short'])
    pg=start(b,'검수둘'); go(pg); fill(pg,{26:[0]},{('서술형 13',0):'is fast than'})
    pg.click('#tsubmit'); pg.wait_for_timeout(800); txt=pg.inner_text('#app')
    chk(pg.locator('#rsubmit').count()==1 and '26번' in txt and '서술형 13' in txt,'B 틀린 번호만'); chk('핵심 ▶' not in pg.content(),'해설 숨김')
    pg.locator('#tq%d .bub'%[k for k,i in enumerate(I) if i.get('n')==26][0]).nth(2).click(); pg.fill('[data-rw]','is faster than'); pg.click('#rsubmit'); pg.wait_for_timeout(800); txt=pg.inner_text('#app')
    chk(pg.locator('.tres').count()==1 and '다시 맞힘' in txt and '핵심 ▶' in pg.content(),'B 다시 맞힘 + 해설')
    chk(not errs,'js '+str(errs)); b.close()
finally: srv.terminate()
print('OK',len(ok),'BAD',bad)

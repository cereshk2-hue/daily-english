# 대진고2 기말 대비 실전 모의고사 djfin1~5 E2E: 전부 정답 → 100 / 1회: 3·11번 + 논술3(C) 틀림 → 다시 도전 → 해설 / 논술1 다른 표현 → 선생님 확인
import subprocess,time,sys
from playwright.sync_api import sync_playwright
port='8996'; folder='h2-ne-oh-L3-liutd'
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
    T=pg.evaluate("PKG.tests.map((t,ti)=>({ti:ti,id:t.id,items:t.items}))")
    def go(pg,t): pg.locator('[data-tab="exam"]').click(); pg.wait_for_timeout(300); pg.locator('[data-tgo2="%d"]'%t['ti']).click(); pg.wait_for_timeout(500)
    def fill(pg,I,wrong={},wv={}):
        for k,it in enumerate(I):
            if it.get('kind')=='write':
                for bb,bl in enumerate(it['blanks']): pg.fill('[data-tw="%d_%d"]'%(k,bb), wv.get((it['n'],bb), bl['ans'][0]))
            else:
                for a in wrong.get(k+1, L(it['ans'])): pg.locator('#tq%d .bub'%k).nth(a).click()
    for n in range(1,6):
        t=[x for x in T if x['id']=='djfin%d'%n][0]; I=t['items']
        chk(abs(sum(i['pts'] for i in I)-100)<1e-9 and len(I)==25,'%d: 25문항 100점'%n)
        pg=start(b,'검수'+'하둘셋넷다'[n-1]); go(pg,t)
        if n==1: pg.screenshot(path='/home/claude/work/djfin_omr.png',full_page=True)
        fill(pg,I); pg.click('#tsubmit'); pg.wait_for_timeout(800)
        chk(pg.locator('.tres').count()==1 and pg.locator('#rsubmit').count()==0,'%d: 바로 결과'%n)
        chk('100' in pg.inner_text('.donut'),'%d: 100점 %s'%(n,pg.inner_text('.donut')))
        chk('핵심 ▶' in pg.content() and '포인트 ▶' in pg.content(),'%d: 해설'%n)
    # 1회 다시 도전
    t=[x for x in T if x['id']=='djfin1'][0]; I=t['items']
    pg=start(b,'검수틀림'); go(pg,t)
    w3=(I[2]['ans']+1)%5; w11=(I[10]['ans']+1)%5
    fill(pg,I,{3:[w3],11:[w11]},{('논술형 3',2):'separately',('논술형 1',0):'Were that the case, her options wouldnt be restricted'})
    pg.click('#tsubmit'); pg.wait_for_timeout(800); txt=pg.inner_text('#app')
    exp=100-I[2]['pts']-I[10]['pts']-1-5
    chk(pg.locator('#rsubmit').count()==1,'retry view'); chk('3번' in txt and '11번' in txt and '논술형 3' in txt,'틀린 번호: '+txt[:250].replace('\n',' '))
    chk('핵심 ▶' not in pg.content(),'해설 숨김')
    pg.screenshot(path='/home/claude/work/djfin_retry.png',full_page=True)
    pg.locator('#tq2 .bub').nth(I[2]['ans']).click(); pg.locator('#tq10 .bub').nth(I[10]['ans']).click()
    for r in pg.locator('[data-rw]').all(): r.fill('simultaneously')
    pg.click('#rsubmit'); pg.wait_for_timeout(800); txt=pg.inner_text('#app')
    chk(pg.locator('.tres').count()==1,'result'); chk('핵심 ▶' in pg.content(),'해설 열림')
    chk(str(round(exp)) in pg.inner_text('.donut'),'first score kept %s / %s'%(exp,pg.inner_text('.donut')))
    chk('선생님' in txt,'논술1 선생님 확인')
    pg.screenshot(path='/home/claude/work/djfin_res.png',full_page=True)
    chk(not errs,'js '+str(errs)); b.close()
finally: srv.terminate()
print('OK',len(ok),'BAD',bad)

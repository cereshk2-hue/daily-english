# 저동고1 3·4과 기출 믹스 jd-gx1~3 E2E: 정답(첫 정답)→100 / 다른 정답 변형(마지막 ans)→100 / 1회 틀림 → 다시 도전(서술형 포함, 선생님 확인 없음) → 해설·첫 점수 유지
import subprocess,time,sys
from playwright.sync_api import sync_playwright
port='8997'; folder='h1-ne-min-L3-2chi2'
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
    T=pg.evaluate("PKG.tests.map((t,ti)=>({ti:ti,id:t.id,items:t.items}))")
    chk(len([x for x in T if x['id'].startswith('jd-')])>=8,'기존 시험 유지 %s'%[x['id'] for x in T])
    def go(pg,t): pg.locator('[data-tab="exam"]').click(); pg.wait_for_timeout(300); pg.locator('[data-tgo2="%d"]'%t['ti']).click(); pg.wait_for_timeout(500)
    def fill(pg,I,wrong={},wv={},alt=False):
        for k,it in enumerate(I):
            if it.get('kind')=='write':
                for bb,bl in enumerate(it['blanks']): pg.fill('[data-tw="%d_%d"]'%(k,bb), wv.get((k+1,bb), bl['ans'][-1] if alt else bl['ans'][0]))
            else: pg.locator('#tq%d .bub'%k).nth(wrong.get(k+1,it['ans'])).click()
    names='가나다라마바'
    for n in range(1,4):
        t=[x for x in T if x['id']=='jd-gx%d'%n][0]; I=t['items']
        chk(sum(i['pts'] for i in I)==100 and len(I)==25,'%d: 25문항 100점'%n)
        for alt in (False,True):
            pg=start(b,'검수'+names[(n-1)*2+alt]); go(pg,t)
            if n==1 and not alt: pg.screenshot(path='/home/claude/work/jdgx_omr.png',full_page=True)
            fill(pg,I,alt=alt); pg.click('#tsubmit'); pg.wait_for_timeout(800)
            chk(pg.locator('.tres').count()==1 and pg.locator('#rsubmit').count()==0,'%d%s: 바로 결과'%(n,' alt' if alt else ''))
            chk('100' in pg.inner_text('.donut'),'%d%s: 100점 %s'%(n,' alt' if alt else '',pg.inner_text('.donut')))
            chk('핵심 ▶' in pg.content(),'%d: 해설'%n)
    t=[x for x in T if x['id']=='jd-gx1'][0]; I=t['items']
    wi=[k for k,it in enumerate(I) if it.get('kind')=='write'][0]
    pg=start(b,'검수틀림'); go(pg,t)
    fill(pg,I,{2:(I[1]['ans']+1)%5, 5:(I[4]['ans']+2)%5},{(wi+1,0):'totally wrong answer'})
    pg.click('#tsubmit'); pg.wait_for_timeout(800); txt=pg.inner_text('#app')
    chk(pg.locator('#rsubmit').count()==1,'retry view'); chk('2번' in txt and '5번' in txt and str(wi+1)+'번' in txt,'틀린 번호: '+txt[:300].replace('\n',' '))
    i0=txt.find('선생님'); print('CTX', txt[max(0,i0-80):i0+40].replace('\n',' ') if i0>=0 else None)
    chk('선생님 확인' not in txt,'선생님 확인 없음'); chk('핵심 ▶' not in pg.content(),'해설 숨김')
    pg.screenshot(path='/home/claude/work/jdgx_retry.png',full_page=True)
    pg.locator('#tq1 .bub').nth(I[1]['ans']).click(); pg.locator('#tq4 .bub').nth(I[4]['ans']).click()
    for r in pg.locator('[data-rw]').all(): r.fill(I[wi]['blanks'][0]['ans'][0])
    pg.click('#rsubmit'); pg.wait_for_timeout(800); txt=pg.inner_text('#app')
    chk(pg.locator('.tres').count()==1,'result'); chk('핵심 ▶' in pg.content(),'해설 열림')
    exp=100-8-I[wi]['blanks'][0]['pts']; es=('%g'%exp)
    chk(es in pg.inner_text('.donut'),'first score %s kept: '%es+pg.inner_text('.donut'))
    chk('선생님 확인' not in txt,'결과에도 선생님 확인 없음')
    pg.screenshot(path='/home/claude/work/jdgx_res.png',full_page=True)
    chk(not errs,'js '+str(errs)); b.close()
finally: srv.terminate()
print('OK',len(ok),'BAD',bad)

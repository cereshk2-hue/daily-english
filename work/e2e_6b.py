# 족보 6과 꼭나오는(01) m1jb-6b: A 1차 3·11번·서9(B) 틀림 → 다시 도전 → 3번·서9 고침, 11번 또 틀림 → 해설 / B 전부 맞힘 + 18(B) 다른 표현 → 바로 해설(선생님 확인)
import subprocess,time,sys,json
from playwright.sync_api import sync_playwright
port='8997'; folder='m1-donga-yoon-L6-my3ip'; TID='m1jb-6b'
srv=subprocess.Popen([sys.executable,'-m','http.server',port,'-d','/home/claude/proj/dist/github/'+folder],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
ok=[];bad=[]
def chk(c,m): (ok if c else bad).append(m)
def L(a): return a if isinstance(a,list) else [a]
def start(b,name):
    pg=b.new_context(viewport={'width':390,'height':844}).new_page(); pg.add_init_script("window.SHEET_URL='http://127.0.0.1:9/x'"); pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U); pg.fill('#nm',name); pg.click('#nameform button'); pg.wait_for_timeout(700); return pg
errs=[]; U='http://localhost:%s/?test'%port
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); pg=start(b,'검수')
    T=pg.evaluate("PKG.tests.map((t,ti)=>({ti:ti,id:t.id,items:t.items}))"); t=[x for x in T if x['id']==TID][0]; I=t['items']
    chk(sum(i['pts'] for i in I)==100 and len(I)==25,'25문항 100점')
    key={1:5,2:5,3:3,5:5,6:2,7:4,8:2,10:5,11:[3,4],12:4,13:2,14:5,15:[3,4],16:4,19:2,20:1,21:2,22:5,23:1,24:3}
    chk(all((i.get('kind')=='write') == (k+1 not in key) for k,i in enumerate(I)),'서술형 위치 4·9·17·18·25')
    chk(all([x+1 for x in L(i['ans'])]==L(key[k+1]) for k,i in enumerate(I) if k+1 in key),'정답 = 족보 정답')
    def go(pg): pg.locator('[data-tab="exam"]').click(); pg.wait_for_timeout(300); pg.locator('[data-tgo2="%d"]'%t['ti']).click(); pg.wait_for_timeout(500)
    def fill(pg,wrong={},wv={}):
        for k,it in enumerate(I):
            if it.get('kind')=='write':
                for bb,bl in enumerate(it['blanks']): pg.fill('[data-tw="%d_%d"]'%(k,bb), wv.get((it['n'],bb), bl['ans'][0]))
            else:
                for a in wrong.get(k+1, L(it['ans'])): pg.locator('#tq%d .bub'%k).nth(a).click()
    go(pg); chk(pg.locator('.orow.w input').count()==9,'서술형 입력칸 9개 %d'%pg.locator('.orow.w input').count())
    fill(pg,{3:[0],11:[2]},{('서술형 9',1):'Do you think using points like money is cool?'})
    pg.click('#tsubmit'); pg.wait_for_timeout(800); txt=pg.inner_text('#app')
    chk(pg.locator('#rsubmit').count()==1,'retry view'); chk('3번, 서술형 9, 11번' in txt,'wrong nums: '+txt[:200].replace('\n',' ')); chk('90점' in txt,'first 90'); chk('핵심 ▶' not in pg.content() and '모범답안' not in pg.content(),'해설 숨김')
    pg.screenshot(path='/home/claude/work/6b_retry.png')
    pg.locator('#tq2 .bub').nth(2).click(); pg.locator('#tq10 .bub').nth(1).click()
    pg.fill('[data-rw]',"Don't you think that using points like money is cool?"); pg.click('#rsubmit'); pg.wait_for_timeout(800); txt=pg.inner_text('#app')
    chk(pg.locator('.tres').count()==1,'result'); chk('다시 맞힘 3번, 서술형 9' in txt and '끝까지 틀림 11번' in txt,'summary: '+txt[:400].replace(chr(10),' ')); chk('90' in pg.inner_text('.donut'),'score stays 90')
    chk('찢다(동사)' in pg.content() and '포인트' in pg.content(),'친절한 해설 표시')
    pg.screenshot(path='/home/claude/work/6b_res.png',full_page=True)
    pg=start(b,'검수둘'); go(pg); fill(pg,{},{('서술형 18',1):"Don't you think that is cool?"})
    pg.click('#tsubmit'); pg.wait_for_timeout(800); txt=pg.inner_text('#app')
    chk(pg.locator('.tres').count()==1 and pg.locator('#rsubmit').count()==0,'B: 바로 결과'); chk('98' in pg.inner_text('.donut') and '선생님' in txt,'B: 98 + 선생님 확인')
    chk(not errs,'js '+str(errs)); b.close()
finally: srv.terminate()
print('OK',len(ok),'BAD',bad)

# 작년 기출형(서술형 포함) + 다시 도전: 1차 = 3·10번 틀림 + 서1(A) 틀림 → 점수 확인, 다시 도전 화면(서술형은 대상 아님) → 3번 맞힘, 10번 또 틀림 → 해설
import subprocess,time,sys,json
from playwright.sync_api import sync_playwright
port='8914'; folder='m1-donga-yoon-L6-my3ip'; TID='m1jb-g25b'
srv=subprocess.Popen([sys.executable,'-m','http.server',port,'-d','/home/claude/proj/dist/github/'+folder],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
ok=[];bad=[]
def chk(c,m): (ok if c else bad).append(m)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':390,'height':844}); pg.add_init_script("window.SHEET_URL='http://127.0.0.1:9/x'"); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    U='http://localhost:%s/?test'%port
    pg.goto(U); pg.fill('#nm','검수'); pg.click('#nameform button'); pg.wait_for_timeout(700)
    T=pg.evaluate("PKG.tests.map((t,ti)=>({ti:ti,id:t.id,items:t.items}))"); t=[x for x in T if x['id']==TID][0]
    chk(sum(i['pts'] for i in t['items'])==100,'100점'); chk(len(t['items'])==25,'25문항')
    pg.locator('[data-tab="exam"]').click(); pg.wait_for_timeout(300); pg.locator('[data-tgo2="%d"]'%t['ti']).click(); pg.wait_for_timeout(500)
    chk(pg.locator('.orow.w input').count()==6,'서술형 입력칸 6개 %d'%pg.locator('.orow.w input').count())
    for k,it in enumerate(t['items']):
        if it.get('kind')=='write':
            for bb,bl in enumerate(it['blanks']):
                v=bl['ans'][0]
                if it['n']=='서술형 1' and bb==0: v='bring them home'
                pg.fill('[data-tw="%d_%d"]'%(k,bb),v)
        else:
            a=it['ans']; 
            if it['n'] in (3,10): a=(a+1)%5
            pg.locator('#tq%d .bub'%k).nth(a).click()
    pg.click('#tsubmit'); pg.wait_for_timeout(800); txt=pg.inner_text('#app')
    exp=100-3-4-3
    chk(pg.locator('#rsubmit').count()==1,'retry view'); chk('3번, 10번, 서술형 1' in txt and pg.locator('[data-rw]').count()==1 and 'bring them home' in txt,'wrong nums: '+txt[:200].replace('\n',' ')); chk('%d점'%exp in txt,'first %d'%exp); chk('정답 ▶' not in pg.content(),'no answers')
    k3=[k for k,i in enumerate(t['items']) if i['n']==3][0]; k10=[k for k,i in enumerate(t['items']) if i['n']==10][0]
    pg.locator('#tq%d .bub'%k3).nth(t['items'][k3]['ans']).click(); pg.locator('#tq%d .bub'%k10).nth((t['items'][k10]['ans']+2)%5).click()
    pg.fill('[data-rw]','bring them home'); pg.click('#rsubmit'); pg.wait_for_timeout(800); txt=pg.inner_text('#app')
    chk(pg.locator('.tres').count()==1,'result'); chk('다시 맞힘 3번' in txt and '끝까지 틀림 10번, 서술형 1' in txt,'summary: '+txt[:400].replace(chr(10),' ')); chk(str(exp) in pg.inner_text('.donut'),'score stays %d'%exp)
    chk('brought them home' in pg.content(),'서술 모범답 표시')
    rows=json.loads(pg.evaluate("localStorage.getItem('daily:outbox')||'[]'")); rows=[r for r in rows if '작년 기출' in r.get('step','')]
    chk(rows and all(r['pct']==exp for r in rows),'sheet '+str([(r['kind'],r['pct']) for r in rows]))
    pg.screenshot(path='/home/claude/work/g25_res.png',full_page=False)
    pg=b.new_context(viewport={'width':390,'height':844}).new_page(); pg.add_init_script("window.SHEET_URL='http://127.0.0.1:9/x'"); pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U); pg.fill('#nm','검수둘'); pg.click('#nameform button'); pg.wait_for_timeout(700)
    pg.locator('[data-tab="exam"]').click(); pg.wait_for_timeout(300); pg.locator('[data-tgo2="%d"]'%t['ti']).click(); pg.wait_for_timeout(500)
    for k,it in enumerate(t['items']):
        if it.get('kind')=='write':
            for bb,bl in enumerate(it['blanks']): pg.fill('[data-tw="%d_%d"]'%(k,bb), 'calm him' if (it['n']=='서술형 2' and bb==1) else bl['ans'][0])
        else: pg.locator('#tq%d .bub'%k).nth(it['ans']).click()
    pg.click('#tsubmit'); pg.wait_for_timeout(800); txt=pg.inner_text('#app')
    chk(pg.locator('#rsubmit').count()==1 and pg.locator('.tres').count()==0,'B: 서술형만 틀려도 바로 해설 ✘ → 다시 도전')
    chk('정답 ▶' not in pg.content() and 'to calm him' not in pg.content(),'B: 모범답 숨김'); chk('99점' in txt,'B: 99점')
    chk(pg.locator('[data-rw]').count()==1,'B: 틀린 빈칸만 입력칸 1개')
    pg.fill('[data-rw]','to calm him'); pg.click('#rsubmit'); pg.wait_for_timeout(800); txt=pg.inner_text('#app')
    chk(pg.locator('.tres').count()==1 and '다시 맞힘 서술형 2' in txt and '99' in pg.inner_text('.donut'),'B: 고친 뒤 해설, 점수 99 유지')
    chk(not errs,'js '+str(errs)); b.close()
finally: srv.terminate()
print('OK',len(ok),'BAD',bad)

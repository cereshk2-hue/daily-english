import subprocess,time,sys,json
from playwright.sync_api import sync_playwright
port='8961'; folder='m2-donga-yoon-L7-qrklg'
srv=subprocess.Popen([sys.executable,'-m','http.server',port,'-d','/home/claude/proj/dist/github/'+folder],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
ok=[];bad=[]
def chk(c,m): (ok if c else bad).append(m)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':390,'height':844}); pg.add_init_script("window.SHEET_URL='http://127.0.0.1:9/x'"); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    U='http://localhost:%s/?test'%port
    pg.goto(U); pg.fill('#nm','검수'); pg.click('#nameform button'); pg.wait_for_timeout(700)
    T=pg.evaluate('PKG.tests.map((t,ti)=>({ti:ti,id:t.id,retry:t.retry,items:t.items.map(i=>({n:i.n,ans:i.ans}))}))')
    t=[x for x in T if x['id']=='m2jb-7b'][0]; chk(t['retry']==1,'retry flag')
    pg.locator('[data-tab="exam"]').click(); pg.wait_for_timeout(300)
    pg.locator('[data-tgo2="%d"]'%t['ti']).click(); pg.wait_for_timeout(400)
    W=[0,4,8]
    for k,it in enumerate(t['items']):
        A=it['ans'] if isinstance(it['ans'],list) else [it['ans']]
        if k in W: A=[(A[0]+1)%5] if k==4 else [4]
        for a in A: pg.locator('#tq%d .bub'%k).nth(a).click()
    pg.click('#tsubmit'); pg.wait_for_timeout(700)
    txt=pg.inner_text('#app')
    chk(pg.locator('#rsubmit').count()==1,'retry view after 1st submit')
    chk('정답 ▶' not in txt and '풀이 ▶' not in txt and '해설' not in txt.split('정답과 해설이 열려요')[0].split('줄 그은')[0][-0:] ,'no answers shown')
    chk('정답 ▶' not in pg.content(),'no 정답 in DOM')
    chk('1번, 5번, 9번' in txt,'wrong numbers listed: '+txt[:300].replace('\n',' '))
    chk('85점' in txt,'first score 85')
    chk(pg.locator('.bub.was').count()==1,'was marks %d'%pg.locator('.bub.was').count())
    pg.screenshot(path='/home/claude/work/retry1.png',full_page=True)
    # 새로고침·목록에서 결과 보기 눌러도 해설 안 열림
    pg.goto(U); pg.wait_for_timeout(500); pg.locator('[data-tab="exam"]').click(); pg.wait_for_timeout(300)
    card=pg.locator('[data-tres="%d"]'%t['ti']); chk('다시 도전' in card.inner_text(),'card button')
    chk(pg.locator('[data-tgo2="%d"]'%t['ti']).count()==0,'no practice btn during retry')
    card.click(); pg.wait_for_timeout(400); chk(pg.locator('#rsubmit').count()==1,'card → retry view')
    # 2번째: 1번 맞히고 5·24 또 틀림
    [pg.locator('#tq0 .bub').nth(a).click() for a in t['items'][0]['ans']]
    pg.locator('#tq4 .bub').nth((t['items'][4]['ans']+2)%5).click()
    pg.locator('#tq8 .bub').nth(1).click()
    pg.click('#rsubmit'); pg.wait_for_timeout(700)
    txt=pg.inner_text('#app')
    chk(pg.locator('.tres').count()==1,'result opened after 2nd')
    chk('다시 맞힘 1번' in txt and '끝까지 틀림 5번, 9번' in txt,'summary')
    chk('85' in pg.inner_text('.donut'),'score stays 88')
    chk('다시 풀어 맞힘' in txt,'badge')
    chk('정답 ▶' in pg.content(),'explanations shown')
    pg.screenshot(path='/home/claude/work/retry2.png',full_page=True)
    st=pg.evaluate("JSON.parse(localStorage.getItem(Object.keys(localStorage).find(k=>localStorage.getItem(k).includes('m2jb-7b'))))")
    s=None
    def find(o):
        global s
        if isinstance(o,dict):
            if 'm2jb-7b' in o: s=o['m2jb-7b']; return
            for v in o.values(): find(v)
    find(st); chk(s and s['first']['score']==85 and s['rt']['done'],'state first=88 done')
    out=pg.evaluate("localStorage.getItem('daily:outbox')||'[]'")
    rows=[r for r in json.loads(out or '[]') if r.get('step','').startswith('족보 OMR · 7과')] if out.startswith('[') else []
    chk(all(r['pct']==85 for r in rows) and len(rows)>=2,'sheet rows pct=88 only: '+str([(r['kind'],r['pct'],r['stepScore']) for r in rows]))
    # 이후 목록: 결과·해설 보기 + 연습 버튼 복귀
    pg.goto(U); pg.wait_for_timeout(500); pg.locator('[data-tab="exam"]').click(); pg.wait_for_timeout(300)
    chk(pg.locator('[data-tgo2="%d"]'%t['ti']).count()==1,'practice btn back')
    # 다 맞히면 다시 도전 없이 바로 해설
    t6=[x for x in T if x['id']=='m2jb-8b'][0]; pg.locator('[data-tgo2="%d"]'%t6['ti']).click(); pg.wait_for_timeout(400)
    for k,it in enumerate(t6['items']):
        for a in (it['ans'] if isinstance(it['ans'],list) else [it['ans']]): pg.locator('#tq%d .bub'%k).nth(a).click()
    pg.click('#tsubmit'); pg.wait_for_timeout(700); chk(pg.locator('.tres').count()==1 and '100' in pg.inner_text('.tres'),'perfect → result')
    chk(not errs,'js errors '+str(errs)); b.close()
finally: srv.terminate()
print('OK',len(ok)); print('BAD',bad)

# 사용: e2e_retry_gen.py <port> <folder> <tid_retry> <tid_perfect>
import subprocess,time,sys,json
from playwright.sync_api import sync_playwright
port,folder,TID,TP=sys.argv[1:5]
srv=subprocess.Popen([sys.executable,'-m','http.server',port,'-d','/home/claude/proj/dist/github/'+folder],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
ok=[];bad=[]
def chk(c,m): (ok if c else bad).append(m)
def A(it): return it['ans'] if isinstance(it['ans'],list) else [it['ans']]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':390,'height':844}); pg.add_init_script("window.SHEET_URL='http://127.0.0.1:9/x'"); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    U='http://localhost:%s/?test'%port
    pg.goto(U); pg.fill('#nm','검수'); pg.click('#nameform button'); pg.wait_for_timeout(700)
    T=pg.evaluate('PKG.tests.map((t,ti)=>({ti:ti,id:t.id,retry:t.retry,items:t.items.map(i=>({n:i.n,ans:i.ans,pts:i.pts}))}))')
    t=[x for x in T if x['id']==TID][0]; n=len(t['items'])
    multi=[k for k,it in enumerate(t['items']) if isinstance(it['ans'],list)]
    W=sorted(set([0,4]+multi[:1])); exp=round(100*(n-len(W))/n)
    pg.locator('[data-tab="exam"]').click(); pg.wait_for_timeout(300); pg.locator('[data-tgo2="%d"]'%t['ti']).click(); pg.wait_for_timeout(400)
    for k,it in enumerate(t['items']):
        picks=[(A(it)[0]+1)%5] if k in W else A(it)
        for a in picks: pg.locator('#tq%d .bub'%k).nth(a).click()
    pg.click('#tsubmit'); pg.wait_for_timeout(700); txt=pg.inner_text('#app')
    nums=', '.join(str(t['items'][k]['n'])+'번' for k in W)
    chk(pg.locator('#rsubmit').count()==1,'retry view'); chk('정답 ▶' not in pg.content(),'no answers'); chk(nums in txt,'wrong nums '+nums); chk('%d점'%exp in txt,'first %d'%exp)
    pg.goto(U); pg.wait_for_timeout(500); pg.locator('[data-tab="exam"]').click(); pg.wait_for_timeout(300)
    chk(pg.locator('[data-tgo2="%d"]'%t['ti']).count()==0,'no practice during retry'); pg.locator('[data-tres="%d"]'%t['ti']).click(); pg.wait_for_timeout(400)
    chk(pg.locator('#rsubmit').count()==1,'card→retry')
    for a in A(t['items'][W[0]]): pg.locator('#tq%d .bub'%W[0]).nth(a).click()
    for k in W[1:]: pg.locator('#tq%d .bub'%k).nth((A(t['items'][k])[0]+2)%5).click()
    pg.click('#rsubmit'); pg.wait_for_timeout(700); txt=pg.inner_text('#app')
    chk(pg.locator('.tres').count()==1,'result after 2nd'); chk('다시 맞힘 %s번'%t['items'][W[0]]['n'] in txt,'fixed line'); chk(str(exp) in pg.inner_text('.donut'),'score stays')
    chk(('정답 ▶' in pg.content()) or ('핵심 ▶' in pg.content()),'explanations')
    rows=[r for r in json.loads(pg.evaluate("localStorage.getItem('daily:outbox')||'[]'")) if r.get('step','').startswith(t['items'] and pg.evaluate("PKG.tests[%d].title"%t['ti']))]
    chk(len(rows)>=2 and all(r['pct']==exp for r in rows),'sheet pct '+str([(r['kind'],r['pct']) for r in rows]))
    tp=[x for x in T if x['id']==TP][0]
    pg.goto(U); pg.wait_for_timeout(500); pg.locator('[data-tab="exam"]').click(); pg.wait_for_timeout(300); pg.locator('[data-tgo2="%d"]'%tp['ti']).click(); pg.wait_for_timeout(400)
    for k,it in enumerate(tp['items']):
        for a in A(it): pg.locator('#tq%d .bub'%k).nth(a).click()
    pg.click('#tsubmit'); pg.wait_for_timeout(700); chk(pg.locator('.tres').count()==1 and '100' in pg.inner_text('.donut'),'perfect '+TP)
    chk(not errs,'js '+str(errs)); b.close()
finally: srv.terminate()
print('OK',len(ok),'BAD',bad)

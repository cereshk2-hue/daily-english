# 사용: e2e_tf.py <port> <folder> <tf_tid> <normal_tid>  — 12/7 T/F OMR 칸 2개(T/F 글자) 확인
import subprocess,time,sys,json
from playwright.sync_api import sync_playwright
port,folder,TID,TN=sys.argv[1:5]
srv=subprocess.Popen([sys.executable,'-m','http.server',port,'-d','/home/claude/proj/dist/github/'+folder],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
ok=[];bad=[]
def chk(c,m): (ok if c else bad).append(m)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':390,'height':844}); pg.add_init_script("window.SHEET_URL='http://127.0.0.1:9/x'"); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    U='http://localhost:%s/?test'%port
    pg.goto(U); pg.fill('#nm','검수'); pg.click('#nameform button'); pg.wait_for_timeout(700)
    T=pg.evaluate('PKG.tests.map((t,ti)=>({ti:ti,id:t.id,items:t.items.map(i=>({n:i.n,ans:i.ans,pts:i.pts}))}))')
    t=[x for x in T if x['id']==TID][0]; n=len(t['items'])
    pg.locator('[data-tab="exam"]').click(); pg.wait_for_timeout(300); pg.locator('[data-tgo2="%d"]'%t['ti']).click(); pg.wait_for_timeout(400)
    counts=[pg.locator('#tq%d .bub'%k).count() for k in range(n)]; labs=pg.locator('#tq0 .bub').all_inner_texts()
    chk(all(c==2 for c in counts),'2 bubbles '+str(set(counts))); chk(labs==['T','F'],'labels '+str(labs))
    pg.screenshot(path='/tmp/tf_omr.png')
    W=[0,4]; exp=100-sum(t['items'][k]['pts'] for k in W)
    for k,it in enumerate(t['items']): pg.locator('#tq%d .bub'%k).nth(1-it['ans'] if k in W else it['ans']).click()
    pg.click('#tsubmit'); pg.wait_for_timeout(700); txt=pg.inner_text('#app')
    chk(pg.locator('#rsubmit').count()==1,'retry view'); chk('%d점'%exp in txt,'first %d'%exp)
    chk(pg.locator('#tq0 .bub').count()==2 and pg.locator('#tq0 .bub').all_inner_texts()==['T','F'],'retry 2 T/F')
    pg.locator('#tq0 .bub').nth(t['items'][0]['ans']).click(); pg.locator('#tq4 .bub').nth(1-t['items'][4]['ans']).click()
    pg.click('#rsubmit'); pg.wait_for_timeout(700); txt=pg.inner_text('#app')
    chk(pg.locator('.tres').count()==1,'result'); chk(str(exp) in pg.inner_text('.donut'),'score stays')
    a5='TF'[t['items'][4]['ans']]; w5='TF'[1-t['items'][4]['ans']]
    chk(('내 답 %s'%w5 in txt) and ('정답 %s'%a5 in txt),'result labels T/F'); chk('①' not in txt.split('내 답')[1][:20],'no circled in result')
    tn=[x for x in T if x['id']==TN][0]
    pg.goto(U); pg.wait_for_timeout(500); pg.locator('[data-tab="exam"]').click(); pg.wait_for_timeout(300); pg.locator('[data-tgo2="%d"]'%tn['ti']).click(); pg.wait_for_timeout(400)
    chk(pg.locator('#tq0 .bub').count()==5 and pg.locator('#tq0 .bub').first.inner_text()=='①','normal 5 bubbles')
    chk(not errs,'js '+str(errs)); b.close()
finally: srv.terminate()
print('OK',len(ok),'BAD',bad)

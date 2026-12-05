# DAY 학생별 리셋 E2E: 명단에 있는 학생만 fx5가 1회차 기록으로 남고 처음부터 / 명단 밖 학생은 그대로 / 리셋 뒤 기록은 다시 안 지움
import subprocess,time,sys,json,glob
from playwright.sync_api import sync_playwright
D='/tmp/rt'; df=glob.glob(D+'/data/*.js')[0]
srv=subprocess.Popen([sys.executable,'-m','http.server','8998','-d',D],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
ok=[];bad=[]
def chk(c,m): (ok if c else bad).append(m)
RT=int(time.time()*1000)
import re as _r; RT=int(_r.search(r"\['fx5', (\d+),",open(df).read()).group(1))
try:
  with sync_playwright() as p:
    b=p.chromium.launch()
    for name,expect in (('김서하',True),('하윤',True),('최동건',True),('로한',True),('김하율',False),('박서하나',False)):
        ctx=b.new_context(); pg=ctx.new_page(); pg.goto('http://localhost:8998/?test')
        pid=pg.evaluate('window.PKG.id')
        st={'name':name,'days':{'fx5':{'scores':{'0':[5,23]},'wrong':{},'started':RT-86400000,'finished':RT-86000000,'run':None,'titles':["5과 본문 오류 고치기"]}}}
        pg.evaluate("([k,v])=>localStorage.setItem(k,v)",['daily:%s:%s'%(pid,name),json.dumps(st)])
        pg.evaluate("([k,v])=>localStorage.setItem(k,v)",['daily:%s'%pid,json.dumps({'last':name})])
        pg.fill('#nm',name); pg.click('#nameform button'); pg.wait_for_timeout(800)
        s=json.loads(pg.evaluate("k=>localStorage.getItem(k)",'daily:%s:%s'%(pid,name)))
        d=s['days']['fx5']
        if expect: chk(d.get('started') is None and len(d.get('history',[]))==1 and d['history'][0]['pct']==22 and d.get('resetAt')==RT, name+' 리셋+1회차 기록 '+json.dumps(d)[:200])
        else: chk(d.get('started')==RT-86400000 and not d.get('history'), name+' 그대로 '+json.dumps(d)[:200])
        if expect:  # 리셋 뒤 다시 시작한 기록은 다시 로드해도 유지
            d['started']=RT+1000; s['days']['fx5']=d
            pg.evaluate("([k,v])=>localStorage.setItem(k,v)",['daily:%s:%s'%(pid,name),json.dumps(s)])
            pg.reload(); pg.wait_for_timeout(800)
            if pg.locator('#nm').count(): pg.fill('#nm',name); pg.click('#nameform button'); pg.wait_for_timeout(600)
            d2=json.loads(pg.evaluate("k=>localStorage.getItem(k)",'daily:%s:%s'%(pid,name)))['days']['fx5']
            chk(d2.get('started')==RT+1000 and len(d2.get('history',[]))==1, name+' 리셋 후 기록 유지')
        ctx.close()
    b.close()
finally: srv.terminate()
print('OK',len(ok),'BAD',bad)

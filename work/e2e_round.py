# 12/6 2차 응시(testRound) + 서술형 자동 채점(m1jb-yz): 1차 기록 → 2차로 넘어가면 1차 점수 남고 다시 첫 제출 · 시트 줄 '(2차)' · 서술형 단어 수
import subprocess,time,sys,json
from playwright.sync_api import sync_playwright
port=sys.argv[1]; folder=[l for l in __import__('os').listdir('/home/claude/proj/dist/github') if l.startswith('m1-donga-yoon-L6-')][0]
srv=subprocess.Popen([sys.executable,'-m','http.server',port,'-d','/home/claude/proj/dist/github/'+folder],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
ok=[];bad=[];errs=[]
def chk(c,m): (ok if c else bad).append(m)
def L(a): return a if isinstance(a,list) else [a]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':390,'height':844}); pg=ctx.new_page(); pg.add_init_script("window.SHEET_URL='http://127.0.0.1:9/x'"); pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:%s/?test'%port); pg.fill('#nm','검수이차'); pg.click('#nameform button'); pg.wait_for_timeout(700)
    T=pg.evaluate("PKG.tests.map((t,ti)=>({ti:ti,id:t.id,items:t.items,short:t.short}))"); t=[x for x in T if x['id']=='m1jb-yz'][0]; I=t['items']; R=pg.evaluate("PKG.testRound[0][1]")
    def go(): pg.locator('[data-tab="exam"]').click(); pg.wait_for_timeout(300); pg.locator('[data-tgo2="%d"]'%t['ti']).click(); pg.wait_for_timeout(500)
    def fill(mcw={},wv={}):
        for k,it in enumerate(I):
            if it.get('kind')=='write':
                for bb,bl in enumerate(it['blanks']): pg.fill('[data-tw="%d_%d"]'%(k,bb), wv.get((k,bb), bl['ans'][0]))
            else:
                for a in mcw.get(k, L(it['ans'])): pg.locator('#tq%d .bub'%k).nth(a).click()
    go(); chk(pg.locator('.wdir').count()==4, '서술형 쓰는 법 4개 보임')
    m0=[k for k,i in enumerate(I) if i.get('kind')!='write' and not isinstance(i['ans'],list)][:5]
    fill({k:[(I[k]['ans']+1)%5] for k in m0}); pg.click('#tsubmit'); pg.wait_for_timeout(900)
    # 이걸 1차로 만들기(라운드 전 제출처럼)
    pg.evaluate("(R)=>{var k='daily:'+PKG.id+':검수이차',S=JSON.parse(localStorage.getItem(k));var st=S.tests['m1jb-yz'];delete st.roundSeen;st.first.at=R-60000;st.first.started=R-120000;localStorage.setItem(k,JSON.stringify(S));}", R)
    pg.reload(); pg.wait_for_timeout(800); pg.locator('[data-tab="exam"]').click(); pg.wait_for_timeout(400)
    card=pg.locator('.card.day',has_text='중산중 대비 중1 2026년 2학기 기말고사 대비 (5·6·7과)').first.inner_text()
    chk('1차' in card and '2차' in card and '아직 안 풀었어요' in card, '카드 1차 점수 + 2차 대기: '+card.replace('\n',' ')[:120])
    s1=pg.evaluate("JSON.parse(localStorage.getItem('daily:'+PKG.id+':검수이차')).tests['m1jb-yz']")
    chk(s1.get('first') is None and len(s1.get('rounds',[]))==1 and s1['rounds'][0]['n']==1, '1차 rounds로 이동 '+str(s1.get('rounds')))
    # 2차: 객관식 다 맞고, 14번 "I am sorry"(세 단어 → 0점), 29(a) 대소문자·마침표, 30 소문자, 28 공백 표기
    k14=[k for k,i in enumerate(I) if i.get('n')=='서술형 14'][0]; k29=[k for k,i in enumerate(I) if i.get('n')=='서술형 29'][0]; k30=[k for k,i in enumerate(I) if i.get('n')=='서술형 30'][0]; k28=[k for k,i in enumerate(I) if i.get('n')=='서술형 28'][0]
    pg.locator('[data-tgo2="%d"]'%t['ti']).click(); pg.wait_for_timeout(500)
    fill({}, {(k14,0):'I am sorry',(k29,0):'To grow taller.',(k30,0):'she wants to be an airplane engineer',(k28,0):'D B A C'}); pg.click('#tsubmit'); pg.wait_for_timeout(900)
    txt=pg.inner_text('#app'); chk('처음 점수 96점' in txt and '서술형 14' in txt, '2차 96점(14번 세 단어 → 0점)'); chk('선생님이 확인' not in txt and '확인 필요' not in txt, '선생님 확인 없음')
    rows=json.loads(pg.evaluate("localStorage.getItem('daily:outbox')||'[]'")); r2=[r for r in rows if r['day']=='Wrap-up '+t['short']+' (2차)']
    chk(len(r2)>=1 and r2[-1]['step'].endswith(' (2차)') and r2[-1]['pct']==96, '시트 2차 줄 '+str([(r['day'][-12:],r['pct']) for r in rows]))
    chk(any(r['day']=='Wrap-up '+t['short'] for r in rows), '시트 1차 줄도 그대로(앞서 보낸 것)')
    pg.locator('[data-tab="exam"]').click() if pg.locator('[data-tab="exam"]').count() else None
    pg.goto('http://localhost:%s/?test'%port); pg.wait_for_timeout(800); pg.locator('[data-tab="exam"]').click(); pg.wait_for_timeout(400)
    card=pg.locator('.card.day',has_text='중산중 대비 중1 2026년 2학기 기말고사 대비 (5·6·7과)').first.inner_text()
    chk('1차' in card and '2차' in card and '96점' in card, '카드 1차·2차 둘 다: '+card.replace('\n',' ')[:140])
    # 다른 시험(2회)은 그대로 1차 표시 없음
    c2=pg.locator('.card.day',has_text='2학기 기말고사 대비 2회').first.inner_text(); chk('1차' not in c2 and '2차' not in c2, '2회 카드 영향 없음')
    pg2=b.new_context(viewport={'width':390,'height':844}).new_page(); pg2.add_init_script("window.SHEET_URL='http://127.0.0.1:9/x'"); pg2.goto('http://localhost:%s/?test'%port); pg2.evaluate("localStorage.removeItem('daily:outbox')"); pg2.reload(); pg2.wait_for_timeout(500)
    if pg2.locator('#nm').count(): pg2.fill('#nm','검수처음'); pg2.click('#nameform button'); pg2.wait_for_timeout(700)
    pg=pg2; go(); fill(); pg.click('#tsubmit'); pg.wait_for_timeout(900)
    rows=json.loads(pg.evaluate("localStorage.getItem('daily:outbox')||'[]'")); mine=[r for r in rows if r['name']=='검수처음']
    chk(mine and mine[-1]['day']=='Wrap-up '+t['short'], '처음 보는 학생 = 꼬리표 없는 1차 '+str([r['day'][-10:] for r in mine]))
    chk(not errs,'js '+str(errs)); b.close()
finally: srv.terminate()
print('OK',len(ok),'BAD',bad)
for m in ok: print(' ✓',m)

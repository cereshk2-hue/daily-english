# 6과 오류 고치기 DAY(fixs): 1차 5문장 틀림 → 번호만 표시·정답 숨김 → 2차 2개 고침 → 3차 1개 → 4차 그대로 → 해설, 점수 = 1차 20/25 = 80
import subprocess,time,sys,json
from playwright.sync_api import sync_playwright
port='9002'; folder='m1-donga-yoon-L6-my3ip'; DI=25
srv=subprocess.Popen([sys.executable,'-m','http.server',port,'-d','/home/claude/proj/dist/github/'+folder],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
ok=[];bad=[]
def chk(c,m): (ok if c else bad).append(m)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':390,'height':844}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:%s/?test'%port); pg.fill('#nm','검수'); pg.click('#nameform button'); pg.wait_for_timeout(600)
    if not pg.locator('[data-go="%d"]'%DI).count(): pg.locator('[data-sel="%d"]'%DI).first.click()
    pg.locator('[data-go="%d"]'%DI).first.click(); pg.wait_for_timeout(500)
    rs=pg.evaluate('__dbg()')
    if rs['phase']=='study': pg.click('#gostart'); pg.wait_for_timeout(400)
    rs=pg.evaluate('__dbg()'); q=rs['qs'][rs['qi']]; IT=q['items']
    chk(q['t']=='fixs' and len(IT)==23,'fixs 23'); chk(pg.locator('textarea[data-x]').count()==23,'23 칸')
    chk('There were lots of leftovers' not in pg.inner_text('#app'),'정답 미리 안 보임')
    def solve(idx, wrong):
        for i in idx:
            it=IT[i]
            if i in wrong:
                if it['a'] is None: pg.fill('[data-x="%d"]'%i, it['s'].replace('.', ' !').rstrip(' !')+' too.')   # 맞는 문장을 괜히 바꿈
                else: pg.fill('[data-x="%d"]'%i, it['s'])   # 안 고침
            else:
                if it['a'] is None: pg.click('[data-o="%d"]'%i)
                else: pg.fill('[data-x="%d"]'%i, {3:'My birthday was last Saturday, and my family and I ate out', 13:'Emma: I often use food delivery services, but today I did not.'}.get(i, it['a'][0].lower().rstrip('.')))  # 대소문자·마침표 무시 확인
        pg.click('#fxchk'); pg.wait_for_timeout(600)
    W=[0,9,12,20,22]
    solve(range(23), W); txt=pg.inner_text('#app')
    chk('01번, 10번, 13번, 21번, 23번' in txt,'1차 틀린 번호: '+txt[:300].replace('\n',' ')); chk(pg.locator('textarea[data-x]').count()==5,'2차 5칸')
    chk('sicker and sicker' not in txt and 'What can I do' not in txt,'정답 숨김'); chk('남은 기회 3번' in txt,'남은 3')
    solve(W, [12,20,22]); txt=pg.inner_text('#app'); chk(pg.locator('textarea[data-x]').count()==3 and '남은 기회 2번' in txt,'3차 3칸')
    solve([12,20,22],[20,22]); chk(pg.locator('textarea[data-x]').count()==2,'4차 2칸')
    solve([20,22],[20,22]); txt=pg.inner_text('#app')
    chk(pg.locator('textarea[data-x]').count()==0 and 'What can I do with those points?' in txt,'4차 뒤 정답 공개')
    chk('1차 18 / 23' in txt,'1차 점수 표시'); pg.screenshot(path='/home/claude/work/fx6_done.png',full_page=True)
    pg.click('#nx'); pg.wait_for_timeout(600)
    rs=pg.evaluate('__dbg()'); print('PH', rs and rs['phase'], rs and rs.get('c'), pg.inner_text('#app')[:300].replace(chr(10),' '))
    if rs and rs['phase']=='summary' and pg.locator('#tores').count(): pg.click('#tores'); pg.wait_for_timeout(500)
    sc=pg.locator('.rc-score').first.inner_text() if pg.locator('.rc-score').count() else pg.inner_text('#app')[:200]
    chk('78' in sc,'DAY 점수 78: '+sc.replace('\n',' '))
    # 오답 학습: 처음 틀린 5문장만
    for _ in range(4):
        rs=pg.evaluate('__dbg()')
        if rs and rs['phase']=='quiz': break
        for sel in ['#gostart','#tonext','#torev','#review','.btn.plank']:
            if pg.locator(sel).count() and pg.locator(sel).first.is_visible(): pg.locator(sel).first.click(); pg.wait_for_timeout(500); break
    rs=pg.evaluate('__dbg()'); print('REV', rs and rs['phase'], rs and rs.get('practice'), rs and [len(x.get('items',[])) for x in rs['qs']])
    chk(rs and rs['phase']=='quiz' and rs['qs'][rs['qi']]['t']=='fixs' and len(rs['qs'][rs['qi']]['items'])==5 and pg.locator('textarea[data-x]').count()==5,'오답 학습 = 틀린 5문장만')
    chk(not errs,'js '+str(errs)); b.close()
finally: srv.terminate()
print('OK',len(ok),'BAD',bad)

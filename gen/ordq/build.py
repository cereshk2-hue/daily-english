# 12/4 세계관 확인 · 글의 순서 (수능형: 주어진 글 + (A)(B)(C), 선지 5개 고정) — 저동고1 15문항 · 중산고2 20문항
# 지문은 앱 데이터 원문 줄을 번호로 골라 그대로 씀(글자 변경 없음). 정답 = 원문 순서. 주어진 글·조각은 원문에서 이어진 줄이어야 함(❶ 같은 단락 표시만 건너뜀) → assert
# 앱 DAY(/* ORDQ-DAYS */, mc keep) + 인쇄 PDF. 사용: python3 build.py jd|js2 [emit] [pdf]
import json, re, subprocess, sys, html, random
ORD = ['(A)-(C)-(B)', '(B)-(A)-(C)', '(B)-(C)-(A)', '(C)-(A)-(B)', '(C)-(B)-(A)']
PERM = {0: 'ACB', 1: 'BAC', 2: 'BCA', 3: 'CAB', 4: 'CBA'}   # 원문 순서대로 붙는 라벨
S = {}
S['jd'] = dict(unit='h1-mock-2610-jeodong', id='oqjd', school='저동고1', title='저동고1 · 능률(민병천) 3·4과 + 2026 고1 10월 모고',
 rng='세계관 확인 · 글의 순서 15 (3·4과 본문 + 10월 모고)', out='저동고1_세계관_글의순서15.pdf',
 Q=[
  ('h1-ne-min-L3', 'd1', '3과 본문 ❶', [2], [3, 4, 5], [6, 7], [8], "Its story = 그 책의 이야기 → 영감은 할머니의 옛이야기(It is called ~) → 그래서 자기 책으로 관심을 되살리려 함"),
  ('h1-ne-min-L3', 'd2', '3과 본문 ❸', [7], [8, 9], [10, 11], [12, 13], "멸종 위기 → 상징이 사라짐 → However 두 올림픽 마스코트로 되살아남 → 1988 호돌이 → 2018 수호랑(시간 순)"),
  ('h1-ne-min-L3', 'l4a', '4과 본문 ❷', [14, 15], [16, 17], [18, 19], [20, 21], "these plastic items(버린 일회용품) → 재활용이 도움 → However 10%도 안 됨 → Furthermore 바다로"),
  ('h1-ne-min-L3', 'l4b', '4과 본문 ❸', [2], [3, 4], [5, 6], [7, 8], "흙을 파서 옮기면 비싸고(Moreover) 문제만 옮김 → Fortunately 버드나무 → These amazing trees의 뿌리 → As a result 유해 물질 흡수"),
  ('h1-mock-2610-jeodong', 'q21', '10월 21번', [1], [2, 3], [4, 5], [6, 7, 8], "they = 불만족한 직장인 → 그래서 뭘 하냐? → 구인 게시판(Efforts like this) → 타이타닉 갑판 의자 정리(It's like) → 방식을 바꿔라"),
  ('h1-mock-2610-jeodong', 'q22', '10월 22번', [1, 2], [3], [4, 5, 6, 7], [8], "시간은 문화가 만든 것 → 그 예: 주(week)는 사회적 발명 → Why 질문들 → These numbers and patterns(앞 질문의 숫자들)"),
  ('h1-mock-2610-jeodong', 'q23', '10월 23번', [1], [2, 3], [4, 5], [6, 7], "Such misconduct(앞의 불법 행위) → Hence 내부 고발자 보호 → 보호가 없으면 생기는 문제(It can harm) → 보호의 두 기능 → both of these"),
  ('h1-mock-2610-jeodong', 'q24', '10월 24번', [1, 2], [3], [4, 5], [6], "In fact 연구도 → 목표를 낭만화하고(In the process) 어려움을 대충 넘김 → As one study summed it up(정리하는 인용)"),
  ('h1-mock-2610-jeodong', 'q29', '10월 29번', [1], [2, 3, 4], [5, 6, 7], [8, 9, 10], "This doesn't mean(죽지 않는다는 뜻 아님) → 노화 연구자의 관심과 한계 → Sometimes 보편적이지만(But) 쥐도 어렵다 → 먼 미래"),
  ('h1-mock-2610-jeodong', 'q30', '10월 30번', [1, 2], [3, 4, 5], [6, 7], [8, 9], "보조금을 선호(The reason is obvious) → But 남의 기회가 줄어듦 → Moreover 효율 면에서도 왜곡 → Indeed 전기 소비 증가"),
  ('h1-mock-2610-jeodong', 'q31', '10월 31번', [1], [2, 3], [4, 5], [6, 7, 8], "고전 경제학 = 희소성(Because of that 시장) → In Star Trek, however 희소성 없음 → 모두 교육받음 → 생성형 AI도 비슷하게"),
  ('h1-mock-2610-jeodong', 'q32', '10월 32번', [1, 2], [3, 4, 5, 6], [7, 8], [9, 10, 11], "들었다고 느끼려면 세 가지(First·Second·third) → This last part is key → 반응 없는 사람 상상(They might ~ But without)"),
  ('h1-mock-2610-jeodong', 'q34', '10월 34번', [1, 2], [3, 4], [5, 6], [7, 8], "모든 모형은 단순화 가정 → 다윈·월리스 예 → Even at the finest level → 물리학자(for example) → 원자 결합 모형 → The key point"),
  ('h1-mock-2610-jeodong', 'q38', '10월 38번', [1], [2, 3], [4, 5], [6, 7, 8], "실험 설계(세 번, 20개만 반복) → then 비교, 놀라운 결과 → 반복할수록 믿음 ↑ → illusory truth effect"),
  ('h1-mock-2610-jeodong', 'q39', '10월 39번', [1, 2], [3, 4], [5, 6], [7, 8], "몸 안팎 압력 균형 → 잠수 땐 물의 압력도 → To achieve this 같은 압력의 공기 공급 / 수압은 깊이에 비례 → 10m마다 1bar → It follows 10m = 2bar"),
 ])
S['js2'] = dict(unit='h2-mock-2609-jungsan', id='oqjs', school='중산고2', title='중산고2 · 2026 고2 9월 모고 + 미래엔(김성연) 4과',
 rng='세계관 확인 · 글의 순서 20 (9월 모고 + 미래엔 4과)', out='중산고2_세계관_글의순서20.pdf',
 Q=[
  ('h2-mock-2609-jungsan', 'd1', '9월 19번', [1, 2], [3, 4, 5], [6, 7, 8], [9, 10, 11], "시무룩한 밴드 → 고개를 저음, 털썩 앉음 → 누가 이겼어?(A Happy Accident) → 미소·환호, That's us!"),
  ('h2-mock-2609-jungsan', 'd1', '9월 20번', [16], [17], [18], [19, 20], "가족·친한 사람에게 보여 줘도 되지만 큰 도움은 X → 가장 값진 피드백은 다른 곳(비판적 독자) → 동료 작가가 이상적, 하지만 아무나 X"),
  ('h2-mock-2609-jungsan', 'd2', '9월 21번', [1], [2, 3], [4, 5], [6, 7], "상록수 비유 → 안건 = 나무 줄기(trunk) → But 직선으로 진행 X(가지를 침) → Other branches / Or sub-groups"),
  ('h2-mock-2609-jungsan', 'd2', '9월 22번', [11, 12, 13], [14, 15], [16, 17], [18], "먹으면서 멀티태스킹 → 통화하며 샌드위치(Some people 능숙) → Others 대충 문자(The result 오해·소화불량) → 먹고 나서 문자"),
  ('h2-mock-2609-jungsan', 'd3', '9월 23번', [1, 2], [3, 4], [5, 6], [7, 8], "긴장을 만드는 과정 → 박자 없는 전주곡에서도(But there 리듬의 모호함) → Therefore 다음 악장에서 해소 → This, in turn 새 긴장"),
  ('h2-mock-2609-jungsan', 'd3', '9월 24번', [10, 11], [12], [13], [14, 15, 16], "주의력 리터러시 → 미디어 리터러시 수업에 이제 포함 → A student might ~(활동 예 1) → Another lesson(예 2) → 비판적 사용자"),
  ('h2-mock-2609-jungsan', 'd4', '9월 26번', [1], [2, 3], [4, 5], [6, 7, 8], "1822 출생 → 어린 시절·14세(예일 못 감) → Instead of college 여러 직업 → 1858 센트럴 파크 → 남북 전쟁 → 1903·1979(시간 순)"),
  ('h2-mock-2609-jungsan', 'd5', '9월 29번', [1], [2], [3, 4, 5, 6], [7], "자본주의 = 값싼 자연 위의 현금 섬 → 삶의 재생산은 점점 비싸짐 → 임금·노동·에너지·기후가 비싸지는 예 → Frontiers(새 값싼 것)가 중요한 이유"),
  ('h2-mock-2609-jungsan', 'd5', '9월 30번', [9, 10], [11, 12], [13], [14, 15], "eco-guilt 생김 → 균형 회복 추구 → In their search for such a balance 빠른 해결 → In the same way 평가도 바꿈 → For instance 청원"),
  ('h2-mock-2609-jungsan', 'd6', '9월 31번', [1, 2], [3], [4, 5], [6], "상태 변화 비유 → One might even say 양자 입자 같다 → 안정으로 돌아가긴 불가(Instead 정착이 어려움) → 양자 인간들(디지털 노마드 등)"),
  ('h2-mock-2609-jungsan', 'd7', '9월 32번', [3, 4], [5, 6], [7], [8, 9], "라운지는 문제 → But 호텔은 뭐가 문제?(After all 좋은 방) → In fact 안정된 집단이 없어서 → The uncertainty itself(앞의 uncertainty)가 문제"),
  ('h2-mock-2609-jungsan', 'd8', '9월 33번', [2, 3], [4, 5], [6, 7], [8], "애도는 상처 회복을 도움 → Grief work의 의미 + 웰러의 정의 → 애도하면 남은 것에 대한 사랑 ↑(In time 바로잡고 싶은 마음) → 슬프면서도 행동하게 함(정리)"),
  ('h2-mock-2609-jungsan', 'd9', '9월 34번', [3, 4], [5, 6], [7], [8, 9, 10], "전자레인지 등장 → Traditionally 오후 내내 요리 → Now 빠른 조리 → But 장기적 영향을 놓침 → As time went on 가족 식사 감소"),
  ('h2-mock-2609-jungsan', 'd13', '9월 38번', [2, 3], [4, 5], [6], [7], "보통 부정적 → However 중립적, 기분을 강화 → So 콘서트는 더 즐겁고 But 싫은 행사는 더 나쁨 → 공동체에선 지배적 행동 강화(공격적 → 폭력) → Conversely 공원"),
  ('h2-mock-2609-jungsan', 'd14', '9월 39번', [1, 2], [3, 4, 5], [6, 7], [8, 9], "조직 배제를 간과 → 기본 욕구 강화 시도(긍정적 사회 행동 → 배제 ↓) → However 적응 못 하면 배제 ↑ → When this situation 계속되면 더 심해짐 → 대책 필요"),
  ('h2-mock-2609-jungsan', 'd15', '9월 40번', [1, 2], [3], [4], [5], "좋은 행동을 이어가려는 성향 → 실험(좋은 일 떠올린 쪽이 두 배 기부) → In addition 반응까지 쓴 쪽은 덜 기부 → In other words 남의 눈을 신경 쓰면 덜 너그러움"),
  ('h2-mock-2609-jungsan', 'd16', '9월 41~42번', [1, 2], [3, 4], [5, 6], [7, 8], "알고리즘 = 설계자 → 우리를 넛지함 · While 조작 가능성 → 질문: 주체성을 어떻게?(It requires 의식적 노력) → It means / It involves(이어지는 설명)"),
  ('h2-mirae-kim-L4', 'd1', '미래엔 4과 ❷❸', [8, 9], [10, 11], [13, 14], [15, 16], "거인은 규모 효과 때문에 불가능 → 길이 2배 = 넓이 4배·부피 8배(These changes 위험) → One issue 발 → However 발 넓이는 100배뿐 → This means 압력"),
  ('h2-mirae-kim-L4', 'd2', '미래엔 4과 ❺', [2, 3, 4], [5, 6], [7, 8, 9], [10, 11], "줄리엣의 대사(변하는 달) → 달은 늘 있고 하루 길이·계절 조절 → Then 달이 없다면? → 하루가 24시간 X · 달의 중력 → 바다 마찰 → This friction 자전 감속 → Without the Moon 감속 X"),
  ('h2-mirae-kim-L4', 'd3', '미래엔 4과 ❽', [11, 12], [13, 14, 15], [16, 17], [18, 19], "지금 산소로는 곤충이 못 커짐 → However 산소 2배면 커짐(잠자리 = 독수리) → Fortunately 쫓길 걱정 X, 더 빨리 달림 → 산소가 에너지 효율 ↑ → 올림픽 신기록"),
 ])
K = sys.argv[1]; cfg = S[K]
CACHE = {}
def pas(unit):
    if unit not in CACHE:
        CACHE[unit] = {d['id']: d['passage'] for d in json.loads(subprocess.check_output(['node', '-e', "global.window={};require('/home/claude/proj/data/%s.js');process.stdout.write(JSON.stringify(window.PKG.days))" % unit]))}
    return CACHE[unit]
MK = re.compile(r'^[❶-❿]$')
items = []
n = len(cfg['Q']); rng = random.Random(1204 + n)
ansl = [k % 5 for k in range(n)]; rng.shuffle(ansl)
for qi, (unit, did, lab, g, c1, c2, c3, clue) in enumerate(cfg['Q']):
    P = pas(unit)[did]
    idx = g + c1 + c2 + c3
    for a, b in zip(idx, idx[1:]):   # 이어진 줄 (단락 표시 ❶만 사이에 올 수 있음)
        assert b > a and all(MK.match(P[k][1]) for k in range(a + 1, b)), (lab, a, b)
    for k in idx: assert P[k][0] != '#' and not MK.match(P[k][1]), (lab, k)
    T = lambda ks: ' '.join(P[k][1] for k in ks)
    KO = lambda ks: ' '.join(P[k][2] for k in ks)
    ai = ansl[qi]; labs = PERM[ai]                     # 원문 순서 c1,c2,c3 에 붙는 라벨
    ch = dict(zip(labs, [c1, c2, c3]))
    items.append(dict(lab=lab, given=T(g), parts=[(L, T(ch[L])) for L in 'ABC'], ai=ai, clue=clue, ko=KO(idx)))
print(cfg['school'], len(items), '정답', ''.join('①②③④⑤'[it['ai']] for it in items))
E = lambda s: html.escape(s, quote=False)
def qhtml(it):
    return ('<div class="wbox"><p><b>%s</b></p><p>%s</p></div>' % ('주어진 글', E(it['given'])) +
            ''.join('<p class="op"><b>(%s)</b> %s</p>' % (L, E(t)) for L, t in it['parts']))
if 'emit' in sys.argv:
    steps = []
    for s0 in range(0, n, 5):
        chunk = items[s0:s0 + 5]
        steps.append({'type': 'mc', 'title': '글의 순서 %d~%d' % (s0 + 1, s0 + len(chunk)), 'guide': '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것을 고르세요.',
                      'items': [{'q': '<b>[%s]</b> 주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?' % it['lab'] + qhtml(it), 'opts': ORD, 'keep': True, 'a': it['ai'],
                                 'ex': '정답 ▶ %s %s\n단서 ▶ %s' % ('①②③④⑤'[it['ai']], ORD[it['ai']], it['clue'])} for it in chunk]})
    passage = []
    for unit, did, lab, g, c1, c2, c3, clue in cfg['Q']:
        P = pas(unit)[did]; passage.append(['#', lab, '']); passage += [list(P[k]) for k in g + c1 + c2 + c3]
    DAY = {'id': cfg['id'], 'name': '', 'range': cfg['rng'], 'story': '세계관에서 읽은 지문을 수능형 글의 순서로 확인해요. 연결어·지시어·시간 흐름이 단서예요.', 'passage': passage, 'steps': steps}
    path = '/home/claude/proj/data/%s.js' % cfg['unit']
    src = open(path, encoding='utf-8').read()
    src = re.sub(r'\n?/\* ORDQ-DAYS.*?/\* /ORDQ-DAYS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
    src += ('/* ORDQ-DAYS: 12/4 세계관 확인 글의 순서 (gen/ordq/build.py · 손으로 고치지 말 것) */\n'
            '(function(){var P=window.PKG,N=[%s];P.days=P.days.filter(function(d){return d.id!=="%s";}).concat(N);P.days.forEach(function(d,i){d.name="DAY "+(i+1);});})();\n'
            '/* /ORDQ-DAYS */\n') % (json.dumps(DAY, ensure_ascii=False), cfg['id'])
    open(path, 'w', encoding='utf-8').write(src)
    print(subprocess.check_output(['node', '-e', "global.window={};require('%s');console.log(window.PKG.days.slice(-2).map(d=>d.name+' '+d.id+' '+d.steps.map(s=>s.items.length).join('/')).join('\\n'))" % path]).decode())
if 'pdf' in sys.argv:
    q, a = '', ''
    for i, it in enumerate(items, 1):
        q += ('<div class="q"><div class="qh"><b>%d</b> <span class="lab">%s</span> 주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?</div><div class="given">%s</div>%s'
              '<div class="opts">%s</div></div>') % (i, E(it['lab']), E(it['given']), ''.join('<p class="op"><b>(%s)</b> %s</p>' % (L, E(t)) for L, t in it['parts']),
                                                     ' '.join('%s %s' % ('①②③④⑤'[k], o) for k, o in enumerate(ORD)))
        a += '<div class="ai"><b>%d &nbsp;%s %s</b> <span class="lab">%s</span> <span class="why">%s</span></div>' % (i, '①②③④⑤'[it['ai']], ORD[it['ai']], E(it['lab']), E(it['clue']))
    CSS = '''<style>@page{size:A4;margin:10mm 11mm}*{box-sizing:border-box;margin:0;padding:0}body{font-family:'Noto Sans KR',sans-serif;color:#111;font-size:10.2pt}
.top{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid #111;padding-bottom:1mm;margin-bottom:2mm}.top b{font-size:13.5pt}.top span{font-size:8pt;color:#555}
.guide{font-size:8.6pt;background:#fff7ed;border:.8px solid #f59e0b;border-radius:1mm;padding:1mm 2mm;margin-bottom:2mm}
.cols{column-count:2;column-gap:6mm}.q{break-inside:avoid;margin:0 0 3mm;border:1px solid #333;border-radius:1.4mm;padding:1.6mm 2.2mm}
.qh{font-size:9.6pt;margin-bottom:1mm}.qh>b{color:#be123c;font-size:11pt;margin-right:1mm}.lab{font-size:8pt;color:#0f766e;font-weight:700;border:.7px solid #0f766e;border-radius:1mm;padding:0 1mm}
.given{font-family:'Noto Serif',serif;font-size:10.4pt;line-height:1.45;border:1px solid #888;background:#f8fafc;padding:1.2mm 1.8mm;margin-bottom:1.2mm}
.op{font-family:'Noto Serif',serif;font-size:10.4pt;line-height:1.45;margin:.8mm 0;text-indent:-6mm;padding-left:6mm}.op b{font-family:'Noto Sans KR';color:#1d4ed8}
.opts{font-size:9pt;margin-top:1mm;color:#374151;word-spacing:1mm}
.page{page-break-before:always}.ai{font-size:9.6pt;line-height:1.45;margin:1.2mm 0}.ai>b{color:#1d4ed8}.why{color:#374151}
</style>'''
    FONTS = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;800&family=Noto+Serif:wght@400;700&display=swap" rel="stylesheet">'
    doc = ('<!doctype html><html><head><meta charset="utf-8">' + FONTS + CSS + '</head><body>'
           '<div class="top"><b>세계관 확인 — 글의 순서 %d</b><span>%s · 이름 ________</span></div>' % (n, cfg['title']) +
           '<div class="guide"><b>이렇게 풀어요</b> ① 세계관 원문판을 덮고 풀기 ② 각 조각의 첫 문장에서 연결어(However, So, Instead)·지시어(this, these, it, they)·시간 표현을 먼저 보기 ③ 정답·단서는 마지막 쪽</div>'
           '<div class="cols">' + q + '</div><div class="page"><div class="top"><b>정답 · 단서</b><span>%s</span></div>' % cfg['title'] + a + '</div></body></html>')
    OUT = '/home/claude/out/ordq/'; import os; os.makedirs(OUT, exist_ok=True)
    open(OUT + K + '.html', 'w', encoding='utf-8').write(doc)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(); pg.goto('file://' + OUT + K + '.html'); pg.wait_for_timeout(1500)
        pg.pdf(path=OUT + cfg['out'], prefer_css_page_size=True, print_background=True); b.close()
    print('pdf', OUT + cfg['out'])

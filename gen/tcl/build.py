# 12/8 중산중1 시간 부사절(when·before·after) 맞다/틀리다 + 고쳐 쓰기 20문항 (선생님: 아직 확실히 이해 못 한 학생용, 개수 고르기 ✘)
# 문항 = 서술형 한 칸: 맞으면 O, 틀리면 틀린 낱말을 바르게 고쳐 씀 → 앱에서 자동 채점, 점수 포함.  python3 build.py [emit] [pdf]
import json, re, sys, os, html, random
O_OK = ['O', '○', 'ㅇ', '0', '맞음', '맞다', 'correct']
# (문장, 맞음?, 고친 낱말(정답 목록), 고친 문장, 핵심, 포인트)
R = [
 ('When Amy arrives, we will have dinner.', 1, [], '', '시간 부사절(When ~)은 미래 일이어도 현재시제 → arrives ✔', '주절에만 will'),
 ('When Dad will come home, we will eat cake.', 0, ['comes'], 'When Dad comes home, we will eat cake.', '시간 부사절은 미래 일이어도 현재시제 → will come ✘ comes ✔', '부사절 will ✘ · 주어 Dad(3인칭 단수) → comes'),
 ('I will call you after I get home.', 1, [], '', 'after 뒤 시간 부사절 → 현재시제 get ✔', '부사절이 뒤에 와도 같은 규칙'),
 ('I will text you after I will finish the test.', 0, ['finish'], 'I will text you after I finish the test.', '시간 부사절(after ~)은 현재시제 → will finish ✘ finish ✔', '부사절이 문장 뒤에 있어도 will ✘'),
 ('Before he will leave, he will turn off the lights.', 0, ['leaves'], 'Before he leaves, he will turn off the lights.', '시간 부사절(Before ~)은 현재시제 → will leave ✘ leaves ✔', '주어 he → leaves'),
 ('Wash your hands before you eat.', 1, [], '', 'before + 주어 + 현재시제 ✔ (명령문 + 부사절)', ''),
 ('When will you visit your grandparents?', 1, [], '', '이 When은 의문사(언제)! 접속사가 아니라서 will 사용 가능 ✔', '의문문 When will ~? = 언제 ~할 거니? → 맞는 문장'),
 ('When I will be a high school student, I will join a band.', 0, ['am'], 'When I am a high school student, I will join a band.', '시간 부사절은 미래 일이어도 현재시제 → will be ✘ am ✔', 'be동사도 현재로: I → am'),
 ('After the movie ended, we went to a pizza place.', 1, [], '', '지난 일 → 부사절도 과거 ended ✔ (주절 went)', '과거 일은 둘 다 과거'),
 ('After the game ends, we went home.', 0, ['ended'], 'After the game ended, we went home.', '주절이 과거(went) = 지난 일 → 부사절도 과거 ended ✔', '현재시제 규칙은 미래 일일 때만!'),
 ('When I was young, I lived in Busan.', 1, [], '', '지난 일 → When I was ✔', ''),
 ('When I am a child, I was afraid of dogs.', 0, ['was'], 'When I was a child, I was afraid of dogs.', '어렸을 때 = 지난 일 → am ✘ was ✔', '과거 일은 부사절도 과거'),
 ("Let's go out after it stops raining.", 1, [], '', '앞으로의 일이지만 시간 부사절 → 현재시제 stops ✔', 'stop + -ing (비가 그치다)'),
 ('Before you will cross the street, look both ways.', 0, ['cross'], 'Before you cross the street, look both ways.', '시간 부사절은 현재시제 → will cross ✘ cross ✔', '명령문 + 부사절'),
 ('When she gets home, she always feeds her dog.', 1, [], '', '늘 하는 일(습관) → 현재시제 gets ✔', 'always = 습관'),
 ('I will tell him the news when he will come back.', 0, ['comes'], 'I will tell him the news when he comes back.', '시간 부사절(when ~)은 현재시제 → will come ✘ comes ✔', '부사절이 뒤에 있어도 will ✘ · he → comes'),
 ('After I finished my homework, I watched TV.', 1, [], '', '지난 일 → 부사절도 과거 finished ✔', 'A, and then B = After A, B'),
 ('When the bell will ring, the class will begin.', 0, ['rings'], 'When the bell rings, the class will begin.', '시간 부사절은 현재시제 → will ring ✘ rings ✔', 'the bell(3인칭 단수) → rings'),
 ('After she graduates next year, she will become a nurse.', 1, [], '', 'next year(미래)라도 시간 부사절 → 현재시제 graduates ✔', 'next year에 속아서 will을 쓰면 ✘'),
 ('He will be happy when he will see the present.', 0, ['sees'], 'He will be happy when he sees the present.', '시간 부사절(when ~)은 현재시제 → will see ✘ sees ✔', 'he → sees'),
]
assert len(R) == 20 and sum(r[1] for r in R) == 10
for s, ok, fx, full, *_ in R:
    if not ok: assert full and all(f in full for f in fx) and full != s
rnd = random.Random(1208)
while True:
    ORDER = list(range(20)); rnd.shuffle(ORDER)
    seq = ''.join('O' if R[i][1] else 'X' for i in ORDER)
    pairs = [(0, 1), (2, 3), (8, 9), (10, 11)]
    if 'OOOO' not in seq and 'XXXX' not in seq and all(abs(ORDER.index(x) - ORDER.index(y)) > 2 for x, y in pairs): break
ITEMS = [R[i] for i in ORDER]
def blank(s, ok, fx, full):
    if ok: return {'label': '', 'pts': 5, 'ans': ['O'], 'chk': O_OK[1:]}
    a, b = s.rstrip('.').replace(',', ' ,').split(), full.rstrip('.').replace(',', ' ,').split()
    k = 0
    while a[k] == b[k]: k += 1
    e = 0
    while len(b) - e - 1 > k and a[-1 - e] == b[-1 - e]: e += 1
    wrong = ' '.join(a[k:len(a) - e]); right = ' '.join(b[k:len(b) - e]); assert right == fx[0], (wrong, right)
    ch = ['%s %s' % (wrong, right), full, full.rstrip('.')]
    pre = re.search(r'(?i)\b(when|before|after) ([^,]*?)\b' + re.escape(right) + r'\b', full)
    if pre: ch.append(pre.group(0))
    return {'label': '', 'pts': 5, 'ans': fx, 'chk': ch}
def item(n, r):
    s, ok, fx, full, core, pt = r
    ex = '핵심 ▶ %s\n%s\n포인트 ▶ %s' % ('맞는 문장 → O' if ok else '틀린 문장 → %s' % fx[0], core + ('' if ok else '\n바른 문장 ▶ ' + full), pt or '시간 부사절(when · before · after + 주어 + 동사): 미래 일 → 현재시제 / 지난 일 → 과거시제')
    return {'kind': 'write', 'n': str(n), 'src': '시간 부사절 when·before·after', 'stem': '맞으면 O, 틀리면 틀린 낱말을 바르게 고쳐 쓰시오.', 'body': '<p>%s</p>' % html.escape(s), 'pts': 5, 'ctx': '',
            'blanks': [blank(s, ok, fx, full)], 'model': 'O' if ok else '%s (→ %s)' % (fx[0], full), 'ex': ex}
TEST = {'id': 'm1tcl-1', 'kind': 'exam', 'retry': 1, 'short': '시간 부사절 O/X', 'title': '문법 집중 OMR · 시간 부사절(when·before·after) 맞다/틀리다 + 고쳐 쓰기 · 20문항', 'school': '중산중 1학년', 'minutes': 15,
        'pmKind': '문법 집중 OMR', 'pmLabel': '시간 부사절 O/X',
        'note': '문장마다 맞으면 O, 틀리면 틀린 낱말을 바르게 고쳐 써요(예: will come → comes 이면 comes). 고친 문장 전체를 써도 맞게 채점돼요. 종이로 풀고 여기엔 답만 입력해요.',
        'items': [item(n, r) for n, r in enumerate(ITEMS, 1)]}
assert sum(i['pts'] for i in TEST['items']) == 100
print(TEST['id'], ' '.join('%s:%s' % (i['n'], i['blanks'][0]['ans'][0]) for i in TEST['items']))
PATH = '/home/claude/proj/data/m1-donga-yoon-L6.js'
if 'emit' in sys.argv:
    src = open(PATH, encoding='utf-8').read()
    src = re.sub(r'\n?/\* TCL-TESTS.*?/\* /TCL-TESTS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
    blk = '/* TCL-TESTS: 12/8 시간 부사절 O/X + 고쳐 쓰기 (gen/tcl/build.py · 손으로 고치지 말 것) */\n(function(){var P=window.PKG,N=[%s];P.tests=(P.tests||[]).filter(function(t){return t.id!=="m1tcl-1";}).concat(N);})();\n/* /TCL-TESTS */\n' % json.dumps(TEST, ensure_ascii=False)
    if '/* JB-NAMES' in src: i = src.index('/* JB-NAMES'); src = src[:i] + blk + src[i:]
    else: src += blk
    open(PATH, 'w', encoding='utf-8').write(src); print('emit ok')
CSS = '''@page { size: A4; margin: 12mm 13mm 13mm }
body { font-family: 'Noto Sans CJK KR', sans-serif; color: #1c1b19; font-size: 10pt; margin: 0 }
.hd { text-align: center; border-bottom: 2px solid #1c1b19; padding-bottom: 1.5mm; margin-bottom: 2.5mm } .hd .t { font-size: 15pt; font-weight: 800 } .hd .s { font-size: 9pt; font-weight: 700 }
.ins { border: 1px solid #333; padding: 1.6mm 3mm; font-size: 8.8pt; margin-bottom: 3mm; line-height: 1.5 } .rule { background: #fff4e6; border: 1.5px solid #c2410c; padding: 1.6mm 3mm; font-size: 9pt; margin-bottom: 3mm; line-height: 1.55 }
table { width: 100%; border-collapse: collapse } td, th { border: 1px solid #555; padding: 2.1mm 2mm; vertical-align: middle } th { background: #f1ede4; font-size: 8.8pt }
td.n { width: 8mm; text-align: center; font-weight: 700 } td.s { font-family: 'Liberation Serif', serif; font-size: 11.2pt } td.a { width: 46mm }
.k td { padding: 1.3mm 2mm; font-size: 9pt } .k td.s { font-size: 10pt } .ok { color: #15803d; font-weight: 700 } .ng { color: #b91c1c; font-weight: 700 } .ko { font-size: 8pt; color: #555 }'''
RULE = '<div class="rule"><b>규칙 한 줄</b> when · before · after + 주어 + 동사 (시간 부사절) → <b>미래 일이어도 현재시제</b> (will ✘) / <b>지난 일이면 과거시제</b><br><b>주의</b> When will you ~? 의 When은 <b>의문사(언제)</b> → will 써도 됨</div>'
def paper(keyp):
    rows = []
    for it, r in zip(TEST['items'], ITEMS):
        s, ok, fx, full, core, pt = r
        if keyp:
            rows.append('<tr><td class="n">%s</td><td class="s">%s<div class="ko">%s%s</div></td><td class="a"><span class="%s">%s</span></td></tr>' % (it['n'], html.escape(s), html.escape(core), ('<br>바른 문장 ▶ ' + html.escape(full)) if not ok else '', 'ok' if ok else 'ng', 'O' if ok else '✘ → ' + fx[0]))
        else:
            rows.append('<tr><td class="n">%s</td><td class="s">%s</td><td class="a"></td></tr>' % (it['n'], html.escape(s)))
    head = '<div class="hd"><div class="s">중산중 1학년 · 2학기 기말 대비 · 문법 집중</div><div class="t">시간 부사절 when · before · after — 맞다/틀리다 + 고쳐 쓰기%s</div></div>' % (' · 정답과 해설' if keyp else '')
    ins = '' if keyp else '<div class="ins">◦ 20문항 × 5점 · 15분 ◦ 맞으면 <b>O</b>, 틀리면 <b>틀린 낱말을 바르게 고쳐</b> 오른쪽 칸에 쓰시오. (예: will come → <b>comes</b>) ◦ 다 풀면 앱 실전기출 → 시간 부사절 O/X 에 답을 입력하시오.&nbsp;&nbsp;____반 ____번 이름 ________</div>'
    return '<div class="%s">%s%s%s<table><tr><th>번호</th><th>문장</th><th>%s</th></tr>%s</table></div>' % ('k' if keyp else '', head, ins, RULE if keyp else '', '정답' if keyp else 'O / 고쳐 쓰기', ''.join(rows))
if 'pdf' in sys.argv:
    from playwright.sync_api import sync_playwright
    OUT = '/home/claude/out/tcl'; os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for keyp, tag in ((0, '시험지'), (1, '정답해설')):
            f = '%s/tcl_%d.html' % (OUT, keyp); open(f, 'w', encoding='utf-8').write('<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body>%s</body></html>' % (CSS, paper(keyp)))
            pg.goto('file://' + f); pg.wait_for_timeout(300)
            pg.pdf(path='%s/중산중1_시간부사절_OX_고쳐쓰기_%s.pdf' % (OUT, tag), format='A4', print_background=True, margin={'top': '12mm', 'bottom': '13mm', 'left': '13mm', 'right': '13mm'})
        b.close()
    print('pdf ok')

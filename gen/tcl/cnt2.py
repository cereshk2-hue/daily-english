# 12/8 중산중1 시간 부사절 [맞는 문장 개수] 2차 5문항 (m1tcl-3, cnt.py와 같은 형식·새 문장). python3 cnt2.py [emit] [pdf]
import json, re, sys, os, html, random
C = '①②③④⑤'; CL = 'ⓐⓑⓒⓓⓔⓕ'
OK = {
 'c1': ('When the movie starts, please turn off your phone.', '부사절 현재 starts'), 'c2': ('I will send you a postcard when I arrive in Paris.', '미래 일 → 부사절 현재 arrive'),
 'c3': ('Before we eat dinner, we always wash our hands.', '습관 → 현재 eat'), 'c4': ('After I cleaned my room, I went to the library.', '지난 일 → 둘 다 과거'),
 'c5': ('When did the accident happen?', 'When = 의문사(언제) · did + 동사원형'), 'c6': ('When will your sister come back from Canada?', 'When = 의문사(언제) → will 가능'),
 'c7': ('We will go hiking after the rain stops.', '미래 일 → 부사절 현재 stops'), 'c8': ('Finish your homework before you play games.', '명령문 + 부사절 현재'),
 'c9': ('When I opened the door, my dog jumped on me.', '지난 일 → 둘 다 과거'), 'c10': ('When winter comes, I will learn to ski.', '미래 일 → 부사절 현재 comes'),
 'c11': ('After the concert ended, we took a taxi home.', '지난 일 → 둘 다 과거'), 'c12': ('Before you buy a new phone, you should compare prices.', '부사절 현재 buy'),
 'c13': ('Jimin cried when she heard the sad news.', '지난 일 → heard'), 'c14': ('Close the windows before you go out.', '명령문 + 부사절 현재'),
 'c15': ('My dad reads the newspaper after he has breakfast.', '습관 → 현재 has'),
}
NG = {
 'w1': ('When the bus will come, we will get on it.', 'When the bus comes, we will get on it.', 'will come → comes'),
 'w2': ('After she will read the book, she will write a review.', 'After she reads the book, she will write a review.', 'will read → reads'),
 'w3': ("Before the store will close, let's buy some milk.", "Before the store closes, let's buy some milk.", 'will close → closes'),
 'w4': ('Mom will be glad when you will help her.', 'Mom will be glad when you help her.', 'will help → help'),
 'w5': ('When I am eight, I broke my arm.', 'When I was eight, I broke my arm.', '지난 일 → am ✘ was'),
 'w6': ('After we visit the museum, we had lunch.', 'After we visited the museum, we had lunch.', '지난 일 → visit ✘ visited'),
 'w7': ('Call me before you will leave the office.', 'Call me before you leave the office.', 'will leave → leave'),
 'w8': ('When I will be an adult, I will live in Jeju.', 'When I am an adult, I will live in Jeju.', 'will be → am'),
 'w9': ('After the game will finish, we will go home.', 'After the game finishes, we will go home.', 'will finish → finishes'),
 'w10': ('We will have a party after Grandpa will arrive.', 'We will have a party after Grandpa arrives.', 'will arrive → arrives'),
 'w11': ('When I meet her last week, she looked happy.', 'When I met her last week, she looked happy.', 'last week → meet ✘ met'),
 'w12': ('When the baby will wake up, give her some milk.', 'When the baby wakes up, give her some milk.', 'will wake → wakes'),
 'w13': ('Before he goes out yesterday, he locked the door.', 'Before he went out yesterday, he locked the door.', 'yesterday → goes ✘ went'),
 'w14': ('After the sun will set, it will get cold.', 'After the sun sets, it will get cold.', 'will set → sets'),
 'w15': ("I'll show you my photos when you will visit me.", "I'll show you my photos when you visit me.", 'will visit → visit'),
}
SETS = [['c1', 'c2', 'c3', 'c4', 'w1', 'w2'], ['c5', 'c6', 'w3', 'w4', 'w5', 'w6'], ['c7', 'c8', 'c9', 'c10', 'c11', 'w7'], ['c12', 'w8', 'w9', 'w10', 'w11', 'w12'], ['c13', 'c14', 'c15', 'w13', 'w14', 'w15']]
rnd = random.Random(813); [rnd.shuffle(s) for s in SETS]
assert sorted(sum(SETS, [])) == sorted(list(OK) + list(NG))
def item(n, S):
    k = sum(1 for x in S if x in OK); lines = []; notes = []
    for j, x in enumerate(S):
        if x in OK: lines.append('%s %s' % (CL[j], OK[x][0])); notes.append('%s ✔ %s (%s)' % (CL[j], OK[x][0], OK[x][1]))
        else: lines.append('%s %s' % (CL[j], NG[x][0])); notes.append('%s ✘ %s → %s (%s)' % (CL[j], NG[x][0], NG[x][1], NG[x][2]))
    okl = [CL[j] for j, x in enumerate(S) if x in OK]
    ex = '핵심 ▶ 맞는 문장 %s → %d개\n%s\n포인트 ▶ 시간 부사절(when·before·after + 주어 + 동사): 미래 일 → 현재시제(will ✘) / 지난 일 → 과거시제 / When will ~? 의 When은 의문사' % (', '.join(okl), k, '\n'.join(notes))
    body = '<div class="given">' + ''.join('<p class="dl">%s</p>' % html.escape(l, quote=False) for l in lines) + '</div>'
    return {'n': n, 'src': '시간 부사절 when·before·after', 'stem': '다음 중 어법상 <u>올바른</u> 문장의 개수는? [20점]', 'body': body, 'opts': ['1개', '2개', '3개', '4개', '5개'], 'en': False,
            'ans': k - 1, 'ex': ex, 'ctx': '', 'pts': 20, 'words': [], 'kos': [], '_lines': lines, '_notes': notes, '_ok': okl}
ITEMS = [item(n, S) for n, S in enumerate(SETS, 1)]
assert sorted(i['ans'] for i in ITEMS) == [0, 1, 2, 3, 4]
TEST = {'id': 'm1tcl-3', 'kind': 'exam', 'retry': 1, 'short': '시간 부사절 맞는 개수 2차', 'title': '문법 집중 OMR · 시간 부사절(when·before·after) 맞는 문장 개수 2차 · 5문항', 'school': '중산중 1학년', 'minutes': 10,
        'pmKind': '문법 집중 OMR', 'pmLabel': '시간 부사절 맞는 개수 2차',
        'note': '문항마다 ⓐ~ⓕ 6문장 중 어법상 올바른 문장이 몇 개인지 고르세요(1~5개). 범위: 시간 부사절 when · before · after. 종이로 풀고 여기엔 답만 입력해요.',
        'items': [{k: v for k, v in i.items() if not k.startswith('_')} for i in ITEMS]}
print(TEST['id'], ''.join(C[i['ans']] for i in ITEMS))
PATH = '/home/claude/proj/data/m1-donga-yoon-L6.js'
if 'emit' in sys.argv:
    src = open(PATH, encoding='utf-8').read()
    src = re.sub(r'\n?/\* TCL3-TESTS.*?/\* /TCL3-TESTS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
    blk = '/* TCL3-TESTS: 12/8 시간 부사절 맞는 문장 개수 2차 (gen/tcl/cnt2.py · 손으로 고치지 말 것) */\n(function(){var P=window.PKG,N=[%s];P.tests=(P.tests||[]).filter(function(t){return t.id!=="m1tcl-3";}).concat(N);})();\n/* /TCL3-TESTS */\n' % json.dumps(TEST, ensure_ascii=False)
    i = src.index('/* JB-NAMES') if '/* JB-NAMES' in src else len(src); src = src[:i] + blk + src[i:]
    open(PATH, 'w', encoding='utf-8').write(src); print('emit ok')
CSS = '''@page{size:A4;margin:12mm 12mm 13mm}*{box-sizing:border-box;margin:0;padding:0}body{font-family:'Noto Sans CJK KR',sans-serif;color:#111;font-size:10pt;line-height:1.45}
.hd{text-align:center;border-bottom:2px solid #111;padding-bottom:1.5mm;margin-bottom:2.5mm}.hd .t{font-size:15pt;font-weight:800}.hd .s{font-size:9.5pt;font-weight:700}
.ins{border:1px solid #333;padding:1.5mm 3mm;font-size:8.8pt;margin-bottom:4mm}.q{break-inside:avoid;margin:0 0 6mm}.stem{font-weight:700;margin-bottom:1.4mm}.stem b{font-size:12pt;font-style:italic;margin-right:1.5mm}
.given{border:1px solid #333;padding:2mm 3mm;font-family:'Liberation Serif',serif;font-size:11pt}.given p{margin:.8mm 0;padding-left:5mm;text-indent:-5mm}.ops{margin:1.6mm 0 0 1mm;display:flex;gap:6mm;font-size:10pt}
table{border-collapse:collapse;width:60%;margin:2mm auto 5mm}td,th{border:1px solid #444;text-align:center;padding:1.2mm;font-size:10pt}
.ai{break-inside:avoid;margin:0 0 4mm;font-size:9.4pt;line-height:1.55}.ai .h{font-weight:800;color:#1d4ed8}.ai .x{color:#be123c}.ai .o{color:#0f766e}.ai .p{color:#555}
.rule{background:#fff4e6;border:1.5px solid #c2410c;padding:1.6mm 3mm;font-size:9pt;margin-bottom:4mm;line-height:1.55}'''
if 'pdf' in sys.argv:
    from playwright.sync_api import sync_playwright
    OUT = '/home/claude/out/tcl/'; E = lambda s: html.escape(s, quote=False)
    head = '<div class="hd"><div class="s">중산중1 · 2학기 기말 대비 · 문법 집중</div><div class="t">시간 부사절 when · before · after — 맞는 문장 개수 2차%s</div></div>'
    doc = head % '' + '<div class="ins">◦ 5문항 × 20점 · 10분 ◦ 문항마다 ⓐ~ⓕ 6문장 중 어법상 <b>올바른</b> 문장의 개수를 고르시오. ◦ 다 풀면 앱 실전기출 → 시간 부사절 맞는 개수 2차 OMR에 답을 입력하시오.&nbsp;&nbsp;____반 ____번 이름 ________</div>' + ''.join(
        '<div class="q"><div class="stem"><b>%d.</b> 다음 중 어법상 <u>올바른</u> 문장의 개수는? [20점]</div>%s<div class="ops">%s</div></div>' % (i['n'], i['body'], ''.join('<span>%s %d개</span>' % (C[a], a + 1) for a in range(5))) for i in ITEMS)
    tb = '<table><tr><th>번호</th>%s</tr><tr><th>정답</th>%s</tr></table>' % (''.join('<td>%d</td>' % i['n'] for i in ITEMS), ''.join('<td><b>%s</b></td>' % C[i['ans']] for i in ITEMS))
    adoc = head % ' · 정답 및 해설' + tb + '<div class="rule"><b>규칙 한 줄</b> when · before · after + 주어 + 동사 → <b>미래 일이어도 현재시제</b>(will ✘) / <b>지난 일이면 과거시제</b> · When will ~? 의 When은 의문사(언제) → will 가능</div>' + ''.join(
        '<div class="ai"><span class="h">%d. 정답 %s %d개</span> (맞는 문장 %s)<br>%s</div>' % (i['n'], C[i['ans']], i['ans'] + 1, ', '.join(i['_ok']), '<br>'.join(('<span class="x">%s</span>' if '✘' in x[:3] else '<span class="o">%s</span>') % E(x) for x in i['_notes'])) for i in ITEMS)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for name, d in (('중산중1_시간부사절_맞는문장개수_2차_시험지.pdf', doc), ('중산중1_시간부사절_맞는문장개수_2차_정답해설.pdf', adoc)):
            hp = OUT + name.replace('.pdf', '.html'); open(hp, 'w', encoding='utf-8').write('<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body>%s</body></html>' % (CSS, d))
            pg.goto('file://' + hp); pg.wait_for_timeout(300); pg.pdf(path=OUT + name, prefer_css_page_size=True, print_background=True)
        b.close()
    print('pdf ok')

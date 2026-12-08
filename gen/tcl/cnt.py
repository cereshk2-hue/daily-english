# 12/8 중산중1 시간 부사절 [맞는 문장 개수] 5문항 (선생님: 학생이 원래 개수 고르기 형식을 더 좋아함 → m1tcl-2). python3 cnt.py [emit] [pdf]
import json, re, sys, os, html, random
C = '①②③④⑤'; CL = 'ⓐⓑⓒⓓⓔⓕ'
OK = {  # 맞는 문장 → 이유
 'c1': ('When the rain stops, we will go out.', '미래 일 → 부사절 현재 stops'), 'c2': ('Please call me when you arrive at the station.', '부사절 현재 arrive'),
 'c3': ('Before Jisu goes to school, she eats breakfast.', '습관 → 현재 goes'), 'c4': ('After we finished dinner, we watched a movie.', '지난 일 → 둘 다 과거'),
 'c5': ('When did you meet Mr. Kim?', 'When = 의문사(언제) · did + 동사원형'), 'c6': ('When will the concert start?', 'When = 의문사(언제) → will 가능'),
 'c7': ('I will lend you my book after I read it.', '부사절 현재 read'), 'c8': ('Brush your teeth before you go to bed.', '명령문 + 부사절 현재'),
 'c9': ('When I got home, my mom was cooking.', '지난 일 → got · was cooking'), 'c10': ('When summer comes, we will go to the beach.', '미래 일 → 부사절 현재 comes'),
 'c11': ('Before the class started, I cleaned my desk.', '지난 일 → 둘 다 과거'), 'c12': ('After you take a shower, you will feel better.', '미래 일 → 부사절 현재 take'),
 'c13': ('Mina was very happy when she won the prize.', '지난 일 → won'), 'c14': ('Turn off the TV before you leave the house.', '명령문 + 부사절 현재'),
 'c15': ('He always drinks milk after he exercises.', '습관 → 현재 exercises'),
}
NG = {  # 틀린 문장 → (바른 문장, 이유)
 'w1': ('When the movie will end, I will call you.', 'When the movie ends, I will call you.', 'will end → ends'),
 'w2': ('After he will finish his homework, he will play games.', 'After he finishes his homework, he will play games.', 'will finish → finishes'),
 'w3': ('Before it will get dark, we should go home.', 'Before it gets dark, we should go home.', 'will get → gets'),
 'w4': ('I will be happy when my grandma will visit us.', 'I will be happy when my grandma visits us.', 'will visit → visits'),
 'w5': ('When I am ten, I lived in Seoul.', 'When I was ten, I lived in Seoul.', '지난 일 → am ✘ was'),
 'w6': ('After we eat lunch, we played soccer.', 'After we ate lunch, we played soccer.', '지난 일 → eat ✘ ate'),
 'w7': ('Text me when you will get to school.', 'Text me when you get to school.', 'will get → get'),
 'w8': ('When she will be twenty, she will travel to Spain.', 'When she is twenty, she will travel to Spain.', 'will be → is'),
 'w9': ("Before the guests will arrive, let's clean the room.", "Before the guests arrive, let's clean the room.", 'will arrive → arrive'),
 'w10': ('We will start the meeting after Tom will come.', 'We will start the meeting after Tom comes.', 'will come → comes'),
 'w11': ('When I see the news yesterday, I was surprised.', 'When I saw the news yesterday, I was surprised.', 'yesterday → see ✘ saw'),
 'w12': ('When Minho will grow up, he will be a pilot.', 'When Minho grows up, he will be a pilot.', 'will grow → grows'),
 'w13': ('Before she goes to bed last night, she read a book.', 'Before she went to bed last night, she read a book.', 'last night → goes ✘ went'),
 'w14': ('After the snow will melt, flowers will bloom.', 'After the snow melts, flowers will bloom.', 'will melt → melts'),
 'w15': ("I'll give this letter to her when I will meet her.", "I'll give this letter to her when I meet her.", 'will meet → meet'),
}
SETS = [['c1', 'c2', 'c3', 'w1', 'w2', 'w3'], ['c4', 'w4', 'w5', 'w6', 'w7', 'w8'], ['c5', 'c6', 'c7', 'c8', 'c9', 'w9'], ['c10', 'c11', 'w10', 'w11', 'w12', 'w13'], ['c12', 'c13', 'c14', 'c15', 'w14', 'w15']]
rnd = random.Random(812); [rnd.shuffle(s) for s in SETS]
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
TEST = {'id': 'm1tcl-2', 'kind': 'exam', 'retry': 1, 'short': '시간 부사절 맞는 개수', 'title': '문법 집중 OMR · 시간 부사절(when·before·after) 맞는 문장 개수 · 5문항', 'school': '중산중 1학년', 'minutes': 10,
        'pmKind': '문법 집중 OMR', 'pmLabel': '시간 부사절 맞는 개수',
        'note': '문항마다 ⓐ~ⓕ 6문장 중 어법상 올바른 문장이 몇 개인지 고르세요(1~5개). 범위: 시간 부사절 when · before · after. 종이로 풀고 여기엔 답만 입력해요.',
        'items': [{k: v for k, v in i.items() if not k.startswith('_')} for i in ITEMS]}
print(TEST['id'], ''.join(C[i['ans']] for i in ITEMS))
PATH = '/home/claude/proj/data/m1-donga-yoon-L6.js'
if 'emit' in sys.argv:
    src = open(PATH, encoding='utf-8').read()
    src = re.sub(r'\n?/\* TCL2-TESTS.*?/\* /TCL2-TESTS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
    blk = '/* TCL2-TESTS: 12/8 시간 부사절 맞는 문장 개수 5문항 (gen/tcl/cnt.py · 손으로 고치지 말 것) */\n(function(){var P=window.PKG,N=[%s];P.tests=(P.tests||[]).filter(function(t){return t.id!=="m1tcl-2";}).concat(N);})();\n/* /TCL2-TESTS */\n' % json.dumps(TEST, ensure_ascii=False)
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
    head = '<div class="hd"><div class="s">중산중1 · 2학기 기말 대비 · 문법 집중</div><div class="t">시간 부사절 when · before · after — 맞는 문장 개수%s</div></div>'
    doc = head % '' + '<div class="ins">◦ 5문항 × 20점 · 10분 ◦ 문항마다 ⓐ~ⓕ 6문장 중 어법상 <b>올바른</b> 문장의 개수를 고르시오. ◦ 다 풀면 앱 실전기출 → 시간 부사절 맞는 개수 OMR에 답을 입력하시오.&nbsp;&nbsp;____반 ____번 이름 ________</div>' + ''.join(
        '<div class="q"><div class="stem"><b>%d.</b> 다음 중 어법상 <u>올바른</u> 문장의 개수는? [20점]</div>%s<div class="ops">%s</div></div>' % (i['n'], i['body'], ''.join('<span>%s %d개</span>' % (C[a], a + 1) for a in range(5))) for i in ITEMS)
    tb = '<table><tr><th>번호</th>%s</tr><tr><th>정답</th>%s</tr></table>' % (''.join('<td>%d</td>' % i['n'] for i in ITEMS), ''.join('<td><b>%s</b></td>' % C[i['ans']] for i in ITEMS))
    adoc = head % ' · 정답 및 해설' + tb + '<div class="rule"><b>규칙 한 줄</b> when · before · after + 주어 + 동사 → <b>미래 일이어도 현재시제</b>(will ✘) / <b>지난 일이면 과거시제</b> · When will ~? 의 When은 의문사(언제) → will 가능</div>' + ''.join(
        '<div class="ai"><span class="h">%d. 정답 %s %d개</span> (맞는 문장 %s)<br>%s</div>' % (i['n'], C[i['ans']], i['ans'] + 1, ', '.join(i['_ok']), '<br>'.join(('<span class="x">%s</span>' if '✘' in x[:3] else '<span class="o">%s</span>') % E(x) for x in i['_notes'])) for i in ITEMS)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for name, d in (('중산중1_시간부사절_맞는문장개수_시험지.pdf', doc), ('중산중1_시간부사절_맞는문장개수_정답해설.pdf', adoc)):
            hp = OUT + name.replace('.pdf', '.html'); open(hp, 'w', encoding='utf-8').write('<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body>%s</body></html>' % (CSS, d))
            pg.goto('file://' + hp); pg.wait_for_timeout(300); pg.pdf(path=OUT + name, prefer_css_page_size=True, print_background=True)
        b.close()
    print('pdf ok')

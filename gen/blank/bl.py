# 12/6 바꿔 말한 정답 빈칸 15문항 — 중산고1(js1) · 안곡고1(ag1) · 저동고1(jd1). 중산고2 js2bl과 같은 모양·해설(① 방향 ② 선지 쪼개기 ③ 바꿔 말하기)
#  python3 bl.py js1|ag1|jd1 [emit] [pdf]
import json, re, subprocess, sys, os, html, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
G = sys.argv[1]
CFG = {'js1': dict(data='h1-mock-2509', tid='js1bl', school='중산고 1학년', name='중산고1', sub='2025 고1 9월 학평 + YBM(김) 3과', subj='영어'),
       'ag1': dict(data='h1-donga-lee-L3', tid='ag1bl', school='안곡고 1학년', name='안곡고1', sub='동아(이병민) 3·4과 + 2026 고1 9·10월 학평', subj='영어'),
       'jd1': dict(data='h1-mock-2610-jeodong', tid='jd1bl', school='저동고 1학년', name='저동고1', sub='능률(민병천) 3·4과 + 2026 고1 10월 학평', subj='영어')}[G]
I = importlib.import_module('items_' + G).I
C = '①②③④⑤'
DATA = '/home/claude/proj/data/%s.js' % CFG['data']
D = {d['id']: d['passage'] for d in json.loads(subprocess.check_output(['node', '-e', "global.window={};require('%s');process.stdout.write(JSON.stringify(window.PKG.days))" % DATA]))}
if G == 'jd1':   # 저동고 교과서(능률 민병천 3·4과)는 다른 단원 데이터 → day 'min:d2'
    for d in json.loads(subprocess.check_output(['node', '-e', "global.window={};require('/home/claude/proj/data/h1-ne-min-L3.js');process.stdout.write(JSON.stringify(window.PKG.days))"])): D['min:' + d['id']] = d['passage']
J = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../js2bl/build.py'), encoding='utf-8').read()
CSS = re.search(r"CSS = '''(.*?)'''", J, re.S).group(1)
exec(J[J.index('GUIDE = ('):J.index("if 'pdf' in sys.argv:")])
BL = '<span class="bl">' + '&nbsp;' * 34 + '</span>'
PTS = [7] * 10 + [6] * 5
assert len(I) == 15 and sum(PTS) == 100
def passage(day, a, b, phrase):
    rows = [r[1] for r in D[day][a:b + 1] if r[0] != '#' and not re.fullmatch(r'\s*[❶-❿]\s*', r[1])]
    txt = ' '.join(rows); assert txt.count(phrase) == 1, (day, phrase, txt.count(phrase), txt[:80])
    h = html.escape(txt, quote=False); ph = html.escape(phrase, quote=False); assert h.count(ph) == 1
    return h.replace(ph, BL)
IT = []
for n, (src, day, a, b, phrase, opts, ans, need, cut, mp, point) in enumerate(I, 1):
    assert len(opts) == 5 and len(set(opts)) == 5 and len(cut) == 5, (n, src)
    assert sum(1 for c in cut if c[1].startswith('✔')) == 1 and cut[ans][1].startswith('✔'), (n, src)
    for (ph, v), o in zip(cut, opts):
        miss = [w for w in re.findall(r"[a-z']+", ph.lower()) if w not in o.lower()]
        if miss: print('  check', n, src, '|', ph, '|', o, miss)
    ex = ('핵심 ▶ ① 빈칸이 원하는 방향: %s\n② 선지 쪼개기 (방향을 정하는 말만 보고 판단)\n%s\n③ 바꿔 말하기 확인: %s\n포인트 ▶ %s'
          % (need, '\n'.join('%s [%s] → %s' % (C[i], ph, v) for i, (ph, v) in enumerate(cut)), mp, point))
    IT.append(dict(n=n, src=src, body=passage(day, a, b, phrase), opts=opts, ans=ans, ex=ex, need=need, cut=cut, mp=mp, point=point))
key = [x['ans'] for x in IT]
assert all(key.count(j) == 3 for j in range(5)) and all(key[i] != key[i + 1] for i in range(14)), key
print(CFG['tid'], ''.join(C[a] for a in key))
T = {'id': CFG['tid'], 'kind': 'exam', 'retry': 1, 'title': '실전 OMR · %s 바꿔 말한 정답 빈칸 (%s) · 15문항' % (CFG['name'], CFG['sub']), 'short': '바꿔 말한 빈칸', 'school': CFG['school'], 'minutes': 30,
     'note': '종이 시험지(%s 바꿔 말한 정답 빈칸)로 풀고 여기엔 답만 입력해요. 학교 시험처럼 정답은 본문 단어를 그대로 쓰지 않고 같은 뜻의 다른 말로 바꿔 놓았어요 — 판단은 단어가 아니라 방향(태도)으로!' % CFG['name'],
     'items': [{'n': x['n'], 'src': x['src'], 'stem': '%d번' % x['n'], 'body': '', 'opts': list(C), 'en': False, 'ans': x['ans'], 'ex': x['ex'], 'ctx': '', 'pts': PTS[x['n'] - 1], 'words': [], 'kos': []} for x in IT]}
if 'emit' in sys.argv:
    src = open(DATA, encoding='utf-8').read(); mk = 'BL-%s-TESTS' % G.upper()
    src = re.sub(r'\n?/\* %s.*?/\* /%s \*/\n?' % (mk, mk), '\n', src, flags=re.S).rstrip('\n') + '\n'
    blk = '/* %s: 12/6 바꿔 말한 정답 빈칸 (gen/blank/bl.py %s · 손으로 고치지 말 것) */\n(function(){var P=window.PKG,N=[%s];P.tests=(P.tests||[]).filter(function(t){return t.id!=="%s";}).concat(N);})();\n/* /%s */\n' % (mk, G, json.dumps(T, ensure_ascii=False), CFG['tid'], mk)
    if '/* JB-NAMES' in src: i = src.index('/* JB-NAMES'); src = src[:i] + blk + src[i:]
    else: src += blk
    open(DATA, 'w', encoding='utf-8').write(src); print('emit', CFG['tid'])
def paper(key=False):
    hdr = ('<table class="hdr"><tr><td class="h">과목</td><td class="k">%s</td><td class="tt k" rowspan="2">2학기 2차 정기시험 대비 · 바꿔 말한 정답 빈칸%s<small>%s · 15문항</small></td><td class="h">학년·반</td><td class="k">1학년 &nbsp;&nbsp; 반</td></tr>'
           '<tr><td class="h">시간</td><td class="k">30분</td><td class="h">이름</td><td></td></tr></table>') % (CFG['subj'], ' · 정답과 해설' if key else '', CFG['sub'])
    tip = '<div class="tip">읽는 법 ▶ 정답은 본문 단어를 <b>그대로 쓰지 않아요</b>. ① 빈칸 앞뒤가 말하는 <b>방향</b>을 먼저 내 말로 정하고 → ② 선지에서 <b>방향을 정하는 말(태도·핵심어)</b>만 보고 틀린 것을 지운 뒤 → ③ 남은 선지가 같은 뜻으로 <b>바꿔 말한</b> 것인지 확인하세요. 본문 단어가 그대로 보이는 선지는 함정일 때가 많아요.</div>'
    qs = []
    for x in IT:
        ex = ''
        if key:
            rows = ''.join('<tr class="%s"><td>%s</td><td><b>%s</b></td><td>%s</td></tr>' % ('ok' if v.startswith('✔') else '', C[i], html.escape(ph), html.escape(v)) for i, (ph, v) in enumerate(x['cut']))
            ex = ('<div class="ex"><p><span class="ans">정답 %s</span></p><p><span class="st">① 빈칸이 원하는 방향</span> %s</p><p><span class="st">② 선지 쪼개기</span> 방향을 정하는 말(태도·핵심어)만 보고 판단</p>'
                  '<table class="cut">%s</table><p><span class="st">③ 바꿔 말하기 확인</span> %s</p><p class="pt2">포인트 ▶ %s</p></div>') % (C[x['ans']], html.escape(x['need']), rows, html.escape(x['mp']), html.escape(x['point']))
        qs.append('<div class="q"><p class="stem"><span class="no">%d</span><span class="pt">%d점</span>다음 빈칸에 들어갈 말로 가장 적절한 것은? <span class="src">(%s)</span></p><p class="pass">%s</p><ul>%s</ul>%s</div>'
                  % (x['n'], PTS[x['n'] - 1], x['src'], x['body'], ''.join('<li>%s %s</li>' % (C[i], html.escape(o)) for i, o in enumerate(x['opts'])), ex))
    top = ('<div class="tip k">빠른 정답 ▶ ' + ' · '.join('%d %s' % (x['n'], C[x['ans']]) for x in IT) + '</div>' + GUIDE) if key else tip
    return '<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body>%s%s<div class="cols">%s</div></body></html>' % (CSS.replace('<style>', '').replace('</style>', ''), hdr, top, ''.join(qs))
if 'pdf' in sys.argv:
    from playwright.sync_api import sync_playwright
    OUT = '/home/claude/out/blank'; os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for key, nm in ((False, '시험지'), (True, '정답해설')):
            hp = '%s/%s_%d.html' % (OUT, G, key); open(hp, 'w', encoding='utf-8').write(paper(key))
            pg.goto('file://' + hp); pg.wait_for_timeout(500)
            pg.pdf(path='%s/%s_바꿔말한정답빈칸_%s.pdf' % (OUT, CFG['name'], nm), format='A4', print_background=True, prefer_css_page_size=True, display_header_footer=True, header_template='<div></div>',
                   footer_template='<div style="width:100%%;text-align:center;font-size:8pt">%s 바꿔 말한 정답 빈칸 · <span class="pageNumber"></span>/<span class="totalPages"></span></div>' % CFG['name'], margin={'top': '11mm', 'bottom': '13mm', 'left': '11mm', 'right': '11mm'})
        b.close()
    print('pdf ok')

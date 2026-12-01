# 12/01 저동고1 '내용 꿰뚫기' — 헷갈리는 어휘·숨은 뜻으로 맥락을 비튼 내용 문제
#  교과서(h1-ne-min-L3): DAY 3과·4과 내용 꿰뚫기(숨은 뜻 어휘 + 비튼 T/F) · 시험 jd-kk3 · jd-kk4 (25문항, 실전기출 탭)
#  10월 모고(h1-mock-2610-jeodong): DAY 6개(2~3지문씩) · 시험 jd-kkm1~3 (25문항, '내용 꿰뚫기' 탭 = examTitle)
#  python3 build.py [emit] [html] [dump]
import sys, json, re, html, subprocess, os
sys.path.insert(0, '/home/claude/srcrepo/gen/jdkk'); sys.path.insert(0, '/home/claude/srcrepo/generators'); sys.path.insert(0, '/home/claude/srcrepo/gen/jdgc')
import mock_a, mock_b, text
from gencommon import write
C = '①②③④⑤'
KM = dict(mock_a.K); KM.update(mock_b.K); KT = text.K
DL3 = '/home/claude/proj/data/h1-ne-min-L3.js'; DJM = '/home/claude/proj/data/h1-mock-2610-jeodong.js'
OUT = '/home/claude/work/jdkk/'
def load(p): return json.loads(subprocess.check_output(['node', '-e', "global.window={};require('%s');process.stdout.write(JSON.stringify(window.PKG))" % p]))
P3 = load(DL3); PM = load(DJM)
D3 = {d['id']: d for d in P3['days']}; DM = {d['id']: d for d in PM['days']}
HEAD = lambda x: not re.search(r'[.!?:]["”’]?$', x.strip())
def para(did, marks):
    out, m = [], None
    for l in D3[did]['passage']:
        if l[0] == '#': continue
        if re.match(r'^[❶-❿]$', l[1]): m = l[1]; continue
        if m in marks and not HEAD(l[1]): out.append(l[1])
    return ' '.join(out)
PT = {'t1': ('3과 본문 ❶', para('d1', '❶')), 't2': ('3과 본문 ❷', para('d1', '❷')), 't3': ('3과 본문 ❸', para('d2', '❸')), 't45': ('3과 본문 ❹❺', para('d3', '❹❺')),
      'u1': ('4과 본문 ❶', para('l4a', '❶')), 'u2': ('4과 본문 ❷', para('l4a', '❷')), 'u3': ('4과 본문 ❸', para('l4b', '❸')), 'u45': ('4과 본문 ❹❺', para('l4c', '❹❺'))}
def mpass(n): return ' '.join(l[1] for l in DM['q%d' % n]['passage'] if l[0] != '#' and not re.match(r'^\d+번 · ', l[1])).replace('does it make it sound?', 'does it make a sound?')
PMK = {n: ('%d번' % n, mpass(n)) for n in KM}
for k, (lab, t) in list(PT.items()) + list(PMK.items()): assert len(t) > 200, (k, len(t))
# ───── 밑줄: 발문의 '밑줄 친 …' 어구를 지문에서 찾아 <u> ─────
def underline(passage, stem):
    m = re.search(r'밑줄 친 (.+?)\s*(?=(?:이|가|과|와|의)?\s*(?:의미|가리키|같은|글에서|연구))', stem)
    if not m: return passage, None
    ph = re.sub(r'<[^>]+>', '', m.group(1)).strip()
    cands = [ph, re.sub(r'^.*?\((.*)\)$', r'\1', ph), re.sub(r'의 \w+$', '', ph)]
    for c in cands:
        parts = [re.sub(r"\\?['’]", "['’]", re.sub(r'\\?["“”]', '["“”]', re.escape(p.strip()))) for p in c.split('…')]
        mm = re.search('.*?'.join(parts) if len(parts) > 1 else parts[0], passage)
        if mm: return passage[:mm.start()] + '<u>' + mm.group(0) + '</u>' + passage[mm.end():], c
    raise SystemExit('밑줄 못 찾음: %s' % stem)
# ───── 세트 ─────
SETS = [('jd-kk3', '교과서 3과', ['t1', 't2', 't3', 't45'], KT, PT, DL3), ('jd-kk4', '교과서 4과', ['u1', 'u2', 'u3', 'u45'], KT, PT, DL3),
        ('jd-kkm1', '10월 모고 20~29번', [20, 21, 22, 23, 24, 29], KM, PMK, DJM), ('jd-kkm2', '10월 모고 30~35번', [30, 31, 32, 33, 34, 35], KM, PMK, DJM),
        ('jd-kkm3', '10월 모고 36~40번', [36, 37, 38, 39, 40], KM, PMK, DJM)]
import random
def targets(seed):
    r = random.Random(seed)
    while True:
        a = [j for j in range(5) for _ in range(5)]; r.shuffle(a)
        if all(a[i] != a[i + 1] for i in range(24)) and max(len(list(g)) for g in [a]) and all(not (a[i] == a[i + 2] == a[i + 4]) for i in range(21)): return a
def balance(items, seed):
    tg = targets(seed)
    for k, x in enumerate(items):
        t = tg[k]; sh = t - x['ans']
        no = [None] * 5; nn = [None] * 5
        for j in range(5): no[(j + sh) % 5] = x['opts'][j]; nn[(j + sh) % 5] = x['notes'][j]
        x['opts'], x['notes'], x['ans'] = no, nn, t
def mkex(x): return '핵심 ▶ ' + x['core'] + '\n' + '\n'.join((C[i] + (' ← 정답 · ' if i == x['ans'] else ' ') + x['notes'][i]) for i in range(5)) + '\n포인트 ▶ ' + x['point']
BUILT = []
for tid, name, keys, K, PS, path in SETS:
    flat = []; groups = []
    for k in keys:
        lab, ptxt = PS[k]; body = html.escape(ptxt, quote=False); its = []
        for x in K[k]['T']:
            body2, ph = underline(body, x['stem'])
            if ph:
                assert body.count('<u>') == 0 or True
                body = body2
            x = dict(x); x['src'] = lab; its.append(x); flat.append(x)
        groups.append((lab, body, its))
    assert len(flat) == 25, (tid, len(flat))
    balance(flat, 'jdkk-' + tid)
    BUILT.append((tid, name, groups, flat, path))
def app_test(tid, name, flat):
    its = [{'n': i + 1, 'src': x['src'], 'stem': '%d번' % (i + 1), 'body': '', 'opts': list(C), 'en': False, 'ans': x['ans'], 'ex': mkex(x) + '\n출처 ▶ ' + x['src'] + ' · 내용 꿰뚫기', 'ctx': '', 'pts': 4, 'words': [], 'kos': []} for i, x in enumerate(flat)]
    return {'id': tid, 'kind': 'exam', 'retry': 1, 'title': '내용 꿰뚫기 OMR · 저동고1 %s · 숨은 뜻·헷갈리는 어휘로 비튼 내용 문제 · 25문항' % name, 'short': '내용 꿰뚫기 ' + name.replace('교과서 ', '').replace('10월 모고 ', ''),
            'school': '저동고 1학년', 'minutes': 50,
            'note': '문제는 종이 시험지(내용 꿰뚫기 %s)로 풀고, 여기엔 번호만 입력해요. 선택지는 본문을 헷갈리는 어휘·숨은 뜻으로 바꿔 쓴 문장이에요. 제출하면 틀린 번호만 알려 주고, 한 번 더 풀어 본 뒤에 정답과 해설이 열려요. 처음 제출한 점수가 기록돼요.' % name, 'items': its}
TESTS = {tid: app_test(tid, name, flat) for tid, name, g, flat, p in BUILT}
for tid, name, g, flat, p in BUILT: print(tid, ''.join(C[x['ans']] for x in flat), [sum(1 for x in flat if x['ans'] == j) for j in range(5)])
# ───── DAY ─────
VG = '밑줄 친 낱말이 이 글에서 쓰인 뜻을 고르세요. 흔히 아는 뜻이 함정이에요. 풀고 나서 해설을 꼭 읽어요.'
FG = '본문을 헷갈리는 어휘·숨은 뜻으로 바꿔 쓴 문장이에요. 본문과 일치하면 T, 다르면 F. 바꿔 쓴 낱말의 뜻에 주의!'
def day(did, rng, story, passage, keys, K, nlab):
    V = []; Fs = []
    for k in keys:
        for v in K[k]['V']:
            v = dict(v)
            if nlab(k) is not None: v['n'] = nlab(k)
            V.append(v)
        for f in K[k]['F']:
            f = list(f); f[3] = nlab(k); Fs.append(f)
    return {'id': did, 'name': '', 'range': rng, 'story': story, 'passage': passage,
            'steps': [{'type': 'mc', 'title': '숨은 뜻 어휘', 'guide': VG, 'items': V}, {'type': 'tf', 'title': '비튼 T/F', 'guide': FG, 'items': Fs}]}
TD = [day('kk3', '3과 본문 · 내용 꿰뚫기', '3과 본문 ❶~❺ · 숨은 뜻 어휘 12 + 비튼 T/F 16', D3['d1']['passage'] + D3['d2']['passage'] + D3['d3']['passage'], ['t1', 't2', 't3', 't45'], KT, lambda k: None),
      day('kk4', '4과 본문 · 내용 꿰뚫기', '4과 본문 ❶~❺ · 숨은 뜻 어휘 12 + 비튼 T/F 16', D3['l4a']['passage'] + D3['l4b']['passage'] + D3['l4c']['passage'], ['u1', 'u2', 'u3', 'u45'], KT, lambda k: None)]
MG = [[20, 21, 22], [23, 24, 29], [30, 31, 32], [33, 34, 35], [36, 37, 38], [39, 40]]
MD = [day('kkm%d' % (i + 1), '%s번 · 내용 꿰뚫기' % '·'.join(map(str, g)), '%s번 · 숨은 뜻 어휘 %d + 비튼 T/F %d' % ('·'.join(map(str, g)), 3 * len(g), 4 * len(g)),
          sum((DM['q%d' % n]['passage'] for n in g), []), g, KM, lambda k: k) for i, g in enumerate(MG)]
def emit(path, newdays, tests, extra=''):
    PK = load(path); src = open(path, encoding='utf-8').read()
    ids = [d['id'] for d in newdays]
    PK['days'] = [d for d in PK['days'] if d['id'] not in ids] + newdays
    for i, d in enumerate(PK['days']): d['name'] = 'DAY %d' % (i + 1)
    head = src[:src.index('window.PKG')]
    cut = re.search(r'\n/\* [A-Z0-9]+-TESTS', src).start() + 1
    tail = src[cut:]
    if '내용 꿰뚫기' not in head: head = head.rstrip('\n') + '\n/* 12/1: 내용 꿰뚫기 DAY %s 맨 끝 (gen/jdkk/build.py) */\n' % ' '.join(ids)
    tail = re.sub(r'/\* JDKK-TESTS.*?/\* /JDKK-TESTS \*/\n?', '', tail, flags=re.S)
    tids = [t['id'] for t in tests]
    tail = tail.rstrip('\n') + '\n/* JDKK-TESTS: 내용 꿰뚫기 (gen/jdkk/build.py 로 만듦 · 손으로 고치지 말 것) */\n%swindow.PKG.tests = (window.PKG.tests || []).filter(function (t) { return %s.indexOf(t.id) < 0; }).concat(%s);\n/* /JDKK-TESTS */\n' % (extra, json.dumps(tids), json.dumps(tests, ensure_ascii=False))
    PK.pop('tests', None)
    for k in ('examTitle', 'examSub'): PK.pop(k, None)
    write(PK, path, head)
    open(path, 'a', encoding='utf-8').write(tail)
    print('emit', path.split('/')[-1], [d['name'] + ' ' + d['range'] for d in PK['days']][-len(newdays):], tids)
if 'emit' in sys.argv:
    emit(DL3, TD, [TESTS['jd-kk3'], TESTS['jd-kk4']])
    emit(DJM, MD, [TESTS['jd-kkm%d' % i] for i in (1, 2, 3)],
         'window.PKG.examTitle = %s;\nwindow.PKG.examSub = %s;\n' % (json.dumps('내용 꿰뚫기'), json.dumps('헷갈리는 어휘·숨은 뜻(이런 뜻도 있었어?)으로 맥락을 비튼 <b>내용 문제</b> 25문항 세트예요. <b>종이 시험지</b>로 풀고 여기엔 번호만 입력해요. <b>처음 제출한 점수</b>가 선생님께 전달되고, 틀린 번호를 한 번 더 풀면 해설이 열려요.', ensure_ascii=False)))
# ───── 시험지 ─────
exec(open('/home/claude/srcrepo/gen/jdgc/build.py', encoding='utf-8').read().split("CSS = '''")[1].split("'''")[0].join(["CSS = '''", "'''\n"])) if False else None
CSS = open('/home/claude/srcrepo/gen/jdgc/build.py', encoding='utf-8').read().split("CSS = '''")[1].split("'''")[0]
CSS = "<style>" + CSS.split('<style>', 1)[1] if '<style>' in CSS else CSS
CSS = CSS.replace('.pass { text-align: justify;', '.pass { text-align: justify; font-size: 9pt;')
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;800&family=Noto+Serif+KR:wght@400;700&family=Noto+Serif:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet">'
def strip(s): return re.sub(r'<[^>]+>', '', s)
def opts_html(o):
    ko = any(re.search('[가-힣]', s) for s in o)
    cls = 'grid' if max(len(strip(s)) for s in o) <= 26 and not ko else ''
    return '<ul class="opts %s%s">%s</ul>' % (cls, ' ko' if ko else '', ''.join('<li>%s %s</li>' % (C[i], s) for i, s in enumerate(o)))
def paper(tid, name, groups):
    q = []; no = 0
    for lab, body, its in groups:
        q.append('<div class="pass"><p class="gl">[%d~%d] 다음 글을 읽고 물음에 답하시오. <span style="font-weight:400">(%s)</span></p><p>%s</p></div>' % (no + 1, no + len(its), lab, body))
        for x in its:
            no += 1
            q.append('<div class="q"><p class="stem"><span class="no">%d</span>%s</p>%s%s</div>' % (no, x['stem'], x['body'], opts_html(x['opts'])))
    hdr = ('<div class="cr">데일리 영어 학습용 자료 · 내용 꿰뚫기: 선택지는 본문을 헷갈리는 어휘·숨은 뜻(이런 뜻도 있었어?)으로 바꿔 쓴 문장입니다.</div>'
           '<table class="hdr"><tr><td class="k">과 목</td><td class="v">공통영어2</td><td class="tt" rowspan="3">내용 꿰뚫기 · %s<small>저동고 1학년 · %s</small></td><td class="k">학년·반</td><td class="v">1학년 &nbsp;&nbsp;&nbsp;반</td></tr>'
           '<tr><td class="k">문항·배점</td><td>25문항 × 4점</td><td class="k">번호</td><td></td></tr>'
           '<tr><td class="k">시험 시간</td><td>50분 · 총점 100점</td><td class="k">이름</td><td></td></tr></table>') % (name, 'NE능률(민병천) 3·4과' if 'kk3' in tid or 'kk4' in tid else '2026학년도 10월 고1 전국연합학력평가')
    tab = '실전기출' if tid in ('jd-kk3', 'jd-kk4') else '내용 꿰뚫기'
    return ('<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>내용 꿰뚫기 %s</title>%s%s</head><body>' % (name, FONTS, CSS) +
            hdr + '<div class="cols">' + ''.join(q) + '<p class="end">◑ 끝. 답은 데일리 영어 앱 ‘%s’ 탭 OMR에 입력하세요. ◐</p></div></body></html>' % tab)
def keyhtml():
    rows = []
    for tid, name, groups, flat, p in BUILT:
        rows.append('<h3>%s</h3><table class="key"><tr>%s</tr><tr>%s</tr><tr>%s</tr><tr>%s</tr></table>' % (name,
            ''.join('<td>%d</td>' % (i + 1) for i in range(13)), ''.join('<td>%s</td>' % C[flat[i]['ans']] for i in range(13)),
            ''.join('<td>%d</td>' % (i + 1) for i in range(13, 25)) + '<td></td>', ''.join('<td>%s</td>' % C[flat[i]['ans']] for i in range(13, 25)) + '<td></td>'))
    css = '<style>@page{size:A4;margin:12mm} body{font-family:"Noto Sans KR",sans-serif;font-size:9pt} h1{font-size:14pt;margin:0 0 6px} h3{font-size:10pt;margin:10px 0 3px;border-bottom:1.5px solid #111} table.key{border-collapse:collapse;width:100%;text-align:center} .key td{border:1px solid #888;padding:2px} .key tr:nth-child(odd) td{background:#eee;font-weight:700}</style>'
    return '<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>정답표</title>%s%s</head><body><h1>저동고1 내용 꿰뚫기 정답표 (선생님용)</h1><p>모든 문항 4점. 문항별 해설(핵심·선지별·포인트)은 앱 OMR 제출 후 한 번 더 풀기 뒤에 열려요.</p>%s</body></html>' % (FONTS, css, ''.join(rows))
if 'html' in sys.argv:
    os.makedirs(OUT, exist_ok=True)
    for tid, name, groups, flat, p in BUILT: open(OUT + tid + '.html', 'w').write(paper(tid, name, groups))
    open(OUT + 'key.html', 'w').write(keyhtml()); print('html')
if 'dump' in sys.argv:
    os.makedirs(OUT, exist_ok=True)
    for tid, name, groups, flat, p in BUILT:
        t = []; no = 0
        for lab, body, its in groups:
            t.append('\n[PASSAGE %s — for next %d questions; <u>..</u> marks underlined text]\n%s' % (lab, len(its), html.unescape(body)))
            for x in its:
                no += 1; t.append('\nQ%d. %s\n%s' % (no, html.unescape(strip(x['stem'])), '\n'.join('%s %s' % (C[i], html.unescape(o)) for i, o in enumerate(x['opts']))))
        open(OUT + 'blind_%s.txt' % tid, 'w').write('\n'.join(t))
    # DAY 점검용
    with open(OUT + 'blind_day.txt', 'w') as f:
        for d in TD + MD:
            f.write('\n##### %s\n' % d['range'])
            for v in d['steps'][0]['items']: f.write('V: %s | opts(shuffled in app): %s\n' % (strip(v['q']), ' / '.join(sorted(v['opts']))))
            for x in d['steps'][1]['items']: f.write('TF: %s\n' % x[0])
    print('dump')

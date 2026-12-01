# 12/01 저동고1 능률(민) 3·4과 기출 믹스 1~3회 — 2025 2학기 기말 다른 학교 기출(14개교)을 새 선택지·새 표현으로 다시 만들어 25문항씩
#  원본: work/jdgc/s1~s15.txt(hwp) · 이미 OMR에 있는 jd-gc2(같은 학교 25문항)와 겹치는 문항·영신고(1·2과)·충북여고 중복본(s15)은 뺌
#  서술형은 답이 하나로 정해지는 것만(review 없음 · 정답 변형을 모두 ans에) → 선생님 확인 없이 자동 채점
#  python3 build.py        : 검사   |  emit : h1-ne-min-L3 /* JDGX-TESTS */ 블록  |  html : work/jdgx/*.html
import sys, json, re, html
sys.path.insert(0, '/home/claude/srcrepo/gen/jdgc')
from common import C, D5, mkex
import pool3, pool4
R = dict(pool3.R); R.update(pool4.R)
DATA = '/home/claude/proj/data/h1-ne-min-L3.js'
OUT = '/home/claude/work/jdgx/'
SETS = [
    ['t01', 't03', 't09', 't12', 't15', 't16', 't18', 't22', 't25', 't31', 'f01', 'f02', 'f05', 'f06', 'f09', 'f13', 'f15', 'f16', 'f18', 'f22'],
    ['t02', 't04', 't07', 't10', 't13', 't14', 't17', 't19', 't20', 't24', 't26', 'f03', 'f04', 'f07', 'f10', 'f12', 'f14', 'f20', 'f21', 'f25'],
    ['t05', 't06', 't08', 't11', 't21', 't23', 't27', 't28', 't29', 't30', 't32', 'f08', 'f11', 'f17', 'f19', 'f23', 'f24', 'f26', 'f27', 'f28', 'f29'],
]
used = [u for s in SETS for u in s]
assert len(used) == len(set(used)) and set(used) == set(R), (set(R) - set(used), [u for u in used if used.count(u) > 1])
# 순서: 3과 → 4과, 서술형만 있는 단독 문항은 각 과 끝으로
def lesson(uid): return 0 if uid[0] == 't' else 1
def key(uid):
    u = R[uid]; w = all(x['t'] == 'write' for x in u['items'])
    src = u['items'][0]['src']
    return (lesson(uid) if '3·4과' not in src else 1, 1 if w else 0, uid)
SETS = [sorted(s, key=key) for s in SETS]
PTS = 4
def fixed(x): return x['opts'] in (list(C), D5) or x['opts'][0].endswith('개')
def balance(S):
    F = [x for uid in S for x in R[uid]['items'] if x['t'] == 'mc']
    cnt = [0] * 5
    for x in F:
        if fixed(x): cnt[x['ans']] += 1
    prev = None
    for x in F:
        if fixed(x): prev = x['ans']; continue
        order = sorted(range(5), key=lambda j: (cnt[j], j == prev, j != x['ans'], j))
        t = order[0]; sh = t - x['ans']
        no = [None] * 5; nn = [None] * 5
        for j in range(5): no[(j + sh) % 5] = x['opts'][j]; nn[(j + sh) % 5] = x['notes'][j]
        x['opts'], x['notes'], x['ans'] = no, nn, t
        cnt[t] += 1; prev = t
for S in SETS: balance(S)
def flat(S):
    out = []
    for uid in S:
        u = R[uid]
        for j, x in enumerate(u['items']): out.append((uid, j, x))
    return out
def app_test(n, S):
    its = []
    for k, (uid, j, x) in enumerate(flat(S)):
        no = k + 1
        ex = (mkex(x) if x['t'] == 'mc' else x['ex']) + '\n출처 ▶ ' + x['src'] + ' 2025 2학기 기말 (새 표현으로 다시 냄)'
        if x['t'] == 'mc':
            its.append({'n': no, 'src': x['src'], 'stem': '%d번' % no, 'body': '', 'opts': list(C), 'en': False, 'ans': x['ans'], 'ex': ex, 'ctx': '', 'pts': PTS, 'words': [], 'kos': []})
        else:
            bl = [{'label': b['label'], 'pts': b['pts'], 'ans': b['ans'], 'chk': []} for b in x['blanks']]
            its.append({'kind': 'write', 'n': '%d번 서술형' % no, 'src': x['src'], 'stem': '%d번 서술형' % no, 'body': '', 'pts': PTS, 'ctx': '', 'blanks': bl, 'model': x['model'], 'ex': ex})
    return {'id': 'jd-gx%d' % n, 'kind': 'exam', 'retry': 1,
            'title': '기출 OMR · 저동고1 능률(민) 3·4과 다른 학교 기출 믹스 %d회 · 25문항' % n,
            'short': '기출 믹스 %d회' % n, 'school': '저동고 1학년', 'minutes': 50,
            'note': '문제는 종이 시험지(3·4과 기출 믹스 %d회)로 풀고, 여기엔 답만 입력해요. 객관식은 번호를, 서술형은 영어로 직접 써요(대·소문자, 마지막 마침표는 상관없어요). 제출하면 틀린 번호만 알려 주고, 한 번 더 풀어 본 뒤에 정답과 해설이 열려요. 처음 제출한 점수가 기록돼요.' % n,
            'items': its}
TESTS = [app_test(k + 1, S) for k, S in enumerate(SETS)]
for t, S in zip(TESTS, SETS):
    assert len(t['items']) == 25 and sum(i['pts'] for i in t['items']) == 100
    mc = [i for i in t['items'] if 'kind' not in i]; ws = [i for i in t['items'] if 'kind' in i]
    for i in ws:
        assert abs(sum(b['pts'] for b in i['blanks']) - PTS) < 1e-9
        for b in i['blanks']: assert b['ans'] and all(a.strip() for a in b['ans'])
    print(t['id'], len(mc), 'MC', len(ws), 'W', ''.join(C[i['ans']] if 'kind' not in i else 'W' for i in t['items']), [sum(1 for i in mc if i['ans'] == j) for j in range(5)])

if 'emit' in sys.argv:
    src = open(DATA, encoding='utf-8').read()
    src = re.sub(r'/\* JDGX-TESTS.*?/\* /JDGX-TESTS \*/\n?', '', src, flags=re.S)
    ids = [t['id'] for t in TESTS]
    src = src.rstrip('\n') + '\n/* JDGX-TESTS: 3·4과 다른 학교 기출 믹스 (gen/jdgc/build.py 로 만듦 · 손으로 고치지 말 것) */\nwindow.PKG.tests = (window.PKG.tests || []).filter(function (t) { return %s.indexOf(t.id) < 0; }).concat(%s);\n/* /JDGX-TESTS */\n' % (json.dumps(ids), json.dumps(TESTS, ensure_ascii=False))
    open(DATA, 'w', encoding='utf-8').write(src)
    print('emit', ids)

# ═════════ A4 시험지 ═════════
CSS = '''<style>
@page { size: A4; margin: 11mm 11mm 13mm }
* { box-sizing: border-box }
body { font-family: 'Noto Serif KR', serif; font-size: 9pt; line-height: 1.42; color: #111; margin: 0 }
.hdr, .stem, .opts.ko, .cond, .wb, .gl, .note, .cr { font-family: 'Noto Sans KR', sans-serif }
.cr { border: 1.5px solid #111; font-size: 7.6pt; padding: 3px 6px; margin-bottom: 5px; font-weight: 700 }
table.hdr { width: 100%; border-collapse: collapse; margin-bottom: 7px; font-size: 9pt }
table.hdr td { border: 1.2px solid #111; padding: 4px 6px; vertical-align: middle }
table.hdr .k { background: #e6e6e6; font-weight: 700; text-align: center; width: 10%; white-space: nowrap }
table.hdr td.v { width: 17%; white-space: nowrap }
table.hdr .tt { text-align: center; font-weight: 800; font-size: 11.5pt; line-height: 1.35 }
table.hdr .tt small { display: block; font-weight: 500; font-size: 8.5pt }
.cols { column-count: 2; column-gap: 7mm; column-rule: 1px solid #111; column-fill: auto }
.gl { font-weight: 700; margin: 0 0 3px; font-size: 9pt }
.pass { text-align: justify; margin: 0 0 6px; border: 1px solid #444; padding: 5px 7px }
.pass p { margin: 0 0 3px }
.q { margin: 0 0 9px } .stem { break-after: avoid } .opts, .wb, .cond { break-inside: avoid } .opts { break-before: avoid }
.stem { margin: 0 0 4px; padding-left: 2.2em; text-indent: -2.2em; font-size: 9pt; font-weight: 500 }
.no { display: inline-block; background: #111; color: #fff; font-weight: 800; padding: 0 5px; margin-right: 4px; text-indent: 0 }
.wt { display: inline-block; border: 1px solid #111; font-size: 7.6pt; padding: 0 3px; margin-right: 4px; text-indent: 0; font-weight: 700 }
.sbox { border: 1px solid #444; padding: 5px 7px; margin: 0 0 5px; text-align: justify }
.sbox p { margin: 0 0 2px }
.opts { margin: 2px 0 0; padding: 0; list-style: none; font-family: 'Noto Serif', 'Noto Serif KR', serif; font-size: 9pt }
.opts li { padding-left: 1.3em; text-indent: -1.3em; margin: 1px 0 }
.opts.row { display: flex; justify-content: space-between; padding: 0 6px }
.opts.grid { display: grid; grid-template-columns: 1fr 1fr; column-gap: 8px }
.opts.ko { font-size: 8.8pt }
.cond { border: 1px dashed #444; padding: 4px 7px; font-size: 8pt; margin: 0 0 5px; line-height: 1.45 }
.wb { font-size: 8.6pt; margin: 2px 0 0 }
.wb div { border-bottom: 1px solid #111; height: 1.8em; margin: 0 0 2px; padding-top: 2px }
.wb div.s { display: inline-block; width: 47%; margin-right: 3% }
table.cmp { border-collapse: collapse; width: 100%; font-size: 8pt; margin: 0 0 5px; font-family: 'Noto Serif', serif }
table.cmp td, table.cmp th { border: 1px solid #555; padding: 2px 4px; vertical-align: top }
table.cmp th { background: #eee }
.end { text-align: center; font-family: 'Noto Sans KR', sans-serif; font-weight: 700; margin-top: 8px }
u { text-underline-offset: 2px }
</style>'''
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;800&family=Noto+Serif+KR:wght@400;700&family=Noto+Serif:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet">'
def strip(s): return re.sub(r'<[^>]+>', '', s)
D5 = ['ⓐ', 'ⓑ', 'ⓒ', 'ⓓ', 'ⓔ']
def opts_html(o):
    if o == list(C) or o == D5 or o == ['(A)', '(B)', '(C)', '(D)', '(E)']:
        return '<ul class="opts row">%s</ul>' % ''.join('<li>%s %s</li>' % (C[i], s if s not in C else '') for i, s in enumerate(o))
    ko = any(re.search('[가-힣]', s) for s in o)
    cls = 'grid' if max(len(strip(s)) for s in o) <= 28 and not ko else ''
    return '<ul class="opts %s%s">%s</ul>' % (cls, ' ko' if ko else '', ''.join('<li>%s %s</li>' % (C[i], s) for i, s in enumerate(o)))
def qhtml(no, x):
    if x['t'] == 'mc':
        return '<div class="q"><p class="stem"><span class="no">%d</span>%s</p>%s%s</div>' % (no, x['stem'], x['body'], opts_html(x['opts']))
    bl = x['blanks']
    if len(bl) == 1 and not bl[0]['label']: lines = '<div></div>' + ('<div></div>' if len(x['model']) > 40 else '')
    elif all(len(b['ans'][0]) < 22 for b in bl): lines = ''.join('<div class="s">%s</div>' % b['label'] for b in bl)
    else: lines = ''.join('<div>%s</div>' % b['label'] for b in bl)
    return '<div class="q"><p class="stem"><span class="no">%d</span><span class="wt">서술형</span>%s</p>%s<div class="cond">%s</div><div class="wb">%s</div></div>' % (no, x['stem'], x['body'], x['cond'], lines)
def paper(n, S):
    q = []; no = 0
    for uid in S:
        u = R[uid]; k = len(u['items'])
        if u['t'] == 'group':
            q.append('<div class="pass"><p class="gl">[%d~%d] %s</p>%s</div>' % (no + 1, no + k, u['label'], u['body']))
        for x in u['items']:
            no += 1; q.append(qhtml(no, x))
    nw = sum(1 for uid in S for x in R[uid]['items'] if x['t'] == 'write')
    hdr = ('<div class="cr">데일리 영어 학습용 기출 변형 자료입니다. 2025년 2학기 기말고사 다른 학교 기출(능률 민병천 3·4과)을 새 선택지·새 표현으로 다시 만들었습니다.</div>'
           '<table class="hdr"><tr><td class="k">과 목</td><td class="v">공통영어2</td><td class="tt" rowspan="3">3·4과 다른 학교 기출 믹스 %d회<small>NE능률(민병천) 3과 Tigers in Korean Culture · 4과 Nature’s Solutions</small></td><td class="k">학년·반</td><td class="v">1학년 &nbsp;&nbsp;&nbsp;반</td></tr>'
           '<tr><td class="k">문항·배점</td><td>25문항 × 4점<br>(객관식 %d · 서술형 %d)</td><td class="k">번호</td><td></td></tr>'
           '<tr><td class="k">시험 시간</td><td>50분 · 총점 100점</td><td class="k">이름</td><td></td></tr></table>') % (n, 25 - nw, nw)
    return ('<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>저동고1 3·4과 기출 믹스 %d회</title>%s%s</head><body>' % (n, FONTS, CSS) +
            hdr + '<div class="cols">' + ''.join(q) + '<p class="end">◑ 끝. 수고하셨습니다. 답은 데일리 영어 앱 ‘실전기출’ 탭 OMR에 입력하세요. ◐</p></div></body></html>')
def keyhtml():
    rows = []
    for n, S in enumerate(SETS, 1):
        F = flat(S)
        cell = lambda x: C[x['ans']] if x['t'] == 'mc' else '서술'
        rows.append('<h3>기출 믹스 %d회</h3><table class="key"><tr>%s</tr><tr>%s</tr><tr>%s</tr><tr>%s</tr></table>' % (n,
            ''.join('<td>%d</td>' % (i + 1) for i in range(13)), ''.join('<td>%s</td>' % cell(F[i][2]) for i in range(13)),
            ''.join('<td>%d</td>' % (i + 1) for i in range(13, 25)) + '<td></td>', ''.join('<td>%s</td>' % cell(F[i][2]) for i in range(13, 25)) + '<td></td>') +
            ''.join('<p class="w"><b>%d번 서술형</b> %s</p>' % (i + 1, html.escape(F[i][2]['model'])) for i in range(25) if F[i][2]['t'] == 'write'))
    css = '<style>@page{size:A4;margin:12mm} body{font-family:"Noto Sans KR",sans-serif;font-size:9pt} h1{font-size:14pt;margin:0 0 6px} h3{font-size:10pt;margin:10px 0 3px;border-bottom:1.5px solid #111} table.key{border-collapse:collapse;width:100%;text-align:center} .key td{border:1px solid #888;padding:2px} .key tr:nth-child(odd) td{background:#eee;font-weight:700} p.w{margin:2px 0;font-size:8.6pt}</style>'
    return '<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>정답표</title>%s%s</head><body><h1>저동고1 3·4과 기출 믹스 정답표 (선생님용)</h1><p>모든 문항 4점. 서술형은 앱에서 자동 채점(정답 변형 포함). 자세한 해설은 앱 OMR 제출 후(한 번 더 풀기 뒤) 문항별로 열려요.</p>%s</body></html>' % (FONTS, css, ''.join(rows))
if 'html' in sys.argv:
    import os; os.makedirs(OUT, exist_ok=True)
    for n, S in enumerate(SETS, 1): open(OUT + 'set%d.html' % n, 'w').write(paper(n, S))
    open(OUT + 'key.html', 'w').write(keyhtml())
    print('html', len(SETS))
if 'dump' in sys.argv:   # 독립 풀이용 텍스트(정답 없음)
    import os; os.makedirs(OUT, exist_ok=True)
    for n, S in enumerate(SETS, 1):
        t = []; no = 0
        for uid in S:
            u = R[uid]
            if u['t'] == 'group': t.append('\n[PASSAGE for next %d] %s\n%s' % (len(u['items']), u['label'], strip(u['body'].replace('</p>', '\n').replace('<br>', '\n'))))
            for x in u['items']:
                no += 1
                body = strip(x['body'].replace('</p>', '\n').replace('<br>', '\n').replace('</tr>', '\n').replace('</td>', ' | '))
                if x['t'] == 'mc': t.append('\nQ%d. %s\n%s\n%s' % (no, strip(x['stem']), body, '\n'.join('%s %s' % (C[i], strip(o)) for i, o in enumerate(x['opts']))))
                else: t.append('\nQ%d. [WRITE] %s\n%s\nCONDITIONS: %s' % (no, strip(x['stem']), body, strip(x['cond'].replace('<br>', ' / '))))
        open(OUT + 'blind%d.txt' % n, 'w').write(html.unescape('\n'.join(t)))
    print('dump')

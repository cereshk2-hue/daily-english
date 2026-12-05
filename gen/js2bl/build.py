# 12/6 중산고2 바꿔 말한 정답 빈칸 1·2회 — 앱 OMR(h2-mock-2609-jungsan, id js2bl-1·2, /* JS2BL-TESTS */) + A4 시험지/정답해설 PDF
#  python3 build.py [emit] [pdf]
import json, re, subprocess, sys, os, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from items import S1, S2
from explain import E1, E2
C = '①②③④⑤'
DATA = '/home/claude/proj/data/h2-mock-2609-jungsan.js'
def days(path): return {d['id']: d['passage'] for d in json.loads(subprocess.check_output(['node', '-e', "global.window={};require('%s');process.stdout.write(JSON.stringify(window.PKG.days))" % path]))}
M, R = days(DATA), days('/home/claude/proj/data/h2-mirae-kim-L4.js')
SEC = {}
for i in range(1, 17):
    cur = None
    for r in M['d%d' % i]:
        if r[0] == '#':
            m = re.match(r'(\d+)', r[1]); cur = m.group(1) if m else None; SEC.setdefault(cur, [])
        elif cur: SEC[cur].append(r[1])
cur = None
for d in ('d1', 'd2', 'd3'):
    for r in R[d]:
        if r[0] == '#': continue
        t = r[1]
        if re.fullmatch(r'[❶-❽]', t): cur = '4-%d' % ('❶❷❸❹❺❻❼❽'.index(t) + 1); SEC[cur] = []; continue
        if re.match(r'^\d\. What if', t): SEC[cur].append('<b>%s</b>' % t); continue
        SEC[cur].append(t)
BL = '<span class="bl">' + '&nbsp;' * 34 + '</span>'
def passage(key, phrase):
    txt = ' '.join(SEC[key]); assert txt.count(phrase) == 1, (key, phrase, txt.count(phrase))
    h = html.escape(txt, quote=False).replace('&lt;b&gt;', '<b>').replace('&lt;/b&gt;', '</b>')
    ph = html.escape(phrase, quote=False); assert h.count(ph) == 1, (key, phrase)
    return h.replace(ph, BL)
def items(S, EX):
    out = []
    for n, (src, key, phrase, opts, ans, notes, point) in enumerate(S, 1):
        assert len(opts) == 5 and len(set(opts)) == 5 and len(notes) == 5 and notes[ans].startswith('✔'), (n, src)
        assert sum(1 for x in notes if x.startswith('✔')) == 1, (n, src)
        body = passage(key, phrase)
        need, cut, mp = EX[n - 1]
        assert len(cut) == 5 and sum(1 for c in cut if c[1].startswith('✔')) == 1 and cut[ans][1].startswith('✔'), (n, src)
        for (ph, v), o in zip(cut, opts):
            miss = [w for w in re.findall(r"[a-z']+", ph.lower()) if w not in o.lower()]
            if miss: print('  check', n, src, '|', ph, '|', o, '| miss', miss)
        ex = ('핵심 ▶ ① 빈칸이 원하는 방향: %s\n② 선지 쪼개기 (방향을 정하는 말만 보고 판단)\n%s\n③ 바꿔 말하기 확인: %s\n포인트 ▶ %s'
              % (need, '\n'.join('%s [%s] → %s' % (C[i], ph, v) for i, (ph, v) in enumerate(cut)), mp, point))
        out.append(dict(n=n, src=src, body=body, opts=opts, ans=ans, ex=ex, need=need, cut=cut, mp=mp, point=point))
    return out
SETS = [(1, items(S1, E1)), (2, items(S2, E2))]
for k, I in SETS:
    key = [x['ans'] for x in I]
    assert all(key.count(j) == 4 for j in range(5)) and all(key[i] != key[i + 1] for i in range(len(key) - 1)), (k, key)
    print('js2bl-%d' % k, ''.join(C[a] for a in key))
NOTE = '종이 시험지(중산고2 바꿔 말한 정답 빈칸 %d회)로 풀고 여기엔 답만 입력해요. 학교 시험처럼 정답은 본문 단어를 그대로 쓰지 않고 같은 뜻의 다른 말로 바꿔 놓았어요 — 본문 단어가 그대로 보이는 선지가 오히려 함정!'
def app_test(k, I):
    its = [{'n': x['n'], 'src': x['src'], 'stem': '%d번' % x['n'], 'body': '', 'opts': list(C), 'en': False, 'ans': x['ans'], 'ex': x['ex'], 'ctx': '', 'pts': 5, 'words': [], 'kos': []} for x in I]
    return {'id': 'js2bl-%d' % k, 'kind': 'exam', 'retry': 1, 'title': '실전 OMR · 중산고2 바꿔 말한 정답 빈칸 %d회 (9월 모고 + 미래엔 4과) · 20문항' % k, 'short': '바꿔 말한 빈칸 %d회' % k,
            'school': '중산고 2학년', 'minutes': 40, 'note': NOTE % k, 'items': its}
TESTS = [app_test(k, I) for k, I in SETS]
if 'emit' in sys.argv:
    src = open(DATA, encoding='utf-8').read()
    src = re.sub(r'\n?/\* JS2BL-TESTS.*?/\* /JS2BL-TESTS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
    ids = [t['id'] for t in TESTS]
    blk = '/* JS2BL-TESTS: 12/6 바꿔 말한 정답 빈칸 1·2회 (gen/js2bl/build.py · 손으로 고치지 말 것) */\n(function(){var P=window.PKG,N=%s;P.tests=(P.tests||[]).filter(function(t){return %s.indexOf(t.id)<0;}).concat(N);})();\n/* /JS2BL-TESTS */\n' % (json.dumps(TESTS, ensure_ascii=False), json.dumps(ids))
    if '/* JB-NAMES' in src: i = src.index('/* JB-NAMES'); src = src[:i] + blk + src[i:]
    else: src += blk
    open(DATA, 'w', encoding='utf-8').write(src); print('emit', ids)
CSS = '''<style>@page{size:A4;margin:11mm 11mm 13mm}*{box-sizing:border-box}body{font-family:'Noto Serif','Noto Serif CJK KR',serif;font-size:9.6pt;line-height:1.55;color:#111;margin:0}
.k{font-family:'Noto Sans CJK KR',sans-serif}table.hdr{width:100%;border-collapse:collapse;margin-bottom:6px;font-size:9pt}table.hdr td{border:1.2px solid #111;padding:4px 6px}table.hdr .h{background:#e6e6e6;font-weight:700;text-align:center;width:13%}
table.hdr .tt{text-align:center;font-weight:800;font-size:12pt;line-height:1.35}table.hdr .tt small{display:block;font-weight:500;font-size:8.5pt}
.tip{border:1.5px solid #111;font-size:8.3pt;padding:4px 7px;margin-bottom:7px;font-family:'Noto Sans CJK KR',sans-serif}
.cols{column-count:2;column-gap:7mm;column-rule:1px solid #111}.q{break-inside:avoid;margin:0 0 12px}.stem{font-family:'Noto Sans CJK KR',sans-serif;font-size:9pt;margin:0 0 3px}
.no{display:inline-block;background:#111;color:#fff;font-weight:800;padding:0 5px;margin-right:4px}.pt{font-size:7.8pt;border:1px solid #111;padding:0 3px;margin-right:4px}
.src{font-size:7.5pt;color:#555}.pass{text-align:justify;margin:0 0 4px}.bl{border-bottom:1.2px solid #111;display:inline-block}ul{list-style:none;margin:0;padding:0}li{padding-left:1.3em;text-indent:-1.3em;margin:1px 0}
.ex{font-family:'Noto Sans CJK KR',sans-serif;font-size:8.2pt;background:#f8fafc;border:0.8px solid #94a3b8;padding:3px 6px;margin-top:4px;line-height:1.42}.ex p{margin:1px 0}.st{display:inline-block;background:#1e3a8a;color:#fff;border-radius:2px;padding:0 4px;font-weight:700;font-size:7.6pt;margin-right:3px}table.cut{width:100%;border-collapse:collapse;margin:2px 0;font-size:7.9pt}table.cut td{border:0.6px solid #cbd5e1;padding:1px 3px;vertical-align:top}table.cut td:first-child{width:4mm;text-align:center}table.cut tr.ok td{background:#dcfce7}.pt2{color:#7c2d12}.guide{border:1.5px solid #1e3a8a;padding:6px 9px;margin-bottom:8px;font-family:'Noto Sans CJK KR',sans-serif;font-size:8.6pt;line-height:1.5;break-after:page}.guide h2{font-size:11pt;margin:0 0 4px;color:#1e3a8a}.guide table{width:100%;border-collapse:collapse;margin:4px 0}.guide td,.guide th{border:0.6px solid #94a3b8;padding:2px 4px;text-align:left}.guide tr.ok td{background:#dcfce7}.ans{color:#b91c1c;font-weight:800}</style>'''
def paper(k, I, key=False):
    hdr = ('<table class="hdr"><tr><td class="h">과목</td><td class="k">영어Ⅰ</td><td class="tt k" rowspan="2">2학기 2차 정기시험 대비 · 바꿔 말한 정답 빈칸 %d회%s<small>2026 고2 9월 학평 + 미래엔(김성연) 4과 · 20문항 × 5점</small></td><td class="h">학년·반</td><td class="k">2학년 &nbsp;&nbsp; 반</td></tr>'
           '<tr><td class="h">시간</td><td class="k">40분</td><td class="h">이름</td><td></td></tr></table>') % (k, ' · 정답과 해설' if key else '')
    tip = '<div class="tip">읽는 법 ▶ 정답은 본문 단어를 <b>그대로 쓰지 않아요</b>. 빈칸 앞뒤가 말하는 <b>뜻</b>을 먼저 내 말로 정리하고, 같은 뜻으로 <b>바꿔 말한</b> 선지를 고르세요. 본문 단어가 그대로 보이는 선지는 함정일 때가 많아요. (학교 기출: learn from the seams → find meaning from the margins of daily schedules)</div>'
    qs = []
    for x in I:
        ex = ''
        if key:
            rows = ''.join('<tr class="%s"><td>%s</td><td><b>%s</b></td><td>%s</td></tr>' % ('ok' if v.startswith('✔') else '', C[i], html.escape(ph), html.escape(v)) for i, (ph, v) in enumerate(x['cut']))
            ex = ('<div class="ex"><p><span class="ans">정답 %s</span></p><p><span class="st">① 빈칸이 원하는 방향</span> %s</p><p><span class="st">② 선지 쪼개기</span> 방향을 정하는 말(태도·핵심어)만 보고 판단</p>'
                  '<table class="cut">%s</table><p><span class="st">③ 바꿔 말하기 확인</span> %s</p><p class="pt2">포인트 ▶ %s</p></div>') % (C[x['ans']], html.escape(x['need']), rows, html.escape(x['mp']), html.escape(x['point']))
        qs.append('<div class="q"><p class="stem"><span class="no">%d</span><span class="pt">5점</span>다음 빈칸에 들어갈 말로 가장 적절한 것은? <span class="src">(%s)</span></p><p class="pass">%s</p><ul>%s</ul>%s</div>'
                  % (x['n'], x['src'], x['body'], ''.join('<li>%s %s</li>' % (C[i], html.escape(o)) for i, o in enumerate(x['opts'])), ex))
    keyrow = ''
    if key: keyrow = '<div class="tip k">빠른 정답 ▶ ' + ' · '.join('%d %s' % (x['n'], C[x['ans']]) for x in I) + '</div>'
    return '<!doctype html><html><head><meta charset="utf-8">%s</head><body>%s%s%s<div class="cols">%s</div></body></html>' % (CSS, hdr, keyrow if key else tip, GUIDE if key else '', ''.join(qs))
GUIDE = ('<div class="guide"><h2>해설 읽는 법 — 빈칸은 \'단어\'가 아니라 \'방향\'으로 푼다</h2>'
 '<p>선지는 거의 항상 <b>[방향을 정하는 말(태도·핵심어)] + [대상]</b>으로 되어 있어요. 대상 단어는 본문과 비슷하게 생긴 함정이 많으니, <b>판단은 방향을 정하는 말로</b> 하고 단어 대응은 마지막에 확인만 해요.</p>'
 '<p><b>① 빈칸이 원하는 방향</b>을 우리말로 먼저 정해요 → <b>② 선지 쪼개기</b>: 방향을 정하는 말만 보고 ✘를 지워요 → <b>③ 바꿔 말하기 확인</b>: 남은 선지가 원문과 같은 뜻인지 확인해요.</p>'
 '<p><b>예) 학교 기출 20번</b> “…tactics for teaching us how to ______.” (원문: learn from the seams)<br>① 방향: 기다림을 짐(burden)에서 도약대(springboard)로 — <b>기다리는 시간에서 능동적으로 의미를 찾는다</b> (기다림을 없애는 전술 ✘)</p>'
 '<table><tr><th>선지</th><th>방향을 정하는 말</th><th>판단</th></tr>'
 '<tr><td>①</td><td><b>endure</b> (참고 견딘다)</td><td>✘ 수동·부정 — 짐으로 보는 태도</td></tr>'
 '<tr><td>②</td><td><b>utilize … by learning activities</b></td><td>✘ 공부에 써먹기 — 글에 없는 방향</td></tr>'
 '<tr><td>③</td><td><b>conform strictly</b> (엄격히 따른다)</td><td>✘ 순응 — 강요된 시간이 문제라는 글과 반대</td></tr>'
 '<tr><td>④</td><td><b>exploit … for efficiency</b></td><td>✘ 효율 — 기다림을 없애는 쪽(대상 in-between moments는 비슷해도 방향이 틀림!)</td></tr>'
 '<tr class="ok"><td>⑤</td><td><b>find meaning</b> (의미를 찾는다)</td><td>✔ 능동·성찰 — 창의성·성찰로 이어짐</td></tr></table>'
 '<p>③ 바꿔 말하기 확인: learn → find meaning · the seams(이음매, 틈) → the margins of daily schedules(일과의 가장자리, 빈틈)<br>'
 '→ “daily schedule이라는 말이 본문에 없다”는 이유로 ⑤를 버리면 안 돼요. 수능식 빈칸은 <b>완벽한 동의어</b>가 아니라 <b>방향이 맞는 가장 적절한 것</b>을 고르는 문제예요. ④처럼 단어는 더 비슷해도 방향이 틀리면 오답!</p></div>')
if 'pdf' in sys.argv:
    from playwright.sync_api import sync_playwright
    OUT = '/home/claude/out/js2bl'; os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for k, I in SETS:
            for key, nm in ((False, '시험지'), (True, '정답해설')):
                hp = '%s/s%d_%d.html' % (OUT, k, key); open(hp, 'w', encoding='utf-8').write(paper(k, I, key))
                pg.goto('file://' + hp); pg.wait_for_timeout(500)
                pg.pdf(path='%s/중산고2_바꿔말한정답빈칸_%d회_%s.pdf' % (OUT, k, nm), format='A4', print_background=True, prefer_css_page_size=True, display_header_footer=True, header_template='<div></div>',
                       footer_template='<div style="width:100%%;text-align:center;font-size:8pt">중산고2 바꿔 말한 정답 빈칸 %d회 · <span class="pageNumber"></span>/<span class="totalPages"></span></div>' % k, margin={'top': '11mm', 'bottom': '13mm', 'left': '11mm', 'right': '11mm'})
        b.close()
    print('pdf ok')

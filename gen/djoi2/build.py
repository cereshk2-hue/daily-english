# 12/16 대진고2 순서·삽입 최종 32문항 (djoi2-1) — 앱 OMR(실전 모의고사 탭) + A4 시험지·해설지 PDF
#  python3 build.py [emit] [pdf]
import sys, re, json, html, random, os
sys.path.insert(0, '/home/claude/srcrepo/gen/djoi2'); sys.path.append('/home/claude/srcrepo/gen/djfin')
S = 2 if 's2' in sys.argv else 1
if S == 2: from data2 import Q
else: from data import Q
import vocab
C = '①②③④⑤'
OPTS = ['(A) – (C) – (B)', '(B) – (A) – (C)', '(B) – (C) – (A)', '(C) – (A) – (B)', '(C) – (B) – (A)']
E = lambda s: html.escape(s, quote=False)
for q in Q:
    if q['k'] == 's':
        q['rest'] = q['ss'][:q['gi']] + q['ss'][q['gi'] + 1:]; n = len(q['rest'])
        q['allowed'] = sorted({q['gi'] - st for st in range(1, n - 3) if 0 <= q['gi'] - st <= 4})
        assert q['allowed'], q['src']
    else: q['allowed'] = [0, 1, 2, 3, 4]
def assign(seed):
    rnd = random.Random(seed); n = len(Q)
    def bt(i, cur, cnt):
        if i == n: return cur
        cand = list(Q[i]['allowed']); rnd.shuffle(cand)
        for p in cand:
            if (cur and cur[-1] == p) or cnt[p] >= 7: continue
            cnt[p] += 1; r = bt(i + 1, cur + [p], cnt); cnt[p] -= 1
            if r: return r
    return bt(0, [], [0] * 5)
ANS = assign(1216 if S == 1 else 1217)
PTS = [4 if q['hard'] else 3 for q in Q]; assert sum(PTS) == 100
# 어휘(학교 프린트) 뜻
VM = {}
for v in vocab.ALL:
    m = re.sub(r'\s+', ' ', v['mean']).strip(); VM.setdefault(v['w'].lower(), (v['w'], m))
    for s in v['syn']: VM.setdefault(s.lower(), (s, m))
for v in vocab.ALL:
    for a in v['ant']: VM.setdefault(a.lower(), (a, '↔ ' + re.sub(r'\s+', ' ', v['mean']).strip() + '의 반대'))
KEYS = sorted((k for k in VM if len(k) >= 4), key=len, reverse=True)
def vline(text):
    t = ' ' + re.sub(r'[^a-z\- ]', ' ', text.lower()) + ' '; got = []
    for k in KEYS:
        if re.search(r'(?<![a-z])' + re.escape(k) + r'(?:s|es|d|ed|ing|ly)?(?![a-z])', t) and not any(k in g for g in got): got.append(k)
    return ' · '.join('<b>%s</b> %s' % (E(VM[k][0]), E(VM[k][1])) for k in got[:8])
def build():
    out = []
    for i, q in enumerate(Q):
        a = ANS[i]
        if q['k'] == 'o':
            perm = OPTS[a].replace(' ', '').split('–'); lab = {}
            for j, L in enumerate(perm): lab[L.strip('()')] = j
            segs = {L: q['segs'][j] for L, j in lab.items()}
            body = '<div class="sbox">%s</div>' % E(q['intro']) + '<div class="sbox">%s</div>' % ''.join('<p>(%s) %s</p>' % (L, E(segs[L])) for L in 'ABC')
            right = [perm[j].strip('()') for j in range(3)]
            lines = []
            for k, o in enumerate(OPTS):
                seq = [x.strip('()') for x in o.replace(' ', '').split('–')]
                if k == a: lines.append('%s ← 정답 · ✔ 주어진 글 → %s' % (C[k], ' → '.join('(%s)' % x for x in seq)))
                else:
                    p = next(t for t in range(3) if seq[t] != right[t]); prev = '주어진 글' if p == 0 else '(%s)' % seq[p - 1]
                    lines.append('%s ✘ %s 다음에 (%s)는 어색 — (%s)는 %s' % (C[k], prev, seq[p], seq[p], q['why'][lab[seq[p]]]))
            core = '주어진 글 → ' + ' → '.join('(%s)' % x for x in right) + ' · ' + ' / '.join('(%s) %s' % (right[j], q['why'][j]) for j in range(3))
            stem = '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?'; opts = OPTS
            full = q['intro'] + ' ' + ' '.join(q['segs'])
        else:
            st = q['gi'] - a; rest = q['rest']; given = q['ss'][q['gi']]
            parts = []
            for g, s in enumerate(rest):
                if st <= g <= st + 4: parts.append('( %s )' % C[g - st])
                parts.append(E(s))
            if st + 4 == len(rest): parts.append('( ⑤ )')
            body = '<div class="sbox gv">%s</div><div class="sbox"><p>%s</p></div>' % (E(given), ' '.join(parts))
            lines = []
            for k in range(5):
                g = st + k; pv = rest[g - 1]; nx = rest[g] if g < len(rest) else None
                tail = lambda s: '…' + ' '.join(s.rstrip('.').split()[-4:]); head = lambda s: ' '.join(s.split()[:4]) + '…'
                if k == a: lines.append('%s ← 정답 · ✔ %s' % (C[k], q['clue']))
                else: lines.append('%s ✘ "%s" → "%s" 사이는 이미 자연스럽게 이어짐' % (C[k], tail(pv), head(nx) if nx else '(글 끝)'))
            core = q['clue']; stem = '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?'; opts = list(C)
            full = ' '.join(q['ss'])
        ex = '핵심 ▶ ' + core + '\n' + '\n'.join(lines) + '\n포인트 ▶ ' + q['point']
        out.append(dict(src=q['src'], stem=stem, body=body, opts=opts, ans=a, ex=ex, pts=PTS[i], k=q['k'], full=full, hard=q['hard']))
    return out
I = build()
print(''.join(C[x['ans']] for x in I), [sum(1 for x in I if x['ans'] == j) for j in range(5)], 'order', sum(1 for x in I if x['k'] == 'o'))
NAME = '기말 순서·삽입 최종 (범위 32지문 빠짐없이)' if S == 1 else '기말 순서·삽입 2회 (범위 32지문 · 1회와 유형 맞바꿈)'
TID = 'djoi2-%d' % S; TAG = 'DJOI2-TESTS' if S == 1 else 'DJOI2B-TESTS'; FN = '순서삽입_최종' if S == 1 else '순서삽입_2회'
TEST = {'id': TID, 'kind': 'exam', 'retry': 1, 'title': '실전 OMR · 대진고2 ' + NAME + ' · 지문 전부 변형 · 32문항', 'short': '순서·삽입 최종' if S == 1 else '순서·삽입 2회', 'school': '대진고 2학년', 'minutes': 50,
        'note': '문제는 종이 시험지(대진고2 %s)로 풀고, 여기엔 번호만 입력해요. 제출하면 틀린 번호만 알려 주고, 한 번 더 풀어 본 뒤에 정답과 해설이 열려요.' % NAME,
        'items': [{'n': i + 1, 'src': x['src'], 'stem': '%d번' % (i + 1), 'body': '', 'opts': list(C), 'en': False, 'ans': x['ans'], 'ex': x['ex'], 'ctx': '', 'pts': x['pts'], 'words': [], 'kos': []} for i, x in enumerate(I)]}
assert abs(sum(i['pts'] for i in TEST['items']) - 100) < 1e-9
DATA = '/home/claude/proj/data/h2-ne-oh-L3.js'
if 'emit' in sys.argv:
    src = open(DATA, encoding='utf-8').read()
    src = re.sub(r'/\* ' + TAG + r'.*?/\* /' + TAG + r' \*/\n?', '', src, flags=re.S)
    src = src.rstrip('\n') + '\n/* %s: %s 32문항 (gen/djoi2/build.py · 손으로 고치지 말 것) */\nwindow.PKG.tests = (window.PKG.tests || []).filter(function (t) { return t.id !== "%s"; }).concat([%s]);\n/* /%s */\n' % (TAG, NAME, TID, json.dumps(TEST, ensure_ascii=False), TAG)
    open(DATA, 'w', encoding='utf-8').write(src); print('emit', TID)
if 'blind' in sys.argv:
    pl = lambda s: re.sub(r'\s+', ' ', re.sub(r'<p>', '\n', re.sub(r'</?(div|b)[^>]*>', '\n', s))).strip()
    t = []
    for i, x in enumerate(I): t.append('%d. %s\n%s\n%s' % (i + 1, x['stem'], re.sub(r'<[^>]+>', ' ', x['body'].replace('</div>', '\n').replace('</p>', '\n')), ' / '.join('%s %s' % (C[k], o) for k, o in enumerate(x['opts'])) if x['k'] == 'o' else ''))
    open('/home/claude/work/djoi2_blind%s.txt' % ('' if S == 1 else '2'), 'w').write('\n\n'.join(t)); print('blind')
if 'pdf' in sys.argv:
    bsrc = open('/home/claude/srcrepo/gen/djvx/build.py', encoding='utf-8').read()
    CSS = re.search(r"CSS = '''(.*?)'''", bsrc, re.S).group(1); FONTS = re.search(r"FONTS = '(.*?)'\n", bsrc).group(1)
    CSS = CSS.replace('</style>', '.gv{border:1.5px solid #111;font-weight:500} .opts.ord{display:grid;grid-template-columns:1fr 1fr;column-gap:8px}</style>')
    qs = []
    for i, x in enumerate(I):
        oh = '<ul class="opts row">%s</ul>' % ''.join('<li>%s</li>' % c for c in C) if x['k'] == 's' else '<ul class="opts ord">%s</ul>' % ''.join('<li>%s %s</li>' % (C[k], o) for k, o in enumerate(x['opts']))
        qs.append('<div class="q"><p class="stem"><span class="no">%d</span><span class="pt">%d</span>%s%s</p>%s%s</div>' % (i + 1, x['pts'], x['stem'], ' <b>[상]</b>' if x['hard'] else '', x['body'], oh))
    hdr = ('<div class="cr">본 시험지는 데일리 영어 학습용 실전 대비 자료입니다. 교과서 본문과 모의고사 지문을 모두 바꿔 쓰기로 변형했습니다(원문과 똑같은 지문 없음).</div>'
           '<table class="hdr"><tr><td class="k">과 목 명</td><td>영어Ⅱ</td><td rowspan="3" class="tt">제2학기 2차 정기시험 대비<br>%s<small>능률(오선영) 3·4과 ❶~❼ + 2026 10월 고2 학평 20~24·29~42번 · 지문마다 1문항</small></td><td class="k">학년·반</td><td>2학년 &nbsp; 반</td></tr>'
           '<tr><td class="k">배점 기준</td><td>3점 × 28 · [상] 4점 × 4</td><td class="k">번호</td><td></td></tr><tr><td class="k">시험 시간</td><td>50분 · 총점 100점</td><td class="k">이름</td><td></td></tr></table>') % NAME
    doc = '<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8">%s%s</head><body>%s<div class="cols">%s<p class="end">• 끝. 수고하셨습니다. 답은 데일리 영어 앱 \'실전 모의고사\' 탭 OMR에 입력하세요. •</p></div></body></html>' % (FONTS, CSS, hdr, ''.join(qs))
    D = '/home/claude/work/djoi2/'; os.makedirs(D, exist_ok=True); open(D + 'paper%d.html' % S, 'w').write(doc)
    # 해설지(haeseol2 방식)
    HC = '''<style>@page{size:A4;margin:9mm 9mm 10mm;@bottom-center{content:counter(page) ' / ' counter(pages);font-size:8pt}}*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Noto Sans KR',sans-serif;font-size:8.8pt;color:#111;line-height:1.42}h1{font-size:14pt;text-align:center;font-weight:800}.sub{text-align:center;color:#475569;font-size:8.6pt;margin:.5mm 0 2mm}
table.key{border-collapse:collapse;width:100%;margin:1mm 0 2.5mm}table.key td,table.key th{border:1px solid #888;text-align:center;padding:.5mm;font-size:9pt}table.key th{background:#f1f5f9}
.cols{columns:2;column-gap:5mm;column-rule:1px solid #ddd}.it{break-inside:avoid;margin-bottom:2.2mm;padding-bottom:1.6mm;border-bottom:1px dashed #ddd}
.n{display:inline-block;background:#1e293b;color:#fff;font-weight:800;border-radius:.8mm;padding:0 1.5mm;margin-right:1mm}.a{color:#ea580c;font-weight:800;margin-right:1mm}.s{color:#64748b;font-size:8pt}
.k{margin-top:.3mm}.o{padding-left:2.5mm;font-size:8.3pt;color:#333}.ok{color:#c2410c;font-weight:700}.pt{font-size:8.3pt;color:#475569}.w{color:#1e3a8a;font-size:8.4pt;margin-top:.4mm}.w b{font-family:'Noto Serif',serif;color:#111}</style>'''
    def kt(a, b): return '<tr><th>번호</th>%s</tr><tr><th>정답</th>%s</tr>' % (''.join('<td>%d</td>' % (i + 1) for i in range(a, b)), ''.join('<td><b>%s</b></td>' % C[I[i]['ans']] for i in range(a, b)))
    its = ''
    for i, x in enumerate(I):
        body = ''
        for l in x['ex'].split('\n'):
            if l.startswith('핵심'): body += '<div class="k"><b>핵심</b> %s</div>' % E(l[5:])
            elif l.startswith('포인트'): body += '<div class="pt"><b>포인트</b> %s</div>' % E(l[6:])
            elif '정답' in l[:8]: body += '<div class="o ok">%s</div>' % E(l.replace('← 정답 · ', '정답 '))
            else: body += '<div class="o">%s</div>' % E(l)
        vl = vline(x['full'])
        its += '<div class="it"><span class="n">%d</span><span class="a">%s</span><span class="s">%s · %s</span>%s%s</div>' % (i + 1, C[x['ans']], E(x['src']), '순서' if x['k'] == 'o' else '삽입', body, '<div class="w">어휘 %s</div>' % vl if vl else '')
    hd = '<!doctype html><html><head><meta charset="utf-8">' + FONTS + HC + '</head><body><h1>대진고2 %s · 해설</h1><div class="sub">정답 · 핵심 흐름 · 선지별 정답/오답 이유 · 어휘 뜻(학교 어휘 프린트)</div><table class="key">%s%s</table><div class="cols">%s</div></body></html>' % (NAME, kt(0, 16), kt(16, 32), its)
    open(D + 'hs%d.html' % S, 'w').write(hd)
    from playwright.sync_api import sync_playwright
    FT = '<div style="width:100%;text-align:center;font-size:8pt;font-family:sans-serif">2학년 &nbsp; 영어Ⅱ &nbsp; ' + ('순서·삽입 최종' if S == 1 else '순서·삽입 2회') + ' &nbsp; <span class="pageNumber"></span>/<span class="totalPages"></span></div>'
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        pg.goto('file://' + D + 'paper%d.html' % S); pg.wait_for_timeout(1500)
        pg.pdf(path=D + '대진고2_기말_%s.pdf' % FN, format='A4', print_background=True, prefer_css_page_size=True, display_header_footer=True, header_template='<div></div>', footer_template=FT, margin={'top': '11mm', 'bottom': '13mm', 'left': '11mm', 'right': '11mm'})
        pg.goto('file://' + D + 'hs%d.html' % S); pg.wait_for_timeout(1500)
        pg.pdf(path=D + '대진고2_기말_%s_해설지.pdf' % FN, prefer_css_page_size=True, print_background=True)
        b.close()
    import pypdf
    for f in ('대진고2_기말_%s.pdf' % FN, '대진고2_기말_%s_해설지.pdf' % FN): print(f, len(pypdf.PdfReader(D + f).pages))

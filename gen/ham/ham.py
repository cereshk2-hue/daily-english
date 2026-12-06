# 12/6 시험 말 바꿔 말하기 10문항 — 밑줄 친 부분의 의미(정답 = 추상 명사로 압축한 시험 말). 중산고1·2 · 안곡고1 · 저동고1
#  python3 ham.py js1|js2|ag1|jd1 [emit] [pdf]   /  python3 ham.py purge  (예전 '바꿔 말한 정답 빈칸' js1bl·ag1bl·jd1bl·js2bl-1·2 삭제)
import json, re, subprocess, sys, os, html, importlib
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, H + '/../blank')
DATA = {'js1': 'h1-mock-2509', 'js1b': 'h1-mock-2509', 'js2': 'h2-mock-2609-jungsan', 'ag1': 'h1-donga-lee-L3', 'jd1': 'h1-mock-2610-jeodong'}
if sys.argv[1] == 'purge':
    for g, mk in (('js1', 'BL-JS1-TESTS'), ('ag1', 'BL-AG1-TESTS'), ('jd1', 'BL-JD1-TESTS'), ('js2', 'JS2BL-TESTS')):
        p = '/home/claude/proj/data/%s.js' % DATA[g]; s = open(p, encoding='utf-8').read()
        n = len(re.findall(r'/\* %s' % mk, s)); s2 = re.sub(r'\n?/\* %s.*?/\* /%s \*/\n?' % (mk, mk), '\n', s, flags=re.S)
        assert n == 1, (g, n)
        open(p, 'w', encoding='utf-8').write(s2); print('purged', g, mk)
    sys.exit()
G = sys.argv[1]
CFG = {'js1': dict(tid='js1ham', school='중산고 1학년', name='중산고1', sub='2025 고1 9월 학평 + YBM(김) 3과', grade='1학년'),
       'js1b': dict(tid='js1ham2', school='중산고 1학년', name='중산고1 2회', sub='2025 고1 9월 학평 + YBM(김) 3과', grade='1학년'),
       'js2': dict(tid='js2ham', school='중산고 2학년', name='중산고2', sub='2026 고2 9월 학평 + 미래엔 4과', grade='2학년'),
       'ag1': dict(tid='ag1ham', school='안곡고 1학년', name='안곡고1', sub='동아(이병민) 3·4과 + 2026 고1 9·10월 학평', grade='1학년'),
       'jd1': dict(tid='jd1ham', school='저동고 1학년', name='저동고1', sub='능률(민병천) 3·4과 + 2026 고1 10월 학평', grade='1학년')}[G]
I = importlib.import_module('items3').JS1B if G == 'js1b' else getattr(importlib.import_module('items2'), G.upper())
PTS = [7] * 10 + [6] * 5
C = '①②③④⑤'
PATH = '/home/claude/proj/data/%s.js' % DATA[G]
def days(path): return {d['id']: d['passage'] for d in json.loads(subprocess.check_output(['node', '-e', "global.window={};require('%s');process.stdout.write(JSON.stringify(window.PKG.days))" % path]))}
if G == 'js2':
    J = open(H + '/../js2bl/build.py', encoding='utf-8').read(); NS = {}
    NS.update(json=json, re=re, subprocess=subprocess); exec(J[J.index('def days'):J.index('BL = ')].replace("M, R = days(DATA)", "M, R = days('%s')" % PATH), NS); SEC = NS['SEC']
    def text_of(src): return re.sub(r'</?b>', '', ' '.join(SEC[src]))
else:
    D = days(PATH)
    if G == 'jd1': D.update({'min:' + k: v for k, v in days('/home/claude/proj/data/h1-ne-min-L3.js').items()})
    RNG = importlib.import_module('items3').RNG if G == 'js1b' else {t[0]: (t[1], t[2], t[3]) for t in importlib.import_module('items_' + G).I}
    def text_of(src):
        d, a, b = RNG[src]; return ' '.join(r[1] for r in D[d][a:b + 1] if r[0] != '#' and not re.fullmatch(r'\s*[❶-❿]\s*', r[1]))
def body(src, ph):
    t = text_of(src); assert t.count(ph) == 1, (src, ph, t.count(ph))
    h = html.escape(t, quote=False); e = html.escape(ph, quote=False); assert h.count(e) == 1
    return h.replace(e, '<span class="bl">' + '&nbsp;' * 30 + '</span>')
LBL = {'js1': lambda s: s, 'js1b': lambda s: s, 'js2': lambda s: '미래엔 4과 ' + '❶❷❸❹❺❻❼❽'[int(s[2]) - 1] if s.startswith('4-') else '2026 고2 9월 %s번' % ('41~42' if s == '41' else s), 'ag1': lambda s: s, 'jd1': lambda s: ('능률 ' + s) if '과' in s else s}[G]
IT = []
for n, (src, ph, opts, ans, notes, core, point) in enumerate(I, 1):
    assert len(opts) == 5 and len(set(opts)) == 5 and len(notes) == 5 and notes[ans].startswith('✔') and sum(x.startswith('✔') for x in notes) == 1, (n, src)
    tx = text_of(src); i0 = tx.index(ph)
    sa = max(tx.rfind('. ', 0, i0), tx.rfind('? ', 0, i0), tx.rfind('! ', 0, i0), tx.rfind('” ', 0, i0)); sa = 0 if sa < 0 else sa + 2
    mm = re.search(r'[.!?](\s|$)', tx[i0 + len(ph):]); sb = i0 + len(ph) + (mm.end() if mm else len(tx) - i0 - len(ph))
    sent = tx[sa:sb].strip().replace(ph, '[' + opts[ans].rstrip('.') + ']')
    tr = (getattr(importlib.import_module('items2'), 'TR', {}).get(G, {}) or {}).get(src)
    ex = ('정답 ▶ %s %s\n빈칸 문장 ▶ %s%s\n원문 ▶ %s\n핵심 ▶ %s\n선지별 ▶\n%s\n포인트 ▶ 바꿔 말하기: %s'
          % (C[ans], opts[ans], sent, ('\n해석 ▶ ' + tr) if tr else '', ph, core, '\n'.join('%s %s — %s' % (C[i], opts[i], x) for i, x in enumerate(notes)), point))
    IT.append(dict(n=n, src=LBL(src), body=body(src, ph), opts=opts, ans=ans, notes=notes, core=core, point=point, ex=ex, sent=sent, tr=tr))
key = [x['ans'] for x in IT]
assert len(IT) == 15 and all(key.count(j) == 3 for j in range(5)) and all(key[i] != key[i + 1] for i in range(14)), key
print(CFG['tid'], ''.join(C[a] for a in key))
T = {'id': CFG['tid'], 'kind': 'exam', 'retry': 1, 'title': '실전 OMR · %s 시험 말 빈칸 (%s) · 15문항' % (CFG['name'], CFG['sub']), 'short': '시험 말 빈칸', 'school': CFG['school'], 'minutes': 30,
     'note': '종이 시험지(%s 시험 말 빈칸)로 풀고 여기엔 답만 입력해요. 빈칸 자리의 원문 구절을 학교 시험처럼 어려운 말로 바꿔 놓았어요 — 단어가 아니라 뜻과 방향으로!' % CFG['name'],
     'items': [{'n': x['n'], 'src': x['src'], 'stem': '%d번' % x['n'], 'body': '', 'opts': list(C), 'en': False, 'ans': x['ans'], 'ex': x['ex'], 'ctx': '', 'pts': PTS[x['n'] - 1], 'words': [], 'kos': []} for x in IT]}
if 'emit' in sys.argv:
    src = open(PATH, encoding='utf-8').read(); mk = 'HAM-%s-TESTS' % G.upper()
    src = re.sub(r'\n?/\* %s.*?/\* /%s \*/\n?' % (mk, mk), '\n', src, flags=re.S).rstrip('\n') + '\n'
    blk = '/* %s: 12/6 시험 말 빈칸 (gen/ham/ham.py %s · 손으로 고치지 말 것) */\n(function(){var P=window.PKG,N=[%s];P.tests=(P.tests||[]).filter(function(t){return t.id!=="%s";}).concat(N);})();\n/* /%s */\n' % (mk, G, json.dumps(T, ensure_ascii=False), CFG['tid'], mk)
    if '/* JB-NAMES' in src: i = src.index('/* JB-NAMES'); src = src[:i] + blk + src[i:]
    else: src += blk
    open(PATH, 'w', encoding='utf-8').write(src); print('emit', CFG['tid'])
CSS = '''@page { size: A4; }
body { font-family: 'Noto Sans CJK KR', sans-serif; color: #111; font-size: 9.4pt; margin: 0 }
.hdr { width: 100%; border-collapse: collapse; margin-bottom: 3mm } .hdr td { border: 1.4px solid #111; padding: 1.6mm 2mm; font-size: 9pt } .hdr .h { background: #eee; font-weight: 700; width: 12mm; text-align: center }
.hdr .tt { font-size: 13pt; font-weight: 800; text-align: center } .hdr .tt small { display: block; font-size: 8.4pt; font-weight: 400; margin-top: 1mm }
.tip { border: 1.5px solid #c2410c; background: #fff7ed; border-radius: 2mm; padding: 2mm 3mm; font-size: 8.8pt; margin-bottom: 3mm; line-height: 1.5 }
.cols { column-count: 2; column-gap: 7mm; column-rule: 1px solid #999 }
.q { break-inside: avoid; margin-bottom: 5mm } .stem { font-weight: 700; margin: 0 0 1.4mm; line-height: 1.45 } .no { font-size: 12pt; margin-right: 1.5mm } .pt { font-weight: 400; font-size: 8pt }
.src { font-weight: 400; color: #555; font-size: 8pt } .pass { font-family: 'Noto Serif', 'Noto Serif CJK KR', serif; text-align: justify; line-height: 1.5; margin: 0 0 1.6mm; border: 1px solid #bbb; padding: 2mm 2.4mm; font-size: 9.2pt }
  .bl { display: inline-block; border-bottom: 1.3px solid #111; min-width: 34mm } .ul { text-decoration: underline; text-decoration-thickness: 1.3px; text-underline-offset: 2px }
ul { list-style: none; padding: 0; margin: 0; font-family: 'Noto Serif', 'Noto Serif CJK KR', serif; font-size: 9.2pt } li { margin: 0.6mm 0 0.6mm 1mm; padding-left: 4mm; text-indent: -4mm; line-height: 1.38 }
.ex { margin-top: 1.6mm; background: #f8fafc; border-left: 3px solid #c2410c; padding: 1.6mm 2.4mm; font-size: 8.4pt; line-height: 1.5 } .ex p { margin: 0.5mm 0 } .ans { font-weight: 800; color: #c2410c } .st { font-weight: 700 }
.ok { color: #15803d; font-weight: 700 }'''
def paper(keyp=False):
    hdr = ('<table class="hdr"><tr><td class="h">과목</td><td>영어</td><td class="tt" rowspan="2">시험 말 빈칸%s<small>%s · %s · 15문항</small></td><td class="h">학년·반</td><td>%s &nbsp;&nbsp; 반</td></tr>'
           '<tr><td class="h">시간</td><td>30분</td><td class="h">이름</td><td></td></tr></table>') % (' · 정답과 해설' if keyp else '', CFG['name'], CFG['sub'], CFG['grade'])
    tip = '<div class="tip">푸는 법 ▶ ① 빈칸 앞뒤를 읽고 들어갈 내용을 <b>쉬운 우리말</b>로 먼저 정하고 → ② 선지를 하나씩 <b>우리말로 바꿔</b> 같은 뜻인지 비교하세요. 단어가 비슷한지가 아니라 <b>뜻과 방향</b>이 같은지로 고르세요.</div>'
    qs = []
    for x in IT:
        ex = ''
        if keyp:
            ex = ('<div class="ex"><p><span class="ans">정답 %s</span></p>%s<p><span class="st">핵심</span> %s</p><p><span class="st">선지별</span></p>%s<p><span class="st">포인트</span> 바꿔 말하기 — %s</p></div>'
                  % (C[x['ans']], ('<p><span class="st">해석</span> ' + html.escape(x['tr']) + '</p>') if x['tr'] else '', html.escape(x['core']), ''.join('<p class="%s">%s %s</p>' % ('ok' if v.startswith('✔') else '', C[i], html.escape(v)) for i, v in enumerate(x['notes'])), html.escape(x['point'])))
        qs.append('<div class="q"><p class="stem"><span class="no">%d</span>다음 빈칸에 들어갈 말로 가장 적절한 것은? <span class="pt">[%d점]</span> <span class="src">(%s)</span></p><p class="pass">%s</p><ul>%s</ul>%s</div>'
                  % (x['n'], PTS[x['n'] - 1], x['src'], x['body'], ''.join('<li>%s %s</li>' % (C[i], html.escape(o)) for i, o in enumerate(x['opts'])), ex))
    top = '<div class="tip">빠른 정답 ▶ ' + ' · '.join('%d %s' % (x['n'], C[x['ans']]) for x in IT) + '</div>' if keyp else tip
    return '<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body>%s%s<div class="cols">%s</div></body></html>' % (CSS, hdr, top, ''.join(qs))
if 'pdf' in sys.argv:
    from playwright.sync_api import sync_playwright
    OUT = '/home/claude/out/ham'; os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for keyp, nm in ((False, '시험지'), (True, '정답해설')):
            hp = '%s/%s_%d.html' % (OUT, G, keyp); open(hp, 'w', encoding='utf-8').write(paper(keyp))
            pg.goto('file://' + hp); pg.wait_for_timeout(500)
            pg.pdf(path='%s/%s_시험말빈칸_%s.pdf' % (OUT, CFG['name'], nm), format='A4', print_background=True, display_header_footer=True, header_template='<div></div>',
                   footer_template='<div style="width:100%%;text-align:center;font-size:8pt">%s 시험 말 빈칸 · <span class="pageNumber"></span>/<span class="totalPages"></span></div>' % CFG['name'], margin={'top': '11mm', 'bottom': '13mm', 'left': '11mm', 'right': '11mm'})
        b.close()
    print('pdf ok')

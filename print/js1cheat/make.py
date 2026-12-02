# 중산고1 치팅 시트 A4 가로 앞뒤 1장 (24칸 = 쪽당 4×3) → out/중산고1_치팅시트_9월모고_YBM3과.pdf
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
JS2 = 'js2' in sys.argv
if JS2:
    from data2 import C
else:
    from data import C
SCH = '중산고2' if JS2 else '중산고1'
SRC = '2026 고2 9월 모의고사 19~42번 + 미래엔(김성연) 4과 본문' if JS2 else '2025 고1 9월 모의고사 18~42번 + YBM(김) 3과 본문'
TAG = '9월모고_미래엔4과' if JS2 else '9월모고_YBM3과'
BIG = 'big' in sys.argv
CORE = 'core' in sys.argv
BLANK = 'blank' in sys.argv or BIG
SC = 1.55 if BIG else 1.0
OUT = '/home/claude/work/js1cheat/'; os.makedirs(OUT, exist_ok=True)
TY = {'목적': '#2563eb', '심경': '#db2777', '주장': '#dc2626', '함축': '#7c3aed', '요지': '#ea580c', '주제': '#0891b2', '제목': '#0d9488', '불일치': '#65a30d',
      '어법': '#b45309', '어휘': '#9333ea', '빈칸': '#be123c', '무관': '#475569', '순서': '#1d4ed8', '삽입': '#0f766e', '요약': '#a16207', '안내문': '#0369a1', '장문': '#4338ca', '교과서': '#15803d'}
CSS = '''<style>
@page { size: A4 landscape; margin: 6mm 6mm 6mm 6mm }
* { box-sizing: border-box; margin: 0; padding: 0 }
body { font-family: 'Noto Sans KR', sans-serif; font-size: 6.55pt; line-height: 1.32; color: #111 }
.page { width: 285mm; height: 198mm; display: flex; flex-direction: column; page-break-after: always; overflow: hidden }
.page:last-child { page-break-after: auto }
.top { display: flex; justify-content: space-between; align-items: baseline; border-bottom: 1.6px solid #111; padding-bottom: 1mm; margin-bottom: 1.4mm }
.guide { font-size: 6.6pt; background: #fff7ed; border: 0.8px solid #f59e0b; border-radius: 1mm; padding: 0.6mm 1.6mm; margin-bottom: 1.2mm } .top b { font-size: 10pt; letter-spacing: -0.2px } .top span { font-size: 6.6pt; color: #444 }
.grid { flex: 1; min-height: 0; display: grid; grid-template-columns: repeat(4, 1fr); grid-template-rows: repeat(3, minmax(0, 1fr)); grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 1.4mm }
.cell { font-size: 6.55pt; border: 1px solid #333; border-radius: 1.2mm; padding: 1.1mm 1.4mm; overflow: hidden; display: flex; flex-direction: column; gap: 0.55mm }
.h { display: flex; align-items: center; gap: 1.2mm; border-bottom: 0.6px dashed #999; padding-bottom: 0.5mm }
.no { color: #fff; font-weight: 800; padding: 0.1mm 1.2mm; border-radius: 0.8mm; font-size: 1.16em; white-space: nowrap }
.ty { font-weight: 700; font-size: 0.98em; white-space: nowrap }
.ti { font-weight: 800; font-size: 1.13em; letter-spacing: -0.2px; line-height: 1.15 }
.sum { font-size: 1.1em; line-height: 1.3; border: 1.2px solid #111; border-radius: 0.8mm; padding: 0.5mm 1mm; background: #fffbea } .sum .x { color: #888; text-decoration: line-through; text-decoration-color: #be123c } .sum .o { font-weight: 700 } .sum .se { font-family: 'Noto Serif', serif; font-style: italic; font-size: 0.95em; color: #1e3a8a; line-height: 1.25 } .sum .o b { color: #be123c } .core { font-size: 1.05em; font-weight: 500; background: #f3f4f6; padding: 0.4mm 0.9mm; border-radius: 0.8mm }
.flow { display: flex; flex-wrap: wrap; align-items: center; gap: 0.35mm 0.5mm }
.nd { border: 0.7px solid #888; border-radius: 0.8mm; padding: 0 0.8mm; background: #fff; line-height: 1.28 }
.ar { color: #888; font-weight: 700; font-size: 0.92em }
.key { font-family: 'Noto Serif', serif; font-style: italic; font-size: 1em; border-left: 1.6px solid #111; padding-left: 1mm; line-height: 1.25 }
.row { display: flex; gap: 0.8mm } .lb { flex: none; font-weight: 800; font-size: 0.92em; color: #fff; background: #111; border-radius: 0.6mm; padding: 0 0.6mm; height: 2.7mm; line-height: 2.7mm; margin-top: 0.2mm }
.lb.a { background: #7c3aed } .lb.g { background: #b45309 } .lb.v { background: #0f766e } .lb.s { background: #be123c } .syn { font-family: 'Noto Serif', serif; font-style: italic } .syn .k { font-family: 'Noto Sans KR', sans-serif; font-style: normal; color: #555; font-size: 0.9em; margin-left: 0.5mm } .syn b { font-style: normal; font-family: 'Noto Sans KR', sans-serif }
.hn { font-weight: 700; color: #be123c } .us { color: #999; letter-spacing: 0.4px; font-weight: 400 } .q { color: #888 } .bk { display: inline-block; border-bottom: 0.7px solid #333; height: 3.2mm; vertical-align: bottom; margin: 0 0.3mm } .nd .bk { border: none } .gl { padding-left: 0; list-style: none } .gl li::before { content: '· ' }
.voc { color: #222 }
</style>'''
if CORE:
    CSS = CSS.replace('.cell { font-size: 6.55pt;', '.cell { font-size: 8.4pt; line-height: 1.38;')
    CSS = CSS.replace('</style>', '.kx { margin-top: auto; font-family: "Noto Serif", serif; font-style: italic; font-size: 0.8em; line-height: 1.3; color: #333; border-top: 0.6px dashed #aaa; padding-top: 0.6mm } .kx::before { content: "본문 핵심 문장 ▸ "; font-family: "Noto Sans KR", sans-serif; font-style: normal; font-weight: 700; color: #777; font-size: 0.9em } .nn { color: #888; font-weight: 700; margin-right: 0.6mm } .fe { display: block; padding-left: 2.4mm; font-family: "Noto Serif", serif; font-style: italic; font-size: 0.82em; color: #1e3a8a; line-height: 1.2 } .flow.v { flex-direction: column; align-items: flex-start; gap: 0.2mm } .flow.v .ar { line-height: 0.9; margin-left: 2mm } .flow.v .nd { border: none; padding: 0 } .sum { margin-bottom: 0.6mm } </style>')
if BIG:
    CSS = CSS.replace('@page { size: A4 landscape; margin: 6mm 6mm 6mm 6mm }', '@page { size: A4 portrait; margin: 8mm }')
    CSS = CSS.replace('.page { width: 285mm; height: 198mm;', '.page { width: 194mm; height: 281mm;')
    CSS = CSS.replace('grid-template-rows: repeat(3, minmax(0, 1fr)); grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 1.4mm', 'grid-template-rows: repeat(2, minmax(0, 1fr)); grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 3mm')
    CSS = CSS.replace('.cell { font-size: 6.55pt;', '.cell { font-size: 9.2pt; line-height: 1.55;')
    CSS = CSS.replace('</style>', '.memo { flex: 1; min-height: 12mm; border-top: 0.8px dashed #999; background: repeating-linear-gradient(transparent 0 6.4mm, #ccc 6.4mm 6.7mm); padding-top: 0.6mm; color: #888; font-size: 0.85em } </style>')
    CSS = CSS.replace('height: 3.2mm; vertical-align: bottom;', 'height: 5.2mm; vertical-align: bottom;')
    CSS = CSS.replace('.lb { flex: none; font-weight: 800; font-size: 0.92em; color: #fff; background: #111; border-radius: 0.6mm; padding: 0 0.6mm; height: 2.7mm; line-height: 2.7mm;', '.lb { flex: none; font-weight: 800; font-size: 0.92em; color: #fff; background: #111; border-radius: 0.6mm; padding: 0 0.8mm; height: 3.8mm; line-height: 3.8mm;')
    CSS = CSS.replace('.cell { ', '.cell { padding: 2.2mm 2.6mm !important; gap: 1.6mm !important; ', 1)
    CSS = CSS.replace('.top b { font-size: 10pt;', '.top b { font-size: 12pt;').replace('.guide { font-size: 6.6pt;', '.guide { font-size: 8pt;')
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;800&family=Noto+Serif:ital,wght@1,400&display=swap" rel="stylesheet">'
def bl(w): return '<span class="bk" style="min-width:%.1fmm"></span>' % (w * SC)
STOP = set('the a an and or but of to in on at for with by from that this these those which who whom whose what when where why how is are was were be been being it its their there they them you your our we us she her he his i my me than then as not no so such can could would should will may might must have has had do does did into about after before over under more most less very only also just'.split())
def hint(w):   # 첫 글자 + 밑줄(글자 수만큼)
    m = __import__('re').match(r'^([^A-Za-z]*)([A-Za-z][A-Za-z’\'-]*)(.*)$', w)
    if not m: return w
    pre, word, post = m.groups()
    return pre + '<span class="hn">' + word[0] + '<span class="us">' + '_' * min(len(word) - 1, 6) + '</span></span>' + post
def blankify(c):
    import copy, re as _re
    c = copy.deepcopy(c)
    plain = lambda t: _re.sub(r'<[^>]+>', '', t)
    # 핵심 한 줄: 굵은 낱말만 비움(나머지 문장이 길잡이)
    c['sum'] = (c['sum'][0], bl(42))
    c['en'] = ' '.join(c['en'].split()[:3]) + ' ' + bl(46)
    c['core'] = ''
    # 구조도: 2·4번째 칸은 앞머리(콜론 앞 or 첫 낱말)만 남기고 비움
    def fb(n):
        t = plain(n)
        if ':' in t: return t.split(':')[0] + ': ' + bl(16)
        return t.split()[0] + ' ' + bl(16)
    c['flow'] = [fb(n) if i in (1, 3) else n for i, n in enumerate(c['flow'])]
    # 핵심 문장: 긴 내용어 3개를 첫 글자 힌트로
    w = c['key'].split()
    if len(w) > 15: w = w[:15] + ['…']
    cand = sorted([i for i, x in enumerate(w) if len(_re.sub(r'[^A-Za-z]', '', x)) >= 5 and _re.sub(r'[^a-z]', '', x.lower()) not in STOP and not _re.sub(r'^[^A-Za-z]*', '', x)[:1].isupper()], key=lambda i: -len(_re.sub(r'[^A-Za-z]', '', w[i])))[:3]
    c['key'] = ' '.join(hint(x) if i in cand else x for i, x in enumerate(w))
    # 의미: 굵은 부분만 비움, 굵은 게 없으면 '=' 뒤 or 문장 뒤쪽 절반을 비움
    if '<b>' in c['abs']: c['abs'] = _re.sub(r'<b>(.*?)</b>', lambda m: bl(max(12, len(plain(m.group(1))) * 1.7)), c['abs'])
    else:
        t = plain(c['abs']); k = t.find('=') + 1 or t.find('(') or len(t) // 2
        c['abs'] = t[:k] + ' ' + bl(30)
    # 문법: 영어 구문만, 괄호 속 한글 설명은 (무슨 문법?) 칸
    c['gram'] = [_re.sub(r'\s*\(([^()]*[가-힣][^()]*)\)', lambda m: ' <span class="q">→ ' + bl(14) + '</span>', g) for g in c['gram'][:3]]
    c['voc'] = ' · '.join(_re.sub(r'^(.*?[A-Za-z)])\s+[^A-Za-z]*$', r'\1', x.strip()) for x in c['voc'].split('·')) + ' <span class="q">(뜻을 소리 내어 말해 보기)</span>'
    # 유의어: 첫 글자 힌트
    out = []
    for x in c['syn'].split('|'):
        h, r = x.split('≈'); out.append(h.strip() + ' ≈ ' + ' · '.join(hint(y.strip()) if ' ' not in y.strip() else hint(y.strip().split()[0]) + ' ' + ' '.join(y.strip().split()[1:]) for y in r.split('·')))
    c['syn'] = '|'.join(out)
    return c
from synk import K as SK
def synfmt(sy):
    out = []
    for x in sy.split('|'):
        h, r = [t.strip() for t in x.split('≈', 1)]
        hk = SK.get(__import__('re').sub(r'<[^>]+>', '', h), '')
        if BLANK:
            out.append('<b>%s</b><span class="k">%s</span> ≈ %s' % (h, hk, r))
        else:
            out.append('<b>%s</b><span class="k">%s</span> ≈ %s' % (h, hk, ' · '.join('%s<span class="k">%s</span>' % (y.strip(), SK.get(y.strip(), '')) for y in r.split('·'))))
    return ' &nbsp;|&nbsp; '.join(out)
MEMO = '<div class="memo"><span>✎ 이 지문을 내 말로 30초 설명 (한 줄 요약 → 흐름 → 결론)</span></div>'
try:
    FE = __import__('flowen2' if JS2 else 'flowen1').FE
except ModuleNotFoundError:
    FE = {}
def cell_core(c):
    col = TY[c['ty']]
    fe = FE.get(c['no'])
    if fe: assert len(fe) == len(c['flow']), (c['no'], len(fe), len(c['flow']))
    if fe:
        fl = ''.join('<span class="nd"><b class="nn">%s</b>%s<span class="fe">%s</span></span>' % ('①②③④⑤⑥⑦⑧'[i], n, fe[i]) for i, n in enumerate(c['flow']))
    else:
        fl = '<span class="ar">↓</span>'.join('<span class="nd">%s</span>' % n for n in c['flow'])
    return ('<div class="cell" style="border-top:2.4px solid %s"><div class="h"><span class="no" style="background:%s">%s</span><span class="ty" style="color:%s">%s</span><span class="ti">%s</span></div>'
            '<div class="sum"><span class="x">✕ %s</span><br><span class="o">◯ %s</span><div class="se">%s</div></div><div class="flow v">%s</div><div class="kx">%s</div></div>') % (
        col, col, c['no'], col, c['ty'], c['ti'], c['sum'][0], c['sum'][1], c['en'], fl, c['key'])
def cell(c):
    if CORE: return cell_core(c)
    import copy
    c = copy.deepcopy(c); c['gram'] = c['gram'][:3]; heads = [x.split('≈')[0].strip().lower() for x in c['syn'].split('|')]
    vv = [x.strip() for x in c['voc'].split('·') if x.strip().split()[0].lower() not in heads]
    c['voc'] = ' · '.join(vv[:3])
    if BLANK: c = blankify(c)
    col = TY[c['ty']]
    fl = '<span class="ar">→</span>'.join('<span class="nd">%s</span>' % n for n in c['flow'])
    return ('<div class="cell" style="border-top:2.2px solid %s"><div class="h"><span class="no" style="background:%s">%s</span><span class="ty" style="color:%s">%s</span><span class="ti">%s</span></div>'
            '<div class="sum"><span class="x">✕ %s</span> <span class="o">◯ %s</span><div class="se">%s</div></div><div class="flow">%s</div><div class="key">%s</div>'
            '<div class="row"><span class="lb a">의미</span><div>%s</div></div>'
            '<div class="row"><span class="lb g">문법</span><ul class="gl">%s</ul></div>'
            '<div class="row"><span class="lb v">어휘</span><div class="voc">%s</div></div>'
            '<div class="row"><span class="lb s">유의어</span><div class="syn">%s</div></div>%s</div>') % (
        col, col, c['no'], col, c['ty'], c['ti'], c['sum'][0], c['sum'][1], c['en'], fl, c['key'], c['abs'], ''.join('<li>%s</li>' % g for g in c['gram']), c['voc'], synfmt(c['syn']), MEMO if BIG else '')
GUIDE = ('<div class="guide"><b>한 줄(4칸)씩!</b> 완성본의 같은 줄 4칸 공부 → 완성본 덮고 이 줄 채우기 → 펼쳐서 빨간 펜으로 맞추기 → 다음 줄 &nbsp;|&nbsp; '
         '노란 칸 = ✕가 아니라 ◯ 딱 이것! / 빈 곳 = 구조도 단계 · 숨은 뜻 / <span class="hn">e<span class="us">____</span></span> = 첫 글자 힌트 / 문법 → 뒤 = 무슨 문법?</div>')
def page(cells, sub, n):
    FMT = '<div class="page"><div class="top"><b>' + SCH + ' 치팅 시트' + ((' STEP 1 핵심판' if FE else ' 핵심판') if CORE else '') + '%s %s</b><span>%s &nbsp;|&nbsp; ' + (('STEP 1 · 한 줄 요약(✕ 흔한 오해 → ◯ 딱 이것) + 흐름 + 본문 영어 표현으로 전체 그림 먼저 잡기' if FE else '한 줄 요약(✕ 흔한 오해 → ◯ 딱 이것) + 흐름만 · 시험 직전 5분용') if CORE else '한 줄 요약(✕ → ◯) → 구조도 → 핵심 문장 → 의미 · 문법 · 어휘 · 유의어') + ' &nbsp;|&nbsp; %d / 2</span></div>%s<div class="grid">%s</div></div>'
    return (FMT % (' (빈칸 · 직접 채우기)' if BLANK else '', sub, ('완성본과 칸 배치가 같아요 · 줄마다 공부 → 덮고 채우기 → 맞추기' if BLANK else SRC), n, GUIDE if BLANK else '', ''.join(cell(c) for c in cells)))
ROWS = [('① 9월 모고 18~21번', 0), ('② 9월 모고 22~26번', 4), ('③ 9월 모고 29~32번', 8), ('④ 9월 모고 33~36번', 12), ('⑤ 9월 모고 37~40번', 16), ('⑥ 41·42번 · YBM 3과', 20)]
def bigpage(sub, i, n):
    return ('<div class="page"><div class="top"><b>중산고1 치팅 시트 빈칸 (크게) %s</b><span>완성본 %s면 %d번째 줄과 같은 4칸 &nbsp;|&nbsp; %d / 6</span></div>%s<div class="grid">%s</div></div>' % (sub, '앞' if n <= 3 else '뒷', (n - 1) % 3 + 1, n, GUIDE, ''.join(cell(c) for c in C[i:i + 4])))
H = '<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>' + SCH + ' 치팅 시트</title>%s%s</head><body>%s%s</body></html>' % (FONTS, CSS, page(C[:12], '① 9월 모고 19~32번' if JS2 else '① 9월 모고 18~32번', 1), page(C[12:], '② 9월 모고 33~42번 · 미래엔 4과' if JS2 else '② 9월 모고 33~42번 · YBM 3과', 2))
if BIG: H = '<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>중산고1 치팅 시트 빈칸 크게</title>%s%s</head><body>%s</body></html>' % (FONTS, CSS, ''.join(bigpage(sub, i, k + 1) for k, (sub, i) in enumerate(ROWS)))
FN = SCH + ('cheat_core' if CORE else '') + ('cheat_big' if BIG else ('cheat_blank' if BLANK else 'cheat'))
open(OUT + FN + '.html', 'w').write(H)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 794, 'height': 1123} if BIG else {'width': 1123, 'height': 794})
    pg.goto('file://' + OUT + FN + '.html'); pg.wait_for_timeout(2000)
    # 칸마다 넘치면 글자를 조금씩 줄임(최소 5.7pt), 그래도 넘치면 경고
    sizes = pg.evaluate("""(()=>{const MINF=""" + ('6.4' if CORE else '7.4' if BIG else '5.2' if BLANK else '5.45') + """; return [...document.querySelectorAll('.cell')].map(c=>{let f=""" + ('8.4' if CORE else '9.2' if BIG else '6.55') + """; while(c.scrollHeight>c.clientHeight+0.5 && f>MINF){f-=0.05; c.style.fontSize=f+'pt';} return Math.round(f*100)/100})})()""")
    print('font', sizes)
    over = pg.evaluate("[...document.querySelectorAll('.cell')].map((c,i)=>[i, c.scrollHeight - c.clientHeight]).filter(x=>x[1]>1)")
    print('overflow', over)
    pg.pdf(path=OUT + SCH + (('_치팅시트_STEP1_핵심판_' if FE else '_치팅시트_핵심판_') if CORE else '_치팅시트_빈칸크게_세로_' if BIG else '_치팅시트_빈칸_' if BLANK else '_치팅시트_') + TAG + '.pdf', prefer_css_page_size=True, print_background=True)
    b.close()

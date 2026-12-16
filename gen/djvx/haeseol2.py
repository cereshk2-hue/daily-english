# 12/16 대진고2 최종 예상 1·2회 해설지(선지별 이유 포함)(2단 · 어휘 뜻 포함) — 친절한 해설지가 너무 길다는 피드백
import html, re, importlib, sys, json, os
sys.path.insert(0, '/home/claude/srcrepo/gen/djvx'); sys.path.append('/home/claude/srcrepo/gen/djfin')
from xcommon import C
import vocab
from playwright.sync_api import sync_playwright
E = lambda s: html.escape(s, quote=False)
plain = lambda s: re.sub(r'<[^>]+>', ' ', s)
# 어휘 프린트: 표제어·유의어 → 표제어 뜻 / 반의어 → '반의어(표제어 뜻의 반대)'
VM = {}
for v in vocab.ALL:
    m = re.sub(r'\s+', ' ', v['mean']).strip()
    VM.setdefault(v['w'].lower(), (v['w'], m, ''))
    for s in v['syn']: VM.setdefault(s.lower(), (s, m, v['w']))
for v in vocab.ALL:
    for a in v['ant']: VM.setdefault(a.lower(), (a, '↔ ' + re.sub(r'\s+', ' ', v['mean']).strip() + '의 반대', v['w']))
KEYS = sorted(VM, key=len, reverse=True)
def find_vocab(text):
    t = ' ' + re.sub(r'[^a-z\- ]', ' ', plain(text).lower()) + ' '
    got = []
    for k in KEYS:
        if len(k) < 4: continue
        pat = r'(?<![a-z])' + re.escape(k) + r'(?:s|es|d|ed|ing|ly)?(?![a-z])'
        if re.search(pat, t):
            if not any(k in g for g in got): got.append(k)
    return got
# 시험에 자주 헷갈리는 비(非)프린트 낱말 뜻(직접 정리)
EXTRA = {'disregarded': '무시된', 'scrutinized': '꼼꼼히 조사된', 'inclination': '선호', 'crown': '우승시키다', 'effortless': '쉬운', 'demanding': '힘든', 'intricate': '복잡한',
 'fostering': '기르는', 'stifling': '억누르는', 'forfeit': '잃다', 'retain': '유지하다', 'faultless': '완벽한', 'defective': '결함 있는', 'diverge': '어긋나다', 'harmonize': '조화되다',
 'correspond': '일치하다', 'undermining': '약화시키는', 'immune': '영향받지 않는', 'fiercer': '더 격렬한', 'milder': '더 약한', 'engender': '낳다', 'curtailed': '줄어든', 'prolonged': '연장된',
 'incorporates': '포함하다', 'excludes': '제외하다', 'signifies': '나타내다', 'adjacent': '인접한', 'remote': '먼', 'priceless': '매우 귀중한', 'worthless': '가치 없는', 'arises': '생기다',
 'vanishes': '사라지다', 'gaze': '응시', 'glance': '흘끗 봄', 'fluctuates': '변동하다', 'inability': '할 수 없음', 'defeats': '이기다', 'unaffected': '영향받지 않는', 'undermine': '약화시키다',
 'innocuous': '무해한', 'lethal': '치명적인', 'eradication': '박멸', 'inventive': '창의적인', 'passively': '수동적으로', 'actively': '능동적으로', 'confined': '국한된', 'costly': '값비싼',
 'evident': '분명한', 'optimal': '최적의', 'render': '~하게 만들다', 'renders': '~하게 만들다', 'wasteful': '낭비하는', 'impeccable': '흠잡을 데 없는', 'drawback': '단점', 'aggregate': '총계의'}
def vocab_line(x, ans_txt):
    words = find_vocab(x.get('body', '') + ' ' + ' '.join(x['opts']) + ' ' + x['ex'].split('\n')[-1])
    out = []; seen = set()
    for k in words:
        w, m, head = VM[k]
        if w.lower() in seen: continue
        seen.add(w.lower()); out.append('<b>%s</b> %s' % (E(w), E(m)))
    for k, m in EXTRA.items():
        if k in plain(x.get('body', '') + ' ' + ' '.join(x['opts'])).lower() and k not in seen and not any(k.startswith(s) for s in seen):
            seen.add(k); out.append('<b>%s</b> %s' % (k, m))
    return ' · '.join(out[:9])
CSS = '''<style>@page{size:A4;margin:9mm 9mm 10mm;@bottom-center{content:counter(page) ' / ' counter(pages);font-size:8pt}}*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Noto Sans KR',sans-serif;font-size:8.8pt;color:#111;line-height:1.42}
h1{font-size:14pt;text-align:center;font-weight:800}.sub{text-align:center;color:#475569;font-size:8.6pt;margin:.5mm 0 2mm}
table.key{border-collapse:collapse;width:100%;margin:1mm 0 2.5mm}table.key td,table.key th{border:1px solid #888;text-align:center;padding:.6mm;font-size:9.4pt}table.key th{background:#f1f5f9}
.cols{columns:2;column-gap:5mm;column-rule:1px solid #ddd}.it{break-inside:avoid;margin-bottom:2.2mm;padding-bottom:1.6mm;border-bottom:1px dashed #ddd}
.n{display:inline-block;background:#1e293b;color:#fff;font-weight:800;border-radius:.8mm;padding:0 1.5mm;margin-right:1mm}.a{color:#ea580c;font-weight:800;margin-right:1mm}.s{color:#64748b;font-size:8pt}
.w{color:#1e3a8a;font-size:8.5pt;margin-top:.4mm}.w b{font-family:'Noto Serif',serif;color:#111}
.k{margin-top:.3mm}.o{padding-left:2.5mm;font-size:8.4pt;color:#333}.ok{color:#c2410c;font-weight:700}.pt{font-size:8.3pt;color:#475569}.an{font-family:'Noto Serif',serif;font-weight:700}
h2{font-size:11pt;border-left:4px solid #1e293b;padding-left:2mm;margin:1mm 0 2mm;column-span:all}
</style>'''
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;800&family=Noto+Serif:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet">'
OUT = '/home/claude/work/djvx/'
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    JOBS = [(1, 'set4', '최종 예상 1회', '대진고2_기말_최종예상_1회_해설지.pdf'), (2, 'set5', '최종 예상 2회', '대진고2_기말_최종예상_2회_해설지.pdf'), (3, 'set6', '약점 보완 (1회 오답 유사)', '대진고2_기말_약점보완_해설지.pdf'), (4, 'set7', '최종 예상 3회', '대진고2_기말_최종예상_3회_해설지.pdf')]
    if len(sys.argv) > 1: JOBS = [j for j in JOBS if j[1] in sys.argv[1:]]
    for n, mod, ttl, fn in JOBS:
        I = importlib.import_module(mod).I
        mcs = [x for x in I if x['t'] == 'mc']; ws = [x for x in I if x['t'] == 'write']
        # 묶음 지문(group) 본문을 그 뒤 문항에 붙여 어휘를 찾게
        last = ''; mc_ctx = []
        for x in I:
            if x['t'] == 'group': last = x['body']
            elif x['t'] == 'mc': mc_ctx.append(x['body'] or last)
        key = '<table class="key"><tr><th>번호</th>%s</tr><tr><th>정답</th>%s</tr><tr><th>번호</th>%s</tr><tr><th>정답</th>%s</tr></table>' % (
            ''.join('<td>%d</td>' % (i + 1) for i in range(10)), ''.join('<td><b>%s</b></td>' % C[x['ans']] for x in mcs[:10]),
            ''.join('<td>%d</td>' % (i + 11) for i in range(10)), ''.join('<td><b>%s</b></td>' % C[x['ans']] for x in mcs[10:]))
        its = ''
        for k, x in enumerate(mcs):
            y = dict(x); y['body'] = mc_ctx[k]
            vl = vocab_line(y, '')
            body = ''
            for l in x['ex'].split('\n'):
                l = l.strip()
                if not l: continue
                if l.startswith('핵심'): body += '<div class="k"><b>핵심</b> %s</div>' % E(l.replace('핵심 ▶ ', ''))
                elif l.startswith('포인트'): body += '<div class="pt"><b>포인트</b> %s</div>' % E(l.replace('포인트 ▶ ', ''))
                elif '정답' in l[:8]: body += '<div class="o ok">%s</div>' % E(l.replace('← 정답 · ', '정답 '))
                else: body += '<div class="o">%s</div>' % E(l)
            its += '<div class="it"><span class="n">%d</span><span class="a">%s</span><span class="s">%s</span>%s%s</div>' % (k + 1, C[x['ans']], E(x['src']), body, '<div class="w">어휘 %s</div>' % vl if vl else '')
        wi = ''
        for w, x in enumerate(ws):
            first = x['ex'].split('\n')
            pt = '<br>'.join(E(l.replace('핵심 ▶ ','').replace('포인트 ▶ ','포인트: ').strip()) for l in first if l.strip())
            vl = vocab_line({'body': x['body'] + x.get('cond', ''), 'opts': [], 'ex': x['ex']}, '')
            wi += '<div class="it"><span class="n">논술 %d</span><span class="s">%s</span><br><span class="an">%s</span><br>%s%s</div>' % (w + 1, E(x['src']), E(x['model']), pt, '<div class="w">어휘 %s</div>' % vl if vl else '')
        doc = ('<!doctype html><html><head><meta charset="utf-8">' + FONTS + CSS + '</head><body><h1>대진고2 기말 최종 예상 %d회 · 해설</h1><div class="sub">정답 · 핵심 · 선지별 정답/오답 이유 · 어휘 뜻(학교 어휘 프린트 유의어·반의어)</div>' % n
               + key + '<div class="cols"><h2>선택형</h2>' + its + '<h2>논술형</h2>' + wi + '</div></body></html>')
        hp = OUT + '해설s%d.html' % n; open(hp, 'w', encoding='utf-8').write(doc)
        pg.goto('file://' + hp); pg.wait_for_timeout(1500)
        pg.pdf(path=OUT + fn, prefer_css_page_size=True, print_background=True)
    b.close()
import pypdf
for f in ('대진고2_기말_최종예상_1회_해설지.pdf', '대진고2_기말_최종예상_2회_해설지.pdf', '대진고2_기말_약점보완_해설지.pdf', '대진고2_기말_최종예상_3회_해설지.pdf'):
    if os.path.exists(OUT + f): print(f, len(pypdf.PdfReader(OUT + f).pages))

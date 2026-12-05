# 12/5 중산고1 시험 세계관 '원문판' — 중1 원문판(print/m1wv·m2wv)과 같은 모양: 원문 한 줄 + 작은 해석, 노랑(문법)·초록(어휘)·핵심 문장 표시, 빨간 콕
# 범위: 2025 고1 9월 18~24·26·29~42 + YBM(김) 3과 ❶~❺. 영어·해석 = 앱 데이터(h1-mock-2509.js) 그대로.
# 표시 재료 = 이미 만든 세계관: STEP1 data.py(유형·제목·한 줄 핵심·핵심 문장·abs) · STEP2 gramw1.py(꼭 알아야 할 문장 <u>·어휘) · STEP3 topw1.py(조심!·유의어)
import json, subprocess, html, re, sys, os
sys.path.insert(0, '/home/claude/srcrepo/print/js1cheat')
import data, gramw1, topw1
PK = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('/home/claude/proj/data/h1-mock-2509.js');process.stdout.write(JSON.stringify(window.PKG.days))"]))
DAY = {d['id']: d['passage'] for d in PK}
NUM = {'18': ('d1', 1, 11), '19': ('d1', 13, 22), '20': ('d1', 24, 30), '21': ('d2', 1, 11), '22': ('d2', 13, 24), '23': ('d3', 1, 5), '24': ('d3', 7, 14), '26': ('d4', 1, 8),
       '29': ('d4', 10, 18), '30': ('d5', 1, 7), '31': ('d5', 9, 16), '32': ('q32', 1, 8), '33': ('q33', 1, 7), '34': ('q34', 1, 8), '35': ('q35', 1, 6), '36': ('q36', 1, 10),
       '37': ('q37', 1, 12), '38': ('q38', 1, 8), '39': ('q39', 1, 8), '40': ('q40', 1, 9), '41·42': ('q41', 1, 14), '3과 ❶❷': ('y1', 1, 17), '3과 ❸': ('y2', 0, 14), '3과 ❹❺': ('y3', 0, 14)}
E = lambda s: html.escape(s, quote=False)
nz = lambda s: s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')
plain = lambda s: re.sub(r'<[^>]+>', '', s)
LOG = []
def lines_of(no):
    d, a, b = NUM[no]
    return [r for r in DAY[d][a:b + 1] if r[0] != '#']
def find_line(ls, frag_src):
    frs = [nz(plain(f)).strip(' .') for f in re.split(r'\.\.\.|…', frag_src)]
    frs = sorted([f for f in frs if len(f) >= 8], key=len, reverse=True)
    for f in frs:
        f = f.lower(); tries = [f, ' '.join(f.split()[2:]), ' '.join(f.split()[2:9])]
        for g in tries:
            if len(g) < 12: continue
            for i, r in enumerate(ls):
                if g.strip(' .,"') in nz(r[1]).lower(): return i
    return -1
def card(c):
    no = c['no']; ls = lines_of(no); spans = {i: [] for i in range(len(ls))}
    def add(i, word, cls, ci=True):
        t = nz(ls[i][1]); w = nz(word); m = None
        pats = [re.escape(w)]
        if cls == 'v' and ' ' not in w:   # 어휘는 어형 변화도 찾기(limits·glanced·expanded·tends)
            stem = w[:-1] if w.endswith('e') else w[:-1] + 'i' if w.endswith('y') else w
            pats.append(re.escape(w) + r'(?:s|es|d|ed|ing)'); pats.append(re.escape(stem) + r'(?:es|ed|ing|ied|ies|e)'); pats.append(re.escape(w) + w[-1] + r'(?:ed|ing)')
        elif cls == 'v':
            pts = w.split(); pats.append(re.escape(pts[0]) + r'(?:s|es|d|ed|ing)?' + ''.join(r'\s+' + re.escape(x) for x in pts[1:]))
        for pt in pats:
            m = re.search(r'(?<![A-Za-z])' + pt + r'(?![A-Za-z])', t, 0 if not ci else re.I)
            if m: break
        if not m: return False
        a, b = m.span()
        if any(not (b <= x or a >= y) for x, y, _ in spans[i]): return True
        spans[i].append((a, b, cls)); return True
    # 핵심 문장
    key = nz(plain(c['key'])).strip()
    ki = find_line(ls, key)
    if ki < 0: LOG.append((no, '핵심 문장 못 찾음', key[:50]))
    # 문법 포인트(STEP 2 꼭 알아야 할 문장의 <u>)
    for s in gramw1.G[no]['s']:
        i = find_line(ls, s[1])
        if i < 0: LOG.append((no, '문법 문장 못 찾음', plain(s[1])[:50])); continue
        for u in re.findall(r'<u>(.*?)</u>', s[1]):
            if not add(i, plain(u), 'g', ci=False): LOG.append((no, '문법 표시 못 함', u))
    # 어휘(STEP 2 헷갈리는 어휘 + STEP 3 유의어의 본문 낱말)
    vw = [v[0] for v in gramw1.G[no]['v']] + [x[0] for x in topw1.T.get(no, {}).get('sy', [])]
    vw = [re.sub(r'\s*\(.*?\)', '', x).strip() for w0 in vw for x in w0.split('/')]
    for w in dict.fromkeys(vw):
        ok = False
        for i in range(len(ls)):
            if add(i, w, 'v'): ok = True; break
        if not ok: LOG.append((no, '어휘 못 찾음', w))
    out = []
    for i, r in enumerate(ls):
        t = nz(r[1]); h, last = '', 0
        for a, b, cls in sorted(spans[i]):
            h += E(t[last:a]) + '<b class="%s">%s</b>' % (cls, E(t[a:b])); last = b
        h += E(t[last:])
        if re.fullmatch(r'[❶-❿]', t.strip()): out.append('<div class="mk">%s</div>' % t.strip()); continue
        sp = '<span class="sp">%s</span>' % E(r[0]) if r[0] else ''
        out.append('<div class="ln%s">%s<div><div class="en">%s</div><div class="ko">%s</div></div></div>' % (' key' if i == ki else '', sp, h, E(r[2] if len(r) > 2 else '')))
    T3 = topw1.T.get(no, {})
    kok = ['<div class="kok"><span>콕</span><div>%s</div></div>' % c['abs']]
    if T3.get('c'): kok.append('<div class="kok"><span>조심</span><div>%s</div></div>' % T3['c'][0])
    title = ('YBM %s' % no) if '과' in no else ('9월 %s번' % no)
    return ('<div class="box"><div class="bt"><b>%s</b> <i>%s</i> %s</div><div class="core">한 줄로 ▶ %s</div>%s%s</div>'
            % (title, c['ty'], c['ti'], c['core'], ''.join(out), ''.join(kok)))
CSS = '''<style>
@page { size: A4 portrait; margin: 9mm 9mm 11mm; @bottom-center { content: counter(page) ' / ' counter(pages); font-size: 7.5pt; color: #666 } }
* { box-sizing: border-box; margin: 0; padding: 0 }
body { font-family: 'Noto Sans CJK KR', 'Noto Sans KR', sans-serif; color: #111 }
.hd { display: flex; justify-content: space-between; align-items: baseline; border-bottom: 2px solid #111; padding-bottom: 1mm; margin-bottom: 1.6mm } .hd b { font-size: 14pt } .hd span { font-size: 8pt; color: #555 }
.guide { font-size: 8.2pt; background: #fff7ed; border: 0.8px solid #f59e0b; border-radius: 1mm; padding: 1mm 2mm; margin-bottom: 2mm; line-height: 1.45 }
.cols { column-count: 2; column-gap: 5mm; column-rule: 0.5px solid #ccc }
.box { border: 1.1px solid #333; border-radius: 1.4mm; padding: 1.6mm 2.2mm; margin-bottom: 3mm; break-inside: auto }
.bt { font-size: 10.5pt; font-weight: 800; color: #1d4ed8; border-bottom: 0.6px dashed #999; padding-bottom: 0.6mm; margin-bottom: 0.8mm; break-after: avoid } .bt i { font-style: normal; font-size: 8pt; background: #1d4ed8; color: #fff; border-radius: 0.6mm; padding: 0 1mm; margin: 0 0.6mm }
.core { font-size: 8.6pt; background: #eff6ff; border-radius: 1mm; padding: 0.6mm 1.4mm; margin-bottom: 1mm; break-after: avoid; line-height: 1.4 }
.ln { display: flex; gap: 1.2mm; margin: 0.9mm 0; break-inside: avoid } .sp { flex: none; font-weight: 800; font-size: 8.4pt }
.en { font-family: 'Noto Serif', 'Noto Serif CJK KR', serif; font-size: 9.6pt; line-height: 1.32 } .ko { font-size: 7.4pt; color: #6b7280; line-height: 1.3 }
.ln.key .en { text-decoration: underline 2px #f59e0b; text-underline-offset: 2.5px; font-weight: 700 } .ln.key { background: #fffbeb; border-left: 2.4px solid #f59e0b; padding-left: 1.2mm }
b.g { background: #fde68a; font-weight: 700 } b.v { background: #d1fae5; font-weight: 700 }
.mk { font-weight: 800; color: #0f766e; font-size: 9pt; margin-top: 1mm }
.kok { font-size: 8.4pt; line-height: 1.42; margin-top: 1.1mm; display: flex; gap: 1.2mm; break-inside: avoid } .kok span { flex: none; background: #be123c; color: #fff; font-weight: 800; border-radius: 0.6mm; padding: 0 1mm; height: 4mm; line-height: 4mm; font-size: 7.6pt; margin-top: 0.3mm }
.kok + .kok span { background: #6b21a8 }
</style>'''
ONLY = 'ybm' in sys.argv   # 12/5 선생님: "본문만" → YBM 3과 교과서 본문만
cards = ''.join(card(c) for c in data.C if (not ONLY or '과' in c['no']))
HD = ('<div class="hd"><b>중산고1 시험 세계관 · 원문판 (교과서 본문)</b><span>YBM(김) 3과 Katherine Johnson 본문 ❶~❺</span></div>' if ONLY else '<div class="hd"><b>중산고1 시험 세계관 · 원문판</b><span>2025 고1 9월 모의고사 18~24·26·29~42번 + YBM(김) 3과 본문 ❶~❺ · 24지문</span></div>')
doc = ('<!doctype html><html><head><meta charset="utf-8">' + CSS + '</head><body>' + HD +
       '<div class="guide">읽는 법 ▶ 지문마다 <b>한 줄로</b>(무슨 글인지) 먼저 → 원문을 읽다가 막히면 바로 아래 작은 해석 → '
       '<b style="background:#fffbeb;border-left:2px solid #f59e0b;padding:0 1mm">밑줄 친 문장 = 핵심 문장</b>(주제·정답 근거) · '
       '<b class="g" style="background:#fde68a">노랑 = 시험에 나오는 문법</b> · <b style="background:#d1fae5">초록 = 헷갈리는 어휘</b> · '
       '<span style="background:#be123c;color:#fff;padding:0 1mm;border-radius:0.6mm">콕</span> = 이 글의 포인트 · <span style="background:#6b21a8;color:#fff;padding:0 1mm;border-radius:0.6mm">조심</span> = 오답 함정</div>'
       '<div class="cols">' + cards + '</div></body></html>')
os.makedirs('/home/claude/out/js1wv', exist_ok=True)
hp = '/home/claude/out/js1wv/js1wv%s.html' % ('_ybm' if ONLY else ''); open(hp, 'w', encoding='utf-8').write(doc)
for l in LOG: print('LOG', l)
if 'pdf' in sys.argv:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(); pg.goto('file://' + hp); pg.wait_for_timeout(800)
        pg.pdf(path='/home/claude/out/js1wv/' + ('중산고1_시험세계관_원문판_YBM3과_교과서본문.pdf' if ONLY else '중산고1_시험세계관_원문판_9월모고_YBM3과.pdf'), prefer_css_page_size=True, print_background=True); b.close()
    print('pdf ok')

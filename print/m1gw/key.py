# 12/1 중산중1 문법 영작 워크시트 — 수업용 컬러 해설지 (ws.py의 T를 그대로 씀)
import re, html
from ws import T, DX
E_ = lambda s: html.escape(s, quote=False)
COL = ['#2563eb', '#0d9488', '#7c3aed', '#db2777', '#ea580c', '#16a34a']
PAT = [  # 주제별 문법 부분 강조
 r"\b(?:more \w+|\w+(?:er|ier)|better|worse|less) than\b|\bthe (?:most \w+|\w+(?:est|iest)|best|worst)\b|\b\w+er and \w+er\b|\bolder\b|\btaller\b|\bfaster\b|\bsmarter\b",
 r"\b(?:There|there) (?:is|are|was|were|isn't|aren't|wasn't|weren't)\b|\b(?:Is|Are|Was|Were) there\b",
 r"\b[Tt]o (?!(?:the|a|an|my|your|his|her|their|our|me|you|him|them|us|everyone|school|bed|space|Paris|6)\b)\w+\b",
 r"\bthat\b|\(that\)",
 r"\b[Tt]o (?!(?:the|a|an|my|your|his|her|their|our|me|you|him|them|us|everyone|school|bed|space|Paris|6)\b)\w+\b",
 r"\b(?:When|when|Before|before|After|after)\b(?= \w)",
]
NOTE = [  # C 문항 해설 (주제별 순서대로)
 ['than이 있으면 비교급 → the fastest ✘ faster ⭕', 'in town(범위) → 최상급 · 3음절 expensive → the most expensive', 'smart는 1음절 → smarter (more와 -er를 같이 쓰면 ✘)', '나이 비교 older / 셋 중 최상급 the tallest · the shortest of the three', '두 명 비교 taller than / 넷 중 the shortest of the four'],
 ['주어 old computers(복수) → Are there', 'cheese는 셀 수 없음 → isn\'t (much와 함께)', '주어 two cats(복수) → are', 'Is there ~? → Yes, there is.', '단수(a park, a lake) is / 복수(flowers) are'],
 ['love + to부정사(목적어)', 'decide + to부정사 (staying ✘)', 'to부정사 주어는 단수 → is', 'plan / hope / want + to부정사', 'to부정사 주어 + 단수 동사 is'],
 ['think 뒤 that + 주어 + 동사', 'believe 뒤 that절 (의문문 그대로)', 'that절 주어 her children(복수) → are', 'want는 that절 ✘ → want to + 동사원형', 'hope (that) + 주어 + will'],
 ['Why? → 목적의 to부정사로 답하기', 'To stay healthy가 앞에 오면 콤마, 뒤에 와도 정답', '목적: ~하기 위해 → to see', '목적: ~하기 위해 → to take', '목적의 to부정사 (catch / get / go)'],
 ['had breakfast(먼저) → After I had breakfast', '시간의 부사절은 미래도 현재시제 → Before I go', '시간의 부사절 → After school is over', 'when(~할 때) / Before(~하기 전에, 앞이면 콤마) / after(~한 후에)', '시간의 부사절 현재시제 → it stops raining'],
]
def hl(s, i):
    s = E_(s)
    return re.sub(PAT[i], lambda m: '<mark>%s</mark>' % m.group(0), s)
def ansfmt(a, i):
    a = hl(a, i)
    a = re.sub(r'\((\d)\) ', lambda m: '<br><span class="sn">(%s)</span> ' % m.group(1), a) if a.startswith('(1)') else a
    if a.startswith('<br>'): a = a[4:]
    a = re.sub(r'(A: |B: )', lambda m: ('<br>' if m.group(1) == 'B: ' else '') + '<span class="sp">%s</span>' % m.group(1)[0], a)
    return a.replace('(= ', '<span class="alt">(= ').replace('.)', '.)</span>') if '(= ' in a else a
out = []
for i, (no, ti, src, core, A, B, C) in enumerate(T):
    c = COL[i]
    s = '<section style="--c:%s"><h2><span class="no">%s</span>%s <small>%s</small></h2>' % (c, no, ti, src)
    s += '<div class="core">%s</div>' % ''.join('<p>%s</p>' % x for x in core)
    for lab, items, tag in (('A', A, '프린트 예문'), ('B', B, '본문 문장')):
        s += '<h3><span class="tag">%s</span>%s</h3><table>' % (lab, tag)
        for k, (ko, hint, ans) in enumerate(items):
            s += '<tr><td class="n">%d</td><td class="k">%s</td><td class="a">%s</td></tr>' % (k + 1, ko, ansfmt(ans, i))
        s += '</table>'
    s += '<h3><span class="tag">C</span>서술형 실전</h3><table>'
    for k, (ins, prob, ans) in enumerate(C):
        p = re.sub(r'<u>(.*?)</u>', r'<s>\1</s>', prob)
        s += '<tr><td class="n">%d</td><td class="k"><span class="ins">%s</span><div class="pr">%s</div></td><td class="a">%s<div class="pt">💡 %s</div></td></tr>' % (k + 1, re.sub('<span class="tb">', '<span class="tb">', ins), p, ansfmt(ans, i), NOTE[i][k])
    s += '</table></section>'
    out.append(s)
CSS = '''<style>
@page { size: A4; margin: 11mm 12mm 13mm }
body { font-family: 'Noto Sans KR', sans-serif; font-size: 9.6pt; color: #1f2937; margin: 0; line-height: 1.45 }
.top { background: linear-gradient(90deg,#1e3a8a,#2563eb); color: #fff; border-radius: 8px; padding: 9px 14px; margin-bottom: 10px }
.top h1 { margin: 0; font-size: 15pt } .top p { margin: 2px 0 0; font-size: 9pt; opacity: .9 }
.leg { font-size: 8.6pt; margin: 0 0 8px; color: #374151 } .leg mark { padding: 0 3px }
section { margin-bottom: 14px } h2, h3 { break-after: avoid }
h2 { margin: 0 0 6px; font-size: 13.5pt; color: var(--c); border-bottom: 3px solid var(--c); padding-bottom: 3px }
h2 .no { display: inline-block; background: var(--c); color: #fff; border-radius: 50%; width: 1.5em; height: 1.5em; line-height: 1.5em; text-align: center; margin-right: 7px; font-size: 11pt }
h2 small { color: #6b7280; font-size: 9pt; font-weight: 500; margin-left: 6px }
.core { border-left: 5px solid var(--c); background: color-mix(in srgb, var(--c) 8%, white); padding: 6px 10px; border-radius: 0 6px 6px 0; margin-bottom: 6px; font-size: 9.1pt }
.core p { margin: 1px 0 }
h3 { font-size: 10.5pt; margin: 9px 0 3px; color: #111; break-after: avoid }
.tag { display: inline-block; background: var(--c); color: #fff; border-radius: 4px; padding: 0 7px; margin-right: 6px; font-size: 9pt }
table { width: 100%; border-collapse: collapse } tr { break-inside: avoid }
td { border-bottom: 1px solid #e5e7eb; padding: 4px 5px; vertical-align: top }
tr:nth-child(even) td { background: #fafafa }
td.n { width: 1.6em; color: var(--c); font-weight: 700; text-align: right }
td.k { width: 41%; color: #374151 }
td.a { font-family: 'Noto Sans', 'Noto Sans KR', sans-serif; color: #0f172a; font-weight: 600; font-size: 10pt }
mark { background: color-mix(in srgb, var(--c) 18%, white); color: var(--c); border-radius: 3px; padding: 0 2px; font-weight: 700 }
.ins { font-size: 8.4pt; color: #6b7280 } .pr { font-family: 'Noto Serif', 'Noto Sans KR', serif; color: #111; margin-top: 1px }
.pr s { color: #dc2626; text-decoration-thickness: 2px }
.tb { display: inline-block; border: 1px solid #cbd5e1; border-radius: 3px; padding: 0 5px; font-size: 8.4pt; margin-top: 2px }
.pt { margin-top: 3px; font-family: 'Noto Sans KR', sans-serif; font-weight: 500; font-size: 8.6pt; color: #b45309; background: #fffbeb; border-radius: 4px; padding: 2px 6px }
.sn { color: var(--c); font-weight: 700 } .sp { display: inline-block; background: #e5e7eb; border-radius: 3px; padding: 0 4px; margin-right: 3px; font-size: 8.4pt }
.alt { color: #6b7280; font-weight: 500; font-size: 8.8pt }
</style>'''
HTML = ('<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>문법 영작 해설지</title><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700&family=Noto+Sans:wght@400;600;700&family=Noto+Serif:wght@400&display=swap" rel="stylesheet">' + CSS +
        '</head><body><div class="top"><h1>중산중1 5·6·7과 문법 영작 — 수업용 해설지</h1><p>학교 프린트 No.14 · No.9 · No.3 &nbsp;|&nbsp; 워크시트 문항 번호 그대로</p></div>'
        '<p class="leg"><mark style="--c:#2563eb">색칠한 부분</mark> = 그 단원의 핵심 문법 &nbsp;·&nbsp; <s style="color:#dc2626">빨간 취소선</s> = 고쳐야 할 곳 &nbsp;·&nbsp; 💡 = 서술형 포인트 &nbsp;·&nbsp; (that), 축약형은 써도 되고 안 써도 돼요</p>'
        + ''.join(out) + '</body></html>')
out2 = []
for i, (no, ti, src, core, A, B, C) in enumerate(T):
    c = COL[i]
    s2 = '<section style="--c:%s"><h2><span class="no">%s</span>%s <small>%s · 2차</small></h2><div class="core">%s</div><table>' % (c, no, ti, src, ''.join('<p>%s</p>' % x for x in core))
    for k, (en, ko, hint) in enumerate(DX[i]):
        s2 += '<tr><td class="n">%d</td><td class="k">%s</td><td class="a">%s</td></tr>' % (k + 1, ko, ansfmt(en, i))
    out2.append(s2 + '</table></section>')
HTML2 = HTML.split('<div class="top">')[0] + ('<div class="top"><h1>중산중1 5·6·7과 문법 영작 2차 — 수업용 해설지</h1><p>1차에 없던 프린트 문장 전부 · 워크시트 2차 번호 그대로</p></div>'
        '<p class="leg"><mark style="--c:#2563eb">색칠한 부분</mark> = 그 단원의 핵심 문법 &nbsp;·&nbsp; 괄호 속 (that = 지시대명사) 같은 표시는 접속사와 구별하는 문장</p>' + ''.join(out2) + '</body></html>')
if __name__ == '__main__':
    open('/home/claude/work/m1gw/key.html', 'w').write(HTML)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(); pg.goto('file:///home/claude/work/m1gw/key.html'); pg.wait_for_timeout(1200)
        pg.pdf(path='/home/claude/work/m1gw/중산중1_5-7과_문법영작_해설지.pdf', format='A4', print_background=True, prefer_css_page_size=True, display_header_footer=True,
               header_template='<div></div>', footer_template='<div style="width:100%;text-align:center;font-size:8pt;font-family:sans-serif;color:#666">문법 영작 해설지 · <span class="pageNumber"></span>/<span class="totalPages"></span></div>',
               margin={'top': '11mm', 'bottom': '13mm', 'left': '12mm', 'right': '12mm'})
        open('/home/claude/work/m1gw/key2.html', 'w').write(HTML2); pg.goto('file:///home/claude/work/m1gw/key2.html'); pg.wait_for_timeout(1200)
        pg.pdf(path='/home/claude/work/m1gw/중산중1_5-7과_문법영작_해설지_2차.pdf', format='A4', print_background=True, prefer_css_page_size=True, display_header_footer=True,
               header_template='<div></div>', footer_template='<div style="width:100%;text-align:center;font-size:8pt;font-family:sans-serif;color:#666">문법 영작 2차 해설지 · <span class="pageNumber"></span>/<span class="totalPages"></span></div>',
               margin={'top': '11mm', 'bottom': '13mm', 'left': '12mm', 'right': '12mm'})
        b.close()

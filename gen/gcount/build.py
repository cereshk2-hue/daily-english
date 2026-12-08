# 12/5 중산중1·중산중2·심학중1·발산중2 [난이도 상] 틀린 문장 개수 찾기 20문항 × 2회 → 앱 OMR + 시험지·정답해설 PDF
# 사용: python3 build.py 1|2|3|4|5|6|7|8 [emit] [pdf]   (8 = 심학중1 3회 bank8, 1회만)   (5 = 중산중1 3·4회 bank5 / 6 = 중산중2 3·4회 bank6 / 7 = 중산중1 5·6회 bank7)
# 문장 재료 = bank1/bank2 (바른·틀린 짝 120개). 1회에서 틀린 문장으로 낸 60개는 2회에서 바른 문장으로, 1회 바른 60개는 2회에서 틀린 문장으로 → 두 회차 문장 겹침 0
import sys, os, json, re, random, html, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collections import Counter
G = sys.argv[1]
B = __import__('bank' + G).B
CFG = {'1': dict(path='/home/claude/proj/data/m1-donga-yoon-L6.js', pre='m1cnt', school='중산중 1학년', scope='동아(윤정미) 5·6·7과 문법', file='중산중1',
                 topics='There is/are · 비교급·최상급 · to부정사(명사적·부사적) · 접속사 that · 시간 부사절'),
       '2': dict(path='/home/claude/proj/data/m2-donga-yoon-L7.js', pre='m2cnt', school='중산중 2학년', scope='동아(윤정미) 7·8과 문법', file='중산중2',
                 topics='가주어 It(for/of) · call A B · 현재완료 · -thing+형용사 · 8과 본문 구문'),
       '3': dict(path='/home/claude/proj/data/m1-chunjae-so-L6.js', pre='m1scnt', school='심학중 1학년', scope='천재(소영순) 4·5·6과 문법', file='심학중1',
                 topics='동명사 · 과거시제 · 비교급·최상급 · to부정사 부사적 · 등위접속사 · 종속접속사(that·when·because·after)'),
       '5': dict(path='/home/claude/proj/data/m1-donga-yoon-L6.js', pre='m1cnt', school='중산중 1학년', scope='동아(윤정미) 5·6·7과 문법', file='중산중1', off=2, mark='GCNT34',
                 topics='There is/are · 비교급·최상급 · to부정사(명사적·부사적) · 접속사 that · 시간 부사절'),
       '6': dict(path='/home/claude/proj/data/m2-donga-yoon-L7.js', pre='m2cnt', school='중산중 2학년', scope='동아(윤정미) 7·8과 문법', file='중산중2', off=2, mark='M2GCNT34',
                 topics='가주어 It(for/of) · call A B · 현재완료 · -thing+형용사 · 8과 본문 구문'),
       '7': dict(path='/home/claude/proj/data/m1-donga-yoon-L6.js', pre='m1cnt', school='중산중 1학년', scope='동아(윤정미) 5·6·7과 문법', file='중산중1', off=4, mark='GCNT56',
                 topics='There is/are · 비교급·최상급 · to부정사(명사적·부사적) · 접속사 that · 시간 부사절'),
       '8': dict(path='/home/claude/proj/data/m1-chunjae-so-L6.js', pre='m1scnt', school='심학중 1학년', scope='천재(소영순) 4·5·6과 문법', file='심학중1', off=2, mark='M1SGCNT3', only=1,
                 topics='동명사 · 과거시제 · 비교급·최상급 · to부정사 부사적 · 등위접속사 · 종속접속사(that·when·because·after·before)'),
       '4': dict(path='/home/claude/proj/data/m2-visang-hwang-L7.js', pre='bscnt', school='발산중 2학년', scope='비상(황종배) 7·8과 문법', file='발산중2',
                 topics='so ~ that·too ~ to·enough to · 가주어 It · not only A but also B·as well as·both/either/neither · 간접의문문')}[G]
C = '①②③④⑤'; CL = 'ⓐⓑⓒⓓⓔⓕ'
OFF = CFG.get('off', 0); MARK = CFG.get('mark', 'GCNT')
NAME = {'There': 'There is/are', '비교': '비교급·최상급', 'to명사': 'to부정사 명사적·동명사', 'that': '접속사 that', 'to부사': 'to부정사 부사적', '시간절': '시간 부사절',
        '가주어': '가주어 It', 'callAB': 'call A B', '현재완료': '현재완료', 'thing형용사': '-thing + 형용사', '본문구문': '8과 본문 구문', '동명사': '동명사', '과거': '과거시제', '등위': '등위접속사', '종속': '종속접속사',
        'so that': 'so~that·too~to·enough', '상관접속사': 'not only~but also·both·either·neither', '간접의문': '간접의문문'}
def make_sets():
    SEED = int(CFG.get('seed', G)); rnd = random.Random(SEED * 1000 + 7)
    idx = list(range(len(B)))
    # 1회 틀린 60개: 주제마다 절반
    by = {}
    for i in idx: by.setdefault(B[i][0], []).append(i)
    W1 = []
    for t, l in by.items():
        l = l[:]; rnd.shuffle(l); W1 += l[:len(l) // 2]
    assert len(W1) == 60
    R1 = [i for i in idx if i not in W1]
    sets = []
    for k, (W, R) in enumerate([(W1, R1), (R1, W1)]):
        r2 = random.Random(SEED * 100 + k * 17 + 3)
        for tries in range(20000):
            ans = [1, 2, 3, 4, 5] * 4; r2.shuffle(ans)
            w, rr = W[:], R[:]; r2.shuffle(w); r2.shuffle(rr)
            items, ok = [], True
            for a in ans:
                pick = []
                for pool, need in ((w, a), (rr, 6 - a)):
                    for _ in range(need):
                        have = Counter(B[i][0] for i, _ in pick)
                        j = min(range(len(pool)), key=lambda j: (have[B[pool[j]][0]], j))
                        pick.append((pool.pop(j), pool is w))
                if max(Counter(B[i][0] for i, _ in pick).values()) > 2: ok = False
                r2.shuffle(pick); items.append(pick)
            if ok: break
        assert ok
        assert sum(sum(1 for _, x in it if x) for it in items) == 60
        sets.append(items)
    # 두 회차 문장 겹침 없음
    s1 = {(i, x) for it in sets[0] for i, x in it}; s2 = {(i, x) for it in sets[1] for i, x in it}
    assert not (s1 & s2) and len(s1) == len(s2) == 120
    return sets
SETS = make_sets()
if CFG.get('only'): SETS = SETS[:CFG['only']]
def item(n, pick):
    lines = []; notes = []; wrong = []
    for j, (i, isw) in enumerate(pick):
        t, good, bad, why = B[i]
        lines.append('%s %s' % (CL[j], bad if isw else good))
        if isw: wrong.append(CL[j]); notes.append('%s ✘ %s → %s (%s)' % (CL[j], bad, good, why))
        else: notes.append('%s ✔ %s' % (CL[j], good))
    k = len(wrong)
    tops = '·'.join(dict.fromkeys(NAME[B[i][0]] for i, _ in pick))
    body = '<div class="given">' + ''.join('<p class="dl">%s</p>' % html.escape(l, quote=False) for l in lines) + '</div>'
    return dict(n=n, k=k, body=body, lines=lines, notes=notes, wrong=wrong, tops=tops)
def tests():
    out = []
    for s, items in enumerate(SETS, 1 + OFF):
        its = []
        for n, pick in enumerate(items, 1):
            it = item(n, pick)
            ex = '핵심 ▶ 틀린 문장 %s → %d개\n%s\n포인트 ▶ %s' % (', '.join(it['wrong']), it['k'], '\n'.join(it['notes']), it['tops'])
            its.append({'n': n, 'src': CFG['scope'], 'stem': '다음 중 어법상 <u>틀린</u> 문장의 개수는? [5점]', 'body': it['body'], 'opts': ['1개', '2개', '3개', '4개', '5개'], 'en': False,
                        'ans': it['k'] - 1, 'ex': ex, 'ctx': '', 'pts': 5, 'words': [], 'kos': []})
        cnt = Counter(x['ans'] for x in its); assert all(cnt[a] == 4 for a in range(5)), cnt
        out.append({'id': '%s-%d' % (CFG['pre'], s), 'kind': 'exam', 'retry': 1, 'short': '틀린 개수 %d회' % s,
                    'title': '족보 OMR · [난이도 상] 틀린 문장 개수 찾기 %d회 · %s · 20문항' % (s, CFG['scope']), 'school': CFG['school'], 'minutes': 30,
                    'pmKind': '난이도 상 OMR', 'pmLabel': '틀린 문장 개수 %d회' % s,
                    'note': '선생님 자료(학교 문법 프린트·족보 최상위·최다오답)에서 난이도 상 포인트만 골라 만든 개수 찾기예요. 문항마다 ⓐ~ⓕ 6문장 중 틀린 문장이 몇 개인지 고르세요(1~5개). 범위: %s. 종이로 풀고 여기엔 답만 입력해요.' % CFG['topics'],
                    'items': its})
    return out
T = tests()
for t in T: print(t['id'], ''.join(C[x['ans']] for x in t['items']))
if 'emit' in sys.argv:
    path = CFG['path']; src = open(path, encoding='utf-8').read()
    src = re.sub(r'\n?/\* %s-TESTS.*?/\* /%s-TESTS \*/\n?' % (MARK, MARK), '\n', src, flags=re.S).rstrip('\n') + '\n'
    ids = json.dumps([t['id'] for t in T])
    blk = ('/* %s-TESTS: 12/5 [난이도 상] 틀린 문장 개수 %d·%d회 (gen/gcount/build.py %s · 손으로 고치지 말 것) */\n'
           '(function(){var P=window.PKG,N=%s;P.tests=(P.tests||[]).filter(function(t){return %s.indexOf(t.id)<0;}).concat(N);})();\n/* /%s-TESTS */\n') % (MARK, 1 + OFF, 2 + OFF, G, json.dumps(T, ensure_ascii=False), ids, MARK)
    m = re.search(r'\n/\* JB-NAMES', src)
    src = src[:m.start()] + '\n' + blk.rstrip('\n') + src[m.start():] if m else src + blk
    open(path, 'w', encoding='utf-8').write(src)
    print(subprocess.check_output(['node', '-e', "global.window={};require('%s');console.log(window.PKG.tests.slice(-3).map(t=>t.id+' '+t.items.length).join(' | '))" % path]).decode())
if 'pdf' in sys.argv:
    from playwright.sync_api import sync_playwright
    OUT = '/home/claude/out/gcount/'; os.makedirs(OUT, exist_ok=True)
    CSS = '''<style>@page{size:A4;margin:11mm 11mm 13mm;@bottom-center{content:counter(page) ' / ' counter(pages);font-size:8pt}}*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Noto Sans KR',sans-serif;color:#111;font-size:10pt;line-height:1.45}
.hd{text-align:center;border-bottom:2px solid #111;padding-bottom:1.5mm;margin-bottom:2.5mm}.hd .t{font-size:16pt;font-weight:800}.hd .s{font-size:9.5pt;font-weight:700}
.ins{border:1px solid #333;padding:1.5mm 3mm;font-size:8.8pt;margin-bottom:3mm}
.cols{column-count:2;column-gap:7mm;column-rule:1px solid #222}.q{break-inside:avoid;margin:0 0 4.5mm}
.stem{font-weight:700;margin-bottom:1.2mm}.stem b{font-size:12pt;font-style:italic;margin-right:1.5mm}
.given{border:1px solid #333;padding:1.5mm 2.5mm;font-family:'Noto Serif',serif;font-size:10pt}.given p{margin:.4mm 0;padding-left:5mm;text-indent:-5mm}
.ops{margin:1.2mm 0 0 1mm;display:flex;gap:4mm;font-size:9.5pt}
table{border-collapse:collapse;width:100%;margin:2mm 0 4mm}td,th{border:1px solid #444;text-align:center;padding:1mm;font-size:9.5pt}
.ai{break-inside:avoid;margin:0 0 3mm;font-size:8.6pt;line-height:1.5}.ai .h{font-weight:800;color:#1d4ed8}.ai .x{color:#be123c}.ai .o{color:#0f766e}.ai .p{color:#555}
</style>'''
    FONTS = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;800&family=Noto+Serif:wght@400;700&display=swap" rel="stylesheet">'
    E = lambda s: html.escape(s, quote=False)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for s, items in enumerate(SETS, 1 + OFF):
            its = [item(n, pk) for n, pk in enumerate(items, 1)]
            head = ('<div class="hd"><div class="s">%s · 2학기 기말 대비 · 족보 [난이도 상]</div><div class="t">틀린 문장 개수 찾기 %d회</div></div>'
                    '<div class="ins">◦ 범위: %s ◦ 20문항 × 5점 · 30분 ◦ 문항마다 ⓐ~ⓕ 6문장 중 어법상 틀린 문장의 개수를 고르시오. ◦ 다 풀면 앱 실전기출 → 틀린 문장 개수 %d회 OMR에 답을 입력하시오.</div>') % (CFG['file'], s, CFG['topics'], s)
            qs = ''.join('<div class="q"><div class="stem"><b>%d.</b> 다음 중 어법상 <u>틀린</u> 문장의 개수는? [5점]</div>%s<div class="ops">%s</div></div>' % (
                it['n'], it['body'], ''.join('<span>%s %d개</span>' % (C[a], a + 1) for a in range(5))) for it in its)
            doc = '<!doctype html><html><head><meta charset="utf-8">' + FONTS + CSS + '</head><body>' + head + '<div class="cols">' + qs + '</div></body></html>'
            tb = ''.join('<table><tr><th>번호</th>%s</tr><tr><th>정답</th>%s</tr></table>' % (''.join('<td>%d</td>' % it['n'] for it in its[a:a + 10]), ''.join('<td><b>%s</b></td>' % C[it['k'] - 1] for it in its[a:a + 10])) for a in (0, 10))
            ex = ''
            for it in its:
                ex += '<div class="ai"><span class="h">%d. 정답 %s %d개</span> (틀린 문장 %s)<br>%s<br><span class="p">포인트 ▶ %s</span></div>' % (
                    it['n'], C[it['k'] - 1], it['k'], ', '.join(it['wrong']), '<br>'.join(('<span class="x">%s</span>' if '✘' in x[:3] else '<span class="o">%s</span>') % E(x) for x in it['notes']), E(it['tops']))
            adoc = '<!doctype html><html><head><meta charset="utf-8">' + FONTS + CSS + '</head><body><div class="hd"><div class="t">%s 틀린 문장 개수 찾기 %d회 · 정답 및 해설</div></div>' % (CFG['file'], s) + tb + '<div class="cols">' + ex + '</div></body></html>'
            for name, d in (('%s_난이도상_틀린문장개수_%d회_시험지.pdf' % (CFG['file'], s), doc), ('%s_난이도상_틀린문장개수_%d회_정답해설.pdf' % (CFG['file'], s), adoc)):
                hp = OUT + name.replace('.pdf', '.html'); open(hp, 'w', encoding='utf-8').write(d)
                pg.goto('file://' + hp); pg.wait_for_timeout(1500); pg.pdf(path=OUT + name, prefer_css_page_size=True, print_background=True)
        b.close()
    print('pdf ok')

# 12/10 안곡고2 기말 적중예상 1·2회 (변형 지문 · 10/1 시험지 ↔ 6월 학평 대조 공식) → agx-1·2 + PDF
# 사용: python3 build.py [emit] [pdf]
import json, re, sys, os, html, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sets import EX, WR, PTSK
from spec import C, PTS
path = '/home/claude/proj/data/h2-mock-2609-angok.js'
def exs(e, labs):
    core, notes, point = e
    return '핵심 ▶ %s\n%s\n포인트 ▶ %s' % (core, '\n'.join(l + x for l, x in zip(labs, notes)), point)
CTXB = {}   # 같은 지문 뒤 문항이 앱에서 지문을 다시 보이도록
def tests():
    out = []
    for k in (1, 2, 3):
        its, last, end = [], '', 0
        for i, it in enumerate(EX[k]):
            n = i + 1
            if it.get('grp'): last = it['body']; m_ = re.search(r'~(\d+)\]', it['grp']); end = int(m_.group(1)) if m_ else n
            body = it['body'] or (last if n <= end else '')
            dot = it['ex'][1][0][:1] in 'ⓐⓑⓒⓓⓔⓕⓖ'
            labs = ['· '] * 5 if dot else [c + ' ' for c in C]
            its.append({'n': n, 'src': it['src'], 'stem': '%s [%s점]' % (it['stem'], PTSK[k][i]), 'body': ('<div class="wbox">%s</div>' % body) if body else '', 'opts': it['opts'], 'en': it['en'], 'ans': it['ans'],
                        'ex': exs(it['ex'], labs), 'ctx': '', 'pts': PTSK[k][i], 'words': [], 'kos': []})
        for w in WR[k]:
            body = w['body']
            bl = []
            for lab, ans, rv, pt in w['blanks']:
                aa = []
                for x in ans: aa += [x, x + '.'] if x[-1] not in '.?!' else [x]
                bl.append(dict(label=lab, pts=pt, ans=aa, chk=[], **({'review': True} if rv else {})))
            core, notes, point = w['ex']
            its.append({'kind': 'write', 'n': w['n'], 'src': w.get('src', ''), 'stem': w['stem'] or '빈칸에 들어갈 말을 &lt;조건&gt;에 맞게 쓰시오. [3.0점]', 'body': body, 'pts': w['pts'], 'ctx': '', 'blanks': bl, 'model': w['model'],
                        'ex': '핵심 ▶ %s\n%s\n포인트 ▶ %s' % (core, '\n'.join('· ' + x for x in notes), point)})
        tot = round(sum(x['pts'] for x in its), 1); assert tot == 100.0, tot
        out.append({'id': 'agx-%d' % k, 'kind': 'exam', 'retry': 1, 'title': '족보 OMR · 안곡고 2학년 영어Ⅱ 2학기 2차(기말) 정기시험 적중예상 %d회 · 변형 지문 · 2학기 1차(10/1) 시험지 출제 공식 (%s · 난이도 상 섞음) · 천재(조수경) 5과 + 2026 고2 9월 24·29·30·34·38·41~42 + 10월 23·24·31·33·37·41~42 + 고3 6월 24·35·40·41~42 + 추가지문 1~6' % (k, '선택형 22 + 논술형 2' if k == 1 else ('선택형 24 · 논술형 없음' if k == 2 else '선택형 24 · 논술형 없음 · 1·2회보다 두 단계 어렵게')), 'short': ('기말 적중예상 %d회 (변형)' % k) if k < 3 else '기말 적중예상 3회 (변형 · 난이도 상)',
                    'school': '안곡고 2학년', 'minutes': 50, 'pmKind': '적중예상 OMR', 'pmLabel': ('기말 적중예상 %d회 (변형 지문 · 10/1 시험 출제 공식)' % k) + (' · 난이도 상' if k == 3 else ''),
                    'note': ('10/1 2학기 1차 시험지를 6월 학평 원본과 대조해 찾은 출제 공식대로 만들었어요(모의 지문은 원래와 다른 유형 · 번호별 배점 동일 · 선택형 90 + 논술형 10 · 난이도 상 섞음).' if k == 1 else '10/1 2학기 1차 시험지 출제 공식대로 만들었어요(모의 지문은 원래와 다른 유형 · 난이도 상 섞음). 이번 2차는 논술형이 없어서 선택형 24문항 100점이에요(1~22번 배점은 10/1 시험과 같고 23·24번 5.0점).' + (' 3회는 1·2회보다 두 단계 어렵게(선지를 촘촘하게 · 어법 개수/모두 고르기 · 일치 모두 고르기) 만들었어요.' if k == 3 else '')) + ' 이번 시험은 지문 변형이 많다고 해서 지문은 모두 바꿔 쓴 변형 지문이에요. 문제는 종이 시험지로 풀고, 여기엔 답만 입력해요(논술형은 완성한 부분을 그대로 적기).',
                    'items': its})
    return out
T = tests()
for t in T: print(t['id'], len(t['items']), '문항', sum(1 for x in t['items'] if x.get('kind') == 'write'), '논술')
if 'emit' in sys.argv:
    src = open(path, encoding='utf-8').read()
    src = re.sub(r'\n?/\* AGX-TESTS.*?/\* /AGX-TESTS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
    blk = ('/* AGX-TESTS: 12/10 안곡고2 기말 적중예상 1·2회 변형 지문 (gen/agfin2/build.py · 손으로 고치지 말 것) */\n'
           '(function(){var P=window.PKG,N=%s;P.tests=(P.tests||[]).filter(function(t){return ["agx-1","agx-2","agx-3"].indexOf(t.id)<0;}).concat(N);})();\n/* /AGX-TESTS */\n') % json.dumps(T, ensure_ascii=False)
    # JB-NAMES 블록이 있으면 그 앞에(이름 블록은 맨 끝 유지)
    m = re.search(r'\n/\* JB-NAMES', src)
    src = src[:m.start()] + '\n' + blk.rstrip('\n') + src[m.start():] if m else src + blk
    open(path, 'w', encoding='utf-8').write(src)
    print(subprocess.check_output(['node', '-e', "global.window={};require('%s');console.log(window.PKG.tests.slice(-4).map(t=>t.id+' '+t.items.length).join(' | '))" % path]).decode())
if 'pdf' in sys.argv:
    from playwright.sync_api import sync_playwright
    OUT = '/home/claude/out/agx/'; os.makedirs(OUT, exist_ok=True)
    CSS = '''<style>@page{size:A4;margin:10mm 10mm 12mm;@bottom-center{content:counter(page) ' / ' counter(pages);font-size:8pt}}*{box-sizing:border-box;margin:0;padding:0}body{font-family:'Noto Serif KR','Noto Serif',serif;color:#111;font-size:9.8pt;line-height:1.45}
.hd{text-align:center;border-bottom:2px solid #111;padding-bottom:1.5mm;margin-bottom:2mm}.hd .s{font-family:'Noto Sans KR';font-size:10pt;font-weight:700}.hd .t{font-family:'Noto Sans KR';font-size:20pt;font-weight:800;letter-spacing:1mm}
.hd .r{display:flex;justify-content:space-between;font-family:'Noto Sans KR';font-size:9.5pt;font-weight:700}
.ins{border:1px solid #333;padding:1.5mm 3mm;font-family:'Noto Sans KR';font-size:8.6pt;line-height:1.55;margin-bottom:2.5mm}
.cols{column-count:2;column-gap:7mm;column-rule:1px solid #222}.q{break-inside:avoid;margin:0 0 4mm}.q.long{break-inside:avoid}
.grp{font-family:'Noto Sans KR';font-weight:800;font-size:9.8pt;margin:1mm 0 1.5mm;break-after:avoid}
.stem{font-family:'Noto Sans KR';font-size:9.8pt;margin-bottom:1.2mm;line-height:1.45}.stem b.n{font-size:12pt;margin-right:1.5mm;font-style:italic}
.pas{border:none;padding:0 1mm;text-align:justify;margin-bottom:1.5mm}.pas p{text-indent:3mm;margin:.4mm 0}
.wbox .pas{border:1px solid #333;padding:1.5mm 2mm}
.given{border:1px solid #333;padding:1.2mm 2mm;margin:1mm 0 1.5mm}.sum{border:1px solid #333;padding:1.2mm 2mm;margin:1.5mm 0}.cond{border:1px solid #333;padding:1.2mm 2mm;margin:1.5mm 0;font-family:'Noto Sans KR';font-size:8.8pt}
.ord p.c{text-align:center;text-indent:0;font-weight:700;margin-top:1mm}.ord{border:1px solid #333;padding:1.2mm 2mm}
.bx{border:1px solid #111;padding:0 .8mm}.blank{display:inline-block;min-width:38mm;border-bottom:1px solid #111}
.op{margin:.5mm 0 .5mm 5mm;text-indent:-5mm;line-height:1.4}.op.ko{font-family:'Noto Sans KR';font-size:9.4pt}.ops2{display:grid;grid-template-columns:1fr 1fr;gap:.6mm 3mm;margin-left:1mm}.ops2 .op{margin-left:5mm}
.wr{margin-top:1.5mm;font-family:'Noto Sans KR';font-size:9pt}.wr .ln{border-bottom:1px solid #111;height:7mm;margin:1mm 0 1mm 4mm}
.dl{text-indent:0!important;margin:.3mm 0}.box{border:1px solid #333;padding:1.2mm 2mm;margin:1mm 0 1.5mm}.pas p.dl{text-indent:0}
.ft{display:none;justify-content:space-between;font-family:'Noto Sans KR';font-size:8pt;color:#333}
.akey{font-family:'Noto Sans KR'}.akey table{border-collapse:collapse;width:100%;margin:2mm 0 4mm}.akey td,.akey th{border:1px solid #444;text-align:center;padding:1mm;font-size:9.5pt}
.ai{break-inside:avoid;margin:0 0 2.6mm;font-family:'Noto Sans KR';font-size:8.8pt;line-height:1.5}.ai .h{font-weight:800;color:#1d4ed8}.ai .k{color:#be123c}.ai .p{color:#0f766e}
.cn{font-family:'Noto Sans KR',sans-serif;font-weight:400}.fo{display:flex;align-items:baseline;margin:.6mm 0 .6mm 1mm;text-indent:0;line-height:1.4}.fo>b{font-weight:400;flex:0 0 5.5mm}.fo.ko{font-family:'Noto Sans KR';font-size:9.4pt}
.ops2 .fo{margin-left:0}.opn{word-spacing:4mm}.sum{text-align:left!important}
.fo,.ops2,.opn{break-before:avoid}.stem{break-after:avoid}
</style>'''
    FONTS = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;800&family=Noto+Serif+KR:wght@400;700&family=Noto+Serif:ital,wght@0,400;0,700;1,700&display=swap" rel="stylesheet">'
    E = lambda s: html.escape(s, quote=False)
    def opts_html(it):
        o = it['opts']
        if all(len(x) == 1 for x in o):
            return '<div class="op opn" style="margin-left:2mm;text-indent:0;white-space:nowrap">' + ' '.join(C[i] if x == C[i] else '%s %s' % (C[i], x) for i, x in enumerate(o)) + '</div>'
        if max(len(x) for x in o) <= 12: return '<div class="ops2">' + ''.join('<div class="fo"><b>%s</b><span>%s</span></div>' % (C[i], x) for i, x in enumerate(o)) + '</div>'
        cls = 'fo' if it['en'] else 'fo ko'
        return ''.join('<div class="%s"><b>%s</b><span>%s</span></div>' % (cls, C[i], x) for i, x in enumerate(o))
    for k in (1, 2, 3):
        qs = ''
        for i, it in enumerate(EX[k]):
            n = i + 1
            g = '<div class="grp">%s</div>' % it['grp'] if it.get('grp') else ''
            b = '<div class="pas">%s</div>' % it['body'] if it['body'] else ''
            if it.get('grp') and n == 3:
                qs += '<div class="q long">%s<div class="pas" style="border:1px solid #333;padding:1.5mm 2mm">%s</div></div>' % (g, it['body']); b = ''
            elif g: qs += g
            qs += '<div class="q"><div class="stem"><b class="n">%d.</b> %s [%s점]</div>%s%s</div>' % (n, it['stem'], PTSK[k][i], b, opts_html(it))
        for w in WR[k]:
            g = '<div class="grp">%s</div>' % w['grp'] if w.get('grp') else ''
            lines = ''.join('<div>%s <div class="ln"></div></div>' % E(lab or '→') for lab, *_ in w['blanks'])
            st = '<div class="stem"><b>【%s】</b> %s</div>' % (w['n'], w['stem'])
            qs += '<div class="q">%s%s<div class="pas">%s</div><div class="wr">%s</div></div>' % (g, st, w['body'], lines)
        head = ('<div class="hd"><div class="s">2026학년도 안곡고등학교 2학기 2차 정기시험 대비 · 적중예상 %d회 (변형 지문%s)</div><div class="r"><span>( 2 )학년</span><span class="t">영어Ⅱ</span><span>천재 5과 + 9·10월 학평 · 고3 6월 · 추가지문</span></div></div>'
                '<div class="ins">◦ 2학기 1차(10/1) 정기시험 출제 공식대로 만들었습니다. 지문은 모두 바꿔 쓴 변형 지문입니다. ◦ %s · 총 100점 ◦ 문항에 따라 배점이 다르니 끝의 배점을 참고하시오. '
                '◦ 다 풀면 앱(데일리 잉글리시) 실전기출 → 기말 적중예상 %d회 (변형) OMR에 답을 입력하시오.</div>') % (k, ' · 난이도 상' if k == 3 else '', '선택형 ( 22 )문항 90점 / 논술형 ( 2 )문항 10점' if k == 1 else '선택형 ( 24 )문항 100점 (2차 지필은 논술형 없음)', k)
        ft = '<div class="ft"><span>무단 복제 및 배포 금지</span><span>영어Ⅱ · 2학년 · 안곡고 대비 적중예상 %d회</span></div>' % k
        import re as _re
        qs = _re.sub(r'([①②③④⑤ⓐⓑⓒⓓⓔⓕ])', r'<span class="cn">\1</span>', qs)
        doc = '<!doctype html><html><head><meta charset="utf-8">' + FONTS + CSS + '</head><body>' + ft + head + '<div class="cols">' + qs + '</div></body></html>'
        # 정답·해설
        rows = ''.join('<td>%d</td>' % (i + 1) for i in range(23)); ans = ''.join('<td><b>%s</b></td>' % C[it['ans']] for it in EX[k])
        tbl = '<table><tr><th>번호</th>%s</tr><tr><th>정답</th>%s</tr></table>' % (rows[:12 * 11], ans[:12 * 17]) if False else ''
        t1 = '<table><tr><th>번호</th>' + ''.join('<td>%d</td>' % n for n in range(1, 12)) + '</tr><tr><th>정답</th>' + ''.join('<td><b>%s</b></td>' % C[EX[k][n - 1]['ans']] for n in range(1, 12)) + '</tr></table>'
        t2 = '<table><tr><th>번호</th>' + ''.join('<td>%d</td>' % n for n in range(12, len(EX[k]) + 1)) + '</tr><tr><th>정답</th>' + ''.join('<td><b>%s</b></td>' % C[EX[k][n - 1]['ans']] for n in range(12, len(EX[k]) + 1)) + '</tr></table>'
        ex = ''
        for i, it in enumerate(EX[k]):
            core, notes, point = it['ex']
            ex += '<div class="ai"><span class="h">%d. 정답 %s</span> <small>[%s · %s점]</small><br><span class="k">핵심 ▶</span> %s<br>%s<br><span class="p">포인트 ▶</span> %s</div>' % (
                i + 1, C[it['ans']], E(it['src']), PTSK[k][i], E(core), '<br>'.join(E((C[j] + ' ' + x) if x[:1] in '✔✘' else x) for j, x in enumerate(notes)), E(point))
        for w in WR[k]:
            core, notes, point = w['ex']
            ex += '<div class="ai"><span class="h">%s 모범 답안</span> %s<br><span class="k">핵심 ▶</span> %s<br>%s<br><span class="p">포인트 ▶</span> %s</div>' % (w['n'], E(w['model']), E(core), '<br>'.join(E(x) for x in notes), E(point))
        adoc = '<!doctype html><html><head><meta charset="utf-8">' + FONTS + CSS + '</head><body><div class="akey"><div class="hd"><div class="s">안곡고2 영어Ⅱ 기말 적중예상 %d회 (변형 지문) · 정답 및 해설</div></div>' % k + t1 + t2 + '</div><div class="cols">' + ex + '</div></body></html>'
        with sync_playwright() as p:
            b = p.chromium.launch(); pg = b.new_page()
            for name, d in (('안곡고2_기말적중예상_변형_%d회_시험지.pdf' % k, doc), ('안곡고2_기말적중예상_변형_%d회_정답해설.pdf' % k, adoc)):
                hp = OUT + name.replace('.pdf', '.html'); open(hp, 'w', encoding='utf-8').write(d)
                pg.goto('file://' + hp); pg.wait_for_timeout(1500); pg.pdf(path=OUT + name, prefer_css_page_size=True, print_background=True)
            b.close()
        print('pdf', k)

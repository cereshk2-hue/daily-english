# 12/4 발산중2 외부지문 1~4 문장 삽입 12문항 (지문마다 3개) → 앱 DAY bqi(/* BSWVQI-DAYS */) + 인쇄 PDF
# 앞서 낸 삽입(d1~d4·ex3·ex4·hx1~4·bqx)의 '주어진 문장'과 겹치지 않게 assert. lines는 원문 연속 줄 assert
import json, re, subprocess, sys, html
path = '/home/claude/proj/data/m2-visang-hwang-L7.js'
PK = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('%s');process.stdout.write(JSON.stringify(window.PKG.days))" % path]))
D = {d['id']: d['passage'] for d in PK}
NAME = {'ex1': '외부지문 1 · 나라별 대화 방식', 'ex2': '외부지문 2 · 우주 비행사의 사인 보험', 'ex3': '외부지문 3 · 큰곰·작은곰자리', 'ex4': '외부지문 4 · 레이디 제인 그레이'}
INS = {
 'ex1': [
  (["Every country has its own unique conversation style.", "You can compare the different styles to sports.", "Japanese conversations are like bowling.", "Each person waits for their turn, just like bowlers."], 2,
   "스포츠에 비유한다 → 첫 예시 '일본 = 볼링' → just like bowlers(볼링 선수처럼)는 볼링이 먼저 나와야 해요."),
  (["Even if there are long pauses during conversation, others never break in.", "On the other hand, American conversations are like basketball.", "When someone hesitates, another person interrupts.", "It's like when basketball players steal the ball.", "Italian conversations are like rugby."], 2,
   "다음 문장의 It = '끼어들기' → 끼어든다는 말이 바로 앞에 있어야 해요."),
 ],
 'ex2': [
  (["Many of the young men who wanted to be the first astronauts had families.", "Besides worrying about training, they were worried about their wives and children.", "They wanted to make sure if they died, their families would be taken care of.", "However, insurance companies did not want to give life insurance policies to these astronauts."], 2,
   "가족 걱정 → 죽어도 가족이 보살핌을 받게 하고 싶음(보험 이야기 시작) → However 보험 회사가 거절"),
  (["It was simply too risky.", "The astronauts decided to use a creative way to get money.", "They signed thousands of autographs for eager fans.", "They knew that people liked to collect famous things.", "They gave the autographs to their friends.", "On the day of the launch, the friends took them to the post office to have the envelopes stamped with the date."], 4,
   "다음 문장의 the friends = 사인을 받은 친구들 → 친구에게 준다는 말이 먼저 와야 해요."),
  (["In the 1960s, going to space was a new venture.", "It was incredibly dangerous.", "Many of the young men who wanted to be the first astronauts had families.", "Besides worrying about training, they were worried about their wives and children."], 1,
   "It = 우주에 가는 것(새로운 모험) → 매우 위험했다 → 그래서 가족이 있는 비행사들이 걱정"),
 ],
 'ex3': [
  (["Every night, we can see the Great Bear and the Little Bear in the north sky.", "How did the bears end up among the stars?", "There is a sad story behind these stars.", "According to a Greek myth, there was a beautiful woman called Callisto whose job was to help the hunting goddess."], 2,
   "어떻게 별이 됐을까? → 슬픈 이야기가 있다(these stars) → 그리스 신화 이야기 시작"),
  (["From them, Arcas was born.", "As Arcas grew, the anger of Zeus' wife also grew.", "One day, she happened to see Callisto in the forest.", "She thought this was the perfect moment to get back at Callisto for stealing her husband.", "So she turned Callisto into an ugly bear."], 3,
   "this = 숲에서 칼리스토를 본 순간 → 복수할 기회라고 생각 → So 곰으로 바꿈"),
  (["So she turned Callisto into an ugly bear.", "Poor Callisto!", "She became a huge bear.", "Many years passed.", "Arcas grew up to be a strong hunter."], 3,
   "곰이 됨 → 여러 해가 지남(시간 흐름) → 아르카스가 자라서 사냥꾼이 됨"),
  (["At that moment, Zeus happened to see them.", "To save the woman he loved, Zeus turned Arcas into a bear, too.", "He placed both of them up in the night sky.", "If you ever see the Great Bear and the Little Bear in the night sky, remember this sad story and wish them happiness."], 3,
   "둘 다 밤하늘에 올려놓음(별자리가 됨) → 마지막에 '밤하늘에서 보면 이 이야기를 기억하라'로 마무리"),
 ],
 'ex4': [
  (["Wouldn't it be great to be a queen or king?", "Although many people wish for this, it is not always great.", "Take the example of Lady Jane Grey, a queen of England for only nine days."], 1,
   "this = 왕이 되는 것 → 항상 멋진 건 아니다 → 그 예(example)로 제인 그레이"),
  (["Powerful families fought one another over religion.", "Jane's great uncle was King Henry VIII.", "Henry wanted to divorce his first wife.", "The Catholic religion did not allow this.", "So Henry rejected the Catholic religion.", "He made England a Protestant nation."], 4,
   "가톨릭이 이혼을 허락 안 함 → So 가톨릭을 거부 → 개신교 국가로"),
  (["She was able to raise a large army.", "Jane's supporters left her out of fear.", "Jane was quickly abandoned in nine days, and Mary was proclaimed queen.", "At first, Mary did not want to harm Jane.", "But Jane's father fought against Queen Mary's army.", "Mary had no choice but to execute Jane and her father."], 3,
   "At first(처음에는) 해치고 싶지 않았다 ↔ But 아버지가 맞서 싸움 → 처형할 수밖에"),
 ],
}
OLD = {it['lines'][it['given']] for d in PK if d['id'] != 'bqi' for s in d['steps'] if s['type'] == 'insert' for it in s['items']}
for k, items in INS.items():
    L = [r[1] for r in D[k] if r[0] != '#']
    assert 2 <= len(items) <= 4
    for ls, gv, cl in items:
        assert 1 <= gv < len(ls); i = L.index(ls[0]); assert L[i:i + len(ls)] == ls, ls
        assert ls[gv] not in OLD, ('이미 낸 삽입', ls[gv])
givens = [ls[gv] for v in INS.values() for ls, gv, _ in v]; assert len(set(givens)) == 12
for v in INS.values():   # 한 장에서 다른 문제의 '주어진 문장'이 지문에 보이면 답이 새어 나감
    for ls, gv, _ in v:
        others = set(givens) - {ls[gv]}; assert not (set(ls) & others), (ls[gv], set(ls) & others)
C = '①②③④⑤⑥'
DAY = {'id': 'bqi', 'name': '', 'range': '외부지문 1~4 · 문장 삽입 12 (새 문장)', 'story': '외부지문 4개에서 12문항(지문 1은 2개, 지문 3은 4개). 앞에서 안 나온 문장만 골랐어요. 대명사·연결어·시간 흐름이 단서예요.',
       'passage': [r for k in INS for r in D[k]],
       'steps': [{'type': 'insert', 'title': '%s' % NAME[k].replace('외부지문 ', '지문 '), 'guide': '주어진 문장이 들어갈 자리를 고르세요.',
                  'items': [{'lines': ls, 'given': gv, 'ex': '정답 ▶ %s번 자리\n단서 ▶ %s' % (C[gv - 1], cl)} for ls, gv, cl in INS[k]]} for k in INS]}
print('ok 12', [C[gv - 1] for v in INS.values() for _, gv, _ in v])
if 'emit' in sys.argv:
    src = open(path, encoding='utf-8').read()
    src = re.sub(r'\n?/\* BSWVQI-DAYS.*?/\* /BSWVQI-DAYS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
    src += ('/* BSWVQI-DAYS: 12/4 외부지문 문장 삽입 12 (gen/bswvq/ins12.py · 손으로 고치지 말 것) */\n'
            '(function(){var P=window.PKG,N=[%s];P.days=P.days.filter(function(d){return d.id!=="bqi";}).concat(N);P.days.forEach(function(d,i){d.name="DAY "+(i+1);});})();\n'
            '/* /BSWVQI-DAYS */\n') % json.dumps(DAY, ensure_ascii=False)
    open(path, 'w', encoding='utf-8').write(src)
    print(subprocess.check_output(['node', '-e', "global.window={};require('%s');console.log(window.PKG.days.slice(-2).map(d=>d.name+' '+d.id+' '+d.steps.map(s=>s.items.length).join('/')).join('\\n'))" % path]).decode())
if 'pdf' in sys.argv:
    E = lambda s: html.escape(s, quote=False)
    q, a, n = '', '', 0
    for k, items in INS.items():
        q += '<div class="sec">%s</div>' % E(NAME[k]); a += '<div class="ah">%s</div>' % E(NAME[k])
        for ls, gv, cl in items:
            n += 1; parts = [l for i, l in enumerate(ls) if i != gv]
            body = E(parts[0]) + ''.join(' <b class="slot">( %s )</b> %s' % (C[i], E(p)) for i, p in enumerate(parts[1:])) + ' <b class="slot">( %s )</b>' % C[len(parts) - 1]
            q += '<div class="ins"><b>%d</b> 글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?<div class="given">%s</div><div class="ib">%s</div></div>' % (n, E(ls[gv]), body)
            a += '<div class="ai"><b>%d &nbsp;%s</b> <span class="why">%s</span></div>' % (n, C[gv - 1], E(cl))
    CSS = '''<style>@page{size:A4;margin:10mm 11mm}*{box-sizing:border-box;margin:0;padding:0}body{font-family:'Noto Sans KR',sans-serif;color:#111;font-size:10.4pt}
.top{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid #111;padding-bottom:1mm;margin-bottom:2mm}.top b{font-size:13.5pt}.top span{font-size:8pt;color:#555}
.guide{font-size:8.6pt;background:#fff7ed;border:.8px solid #f59e0b;border-radius:1mm;padding:1mm 2mm;margin-bottom:2mm}
.cols{column-count:2;column-gap:6mm}.sec{font-weight:800;color:#0f766e;border-bottom:1px solid #0f766e;margin:2mm 0 1mm;font-size:11.5pt;break-after:avoid}
.ins{break-inside:avoid;margin:1.6mm 0 2.4mm;border:1px solid #333;border-radius:1.4mm;padding:1.6mm 2.2mm}.ins>b{color:#be123c;font-size:11pt;margin-right:1mm}
.given{font-family:'Noto Serif',serif;font-size:11pt;border:1px dashed #be123c;background:#fff7f7;padding:1mm 1.8mm;margin:1.2mm 0;font-weight:700;line-height:1.4}
.ib{font-family:'Noto Serif',serif;font-size:11pt;line-height:1.5}.slot{font-family:'Noto Sans KR';color:#be123c}
.page{page-break-before:always}.ah{font-weight:800;color:#0f766e;margin:2mm 0 .8mm;font-size:10.4pt}.ai{font-size:9.6pt;line-height:1.45;margin:.8mm 0}.ai b{color:#1d4ed8}.why{color:#374151}
</style>'''
    FONTS = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;800&family=Noto+Serif:wght@400;700&display=swap" rel="stylesheet">'
    doc = ('<!doctype html><html><head><meta charset="utf-8">' + FONTS + CSS + '</head><body>'
           '<div class="top"><b>세계관 확인 — 외부지문 1~4 문장 삽입 12</b><span>발산중2 · 비상(황종배) · 이름 ________</span></div>'
           '<div class="guide"><b>이렇게 풀어요</b> ① 세계관 원문판을 덮고 풀기 ② 주어진 문장 속 대명사(this, they, she)·연결어(So, However, At first)·시간 표현(Many years passed)이 가리키는 것을 찾기 ③ 정답·단서는 마지막 쪽</div>'
           '<div class="cols">' + q + '</div><div class="page"><div class="top"><b>정답 · 단서</b><span>외부지문 문장 삽입 12</span></div>' + a + '</div></body></html>')
    OUT = '/home/claude/out/bswv/'; open(OUT + 'ins12.html', 'w', encoding='utf-8').write(doc)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(); pg.goto('file://' + OUT + 'ins12.html'); pg.wait_for_timeout(1500)
        pg.pdf(path=OUT + '발산중2_세계관_외부지문_문장삽입12.pdf', prefer_css_page_size=True, print_background=True); b.close()
    print('pdf ok')

# 12/6 안곡고1 시험 전날 마무리: 내용 일치·불일치 10문항 (학교 기출 22·23번 모양, 선지 = 본문을 어려운 말로 바꿔 쓴 영어 = 시험 말)
#  python3 ilji.py [emit] [pdf]
import json, re, subprocess, sys, os, html
H = os.path.dirname(os.path.abspath(__file__)); C = '①②③④⑤'
PATH = '/home/claude/proj/data/h1-donga-lee-L3.js'
D = {d['id']: d['passage'] for d in json.loads(subprocess.check_output(['node', '-e', "global.window={};require('%s');process.stdout.write(JSON.stringify(window.PKG.days))" % PATH]))}
def text(d, a, b): return ' '.join(r[1].strip() for r in D[d][a:b + 1] if r[0] != '#' and not re.fullmatch(r'\s*[❶-❿]\s*', r[1]))
# (지문, 범위, 일치/불일치, 선지[(영어, 해석, 판정)], 정답)
I = [
 ('3과 본문 1', ('d1', 1, 11), '일치', [
   ('Algorithms show content in a random order to keep users interested.', '알고리즘은 흥미를 끌려고 콘텐츠를 무작위 순서로 보여 준다.', '✘ not random'),
   ('The suggestions we receive reflect what we have viewed or clicked before.', '우리가 받는 추천은 전에 보거나 누른 것을 반영한다.', '✔ based on our previous activity'),
   ('Algorithms decide what to show without using any information about us.', '알고리즘은 우리에 대한 정보 없이 보여 줄 것을 정한다.', '✘ 우리 활동 정보를 넣음'),
   ('Social media algorithms are described as entirely harmful.', '소셜 미디어 알고리즘은 전적으로 해롭다고 묘사된다.', '✘ 장점과 문제 둘 다(양날의 검)'),
   ('The writer argues that people should stop using video apps.', '글쓴이는 영상 앱을 그만 쓰라고 주장한다.', '✘ 글에 없음')], 1),
 ('3과 본문 2', ('d2', 2, 17), '불일치', [
   ('Algorithms spare us from sorting through a great deal of irrelevant content.', '알고리즘 덕분에 관련 없는 정보를 일일이 걸러 내지 않아도 된다.', '일치 — do this job for us'),
   ('They can recall the brands we have looked at or bought before.', '전에 보거나 산 브랜드를 기억한다.', '일치'),
   ('Posts from close friends often appear at the top because of algorithms.', '친한 친구의 게시물이 위에 뜨는 건 알고리즘 때문이다.', '일치 — not by chance'),
   ('Algorithms have nothing to do with helping us meet new people.', '알고리즘은 새 사람을 만나는 것과 아무 상관이 없다.', '✔ 불일치 — 비슷한 관심사의 새 사람과 연결해 줌'),
   ('Algorithms let us spend more time enjoying what interests us.', '관심 있는 것을 즐기는 시간이 늘어난다.', '일치')], 3),
 ('4과 본문 1·2', ('e1', 1, 23), '일치', [
   ('The engineer found that the painting had been changed several times.', '엔지니어는 그림이 여러 번 바뀌었다는 것을 발견했다.', '✔ 여러 층(버전)'),
   ('The ermine was part of the very first version of the portrait.', '흰담비는 초상화 맨 처음 버전부터 있었다.', '✘ 처음엔 여자 혼자'),
   ('The ermine in the second version was large and white.', '두 번째 버전의 흰담비는 크고 하얬다.', '✘ 작고 회색, 세 번째에 크고 하얗게'),
   ('Da Vinci clearly explained why he added the animal.', '다빈치는 동물을 넣은 이유를 분명히 밝혔다.', '✘ No one knows for sure'),
   ('The painting was examined by an art historian in 2014.', '2014년 미술사학자가 그림을 분석했다.', '✘ 엔지니어')], 0),
 ('4과 본문 3', ('e2', 1, 14), '불일치', [
   ('The hidden portrait was found while the painting was being X-rayed.', '그림을 엑스레이로 찍다가 숨은 초상화를 찾았다.', '일치'),
   ('Van Gogh became famous only after he died.', '반 고흐는 죽은 뒤에야 유명해졌다.', '일치'),
   ('Van Gogh sold just one painting during his life.', '반 고흐는 살아 있는 동안 그림을 한 점만 팔았다.', '일치'),
   ('He painted on both sides of canvases because he was short of money.', '돈이 없어서 캔버스 양면에 그렸다.', '일치'),
   ('The hidden portrait shows him after he had injured his ear.', '숨은 초상화는 귀를 다친 뒤의 모습이다.', '✔ 불일치 — 귀가 멀쩡 → 초기 작품')], 4),
 ('4과 본문 4·5', ('e3', 1, 15), '일치', [
   ('The painting has never been attacked or damaged.', '그림은 공격이나 훼손을 당한 적이 없다.', '✘ 칼·산 피해'),
   ('Human artists painted the missing parts by hand.', '사람 화가들이 잘린 부분을 손으로 그렸다.', '✘ AI가 재현'),
   ('The painting was cut down so that it could fit on a wall.', '벽에 맞추려고 그림을 잘라 냈다.', '✔ 1715년 시청 벽'),
   ('The largest missing piece was taken from the top.', '가장 크게 잘린 부분은 위쪽이다.', '✘ 왼쪽 60cm'),
   ('The trimmed pieces were found and returned to the museum.', '잘린 조각들을 찾아 박물관에 돌려주었다.', '✘ AI로 새로 만듦')], 2),
 ('4과 Link', ('e4', 1, 6), '불일치', [
   ('The painting actually shows an event that took place during the day.', '그림은 사실 낮에 있었던 일을 그렸다.', '일치'),
   ('Dust and varnish made the painting appear darker.', '먼지와 니스 때문에 그림이 어두워 보였다.', '일치'),
   ('The name came from a misunderstanding about the scene.', '이름은 장면을 잘못 이해해서 생겼다.', '일치 — mistakenly believe'),
   ('People started calling it by this name in the late 18th century.', '18세기 후반부터 이 이름으로 불렀다.', '일치'),
   ('After the varnish was removed, the painting was given a new name.', '니스를 벗긴 뒤 그림에 새 이름이 붙었다.', '✔ 불일치 — 이름은 그대로 남음')], 4),
 ('9월 35번', ('q35', 1, 5), '일치', [
   ('Most dogs should be bathed several times a week.', '대부분의 개는 일주일에 여러 번 목욕시켜야 한다.', '✘ 정기적으로 씻길 필요 없음'),
   ("Experts warn that frequent bathing can harm a dog's skin.", '전문가들은 잦은 목욕이 개 피부에 해롭다고 경고한다.', '✔ veterinary dermatologists warn'),
   ('Waterless shampoo should never be used on dogs.', '물 없는 샴푸는 절대 쓰면 안 된다.', '✘ 써도 된다고 함'),
   ('Dogs with thick coats need baths more often than other dogs.', '털이 두꺼운 개는 더 자주 씻겨야 한다.', '✘ 6~8주에 한 번'),
   ('Owners should base pet care mainly on their own preferences.', '주인은 자기 취향을 기준으로 돌봐야 한다.', '✘ 반려동물에게 필요한 것 기준')], 1),
 ('9월 37번', ('q37', 1, 11), '불일치', [
   ('Ancient peoples mapped the movements of stars before telescopes existed.', '망원경 이전에도 옛사람들은 별의 움직임을 기록했다.', '일치'),
   ('Copernicus made his observations without a telescope.', '코페르니쿠스는 망원경 없이 관찰했다.', '일치 — by eye'),
   ('Copernicus published his theory even though many people objected.', '많은 반대에도 코페르니쿠스는 이론을 책으로 냈다.', '일치'),
   ('Galileo proved that the Sun travels around Earth.', '갈릴레오는 태양이 지구를 돈다는 것을 증명했다.', '✔ 불일치 — 코페르니쿠스(지구가 돈다)가 옳음을 확인'),
   ('Galileo discovered the four largest moons of Jupiter.', '갈릴레오는 목성의 가장 큰 위성 네 개를 발견했다.', '일치')], 3),
 ('9월 39번', ('q39', 1, 8), '일치', [
   ('The ants feed on fruiting bodies produced by the fungus they grow.', '개미는 자기가 기른 곰팡이가 만든 열매 같은 부분을 먹는다.', '✔'),
   ('The ants eat the leaves as soon as they bring them home.', '개미는 잎을 가져오자마자 먹는다.', '✘ 잎은 안 먹음'),
   ('Larger worker ants chew the leaves into small pieces.', '큰 일개미가 잎을 잘게 씹는다.', '✘ 더 작은 일개미'),
   ('The fungus gardens are kept on the ground near the nest.', '곰팡이 정원은 둥지 근처 땅 위에 있다.', '✘ 땅속'),
   ('A colony usually has only a few hundred members.', '한 군체는 보통 수백 마리뿐이다.', '✘ 수백만 마리')], 0),
 ('10월 29번', ('o29', 1, 10), '불일치', [
   ('Hydra show no obvious signs of growing old.', '히드라는 뚜렷한 노화 징후가 없다.', '일치'),
   ('Being called biologically immortal does not mean they never die.', '생물학적으로 불멸이라 불려도 죽지 않는 건 아니다.', '일치'),
   ('Like most animals, they become more likely to die as they age.', '대부분의 동물처럼 나이가 들수록 죽을 확률이 높아진다.', '✔ 불일치 — 나이가 들어도 늘지 않음'),
   ('They can regrow entire parts of their bodies.', '몸의 일부 전체를 다시 자라게 할 수 있다.', '일치'),
   ('Findings from them may take a long time to benefit humans.', '이들에게서 얻은 발견이 사람에게 쓰이려면 오래 걸릴 수 있다.', '일치')], 2),
]
key = [x[4] for x in I]
assert all(key.count(j) == 2 for j in range(5)) and all(key[i] != key[i + 1] for i in range(9)), key
for x in I: assert sum(o[2].startswith('✔') for o in x[3]) == 1 and x[3][x[4]][2].startswith('✔'), x[0]
print('ag1il', ''.join(C[k] for k in key))
def ex_of(x): return '핵심 ▶ 내용 %s — 선지는 본문을 어려운 말로 바꿔 쓴 문장\n선지별 ▶\n%s\n포인트 ▶ 숫자·주어·반대말(동사) 바꿔치기를 찾기' % (x[2], '\n'.join('%s %s (%s) — %s' % (C[i], o[0], o[1], o[2]) for i, o in enumerate(x[3])))
T = {'id': 'ag1il', 'kind': 'exam', 'retry': 1, 'title': '실전 OMR · 안곡고1 내용 일치·불일치 (시험 말 선지 · 동아(이병민) 3·4과 + 2026 고1 9·10월 학평) · 10문항', 'short': '내용 일치·불일치 (시험 말)', 'school': '안곡고 1학년', 'minutes': 25,
     'note': '종이 시험지로 풀고 답만 입력해요. 선지는 본문을 어려운 말로 바꿔 쓴 문장 — 숫자·주어·반대말 바꿔치기를 찾으면 돼요.',
     'items': [{'n': k, 'src': x[0], 'stem': '%d번' % k, 'body': '', 'opts': list(C), 'en': False, 'ans': x[4], 'ex': ex_of(x), 'ctx': '', 'pts': 10, 'words': [], 'kos': []} for k, x in enumerate(I, 1)]}
if 'emit' in sys.argv:
    src = open(PATH, encoding='utf-8').read(); mk = 'ILJI-AG1-TESTS'
    src = re.sub(r'\n?/\* %s.*?/\* /%s \*/\n?' % (mk, mk), '\n', src, flags=re.S).rstrip('\n') + '\n'
    blk = '/* %s: 12/6 내용 일치·불일치 시험 말 (gen/ham/ilji_ag1.py · 손으로 고치지 말 것) */\n(function(){var P=window.PKG,N=[%s];P.tests=(P.tests||[]).filter(function(t){return t.id!=="ag1il";}).concat(N);})();\n/* /%s */\n' % (mk, json.dumps(T, ensure_ascii=False), mk)
    if '/* JB-NAMES' in src: i = src.index('/* JB-NAMES'); src = src[:i] + blk + src[i:]
    else: src += blk
    open(PATH, 'w', encoding='utf-8').write(src); print('emit ok')
CSS = '''@page { size: A4 } body { font-family: 'Noto Sans CJK KR', sans-serif; color: #111; font-size: 9.6pt; margin: 0 }
.hdr { width: 100%; border-collapse: collapse; margin-bottom: 3mm } .hdr td { border: 1.4px solid #111; padding: 1.6mm 2mm } .tt { font-size: 13pt; font-weight: 800; text-align: center } .tt small { display: block; font-size: 8.4pt; font-weight: 400 }
.tip { border: 1.5px solid #c2410c; background: #fff7ed; border-radius: 2mm; padding: 2mm 3mm; font-size: 9pt; margin-bottom: 3mm }
.cols { column-count: 2; column-gap: 7mm; column-rule: 1px solid #999 } .q { break-inside: avoid; margin-bottom: 5mm } .stem { font-weight: 700; margin: 0 0 1.4mm } .src { font-weight: 400; color: #555; font-size: 8pt }
.pass { font-family: 'Noto Serif', serif; text-align: justify; line-height: 1.5; border: 1px solid #bbb; padding: 2mm 2.4mm; font-size: 9.2pt; margin: 0 0 1.6mm }
ul { list-style: none; padding: 0; margin: 0; font-family: 'Noto Serif', serif; font-size: 9.3pt } li { margin: .7mm 0; padding-left: 4mm; text-indent: -4mm; line-height: 1.38 } li span { display: block; text-indent: 0; font-family: 'Noto Sans CJK KR'; font-size: 8pt; color: #555 } li span.ok { color: #15803d; font-weight: 700 }'''
def paper(keyp):
    qs = []
    for k, x in enumerate(I, 1):
        lis = ''.join('<li>%s %s%s</li>' % (C[i], html.escape(o[0]), ('<span class="%s">%s · %s</span>' % ('ok' if i == x[4] else '', o[1], o[2])) if keyp else '') for i, o in enumerate(x[3]))
        neg = '않는' if x[2] == '불일치' else ''
        st = '다음 글의 내용과 일치%s 것은? <span class="src">[10점] (%s)</span>' % ('하지 <u>않는</u>' if neg else '하는', x[0])
        qs.append('<div class="q"><p class="stem">%d. %s</p><p class="pass">%s</p><ul>%s</ul></div>' % (k, st, html.escape(text(*x[1])), lis))
    hdr = '<table class="hdr"><tr><td class="tt">내용 일치·불일치 — 시험 말 선지%s<small>안곡고1 · 동아(이병민) 3·4과 + 2026 고1 9·10월 학평 · 10문항 · 25분</small></td><td style="width:45mm">1학년 &nbsp;&nbsp; 반<br>이름</td></tr></table>' % (' · 정답과 해설' if keyp else '')
    top = ('<div class="tip">빠른 정답 ▶ ' + ' · '.join('%d %s' % (k, C[x[4]]) for k, x in enumerate(I, 1)) + '</div>') if keyp else '<div class="tip">선지는 본문 문장을 <b>어려운 말로 바꿔 쓴</b> 영어예요. 지문에서 같은 내용을 찾아 <b>숫자 · 누가 · 반대말</b>이 바뀌었는지만 보면 돼요.</div>'
    return '<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body>%s%s<div class="cols">%s</div></body></html>' % (CSS, hdr, top, ''.join(qs))
if 'pdf' in sys.argv:
    from playwright.sync_api import sync_playwright
    OUT = '/home/claude/out/ham'; os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for keyp, nm in ((False, '시험지'), (True, '정답해설')):
            hp = '%s/ag1il_%d.html' % (OUT, keyp); open(hp, 'w', encoding='utf-8').write(paper(keyp)); pg.goto('file://' + hp); pg.wait_for_timeout(500)
            pg.pdf(path='%s/안곡고1_내용일치_시험말_%s.pdf' % (OUT, nm), format='A4', print_background=True, margin={'top': '11mm', 'bottom': '12mm', 'left': '11mm', 'right': '11mm'})
        b.close()
    print('pdf ok')

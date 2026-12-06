# 12/6 중산고1 시험 전날 마무리: 내용 일치·불일치 10문항 (학교 기출 22·23번 모양, 선지 = 본문을 어려운 말로 바꿔 쓴 영어 = 시험 말)
#  python3 ilji.py [emit] [pdf]
import json, re, subprocess, sys, os, html
H = os.path.dirname(os.path.abspath(__file__)); C = '①②③④⑤'
PATH = '/home/claude/proj/data/h1-mock-2509.js'
D = {d['id']: d['passage'] for d in json.loads(subprocess.check_output(['node', '-e', "global.window={};require('%s');process.stdout.write(JSON.stringify(window.PKG.days))" % PATH]))}
def text(d, a, b): return ' '.join(r[1].strip() for r in D[d][a:b + 1] if r[0] != '#' and not re.fullmatch(r'\s*[❶-❿]\s*', r[1]))
# (지문, 범위, 일치/불일치, 선지[(영어, 해석, 판정)], 정답)
I = [
 ('9월 18번', ('d1', 1, 11), '일치', [
   ('The letter was written by a teacher to the school board.', '교사가 학교 이사회에 쓴 편지이다.', '✘ 학생회장 → 교장'),
   ('The library currently stays open until seven in the evening.', '도서관은 지금 저녁 7시까지 연다.', '✘ 지금은 5시에 닫음'),
   ('The writer believes later hours would help students pursue their academic goals.', '늦게까지 열면 학생들이 학업 목표를 이루는 데 도움이 된다고 본다.', '✔ greatly benefit … focus on academic goals'),
   ('The writer complains that the library lacks enough study materials.', '도서관에 공부 자료가 부족하다고 불평한다.', '✘ 자료는 있는데 쓸 시간이 부족'),
   ('The request is mainly for students who join after-school clubs.', '방과 후 동아리 학생들을 위한 요청이다.', '✘ 입시 준비·학업 과제 학생')], 2),
 ('9월 22번', ('d2', 13, 24), '불일치', [
   ('Gardening is too demanding for people who struggle with ordinary exercise.', '보통 운동을 힘들어하는 사람에게 정원 일은 너무 힘들다.', '✔ 불일치 — 오히려 특히 이롭고 부담이 적음(low-impact)'),
   ('Even minor garden chores can use up a considerable amount of energy.', '사소한 정원 일도 꽤 많은 에너지를 쓴다.', '일치 — burn many calories'),
   ('Caring for plants can help people stay focused on the present.', '식물을 돌보면 지금 이 순간에 집중하게 된다.', '일치'),
   ('Time spent among plants has been linked to a brighter mood.', '식물 사이에서 보내는 시간은 기분이 좋아지는 것과 관련 있다.', '일치 — elevate mood'),
   ("Seeing one's plants flourish can raise a person's self-esteem.", '식물이 잘 자라는 걸 보면 자존감이 높아질 수 있다.', '일치')], 0),
 ('9월 26번', ('d4', 1, 8), '불일치', [
   ('He completed his doctoral degree at Cornell in 1961.', '1961년 코넬에서 박사 학위를 받았다.', '일치'),
   ('He found that humpback whales produce long, complex sounds.', '혹등고래가 길고 복잡한 소리를 낸다는 것을 발견했다.', '일치'),
   ('His recording of whale songs became unexpectedly popular.', '고래 노래 음반이 뜻밖에 인기를 끌었다.', '일치 — a surprise hit'),
   ('He established an organization devoted to protecting the oceans.', '바다를 보호하는 단체를 세웠다.', '일치 — Ocean Alliance'),
   ('His research methods often caused harm to the whales he studied.', '그의 연구 방법은 고래에게 자주 해를 끼쳤다.', '✔ 불일치 — 해치지 않는 안전한 방법')], 4),
 ('9월 29번', ('d4', 10, 18), '일치', [
   ('Nervous animals tend to adapt easily to life in captivity.', '겁 많은 동물은 갇혀 사는 데 쉽게 적응한다.', '✘ 키우기 어려움'),
   ('Gazelles were among the animals hunted most often in parts of the Fertile Crescent.', '가젤은 비옥한 초승달 지대 일부에서 가장 자주 사냥된 동물이었다.', '✔'),
   ('Slower species usually run away at the first sign of danger.', '느린 종은 위험 신호가 보이자마자 달아난다.', '✘ 꼭 필요할 때까지 안 달아남'),
   ('Early settlers had little chance to tame gazelles.', '초기 정착민은 가젤을 길들일 기회가 거의 없었다.', '✘ 기회가 가장 많았음'),
   ('Gazelles can run at speeds of about 30 miles per hour.', '가젤은 시속 약 30마일로 달린다.', '✘ 시속 50마일(30피트는 뛰는 높이)')], 1),
 ('9월 32번', ('q32', 1, 8), '불일치', [
   ('The urge to sleep eventually overpowers efforts to stay awake.', '잠을 참으려 해도 결국 잠이 이긴다.', '일치'),
   ('Adenosine accumulates in the blood the longer we stay awake.', '깨어 있을수록 아데노신이 피에 쌓인다.', '일치'),
   ('The body breaks down adenosine while we sleep.', '자는 동안 몸이 아데노신을 분해한다.', '일치'),
   ('People can train their bodies to function well on less sleep.', '사람은 적게 자고도 잘 지내도록 몸을 훈련할 수 있다.', "✔ 불일치 — can't become accustomed"),
   ('Several short nights can leave a person with a sleep debt.', '며칠 적게 자면 수면 빚이 생긴다.', '일치')], 3),
 ('9월 36번', ('q36', 1, 10), '일치', [
   ('The tortoise spends most of its life without moving.', '거북은 삶의 대부분을 움직이지 않고 보낸다.', '✔ 90% 이상 움직이지 않음'),
   ('The tortoise is most active during the hottest summer days.', '거북은 가장 더운 여름날에 가장 활발하다.', '✘ 여름엔 굴속'),
   ('The tortoise gets most of its water by drinking from rivers.', '거북은 주로 강물을 마셔 물을 얻는다.', '✘ 식물·빗물 구덩이'),
   ('The tortoise needs fresh water at least once a month.', '거북은 적어도 한 달에 한 번은 물이 필요하다.', '✘ 1년 동안 안 마셔도 됨'),
   ('Park rangers encourage visitors to carry tortoises across roads.', '공원 관리인은 거북을 들어 길을 건네주라고 권한다.', '✘ 돕지 말라고 함')], 0),
 ('9월 38번', ('q38', 1, 8), '불일치', [
   ('Nonlinear systems let editors jump straight to any shot.', '비선형 시스템은 어느 장면이든 바로 찾아간다.', '일치 — random access'),
   ('Nonlinear systems can produce effects such as slow motion.', '비선형 시스템은 슬로 모션 같은 효과를 만든다.', '일치'),
   ('With nonlinear editing, the program length must be adjusted by hand.', '비선형 편집에서는 프로그램 길이를 손으로 맞춰야 한다.', '✔ 불일치 — 컴퓨터가 자동으로 맞춤'),
   ('Linear editing is compared to writing on a typewriter.', '선형 편집은 타자기로 글 쓰는 것에 비유된다.', '일치'),
   ('In nonlinear editing, errors can be corrected with a few keystrokes.', '비선형 편집에서는 키 몇 번으로 실수를 고친다.', '일치')], 2),
 ('YBM 3과 1·2', ('y1', 1, 17), '일치', [
   ('Katherine was the oldest of four children.', '캐서린은 네 남매 중 맏이였다.', '✘ 막내'),
   ('Her hometown allowed black students to attend high school.', '고향에서는 흑인 학생도 고등학교에 갈 수 있었다.', '✘ 갈 수 없어 이사함'),
   ('She entered college at the age of eighteen.', '18세에 대학에 들어갔다.', '✘ 15세 입학, 18세 졸업'),
   ('Her mentor promised her a job as a research mathematician.', '스승은 연구 수학자 자리를 약속했다.', "✘ \"That will be your problem.\""),
   ('After graduating, she became a teacher, the only path open to her at the time.', '졸업 후 그 당시 유일한 길이던 교사가 되었다.', '✔')], 4),
 ('YBM 3과 3', ('y2', 1, 14), '불일치', [
   ('It was in 1953 that Katherine began working at a NASA field center.', '1953년에야 NASA 연구소에서 일하기 시작했다.', '일치'),
   ('She was allowed to attend the research meetings from her very first day.', '첫날부터 연구 회의에 참석할 수 있었다.', '✔ 불일치 — 직접 물어서야 들어감'),
   ('Her male colleagues at first said women did not usually attend the meetings.', '남자 동료들은 처음에 여자들은 보통 회의에 안 간다고 했다.', '일치'),
   ('She co-wrote a paper on how to put a spacecraft into orbit.', '우주선을 궤도에 올리는 방법에 관한 논문을 함께 썼다.', '일치'),
   ('She became the first woman in her division to be credited as an author of a report.', '부서에서 처음으로 보고서 저자로 이름을 올린 여성이 되었다.', '일치')], 1),
 ('YBM 3과 4·5', ('y3', 1, 14), '일치', [
   ("NASA's electronic computer made no mistakes in its calculations.", 'NASA의 전자 컴퓨터는 계산 실수가 없었다.', '✘ 작은 오류가 많았음'),
   ('Katherine checked the figures using a modern digital calculator.', '캐서린은 최신 디지털 계산기로 확인했다.', '✘ 연필과 계산자'),
   ('It took Katherine less than a day to verify the calculations.', '확인하는 데 하루도 안 걸렸다.', '✘ 하루 반'),
   ('Katherine also contributed calculations to the mission that sent the first astronauts to the Moon.', '처음으로 달에 우주비행사를 보낸 임무에도 계산으로 기여했다.', '✔ Apollo 11'),
   ('She spent the rest of her life working at NASA.', '남은 평생을 NASA에서 일했다.', '✘ 1986년 은퇴 후 STEM 교육')], 3),
]
key = [x[4] for x in I]
assert all(key.count(j) == 2 for j in range(5)) and all(key[i] != key[i + 1] for i in range(9)), key
for x in I: assert sum(o[2].startswith('✔') for o in x[3]) == 1 and x[3][x[4]][2].startswith('✔'), x[0]
print('js1il', ''.join(C[k] for k in key))
def ex_of(x): return '핵심 ▶ 내용 %s — 선지는 본문을 어려운 말로 바꿔 쓴 문장\n선지별 ▶\n%s\n포인트 ▶ 숫자·주어·반대말(동사) 바꿔치기를 찾기' % (x[2], '\n'.join('%s %s (%s) — %s' % (C[i], o[0], o[1], o[2]) for i, o in enumerate(x[3])))
T = {'id': 'js1il', 'kind': 'exam', 'retry': 1, 'title': '실전 OMR · 중산고1 내용 일치·불일치 (시험 말 선지 · 2025 고1 9월 학평 + YBM(김) 3과) · 10문항', 'short': '내용 일치·불일치 (시험 말)', 'school': '중산고 1학년', 'minutes': 25,
     'note': '종이 시험지로 풀고 답만 입력해요. 선지는 본문을 어려운 말로 바꿔 쓴 문장 — 숫자·주어·반대말 바꿔치기를 찾으면 돼요.',
     'items': [{'n': k, 'src': x[0], 'stem': '%d번' % k, 'body': '', 'opts': list(C), 'en': False, 'ans': x[4], 'ex': ex_of(x), 'ctx': '', 'pts': 10, 'words': [], 'kos': []} for k, x in enumerate(I, 1)]}
if 'emit' in sys.argv:
    src = open(PATH, encoding='utf-8').read(); mk = 'ILJI-JS1-TESTS'
    src = re.sub(r'\n?/\* %s.*?/\* /%s \*/\n?' % (mk, mk), '\n', src, flags=re.S).rstrip('\n') + '\n'
    blk = '/* %s: 12/6 내용 일치·불일치 시험 말 (gen/ham/ilji.py · 손으로 고치지 말 것) */\n(function(){var P=window.PKG,N=[%s];P.tests=(P.tests||[]).filter(function(t){return t.id!=="js1il";}).concat(N);})();\n/* /%s */\n' % (mk, json.dumps(T, ensure_ascii=False), mk)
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
    hdr = '<table class="hdr"><tr><td class="tt">내용 일치·불일치 — 시험 말 선지%s<small>중산고1 · 2025 고1 9월 학평 + YBM(김) 3과 · 10문항 · 25분</small></td><td style="width:45mm">1학년 &nbsp;&nbsp; 반<br>이름</td></tr></table>' % (' · 정답과 해설' if keyp else '')
    top = ('<div class="tip">빠른 정답 ▶ ' + ' · '.join('%d %s' % (k, C[x[4]]) for k, x in enumerate(I, 1)) + '</div>') if keyp else '<div class="tip">선지는 본문 문장을 <b>어려운 말로 바꿔 쓴</b> 영어예요. 지문에서 같은 내용을 찾아 <b>숫자 · 누가 · 반대말</b>이 바뀌었는지만 보면 돼요.</div>'
    return '<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body>%s%s<div class="cols">%s</div></body></html>' % (CSS, hdr, top, ''.join(qs))
if 'pdf' in sys.argv:
    from playwright.sync_api import sync_playwright
    OUT = '/home/claude/out/ham'; os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for keyp, nm in ((False, '시험지'), (True, '정답해설')):
            hp = '%s/js1il_%d.html' % (OUT, keyp); open(hp, 'w', encoding='utf-8').write(paper(keyp)); pg.goto('file://' + hp); pg.wait_for_timeout(500)
            pg.pdf(path='%s/중산고1_내용일치_시험말_%s.pdf' % (OUT, nm), format='A4', print_background=True, margin={'top': '11mm', 'bottom': '12mm', 'left': '11mm', 'right': '11mm'})
        b.close()
    print('pdf ok')

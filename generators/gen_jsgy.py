# 11/30 중산중2 외부지문 '고양국제꽃박람회(Goyang International Flower Festival)' 완벽 대비 1세트 → m2-donga-yoon-L7 맨 끝 DAY exgy
# 지문은 선생님이 보낸 사진(5문장, 끊어 읽기 표) 그대로. 한 줄씩 완벽 학습 14단계(gen_bsrm3.py 구조) — 바꾼 문장은 원문과 같은지 전부 assert
# 시험 포인트: 가주어 it ~ to부정사(7과 문법) · 목적의 to부정사 · 수동태 is held · be popular with · 병렬(A, B, and C) · from around the world
import sys, json, re, subprocess
sys.path.insert(0, '/home/claude/srcrepo/generators')
from gencommon import write
path = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/proj/data/m2-donga-yoon-L7.js'
TITLE = 'Goyang International Flower Festival'
S = [("Goyang International Flower Festival is held every spring at Ilsan Lake Park.", "고양국제꽃박람회는 매년 봄 일산호수공원에서 열린다."),
     ("Many people visit the festival to see beautiful flowers from many countries.", "많은 사람들이 여러 나라에서 온 아름다운 꽃들을 보기 위해 그 축제를 방문한다."),
     ("Visitors can also enjoy flower shows, concerts, and fun activities.", "방문객들은 꽃 쇼, 콘서트, 그리고 재미있는 활동들도 즐길 수 있다."),
     ("The festival is colorful and popular with people of all ages.", "그 축제는 화려하고 모든 연령대의 사람들에게 인기가 있다."),
     ("It is wonderful to see flowers from around the world.", "전 세계에서 온 꽃들을 보는 것은 멋지다.")]
CH = [["Goyang International Flower Festival", "is held every spring", "at Ilsan Lake Park."], ["Many people visit the festival", "to see beautiful flowers", "from many countries."],
      ["Visitors can also enjoy", "flower shows, concerts,", "and fun activities."], ["The festival is colorful", "and popular with people of all ages."], ["It is wonderful", "to see flowers", "from around the world."]]
E = [s for s, _ in S]; K = [k for _, k in S]; TXT = ' '.join(E)
for c, s in zip(CH, E): assert ' '.join(c) == s
VOC = [("international", "국제적인"), ("festival", "축제"), ("be held", "열리다, 개최되다"), ("every spring", "매년 봄"), ("lake", "호수"), ("park", "공원"),
       ("visit", "방문하다"), ("from many countries", "여러 나라에서 온"), ("visitor", "방문객"), ("also", "또한, ~도"), ("enjoy", "즐기다"), ("flower show", "꽃 쇼(꽃 전시 공연)"),
       ("concert", "콘서트, 음악회"), ("activity", "활동"), ("fun", "재미있는"), ("colorful", "다채로운, 화려한"), ("be popular with", "~에게 인기가 있다"),
       ("people of all ages", "모든 연령대의 사람들"), ("wonderful", "멋진, 훌륭한"), ("from around the world", "전 세계에서 온")]
P1 = [("Goyang International Flower Festival is held every {spring|winter} at Ilsan Lake Park.", "꽃 축제 → 꽃이 피는 봄(spring)에 열려요."),
      ("Many people visit the festival to see beautiful {flowers|animals} from many countries.", "꽃 축제(Flower Festival)에서 보는 것 → 꽃(flowers)"),
      ("{Visitors|Teachers} can also enjoy flower shows, concerts, and fun activities.", "축제를 '방문한 사람들' → 방문객(visitors)"),
      ("The festival is {colorful|boring} and popular with people of all ages.", "인기가 있다(popular)와 함께 오는 좋은 말 → 다채로운(colorful). boring(지루한)이면 인기와 안 맞아요."),
      ("The festival is colorful and popular with people of all {ages|countries}.", "people of all ages = 모든 '연령대'의 사람들(아이부터 어른까지)"),
      ("It is {wonderful|terrible} to see flowers from around the world.", "전 세계 꽃을 보는 것 → 멋지다(wonderful). terrible(끔찍한) ✘"),
      ("Visitors can {also|never} enjoy flower shows, concerts, and fun activities.", "꽃 구경에 더해 '또한' 즐길 수 있다 → also")]
def tfx(b, kor, ev, why): return '정답 %s\n문장 해석 ▶ %s\n본문 ▶ %s\n왜 %s일까? ▶ %s' % ('T ✔' if b else 'F ✘', kor, ev, 'T' if b else 'F', why)
TF = [("The festival is held every autumn.", False, "그 축제는 매년 가을에 열린다.", "is held every spring", "가을(autumn)이 아니라 봄(spring) → F"),
      ("The festival takes place at Ilsan Lake Park.", True, "그 축제는 일산호수공원에서 열린다.", "at Ilsan Lake Park", "take place = be held(열리다) → T"),
      ("Visitors can see flowers only from Korea.", False, "방문객들은 한국 꽃만 볼 수 있다.", "beautiful flowers from many countries", "여러 나라(many countries)의 꽃 → '한국 꽃만'은 F"),
      ("Visitors can enjoy concerts at the festival.", True, "방문객들은 축제에서 콘서트를 즐길 수 있다.", "Visitors can also enjoy flower shows, concerts, and fun activities.", "concerts가 즐길 거리에 들어 있어요 → T"),
      ("The festival is popular only with children.", False, "그 축제는 아이들에게만 인기가 있다.", "popular with people of all ages", "모든 연령대(all ages)에게 인기 → '아이들에게만'은 F"),
      ("The festival takes place once a year.", True, "그 축제는 1년에 한 번 열린다.", "is held every spring", "매년 봄(every spring) = 1년에 한 번 → T"),
      ("Flower shows are not part of the festival.", False, "꽃 쇼는 축제의 일부가 아니다.", "flower shows, concerts, and fun activities", "꽃 쇼도 즐길 수 있어요 → F"),
      ("The writer thinks seeing flowers from around the world is wonderful.", True, "글쓴이는 전 세계의 꽃을 보는 것이 멋지다고 생각한다.", "It is wonderful to see flowers from around the world.", "마지막 문장 그대로 → T"),
      ("Only a few people visit the festival.", False, "소수의 사람들만 그 축제를 방문한다.", "Many people visit the festival", "많은 사람들(Many people)이 방문 → F")]
for _, b, _, ev, _ in TF: assert ev in TXT, ev
BOX = [TITLE]
def M(q, opts, ex, per=None, keep=None):
    d = {'n': TITLE, 'box': BOX, 'q': q, 'opts': opts, 'ex': ex}
    if per: d['per'] = per
    if keep is not None: d.update({'keep': True, 'a': keep})
    return d
MC1 = [
 M("글의 내용과 일치하지 <u>않는</u> 것은?", ["The festival shows flowers only from Asia.", "The festival is held at Ilsan Lake Park.", "Visitors can enjoy fun activities.", "The festival is held every spring.", "People of all ages like the festival."],
   "정답 근거: beautiful flowers from many countries / from around the world — 아시아만이 아니에요.\n· 바꿔 쓴 표현: popular with people of all ages = people of all ages like",
   [["축제는 아시아 꽃만 보여 준다.", "from many countries", "불일치 → 여러 나라·전 세계의 꽃"], ["축제는 일산호수공원에서 열린다.", "at Ilsan Lake Park", "일치"],
    ["방문객은 재미있는 활동을 즐길 수 있다.", "fun activities", "일치"], ["축제는 매년 봄에 열린다.", "is held every spring", "일치"], ["모든 연령대 사람들이 축제를 좋아한다.", "popular with people of all ages", "일치"]]),
 M("글의 내용과 일치하는 것은?", ["Visitors can watch flower shows and concerts.", "The festival is held in a big city hall.", "Only adults can visit the festival.", "Most flowers come from one country.", "The festival happens twice a year."],
   "정답 근거: Visitors can also enjoy flower shows, concerts, and fun activities.\n· 바꿔 쓴 표현: enjoy = watch, every spring = 1년에 한 번",
   [["방문객은 꽃 쇼와 콘서트를 볼 수 있다.", "Visitors can also enjoy flower shows, concerts", "일치"], ["축제는 큰 시청에서 열린다.", "at Ilsan Lake Park", "불일치 → 호수공원"],
    ["어른만 방문할 수 있다.", "people of all ages", "불일치 → 모든 연령대"], ["대부분의 꽃이 한 나라에서 온다.", "from many countries", "불일치 → 여러 나라"], ["축제는 1년에 두 번 열린다.", "every spring", "불일치 → 매년 봄 한 번"]]),
 M("글을 읽고 답할 수 <u>없는</u> 질문은?", ["How much is a ticket for the festival?", "Where is the festival held?", "When is the festival held?", "What can visitors enjoy at the festival?", "Who is the festival popular with?"],
   "정답 근거: 표 가격(ticket)은 글에 나오지 않아요.",
   [["축제 표는 얼마인가?", "Goyang International Flower Festival", "본문에 없음 → 답할 수 없음"], ["축제는 어디서 열리나?", "at Ilsan Lake Park", "일산호수공원"],
    ["축제는 언제 열리나?", "every spring", "매년 봄"], ["방문객은 무엇을 즐길 수 있나?", "flower shows, concerts, and fun activities", "꽃 쇼·콘서트·재미있는 활동"], ["축제는 누구에게 인기 있나?", "people of all ages", "모든 연령대"]]),
 M("글의 제목으로 가장 알맞은 것은?", ["A Colorful Flower Festival in Goyang", "How to Grow Flowers at Home", "The History of Ilsan Lake", "Popular Concerts in Seoul", "Why Flowers Die in Winter"],
   "고양에서 매년 봄 열리는, 세계의 꽃과 공연을 즐기는 화려한 축제 소개 → ①",
   [["고양의 화려한 꽃 축제", "The festival is colorful", "글 전체 내용"], ["집에서 꽃 기르는 법", "Goyang International Flower Festival", "본문에 없음"],
    ["일산호수의 역사", "at Ilsan Lake Park", "장소만 나옴, 역사 ✘"], ["서울의 인기 콘서트", "concerts", "콘서트는 즐길 거리 중 하나, 서울 ✘"], ["꽃이 겨울에 죽는 이유", "every spring", "본문에 없음"]]),
 M("글의 목적으로 가장 알맞은 것은?", ["축제를 소개하려고", "축제 취소를 알리려고", "꽃 기르는 법을 설명하려고", "공원 이용 규칙을 안내하려고", "콘서트 표를 팔려고"],
   "언제·어디서 열리고, 무엇을 볼 수 있고, 누구에게 인기 있는지 → 축제 소개",
   [["축제를 소개하려고", "is held every spring at Ilsan Lake Park", "언제·어디서·무엇을"], ["축제 취소를 알리려고", "is held every spring", "취소 이야기 없음"],
    ["꽃 기르는 법 설명", "beautiful flowers", "기르는 법 ✘"], ["공원 이용 규칙 안내", "Ilsan Lake Park", "규칙 ✘"], ["콘서트 표 판매", "concerts", "표 판매 ✘"]]),
]
for m in MC1:
    for p in m['per']: assert p[1] in TXT, p[1]
P2 = [("Goyang International Flower Festival {is held|holds} every spring at Ilsan Lake Park.", "축제가 '열리는' 것 → 수동태 be + p.p. (is held)"),
      ("Goyang International Flower Festival is {held|hold} every spring at Ilsan Lake Park.", "be동사 + 과거분사 → held (hold - held - held)"),
      ("Goyang International Flower Festival is held {every|all} spring at Ilsan Lake Park.", "매년 봄 = every spring (every + 단수 명사)"),
      ("Many people {visit|visits} the festival to see beautiful flowers from many countries.", "주어 Many people(복수) → visit"),
      ("Many people visit the festival {to see|seeing} beautiful flowers from many countries.", "'보기 위해' 목적 → to부정사 to see"),
      ("Many people visit the festival to see beautiful flowers from {many|much} countries.", "셀 수 있는 복수 countries → many"),
      ("Visitors can also {enjoy|enjoys} flower shows, concerts, and fun activities.", "조동사 can + 동사원형 → enjoy"),
      ("Visitors can also enjoy flower shows, concerts, and fun {activities|activity}.", "A, B, and C — 앞의 shows, concerts처럼 복수 → activities"),
      ("The festival is colorful and popular {with|to} people of all ages.", "~에게 인기가 있다 = be popular with"),
      ("The festival is colorful and popular with people of all {ages|age}.", "all + 복수 명사 → ages"),
      ("{It|That} is wonderful to see flowers from around the world.", "뒤의 to부정사를 대신하는 가주어 → It"),
      ("It is wonderful {to see|see} flowers from around the world.", "가주어 It ~ 진주어 to부정사 → to see"),
      ("It is {wonderful|wonderfully} to see flowers from around the world.", "be동사 뒤 보어 → 형용사 wonderful")]
VB = [("Goyang International Flower Festival is ___ every spring at Ilsan Lake Park.", "hold", ["held"], "수동태 be + p.p. → held"),
      ("Many people visit the festival ___ beautiful flowers from many countries.", "see", ["to see"], "목적(~하기 위해) → to see"),
      ("Visitors can also ___ flower shows, concerts, and fun activities.", "enjoy", ["enjoy"], "can + 동사원형"),
      ("It is wonderful ___ flowers from around the world.", "see", ["to see"], "가주어 It ~ to부정사")]
ER = [("Goyang International Flower Festival [[is]] [[holding]] [[every]] spring [[at]] Ilsan Lake Park.", 1, "held", "축제는 '열리는' 것 → is held (수동태)"),
      ("Many people [[visit]] the festival [[seeing]] [[beautiful]] flowers [[from]] many countries.", 1, "to see", "'보기 위해' → to see (목적의 to부정사)"),
      ("Visitors [[can]] also [[enjoys]] flower shows, [[concerts]], and fun [[activities]].", 1, "enjoy", "can + 동사원형 → enjoy"),
      ("The festival [[is]] [[colorful]] and popular [[to]] people of all [[ages]].", 2, "with", "be popular with = ~에게 인기 있다"),
      ("[[It]] is [[wonderfully]] [[to see]] flowers [[from]] around the world.", 1, "wonderful", "be동사의 보어 → 형용사 wonderful")]
fill = lambda s: re.sub(r'\{([^|}]*)\|[^}]*\}', r'\1', s)
for s, _ in P1 + P2: assert fill(s) in E, s
for s, v, a, _ in VB: assert s.replace('___', a[0]) in E, s
for s, w, fx, _ in ER:
    c = [0]
    def rp(m):
        c[0] += 1; return fx if c[0] - 1 == w else m.group(1)
    assert len(re.findall(r'\[\[(.*?)\]\]', s)) == 4 and re.sub(r'\[\[(.*?)\]\]', rp, s) in E, s
ORD = [E]
FLOWO = ['축제 소개(언제·어디서) → 많은 사람이 여러 나라 꽃을 보러 옴 → 또한(also) 꽃 쇼·콘서트·활동 → 화려하고 모든 연령에 인기 → 전 세계 꽃을 보는 건 멋지다(마무리)']
INS = [(E, 1, "'Many people visit the festival' 뒤에 와야 다음 문장의 also(~도 또한)가 자연스러워요. 꽃 구경 → 또한 쇼·콘서트를 즐김.")]
ODD = [([E[0], E[1], "Spring is the best season for planting rice in Korea.", E[2], E[3]], 2, "축제 소개 글인데 '모내기에 좋은 계절'은 관계없는 내용이에요."),
       ([E[1], E[2], E[3], "Many people do not like to visit crowded places.", E[4]], 3, "축제가 인기 있다는 흐름인데 '붐비는 곳을 싫어한다'는 관계없는 내용이에요.")]
BL = [("Visitors can ____ flower shows, concerts, and fun activities.", ["also enjoy", "never see", "not join", "only sell"], "꽃 구경에 더해 '또한 즐길 수 있다' → also enjoy"),
      ("The festival is colorful and ____ people of all ages.", ["popular with", "afraid of", "different from", "bad for"], "모든 연령대에게 '인기 있다' → popular with"),
      ("It is wonderful to see flowers ____.", ["from around the world", "only in Goyang", "in the winter", "at night"], "여러 나라의 꽃 → 전 세계에서 온(from around the world)")]
for s, o, _ in BL: assert s.replace('____', o[0]) in E, s
GM = [
 {"q": "다음 문장과 의미가 같은 것은?<br><b>It is wonderful to see flowers from around the world.</b>", "opts": ["To see flowers from around the world is wonderful.", "To see flowers from around the world are wonderful.", "See flowers from around the world is wonderful.", "It is wonderful see flowers from around the world.", "That is wonderful to seeing flowers from around the world."],
  "ex": "가주어 It ~ 진주어 to부정사 = To부정사 주어(단수 취급 → is)"},
 {"q": "밑줄 친 It과 쓰임이 같은 것은?<br><b><u>It</u> is wonderful to see flowers from around the world.</b>", "opts": ["It is fun to visit a flower festival.", "It is spring now.", "It is my new bag.", "It is very cold today.", "It is seven o'clock."],
  "ex": "본문 It = 가주어(뒤의 to부정사를 대신) → ① / ②④⑤ 비인칭 주어(계절·날씨·시간) ③ 대명사(그것)"},
 {"q": "밑줄 친 <u>to see</u>와 쓰임이 같은 것은?<br><b>Many people visit the festival <u>to see</u> beautiful flowers.</b>", "opts": ["She went to the park to take pictures.", "I want to see the flowers.", "It is fun to see the flowers.", "My dream is to see the world.", "To see flowers is wonderful."],
  "ex": "본문 to see = ~하기 위해(목적) → ① 사진을 찍기 위해 / ② 목적어 ③ 진주어 ④ 보어 ⑤ 주어(모두 '~하는 것')"},
 {"q": "다음 문장을 바르게 바꾼 것은?<br><b>People hold the festival every spring.</b>", "opts": ["The festival is held every spring.", "The festival is hold every spring.", "The festival held every spring.", "The festival is holding every spring.", "The festival was holded every spring."],
  "ex": "수동태: be + p.p. → is held (hold - held - held)"},
 {"q": "빈칸에 알맞은 것은?<br><b>The festival is popular ______ people of all ages.</b>", "opts": ["with", "to", "of", "at", "in"], "ex": "be popular with + 사람: ~에게 인기가 있다"},
 {"q": "우리말을 영어로 바르게 옮긴 것은?<br><b>전 세계에서 온 꽃들을 보는 것은 멋지다.</b>", "opts": ["It is wonderful to see flowers from around the world.", "It is wonderful seeing flowers around from the world.", "That is wonderful to see flowers from around the world.", "It is wonderfully to see flowers from around the world.", "It are wonderful to see flowers from around the world."],
  "ex": "가주어 It + is + 형용사 wonderful + to see + from around the world(전 세계에서 온)"},
]
passage = [["#", "외부지문 · 중산중2 프린트 (끊어 읽기 표)", ""], ["", TITLE, "고양국제꽃박람회"]] + [["", s, k] for s, k in S]
D = {'id': 'exgy', 'name': '', 'range': '외부지문 · 고양국제꽃박람회 완벽 대비', 'story': 'Goyang International Flower Festival · 5문장 한 줄씩, 끊어 읽기부터 문법·내용까지 — 이것만 하면 다 외워져요',
     'passage': passage, 'steps': [
  {'type': 'vocab', 'title': '핵심어휘·숙어', 'quizN': 15, 'items': [list(v) for v in VOC]},
  {'type': 'scramble', 'title': '끊어 읽기 덩어리 맞추기 (14덩어리)', 'guide': '사진의 끊어 읽기(/) 단위 그대로예요. 우리말에 맞게 단어를 눌러 덩어리를 완성하세요.',
   'items': [{'ko': kc, 'en': c} for row, krow in zip(CH, [["고양국제꽃박람회는", "매년 봄 열린다", "일산호수공원에서"], ["많은 사람들이 그 축제를 방문한다", "아름다운 꽃들을 보기 위해", "여러 나라에서 온"],
             ["방문객들은 또한 즐길 수 있다", "꽃 쇼, 콘서트,", "그리고 재미있는 활동들을"], ["그 축제는 다채롭다", "그리고 모든 연령대의 사람들에게 인기가 있다"], ["멋지다", "꽃들을 보는 것은", "전 세계에서 온"]]) for c, kc in zip(row, krow)]},
  {'type': 'pick', 'title': '어휘선택', 'guide': '문맥에 맞는 낱말을 고르세요.', 'items': [{'s': s, 'ex': e} for s, e in P1]},
  {'type': 'tf', 'title': 'T/F 내용 확인', 'guide': '본문 내용과 일치하면 T, 다르면 F를 고르세요. 바꿔 쓴 표현(take place = be held 등)에 주의!', 'items': [[a, b, tfx(b, k, ev, why), None, ev] for a, b, k, ev, why in TF]},
  {'type': 'mc', 'title': '일치·불일치·제목·목적', 'guide': '선택지는 본문 표현을 조금 바꿔 썼어요. 해설의 "바꿔 쓴 표현"을 꼭 확인하세요.', 'items': MC1},
  {'type': 'pick', 'title': '어법선택', 'guide': '어법상 알맞은 것을 고르세요.', 'items': [{'s': s, 'ex': e} for s, e in P2]},
  {'type': 'verb', 'title': '동사변형', 'guide': '( ) 안의 동사를 알맞은 형태로 바꿔 쓰세요.', 'items': [{'s': s, 'v': v, 'a': a, 'ex': e} for s, v, a, e in VB]},
  {'type': 'error', 'title': '오류찾기', 'guide': '어법상 틀린 곳을 고르세요.', 'items': [{'s': s, 'w': w, 'fix': f, 'ex': e} for s, w, f, e in ER]},
  {'type': 'scramble', 'title': '본문 스크램블 (5문장 전부)', 'guide': '우리말에 맞게 단어를 눌러 문장을 완성하세요.', 'items': [{'ko': k, 'en': s} for s, k in S]},
  {'type': 'order', 'title': '문장순서', 'guide': '5문장을 본문 순서대로 눌러서 배열하세요.', 'items': [{'lines': l, 'flow': [f]} for l, f in zip(ORD, FLOWO)]},
  {'type': 'insert', 'title': '문장삽입', 'guide': '주어진 문장이 들어가기에 가장 알맞은 곳을 고르세요.', 'items': [{'lines': l, 'given': g, 'ex': e} for l, g, e in INS]},
  {'type': 'odd', 'title': '어색한 문장', 'guide': '글의 흐름과 관계없는 문장을 고르세요.', 'items': [{'lines': l, 'odd': o, 'ex': e} for l, o, e in ODD]},
  {'type': 'blank', 'title': '빈칸추론', 'guide': '빈칸에 들어갈 말로 가장 알맞은 것을 고르세요.', 'items': [{'s': s, 'opts': o, 'ex': e} for s, o, e in BL]},
  {'type': 'mc', 'title': '핵심문법 (가주어 it · to부정사 · 수동태)', 'guide': '알맞은 답을 고르세요.', 'items': GM},
]}
src = open(path, encoding='utf-8').read()
cut = re.search(r'\n/\* [A-Z0-9]+-TESTS', src).start() + 1
head, tail = src[:cut], src[cut:]
PK = json.loads(subprocess.check_output(['node', '-e', "global.window={};eval(require('fs').readFileSync(0,'utf8'));process.stdout.write(JSON.stringify(window.PKG))"], input=head.encode()))
head = head[:head.index('window.PKG')]
PK['days'] = [d for d in PK['days'] if d['id'] != 'exgy'] + [D]
for i, d in enumerate(PK['days']): d['name'] = 'DAY %d' % (i + 1)
if 'gen_jsgy' not in head: head = head.rstrip('\n') + '\n/* 11/30: 외부지문 고양국제꽃박람회 DAY exgy 맨 끝 (generators/gen_jsgy.py) */\n'
write(PK, path, head)
open(path, 'a', encoding='utf-8').write(tail)
print(D['range'], PK['days'][-1]['name'], [len(s['items']) for s in D['steps']])

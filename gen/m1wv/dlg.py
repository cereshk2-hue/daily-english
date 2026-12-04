# 12/4 중산중1 5·6·7과 '대화문 확인학습 (시험 직전)' DAY 3개 (선생님: 대화문 확인학습이 빠짐 — 순서·삽입·일치불일치·주요표현 쓰기)
# ① 주요 표현 쓰기 = 원문판(l5b·l6·l7 HTML) 1쪽 노란·초록 칠 → 빈칸(우리말 + 첫 글자) ② 대화 순서(주어진 줄 + (A)(B)(C)(D), 질문↔대답으로 답 하나뿐인 것만)
# ③ 대화 삽입(답 한 곳) ④ 일치·불일치 T/F ⑤ 대화 내용 객관식 → m1-donga-yoon-L6 맨 끝 /* M1DV-DAYS */. 'python3 dlg.py emit'
import sys, re, json, subprocess, itertools
from bs4 import BeautifulSoup
OUT = '/home/claude/out/m1wv/'
path = '/home/claude/proj/data/m1-donga-yoon-L6.js'
P = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('%s');process.stdout.write(JSON.stringify(window.PKG))" % path]))
D = {d['id']: d['passage'] for d in P['days']}
DLG = {'5': ('c5a', 'c5b'), '6': ('c6a', 'c6b'), '7': ('c7a', 'c7b')}
LINES, KO = {}, {}
for n, ids in DLG.items():
    for pid in ids:
        for sp, en, ko in D[pid]:
            if sp != '#': LINES[en] = sp; KO[en] = ko
FULL = {n: ' '.join(r[1] for pid in DLG[n] for r in D[pid]) for n in DLG}
def S(e):
    sp = None
    if '|' in e: sp, e = e.split('|', 1)   # 같은 말이 두 대화에 나오면(Sure. No problem.) 말한 사람을 직접 적음
    assert e in LINES, e; return ('%s: %s' % (sp or LINES[e], e), KO[e])
L = 'ABCD'; C = '①②③④⑤'
def hint(ph): return ' '.join(w[0] + '_' * max(1, len(re.sub(r"[^A-Za-z']", '', w)) - 1) if re.match(r'[A-Za-z]', w) else w for w in ph.split())
def order_item(tag, given, chunks, perm, clue):
    given = [S(e) for e in given]; chunks = [[S(e) for e in c] for c in chunks]
    n = len(chunks); assert sorted(perm) == list(range(n)) and perm != list(range(n))
    shown = sorted(range(n), key=lambda k: perm[k])
    box = ('<span class="exam-box en">%s</span>' % '<br>'.join(e for e, _ in given) +
           ''.join('<span class="exam-box en"><b>(%s)</b> %s</span>' % (L[perm[k]], '<br>'.join(e for e, _ in chunks[k])) for k in shown))
    right = '-'.join('(%s)' % L[perm[k]] for k in range(n))
    others = sorted(['-'.join('(%s)' % L[x] for x in p) for p in itertools.permutations(range(n)) if '-'.join('(%s)' % L[x] for x in p) != right],
                    key=lambda o: (sum(a != b for a, b in zip(o.split('-'), right.split('-'))), o))
    ex = '핵심 ▶ %s\n흐름 ▶ %s\n포인트 ▶ %s' % (right, ' → '.join('(%s) %s' % (L[perm[k]], ' '.join(ko for _, ko in chunks[k])) for k in range(n)), clue)
    return {'q': '<b>주어진 말 다음에 이어질 대화의 순서로 알맞은 것은?</b> <span class="gl">(%s)</span>%s' % (tag, box), 'opts': [right] + others[:4], 'sort': True, 'ex': ex}
def insert_item(lines, g, clue):
    ls = [S(e)[0] for e in lines]; assert 1 <= g < len(ls)
    return {'lines': ls, 'given': g, 'ex': '핵심 ▶ %s번 자리\n포인트 ▶ %s' % (C[g - 1], clue)}
def tfx(b, kor, ev, why): return '정답 %s\n문장 해석 ▶ %s\n대화 ▶ %s\n왜 %s일까? ▶ %s' % ('T ✔' if b else 'F ✘', kor, ev, 'T' if b else 'F', why)
X = {}
X['5'] = dict(
 O=[('5과 대화 1', ["Excuse me, but you must not talk on the phone here."], [["I'm terribly sorry. I'll turn off my phone."], ["You don't have to. Texting is OK."], ["I see. Thank you."]], [2, 0, 1],
     "사과하며 폰을 끄겠다 → 그럴 필요 없다(don't have to), 문자는 OK → 알겠어요"),
    ('5과 대화 3', ["May I go to the video room, Mom?"], [["Of course, but don't run."], ["Why not?"], ["Look at that sign. You must not run inside the museum."]], [1, 2, 0],
     "허락 + 뛰지 마 → Why not?(왜요?) → 표지판, 박물관 안에서 뛰면 안 됨(이유)"),
    ('5과 대화 4', ["May I take food into the museum?"], [["No, you may not. You must not bring any food inside."], ["How about water?"], ["Only bottled water is OK."]], [2, 1, 0],
     "음식 안 됨 → How about water?(물은요?) → 병에 든 물만 OK"),
    ('5과 대화 5', ["Everybody, look over here, please. This is Sunflowers by Van Gogh."], [["Wow, this is my favorite painting. May I take a picture of it?"], ["Yes, you may, but you must not use the flash."], ["Why not? It's a little dark in here."], ["I'm sorry, but using the flash can damage paintings."]], [1, 3, 0, 2],
     "사진 찍어도 되나요? → 되지만 플래시는 금지 → Why not? 어두운데 → 플래시가 그림을 훼손(이유)"),
    ('5과 대화 5', ["Why not? It's a little dark in here."], [["I'm sorry, but using the flash can damage paintings."], ["Oh, I didn't know that."], ["Everyone, we'll move on to Monet's paintings next."], ["Great!"]], [2, 0, 3, 1],
     "왜요? → 플래시가 그림 훼손 → 몰랐어요 → 다음은 모네 → 좋아요")],
 I=[(["Excuse me, but you must not talk on the phone here.", "I'm terribly sorry. I'll turn off my phone.", "You don't have to. Texting is OK.", "I see. Thank you."], 2,
     "'폰을 끄겠다' 바로 뒤 → 그럴 필요 없다(You don't have to). 뒤의 '알겠어요, 고마워요'가 이 말에 대한 대답"),
    (["May I go to the video room, Mom?", "Of course, but don't run.", "Why not?", "Look at that sign. You must not run inside the museum."], 2,
     "'뛰지 마' → Why not?(왜요?) → 표지판을 보라는 이유가 이어짐"),
    (["Everybody, look over here, please. This is Sunflowers by Van Gogh.", "Wow, this is my favorite painting. May I take a picture of it?", "Yes, you may, but you must not use the flash.",
      "Why not? It's a little dark in here.", "I'm sorry, but using the flash can damage paintings.", "Oh, I didn't know that."], 4,
     "Why not?(왜요?) 바로 뒤에 이유(플래시가 그림 훼손) → 뒤 '몰랐어요'가 이 이유에 대한 대답")],
 TF=[("The boy can send text messages here.", True, "소년은 여기서 문자를 보낼 수 있다.", "Texting is OK.", "문자는 괜찮다고 했어요."),
     ("The girl may touch the golden bear.", False, "소녀는 황금 곰을 만져도 된다.", "No, you may not.", "안 된다고 했어요(금지)."),
     ("The boy's mom doesn't let him go to the video room.", False, "소년의 엄마는 그가 비디오방에 가지 못하게 한다.", "Of course, but don't run.", "가도 되지만(Of course) 뛰지만 말라고 했어요."),
     ("People must not run inside the museum.", True, "박물관 안에서 뛰면 안 된다.", "You must not run inside the museum.", "표지판 내용 그대로예요."),
     ("The boy can take bottled water into the museum.", True, "소년은 병에 든 물을 박물관에 가지고 들어갈 수 있다.", "Only bottled water is OK.", "병에 든 물만 괜찮아요."),
     ("Sunflowers is a painting by Monet.", False, "해바라기는 모네의 그림이다.", "This is Sunflowers by Van Gogh.", "반 고흐의 그림이에요. 모네는 다음에 볼 그림."),
     ("The girl can use the flash because it is dark.", False, "소녀는 어두워서 플래시를 쓸 수 있다.", "you must not use the flash", "어두워도 플래시는 금지예요."),
     ("Using the flash can damage paintings.", True, "플래시를 쓰면 그림이 손상될 수 있다.", "using the flash can damage paintings", "안내원이 말한 이유예요.")],
 MC={'q': '대화 5의 내용과 일치하지 <u>않는</u> 것은?', 'opts': ['소녀는 사진을 찍을 수 없다.', '해바라기는 소녀가 가장 좋아하는 그림이다.', '플래시를 쓰면 그림이 손상될 수 있다.', '소녀는 플래시가 그림을 해친다는 것을 몰랐다.', '다음에는 모네의 그림을 볼 것이다.'],
     'ex': '핵심 ▶ Yes, you may, but you must not use the flash. → 사진은 찍어도 됨(플래시만 금지)\n포인트 ▶ 허락 + 금지가 같이 나오면 무엇이 허락이고 무엇이 금지인지 구별'})
X['6'] = dict(
 O=[('6과 대화 2', ["For here or to go?"], [["For here, please. And can you please put my smoothie in a plastic cup, not in a glass?"], ["I'm sorry, but we don't use single-use plastic cups inside the café."], ["Oh, I see."]], [2, 0, 1],
     "여기서 먹을게요 + 플라스틱 컵 부탁 → 거절(I'm sorry, but + 이유) → 알겠어요"),
    ('6과 대화 3', ["Look. Somebody forgot to turn off the water."], [["Again? People are so forgetful."], ["I know. Can you run over there and turn off the water?"], ["B|Sure. No problem."]], [1, 2, 0],
     "또? 잘 잊어버려 → 맞아, 가서 물 좀 잠가 줄래?(부탁) → 그럼(수락)"),
    ('6과 대화 5', ["Hi, Yuna. What are you doing here?"], [["Hi, Alex. I'm plogging with my club members."], ["Excuse me?"], ["Plogging. It means jogging and picking up trash at the same time."], ["Sounds cool! So you're a member of a plogging club."]], [2, 0, 3, 1],
     "뭐 해? → 플로깅 중 → Excuse me?(뭐라고?) → 플로깅 뜻 설명 → 멋지다, 동아리 회원이구나"),
    ('6과 대화 5', ["Sounds cool! So you're a member of a plogging club."], [["Yes. We plog together every Saturday morning from 10 to 12. Interested?"], ["Well, I'll think about it."], ["OK. By the way, can you please help me with this trash bag? It's heavy."], ["Sure. No problem."]], [1, 3, 0, 2],
     "응, 토요일 10~12시, 관심 있어? → 생각해 볼게 → By the way(그런데) 쓰레기봉투 좀 도와줄래? → 그럼")],
 I=[(["For here or to go?", "For here, please. And can you please put my smoothie in a plastic cup, not in a glass?", "I'm sorry, but we don't use single-use plastic cups inside the café.", "Oh, I see."], 2,
     "플라스틱 컵 부탁 → 거절(I'm sorry, but ~) → 뒤 '아, 알겠어요'가 거절에 대한 대답"),
    (["Look. Somebody forgot to turn off the water.", "Again? People are so forgetful.", "I know. Can you run over there and turn off the water?", "B|Sure. No problem."], 2,
     "'잘 잊어버려' → I know(맞아) + 부탁 → 뒤 Sure. No problem.(수락)"),
    (["Hi, Yuna. What are you doing here?", "Hi, Alex. I'm plogging with my club members.", "Excuse me?", "Plogging. It means jogging and picking up trash at the same time.", "Sounds cool! So you're a member of a plogging club."], 3,
     "Excuse me?(뭐라고?) 바로 뒤 → 플로깅 뜻 설명(It means ~)"),
    (["Sounds cool! So you're a member of a plogging club.", "Yes. We plog together every Saturday morning from 10 to 12. Interested?", "Well, I'll think about it.", "OK. By the way, can you please help me with this trash bag? It's heavy.", "Sure. No problem."], 3,
     "생각해 볼게 → OK. By the way(화제 바꾸기) 부탁 → 뒤 Sure. No problem.(수락)")],
 TF=[("The air conditioner is on.", True, "에어컨이 켜져 있다.", "The air conditioner is on.", "문을 닫아 달라는 이유예요."),
     ("The café uses single-use plastic cups inside.", False, "카페는 안에서 일회용 플라스틱 컵을 쓴다.", "we don't use single-use plastic cups inside the café", "카페 안에서는 쓰지 않아요."),
     ("The boy agrees to turn off the water.", True, "소년은 물을 잠그는 것에 동의한다.", "Sure. No problem.", "부탁에 '그럼'이라고 수락했어요."),
     ("The girl carries the box to her dad's car.", False, "소녀는 아빠의 차로 상자를 옮긴다.", "I'm really sorry, Dad, but I'm late for my class.", "수업에 늦어서 거절했어요."),
     ("Plogging means jogging and picking up trash at the same time.", True, "플로깅은 조깅과 쓰레기 줍기를 동시에 하는 것이다.", "It means jogging and picking up trash at the same time.", "Yuna의 설명 그대로예요."),
     ("Yuna's club plogs every Sunday afternoon.", False, "Yuna의 동아리는 매주 일요일 오후에 플로깅을 한다.", "every Saturday morning from 10 to 12", "토요일 아침 10~12시예요."),
     ("Alex joins the plogging club right away.", False, "Alex는 바로 플로깅 동아리에 들어간다.", "Well, I'll think about it.", "생각해 보겠다고만 했어요."),
     ("Alex agrees to help Yuna with the trash bag.", True, "Alex는 Yuna의 쓰레기봉투를 도와주기로 한다.", "Sure. No problem.", "부탁을 수락했어요.")],
 MC={'q': '대화 5의 내용과 일치하지 <u>않는</u> 것은?', 'opts': ['Alex는 플로깅 동아리에 가입하기로 했다.', 'Yuna는 동아리 회원들과 플로깅을 하고 있다.', '플로깅은 조깅과 쓰레기 줍기를 함께 하는 것이다.', '동아리는 토요일 아침 10시부터 12시까지 활동한다.', 'Yuna의 쓰레기봉투는 무겁다.'],
     'ex': "핵심 ▶ Well, I'll think about it. → 생각해 보겠다고만 함(가입 ✘)\n포인트 ▶ I'll think about it. = 바로 결정하지 않음"})
X['7'] = dict(
 O=[('7과 대화 1', ["What do you want to be in the future, Minsu?"], [["I want to be a sports reporter."], ["Oh, really? Do you watch a lot of sports games?"], ["Yes, I do. I'm interested in all kinds of sports."]], [2, 0, 1],
     "장래 희망? → 스포츠 기자 → 경기를 많이 보니? → 응(Yes, I do), 모든 스포츠에 관심"),
    ('7과 대화 2', ["David, what are you making?"], [["I'm making pizza and pasta."], ["They look delicious. Are you interested in Italian food?"], ["Yes, I am. I want to be a world-famous chef in the future!"]], [1, 2, 0],
     "뭐 만들어? → 피자와 파스타 → They(= 피자와 파스타) 맛있어 보여, 관심 있니? → Yes, I am. 요리사가 꿈"),
    ('7과 대화 3', ["What's this music, Hojin? It's awesome."], [["I'm writing a song with this computer program."], ["You're very good. Do you want to be a songwriter?"], ["Yes, I'm really interested in writing songs."]], [2, 1, 0],
     "이 음악 뭐야? → 프로그램으로 작곡 중 → 잘한다, 작곡가가 되고 싶니? → 응, 작곡에 관심"),
    ('7과 대화 4', ["Are you interested in fashion, Jacob?"], [["Yes, I love to make clothes."], ["Really? That's so cool!"], ["Thanks. I want to be a fashion designer. I'll make clothes for you someday."]], [1, 0, 2],
     "패션에 관심 있니? → 옷 만드는 걸 좋아해 → 정말? 멋지다 → Thanks, 패션 디자이너가 꿈"),
    ('7과 대화 5', ["Jiho, why don't we try this? We can fly an airplane!"], [["Sure. It looks like fun!"], ["Do you want to be a pilot in the future?"], ["Yes, I'm interested in flying airplanes. How about you, Lucy?"], ["I'm interested in making airplanes, not flying. I want to be an airplane engineer."]], [3, 1, 0, 2],
     "해 보자 → 좋아 → 조종사가 되고 싶니? → 응, How about you? → 나는 만들기(엔지니어)"),
    ('7과 대화 5', ["I'm interested in making airplanes, not flying. I want to be an airplane engineer."], [["That sounds cool!"], ["Thank you. I want to make an airplane someday!"], ["Let's fly this airplane, and then we can try making an airplane, too."], ["Good idea."]], [0, 2, 1, 3],
     "엔지니어가 꿈 → 멋지다 → 고마워, 언젠가 비행기를 만들고 싶어 → 이거 타고 그다음 만들기도 해 보자 → 좋은 생각")],
 I=[(["What do you want to be in the future, Minsu?", "I want to be a sports reporter.", "Oh, really? Do you watch a lot of sports games?", "Yes, I do. I'm interested in all kinds of sports."], 2,
     "Do you ~? 질문 뒤 → Yes, I do.(대답) — 질문이 바로 앞에 있어야 해요"),
    (["David, what are you making?", "I'm making pizza and pasta.", "They look delicious. Are you interested in Italian food?", "Yes, I am. I want to be a world-famous chef in the future!"], 2,
     "They = 앞의 pizza and pasta / Are you ~? 질문 → 뒤 Yes, I am."),
    (["Jiho, why don't we try this? We can fly an airplane!", "Sure. It looks like fun!", "Do you want to be a pilot in the future?", "Yes, I'm interested in flying airplanes. How about you, Lucy?",
      "I'm interested in making airplanes, not flying. I want to be an airplane engineer."], 3,
     "Do you want to be a pilot? → Yes + How about you? → 뒤 Lucy의 대답"),
    (["That sounds cool!", "Thank you. I want to make an airplane someday!", "Let's fly this airplane, and then we can try making an airplane, too.", "Good idea."], 2,
     "Let's ~(제안) → 뒤 Good idea.(좋은 생각)")],
 TF=[("Minsu wants to be a sports reporter.", True, "민수는 스포츠 기자가 되고 싶어 한다.", "I want to be a sports reporter.", "대화 1 그대로예요."),
     ("David is making Korean food.", False, "David는 한국 음식을 만들고 있다.", "I'm making pizza and pasta.", "피자와 파스타(이탈리아 음식)예요."),
     ("David wants to be a world-famous chef.", True, "David는 세계적인 요리사가 되고 싶어 한다.", "I want to be a world-famous chef in the future!", "대화 2 그대로예요."),
     ("Hojin is writing a song with a computer program.", True, "호진이는 컴퓨터 프로그램으로 노래를 쓰고 있다.", "I'm writing a song with this computer program.", "대화 3 그대로예요."),
     ("Jacob wants to be a chef.", False, "Jacob은 요리사가 되고 싶어 한다.", "I want to be a fashion designer.", "패션 디자이너예요."),
     ("Jacob says he will make clothes for the girl someday.", True, "Jacob은 언젠가 소녀에게 옷을 만들어 주겠다고 한다.", "I'll make clothes for you someday.", "대화 4 마지막 말이에요."),
     ("Jiho is interested in flying airplanes.", True, "지호는 비행기 조종에 관심이 있다.", "I'm interested in flying airplanes.", "대화 5 그대로예요."),
     ("Lucy wants to be a pilot.", False, "Lucy는 조종사가 되고 싶어 한다.", "I want to be an airplane engineer.", "비행기를 만드는 엔지니어예요(조종 ✘).")],
 MC={'q': '대화 5의 내용과 일치하지 <u>않는</u> 것은?', 'opts': ['Lucy는 비행기 조종에 관심이 있다.', '지호는 조종사가 되고 싶어 한다.', 'Lucy는 비행기 엔지니어가 되고 싶어 한다.', '두 사람은 비행기 조종을 먼저 해 볼 것이다.', 'Lucy는 언젠가 비행기를 만들고 싶어 한다.'],
     'ex': "핵심 ▶ I'm interested in making airplanes, not flying. → Lucy는 조종이 아니라 만들기\n포인트 ▶ A, not B = B가 아니라 A"})
DAYS = []
for n, f in (('5', 'l5b.html'), ('6', 'l6.html'), ('7', 'l7.html')):
    s = BeautifulSoup(open(OUT + f, encoding='utf-8').read(), 'html.parser')
    fill = []
    for ln in s.select('.page')[0].select('.box .ln'):
        en_el = ln.select_one('.en'); en = en_el.get_text(); ko = ln.select_one('.ko').get_text().strip(); sp = ln.select_one('.sp').get_text().strip()
        assert en in LINES, en
        for b in en_el.select('b.k, b.g, b.v'):
            ph = b.get_text(); idx = sum(len(x.get_text() if hasattr(x, 'get_text') else str(x)) for x in reversed(list(b.previous_siblings)))
            assert en[idx:idx + len(ph)] == ph, (en, ph)
            fill.append({'s': '%s: %s' % (sp, en[:idx] + '___' + en[idx + len(ph):]), 'v': ko + ' · ' + hint(ph), 'a': [ph],
                         'ex': '핵심 ▶ %s: %s\n포인트 ▶ 원문판 칠한 표현 — 첫 글자: %s' % (sp, en, hint(ph))})
    x = X[n]
    for tag, g, cs, perm, clue in x['O']:
        flat = g + [e for c in cs for e in c]
        txt = ' '.join(e.split('|')[-1] for e in flat)
        assert txt in ' '.join(r[1] for pid in DLG[n] for r in D[pid] if r[0] != '#'), tag   # 원래 대화에서 이어진 줄
    for ls, g, clue in x['I']:
        assert ' '.join(e.split('|')[-1] for e in ls) in ' '.join(r[1] for pid in DLG[n] for r in D[pid] if r[0] != '#'), ls[0]
    for t in x['TF']: assert t[3] in FULL[n], t[3]
    passage = [[r[0], r[1], r[2]] for pid in DLG[n] for r in D[pid]]
    DAYS.append({'id': 'dv%s' % n, 'name': '', 'range': '%s과 대화문 확인학습 (시험 직전)' % n, 'story': '주요 표현 쓰기 → 대화 순서 → 대화 삽입 → 일치·불일치', 'passage': passage, 'steps': [
        {'type': 'verb', 'title': '주요 표현 쓰기', 'ph': '빈칸에 들어갈 표현', 'guide': '원문판 대화문에서 노란·초록으로 칠한 표현이에요. 우리말과 첫 글자 힌트를 보고 빈칸을 채워요. 대소문자는 안 봐요.', 'items': fill},
        {'type': 'mc', 'title': '대화 순서', 'guide': '주어진 말 다음에 이어질 순서를 골라요. 질문 ↔ 대답, Why not?·How about ~? 같은 말이 단서예요.', 'items': [order_item(*o) for o in x['O']]},
        {'type': 'insert', 'title': '대화 삽입', 'guide': '주어진 말이 들어갈 곳을 골라요. 바로 앞 말에 대한 대답인지, 바로 뒤 말이 이 말에 대한 대답인지 확인해요.', 'items': [insert_item(*i) for i in x['I']]},
        {'type': 'tf', 'title': '일치·불일치 T/F', 'guide': '대화 내용과 맞으면 T, 다르면 F를 골라요.', 'items': [[a, b, tfx(b, k, ev, why), None, ev] for a, b, k, ev, why in x['TF']]},
        {'type': 'mc', 'title': '대화 내용 확인', 'guide': '알맞은 답을 골라요.', 'items': [x['MC']]}]})
    print(n, '표현', len(fill), '순서', len(x['O']), '삽입', len(x['I']), 'TF', len(x['TF']))
if 'emit' in sys.argv:
    src = open(path, encoding='utf-8').read()
    src = re.sub(r'\n?/\* M1DV-DAYS.*?/\* /M1DV-DAYS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
    ids = [d['id'] for d in DAYS]
    src += ('/* M1DV-DAYS: 12/4 5·6·7과 대화문 확인학습 (gen/m1wv/dlg.py · 손으로 고치지 말 것) */\n'
            '(function(){var P=window.PKG,N=%s;P.days=P.days.filter(function(d){return %s.indexOf(d.id)<0}).concat(N);P.days.forEach(function(d,i){d.name="DAY "+(i+1)});})();\n'
            '/* /M1DV-DAYS */\n') % (json.dumps(DAYS, ensure_ascii=False), json.dumps(ids))
    open(path, 'w', encoding='utf-8').write(src); print('emit')

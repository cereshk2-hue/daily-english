# 12/7 중산중2 족보 [최다오답 공략] 7과·8과 (02)(03) 쌍둥이 — 난이도 상만, 25문항 × 4점
# 원본 유형 그대로(대화 일치 답2·답할 수 없는 질문·개수형·삽입·무관·요약·어법 (A)(B)(C)·it 쓰임·5형식·현재완료·-thing+형용사·배열), 문장·선지는 새로 씀
import json, subprocess, re
PK = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('/home/claude/proj/data/m2-donga-yoon-L7.js');process.stdout.write(JSON.stringify(window.PKG.days))"]))
ALL = ' '.join(r[1] for d in PK if d['id'] in ('k7a', 'k7b', 'd1', 'd2', 'd3', 'd4') for r in d['passage'])
def chk(*ss):
    for s in ss: assert s in ALL, 'NOT IN TEXT: ' + s[:80]
C = '①②③④⑤'
def Q(stem, opts, ans, core, notes, point, body='', cols=1, g=None):
    assert len(opts) == 5 and len(set(opts)) == 5 and len(notes) == 5
    return dict(stem=stem, opts=opts, ans=ans, core=core, notes=notes, point=point, body=body, cols=cols, g=g)
def place(opts, notes, pos):
    o, n = list(opts), list(notes); a, an = o.pop(0), n.pop(0); o.insert(pos, a); n.insert(pos, an); return o, n, pos
def DLG(*ls):
    chk(*[l.split(': ', 1)[1] for l in ls if ': ' in l and '____' not in l and '(A)' not in l and '(B)' not in l]); return ''.join('<p class="dl">%s</p>' % l for l in ls)
def S(*ss): chk(*[re.sub('<[^>]+>', '', s) for s in ss]); return ' '.join(ss)
U = lambda t, w: '<u>%s %s</u>' % (t, w)
M = lambda i: ' ( %s ) ' % C[i]
BX = lambda a, b: '[%s / %s]' % (a, b)
CNT = lambda lo: ['%d개' % k for k in range(lo, lo + 5)]
I = []

# ── [1~2] 7과 대화 5 불꽃놀이
G1 = dict(head='[1~2] 다음 대화를 읽고 물음에 답하시오.', parts=[('', DLG(
    "G: Hi, Jihan. What a surprise!", "B: Hey, Emma. Are you here to see the fireworks, too?", "G: Yes. I hear China, Italy, and the USA are participating this year.",
    "B: Don't forget Korea.", "G: Of course, Korea, too. So, the fireworks start at 7 p.m. Right?", "B: Yeah. Let's do something together until then.",
    "G: I guess we can ride bikes or go for a boat ride. Which do you like more?", "B: Going for a boat ride. I think it'll be more fun.", "G: Then, let's go for a boat ride."))])
I.append(Q('위 대화의 내용과 일치하는 것을 <u>모두</u> 고르면? (답 2개)', [
    'Emma and Jihan planned to meet each other at the festival.', 'Four countries are taking part in the fireworks this year.',
    'Emma thinks riding bikes will be more fun than a boat ride.', 'The two are going to do something together before the fireworks start.',
    'Jihan forgot that Korea is participating in the fireworks.'], [1, 3],
    '② 중국·이탈리아·미국 + 한국 = 4개국 ④ until then(7시까지) 함께 무언가를 하자',
    ['✘ What a surprise! = 우연히 만남(약속 ✘)', '✔ China, Italy, the USA + Korea = 4', '✘ 보트가 더 재미있겠다고 한 사람은 지한(Emma는 둘 다 제안만)', '✔ Let\'s do something together until then.', '✘ 반대 — 한국을 잊은 사람은 Emma, 지한이 Don\'t forget Korea.'],
    '말한 사람을 바꾼 선지(③⑤)와 What a surprise!(우연) 함정', g=G1))
o, n, a = place(['Which country\'s fireworks will be shown first?', 'What will Emma and Jihan do before the fireworks?', 'What time do the fireworks begin?', 'Which countries are participating in the fireworks this year?', 'Why does Jihan want to go for a boat ride?'],
                ['✔ 답할 수 없음 — 참가국만 나오고 순서는 없음', '보트 타기(go for a boat ride)', '오후 7시', '중국·이탈리아·미국·한국', 'I think it\'ll be more fun.'], 3)
I.append(Q('위 대화를 읽고 답할 수 <u>없는</u> 질문은?', o, a, '대화에 나온 정보: 참가국 · 시작 시각 · 그때까지 할 일 · 보트를 고른 이유 — 어느 나라가 먼저인지는 없음', n, '질문 하나씩 대화에서 근거 문장을 찾아 지우기', g=G1))

# ── [3] 7과 Review 2 할머니 선물 — 일치 개수
G3 = dict(head='[3] 다음 대화를 읽고 물음에 답하시오.', parts=[('', DLG(
    "B: I'm looking for a gift for my grandmother.", "W: How about this bag?", "B: It's too big. I think it'll be heavy, too.",
    "W: Not at all. It's big but very light. It's perfect for older women.", "B: Really? Then, I'll take it."))])
I.append(Q('위 대화의 내용과 일치하는 것의 개수는?', CNT(1), 2, '(a)(b)(d) 일치 → 3개',
    ['', '', '✔ 3개', '', ''], '(c) 크다(big) (e) 나이 드신 여성(older women)에게 딱 (f) 할머니 취향은 나오지 않음',
    body='<div class="gk"><p>(a) 소년은 할머니께 드릴 선물을 찾고 있다.</p><p>(b) 소년은 처음에 가방이 무거울 거라고 생각했다.</p><p>(c) 여자는 가방이 작고 가볍다고 말했다.</p><p>(d) 소년은 결국 그 가방을 사기로 했다.</p><p>(e) 여자는 그 가방이 젊은 사람들에게 잘 맞는다고 했다.</p><p>(f) 소년의 할머니는 가벼운 물건을 좋아한다.</p></div>', cols=5, g=G3))

# ── [4] 7과 대화 1 — 빈칸 (A)(B)
G4 = dict(head='[4] 다음 대화의 빈칸 (A), (B)에 들어갈 말로 가장 알맞은 것은?', parts=[('', DLG(
    "B: We can do face painting or play VR games. Which do you like more?", "G: I like face painting more. What about you?",
    "B: I want to play VR games. (A) ______________", "G: (B) ______________ Let's go play VR games together."))])
chk("I don't want to wash my face again.", "Playing VR games is OK, too.")
I.append(Q('', [
    "(A) I don't want to wash my face again. — (B) Playing VR games is OK, too.",
    "(A) I think face painting is more fun. — (B) Playing VR games is OK, too.",
    "(A) I don't want to wash my face again. — (B) Then, I'll do face painting alone.",
    "(A) VR games make me feel sick. — (B) Playing VR games is OK, too.",
    "(A) I don't want to wash my face again. — (B) I don't want to play VR games."], 0,
    '(A) VR을 고른 이유(페인팅 하면 다시 세수해야 함) (B) 같이 VR 하러 가자 → VR도 괜찮다고 양보',
    ['✔', '(A) VR을 원한다면서 페인팅이 더 재밌다 → 모순', '(B) 혼자 페인팅 하겠다면서 같이 VR 하러 가자 → 모순', '(A) VR이 어지럽다면 VR을 원하는 이유가 안 됨', '(B) VR 싫다면서 같이 VR 하러 가자 → 모순'],
    '빈칸 앞뒤 말(I want to play VR games / Let\'s go play VR games together)과 이어지는지', g=G4))

# ── [5~8] 7과 본문 ❶❷
F1 = ["People in Valencia celebrate the coming of spring with the Fallas festival.", "This festival takes place from March 15 to 19.", "During the festival, people enjoy parades and fireworks.",
      "The stars of the festival are fallas, giant wooden statues.", "You can find hundreds of them all over the city.", "Burning them symbolizes saying goodbye to old things and hello to a new start."]
chk(*F1, "Surprisingly, the fallas are burned on the last day of the festival.")
pA = '<b>Fallas Festival in Valencia, Spain</b><br>' + F1[0] + ''.join(M(i) + F1[i + 1] for i in range(5))
W2 = S("Winter in Sweden is long and dark, so the people there especially welcome summer.")
pB = ('<b>Midsummer Festival in Sweden</b><br>Winter in Sweden is long and dark, so the people there especially <b>(A)</b> %s summer. To <b>(B)</b> %s the longest day of the year, they have a special festival. They call it the Midsummer festival. The festival starts on the Friday evening between June 19 and 25 and ends on the Sunday. During the festival, people decorate a tall pole with flowers and green leaves and <b>(C)</b> %s traditional dances around it. Because the sun hardly sets at this time of year in Sweden, people can enjoy the festival all night long.'
      % (BX('welcome', 'welcomes'), BX('celebrate', 'celebrating'), BX('enjoy', 'enjoys')))
chk("They call it the Midsummer festival.", "The festival starts on the Friday evening between June 19 and 25 and ends on the Sunday.", "Because the sun hardly sets at this time of year in Sweden, people can enjoy the festival all night long.")
G5 = dict(head='[5~8] 다음 글을 읽고 물음에 답하시오.', parts=[('(가)', pA), ('(나)', pB)])
I.append(Q('(가)의 글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?', list(C), 4, 'Burning them(그것들을 태우는 것) 앞에 \'파야를 태운다\'는 말이 먼저 와야 함',
    ['', '', '', '', '✔ 수백 개의 파야 → 놀랍게도 마지막 날 태움 → 태우는 것의 의미'], '대명사 them + 동명사 Burning이 가리키는 내용이 앞에 있어야', cols=5,
    body='<div class="gv"><p>Surprisingly, the fallas are burned on the last day of the festival.</p></div>', g=G5))
o, n, a = place(['welcome — celebrate — enjoy', 'welcomes — celebrate — enjoy', 'welcome — celebrating — enjoys', 'welcomes — celebrating — enjoy', 'welcome — celebrate — enjoys'],
                ['✔', '(A) 주어는 the people(복수) — there는 꾸미는 말 → welcome', '(B) To + 동사원형 (C) people이 주어, decorate와 병렬', '(A)(B) 틀림', '(C) decorate와 병렬 → enjoy'], 1)
I.append(Q('(나)의 (A), (B), (C)의 각 네모 안에서 문맥과 어법에 맞는 표현으로 가장 적절한 것은?', o, a,
    '(A) the people there(복수 주어) → welcome (B) 목적의 to부정사 To celebrate (C) people decorate … and enjoy (병렬)', n, '주어 찾기(the people there ≠ there is) / and 앞뒤 동사 모양 맞추기', g=G5))
I.append(Q('(가), (나)의 내용과 일치하는 것의 개수는?', CNT(1), 3, '(a)(b)(d)(f) → 4개',
    ['', '', '', '✔ 4개', ''], '(b) 3월 15~19일 = 5일 (c) 마지막 날(last day) 태움 (e) 금요일 저녁 ~ 일요일',
    body='<div class="gk"><p>(a) 파야스 축제는 봄이 오는 것을 축하한다.</p><p>(b) 파야스 축제는 5일 동안 열린다.</p><p>(c) 파야는 축제 첫날 불태워진다.</p><p>(d) 한여름 축제는 6월 19일과 25일 사이의 금요일에 시작한다.</p><p>(e) 한여름 축제는 일주일 동안 계속된다.</p><p>(f) 이 시기 스웨덴에서는 해가 거의 지지 않는다.</p></div>', cols=5, g=G5))
o, n, a = place(['letting go of — welcoming', 'keeping — welcoming', 'letting go of — fearing', 'repairing — building', 'remembering — avoiding'],
                ['✔ saying goodbye to old things = 낡은 것을 떠나보냄 / hello to a new start = 새 출발을 맞이함', '(A) 반대 — 태워 없앰', '(B) 반대 — 새 출발을 반김', '글에 없음', '(B) 반대'], 0)
I.append(Q('(가)의 내용을 다음과 같이 요약할 때, 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', o, a,
    'Burning them symbolizes saying goodbye to old things and hello to a new start. → 바꿔 말하기', n, 'saying goodbye to = letting go of / hello to = welcoming', cols=1,
    body='<div class="gv"><p>In Valencia, the giant wooden statues are burned at the end of the festival, which means <b>(A)</b> ________ the old and <b>(B)</b> ________ a fresh beginning.</p></div>', g=G5))

# ── [9~12] 7과 본문 ❸❹
D3 = ["Many Mexicans believe that once a year dead people come back home to meet their family and friends.", "They call this day the Day of the Dead.", "To welcome dead people, Mexicans hold a festival on November 1 and 2.",
      "They believe it is important to remember dead people.", "So, people set up altars in their homes and have big parties in cemeteries.", "In some areas, people dress up like skeletons and hold big parades."]
D4 = ["At the end of February, people in Alaska hold the Fur Rondy festival, one of the biggest winter festivals in the world.", "During this festival, visitors can enjoy various winter sports and Alaskan traditional games.",
      "They can also enjoy many special events such as the Running of the Reindeer.", "People who participate in this race wear fun costumes and try to run faster than reindeer.", "Is it possible to do so?", "Everyone is just having fun!"]
chk(*D3, *D4, "Not really, but it doesn't matter.")
G9 = dict(head='[9~12] 다음 글을 읽고 물음에 답하시오.', parts=[('(가)', '<b>Day of the Dead Festival in Mexico</b><br>' + ' '.join(D3)),
     ('(나)', '<b>Fur Rondy Festival in Alaska, USA</b><br>' + ' '.join(D4[:5]) + ' <u>Not really, but it doesn\'t matter.</u> ' + D4[5])])
o, n, a = place(['Winning the race is not the point of the event.', 'Nobody cares about the safety of the reindeer.', 'The runners do not have to wear costumes.', 'It is impossible to hold the race in winter.', 'The reindeer are too slow to join the race.'],
                ['✔ 순록보다 빨리 못 달려도 괜찮다 → 이기는 게 목적이 아님(Everyone is just having fun!)', '글에 없음', '글에 없음 — 오히려 재미있는 복장을 입음', '글에 없음 — 겨울 축제', '반대 — 사람이 순록보다 느림'], 1)
I.append(Q('(나)의 밑줄 친 부분이 의미하는 바로 가장 적절한 것은?', o, a, 'Is it possible to do so?(순록보다 빨리?) → Not really(아니) → but it doesn\'t matter(상관없다) → 모두 즐길 뿐', n, '밑줄 다음 문장(Everyone is just having fun!)이 근거', g=G9))
I.append(Q('&lt;보기&gt;의 밑줄 친 it과 쓰임이 같은 것의 개수는?', CNT(1), 2, '가주어 it: (a)(d)(f) → 3개',
    ['', '', '✔ 3개', '', ''], '(b) 비인칭(명암) (c)(e) 대명사(그것) — 뒤에 진주어 to부정사가 있고 it 자리가 주어인지 보기', cols=5,
    body='<div class="gv"><p>&lt;보기&gt; They believe <u>it</u> is important to remember dead people.</p></div><div class="gv"><p>(a) <u>It</u> is fun to watch the parade with friends.</p><p>(b) <u>It</u> is getting dark, so let\'s go home.</p><p>(c) Look at that statue. <u>It</u> is made of wood.</p><p>(d) Is <u>it</u> possible to run faster than reindeer?</p><p>(e) <u>It</u> was my birthday present, so I kept it.</p><p>(f) <u>It</u> isn\'t easy for me to keep a diary every day.</p></div>', g=G9))
o, n, a = place(['How long has the Fur Rondy festival been held?', 'When do people in Alaska hold the Fur Rondy festival?', 'What can visitors enjoy during the Fur Rondy festival?', 'What do the runners in the Running of the Reindeer wear?', 'Can the runners run faster than reindeer?'],
                ['✔ 답할 수 없음 — 축제가 열려 온 기간은 나오지 않음', '2월 말(At the end of February)', '겨울 스포츠·알래스카 전통 게임·순록 달리기', '재미있는 복장(fun costumes)', 'Not really'], 4)
I.append(Q('(나)를 읽고 답할 수 <u>없는</u> 질문은?', o, a, '시기 · 즐길 거리 · 복장 · 가능 여부는 나옴 / 몇 년째 열렸는지는 없음', n, '현재완료 질문(How long has ~ been held?)도 근거가 글에 있어야 답할 수 있음', g=G9))
o, n, a = place(['visit their families — honor', 'visit their families — scare away', 'leave their homes — honor', 'visit their families — forget', 'become skeletons — celebrate'],
                ['✔ come back home to meet their family = 가족을 찾아옴 / remember·welcome = 기리다(honor)', '(B) 반대 — 맞이하고 기억함', '(A) 반대 — 집으로 돌아옴', '(B) 반대 — 기억하는 것이 중요', '(A) 해골 분장은 사람들이 함'], 1)
I.append(Q('(가)의 내용을 다음과 같이 요약할 때, 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', o, a, '죽은 사람들이 1년에 한 번 가족을 만나러 돌아옴 → 그들을 맞이하고 기억하는 축제', n, 'remember / welcome → honor(기리다)로 바꿔 말함',
    body='<div class="gv"><p>Mexicans believe that the dead <b>(A)</b> ________ once a year, so they hold a festival to <b>(B)</b> ________ them.</p></div>', g=G9))

# ── [13~15] 7과 문법
G13 = dict(head='', parts=[])
o, n, a = place(['It is exciting for the visitors to wear fun costumes and run with reindeer.', 'It is exciting for the visitors to wear fun costumes and running with reindeer.', 'It is exciting of the visitors to wear fun costumes and run with reindeer.',
                 'It is excited for the visitors to wear fun costumes and run with reindeer.', 'It is exciting for the visitors wear fun costumes and run with reindeer.'],
                ['✔ It(가주어) + is exciting + for 의미상 주어 + to wear … and (to) run', 'running ✘ — to wear와 병렬 → run', 'of ✘ — 성격 형용사(kind, wise…)만 of', 'excited ✘ — 일이 신나게 하는 것 → exciting', 'to 빠짐 — 진주어는 to부정사(to wear)'], 0)
I.append(Q('주어진 문장과 의미가 같도록 어법상 올바르게 바꿔 쓴 것은?', o, a, 'To부정사 주어 → It is + 형용사 + for 목적격 + to부정사', n, 'exciting/excited · for/of · to부정사 병렬 세 군데를 한 번에',
    body='<div class="gv"><p>To wear fun costumes and run with reindeer is exciting for the visitors.</p></div>', g=G13))
o, n, a = place(['The people elected him the new president.', 'My aunt made me a beautiful dress.', 'He gave his sister a birthday card.', 'She showed us some pictures of the festival.', 'I bought my dad a warm scarf.'],
                ['✔ 5형식 — him = the new president (목적어 = 목적격 보어)', '4형식 — me ≠ a dress (나에게 드레스를)', '4형식', '4형식', '4형식'], 2)
I.append(Q('&lt;보기&gt;의 문장과 문장의 형식이 같은 것은?', o, a, 'call A B = A를 B라고 부르다 (A = B, 5형식)', n, '목적어와 뒤 명사가 같은 대상이면 5형식, \'~에게 …을\'이면 4형식',
    body='<div class="gv"><p>&lt;보기&gt; They call this day the Day of the Dead.</p></div>', g=G13))
I.append(Q('다음 중 어법상 옳은 문장의 개수는?', CNT(1), 3, '(a)(c)(e)(f) 옳음 → 4개',
    ['', '', '', '✔ 4개', ''], '(b) call it the Midsummer festival (as ✘) (d) hardly sets (hard = 열심히/어려운)', cols=5,
    body='<div class="gv"><p>(a) Which do you like better, the T-shirt or the cap?</p><p>(b) They call it as the Midsummer festival.</p><p>(c) It is important to remember dead people.</p><p>(d) The sun hard sets at this time of year in Sweden.</p><p>(e) It isn\'t easy for me to keep a diary every day.</p><p>(f) People who participate in this race wear fun costumes.</p></div>', g=G13))

# ── [16] 8과 ❷ 무관한 문장
chk("He felt the machine moving under his feet.", "After only a few minutes, the machine stopped.", "You must not leave it at any time.", "Do not touch anything.", "You might kill something by accident.")
G16 = dict(head='[16] 다음 글에서 전체 흐름과 관계 <u>없는</u> 문장은?', parts=[('', 'Inside the time machine, there were two other travelers. Eckels sat down and closed his eyes. ① He felt the machine moving under his feet. ② After only a few minutes, the machine stopped. "We\'ve just arrived in the jungle of 60 million years ago," Travis explained. "Do you see the path over there? ③ You must not leave it at any time. ④ Do not touch anything. ⑤ Some dinosaurs ate only plants. You might kill something by accident. A little change here can cause something unthinkable in the future."')])
chk("A little change here can cause something unthinkable in the future.")
I.append(Q('', list(C), 4, 'Travis의 규칙(길에서 벗어나지 마라 · 아무것도 만지지 마라 · 실수로 무언가를 죽일 수도) 사이에 공룡 먹이 이야기는 흐름과 무관',
    ['', '', '', '', '✔ 규칙과 그 이유 사이에 끼어든 일반 지식'], '⑤ 다음 You might kill something by accident.는 ④ Do not touch anything.의 이유', cols=5, g=G16))

# ── [17] 8과 ❹ 문장 삽입 (주어진 문장 = Eckels turned around and started to run.)
P17 = ['"I can\'t breathe," said Eckels. "Get me out of here!"', '"Don\'t panic, Eckels," said Travis. "Turn around, and walk quietly back to the machine."', 'He was so terrified that he left the path by accident.',
       '"Eckels!" shouted Travis. "Don\'t leave the path!"', 'The T. rex heard Travis and turned its head toward him and the other travelers.', 'There was a moment of silence.']
chk("I can't breathe,", "Get me out of here!", "Don't panic, Eckels,", "Turn around, and walk quietly back to the machine.", "Eckels turned around and started to run.", P17[2], "Don't leave the path!", P17[4], P17[5])
G17 = dict(head='[17] 글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?', parts=[('', P17[0] + ''.join(M(i) + P17[i + 1] for i in range(5)))])
I.append(Q('', list(C), 1, 'Travis: Turn around(돌아서) → Eckels turned around(돌아섬) and started to run(걷지 않고 뜀) → 너무 겁에 질려 길을 벗어남',
    ['Travis가 "돌아서라"고 말하기 전에 돌아설 수 없음', '✔ Turn around 지시 → turned around and started to run → 뛰다가 길을 벗어남', '길을 벗어난 뒤 다시 돌아서서 뛰기 시작 → 순서 ✘', 'Travis가 외친 뒤 돌아섬 → 이미 길을 벗어난 뒤라 순서 ✘', 'T. rex가 고개를 돌린 뒤 → 흐름 ✘'],
    'walk quietly(조용히 걸어라) ↔ started to run(뛰기 시작) 대조 + He was so terrified(뛴 이유·결과)가 바로 뒤', cols=5,
    body='<div class="gv"><p>Eckels turned around and started to run.</p></div>', g=G17))

# ── [18~20] 8과 ❺❻
G18 = dict(head='[18~20] 다음 글을 읽고 물음에 답하시오.', parts=[('', ' '.join([
    'Travis and the other travelers returned <u>ⓐ safely</u> to the machine and found Eckels inside.', '"You put all of us in danger," said Travis to Eckels in an <u>ⓑ angry</u> voice. "You left the path."',
    '"I\'m sorry, but I didn\'t kill anything," said Eckels. "There\'s only a little mud on my shoes."', 'Travis <u>ⓒ stared</u> at Eckels for a long time without saying anything. "Let\'s go home," said Travis finally.',
    'The machine stopped. They all returned to the present safely. "Is everything okay here?" asked Travis. "Fine. Welcome home!" said Mr. Parker. Eckels looked around the room carefully. Everything looked the same, except the big sign on the wall.',
    'The sign now said, "NAIM ANY YEER EN THE PAST. WEE TAEK YU THAIR." Eckels was <u>ⓓ relieved</u>. Then, he saw the TV. The new president was on the news, but it was not Mr. Keith. "What\'s going on?" He got more confused.',
    'He sat down and looked closely at the mud on his shoes. "No, it can\'t be," said Eckels. "It\'s all because of this little thing?" He was <u>ⓔ shocked</u>. In the mud on his right shoe, he found a small dead butterfly.']))])
chk("Travis and the other travelers returned safely to the machine and found Eckels inside.", "said Travis to Eckels in an angry voice.", "Travis stared at Eckels for a long time without saying anything.", "Eckels was confused.", "He got more confused.", "He was shocked.", "In the mud on his right shoe, he found a small dead butterfly.", "Everything looked the same, except the big sign on the wall.")
I.append(Q('윗글의 밑줄 친 ⓐ~ⓔ 중 문맥상 쓰임이 적절하지 <u>않은</u> 것은?', ['ⓐ', 'ⓑ', 'ⓒ', 'ⓓ', 'ⓔ'], 3, '간판 철자가 엉망 → 안도(relieved) ✘ → 혼란스러웠다(confused). 바로 뒤 He got <b>more</b> confused가 근거',
    ['safely — 무사히 돌아옴 ✔', 'angry — 위험에 빠뜨려 화남 ✔', 'stared — 말없이 오래 쳐다봄 ✔', '✔ 부적절 — relieved → confused', 'shocked — 나비 하나 때문에 충격 ✔'], 'more confused의 more = 앞에서 이미 혼란스러웠다는 뜻', cols=5, g=G18))
o, n, a = place(['leaving — made the present different', 'following — made the present different', 'leaving — kept the present the same', 'touching — kept the present the same', 'following — saved the present'],
                ['✔ 길을 벗어남(left the path) → 나비가 죽음 → 현재가 바뀜(간판 철자·대통령)', '(A) 반대 — 길을 벗어났음', '(B) 반대 — 간판·대통령이 바뀜', '(A) 만졌다는 말은 없음 (B) 반대', '(A)(B) 반대'], 0)
I.append(Q('윗글의 내용을 다음과 같이 요약할 때, 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', o, a, '과거의 작은 변화(죽은 나비) → 현재가 달라짐', n, 'A little change here can cause something unthinkable in the future. (❷의 경고)',
    body='<div class="gv"><p>By <b>(A)</b> ________ the path in the past, Eckels accidentally killed a tiny butterfly, and this small change <b>(B)</b> ________.</p></div>', g=G18))
I.append(Q('윗글의 내용과 일치하는 것의 개수는?', CNT(1), 2, '(a)(c)(d) → 3개',
    ['', '', '✔ 3개', '', ''], '(b) 아무것도 죽이지 않았다고 함 (e) Keith 씨가 아니었음 (f) 오른쪽(right) 신발', cols=5,
    body='<div class="gk"><p>(a) Travis는 Eckels 때문에 모두가 위험에 처했다고 말했다.</p><p>(b) Eckels는 자신이 무언가를 죽였다고 인정했다.</p><p>(c) Eckels의 신발에는 진흙이 조금 묻어 있었다.</p><p>(d) 현재로 돌아오니 벽의 간판 철자가 바뀌어 있었다.</p><p>(e) 뉴스에 나온 새 대통령은 여전히 Keith 씨였다.</p><p>(f) 죽은 나비는 Eckels의 왼쪽 신발 진흙 속에 있었다.</p></div>', g=G18))

# ── [21~25] 8과 문법
G21 = dict(head='', parts=[])
o, n, a = place(['I have stayed at that hotel once before.', 'How long have you lived here?', 'I have lived here since I was born.', 'They have stayed at the hotel for a week.', 'Eckels has always wanted to see a dinosaur.'],
                ['✔ 경험 — once, before(~한 적 있다)', '계속', '계속(since + 시점)', '계속(for + 기간)', '계속 — always(늘 ~해 왔다), for/since 없어도 계속'], 1)
I.append(Q('다음 문장의 현재완료 용법이 나머지 넷과 <u>다른</u> 것은?', o, a, 'How long ~? / for / since / always = 계속 · once, before, ever, never = 경험', n, '같은 동사(stay)라도 붙은 말(for a week ↔ once before)로 용법이 갈림', g=G21))
o, n, a = place(['(b), (d), (f)', '(a), (b), (d)', '(b), (c), (f)', '(d), (e), (f)', '(b), (d), (e), (f)'],
                ['✔', '(a) 의문사 When은 현재완료와 ✘', '(c) ten years ago(명확한 과거)와 현재완료 ✘', '(e) since + 기간 ✘ → for five years', '(e) 틀림'], 0)
I.append(Q('다음 중 어법상 옳은 것만을 있는 대로 고른 것은?', o, a, '(b) 경험 (d) has gone to = 가 버려서 지금 없음 (f) Have you ever been to ~?', n, 'When / ~ ago / yesterday → 과거시제, for + 기간 · since + 시점', cols=2,
    body='<div class="gv"><p>(a) When have you arrived at the office?</p><p>(b) I have never seen such a huge thing.</p><p>(c) Mr. Parker has founded Time Travel ten years ago.</p><p>(d) Eckels has gone to the past, so he isn\'t here now.</p><p>(e) They have known each other since five years.</p><p>(f) Have you ever been to a dinosaur museum?</p></div>', g=G21))
o, n, a = place(['Jun has learned taekwondo since 2022.', 'Jun has been learning taekwondo for 2022.', 'Jun learned taekwondo since 2022.', 'Jun has been learned taekwondo since 2022.', 'Jun has learned taekwondo in 2022.'],
                ['✔ 과거에 시작 + 지금도 → 현재완료(계속) + since 시점', 'for + 기간인데 2022는 시점 → since', '과거시제 + since ✘', 'has been learned = 수동태 ✘', 'in 2022(과거 시점)는 현재완료와 ✘'], 4)
I.append(Q('두 문장을 한 문장으로 바르게 바꾼 것은?', o, a, '2022년에 시작 + 지금도 배움 → has learned … since 2022', n, 'since + 시점(2022) / for + 기간(four years)',
    body='<div class="gv"><p>Jun started to learn taekwondo in 2022. He still learns it.</p></div>', g=G21))
I.append(Q('다음 중 어법상 옳은 문장의 개수는?', CNT(1), 3, '(b)(c)(d)(e) 옳음 → 4개',
    ['', '', '', '✔ 4개', ''], '(a) something cold (f) anything foolish — -thing은 형용사가 뒤에서 / (d) 의문문 anything + 형용사 / (e) -thing + 형용사 + to부정사', cols=5,
    body='<div class="gv"><p>(a) I want cold something to drink.</p><p>(b) Is there anything wrong with my answer?</p><p>(c) There is nothing new in his idea.</p><p>(d) Did you hear anything strange last night?</p><p>(e) She bought something sweet to eat.</p><p>(f) I don\'t want you to do foolish anything.</p></div>', g=G21))
o, n, a = place(['dangerous', 'touch', 'anything', 'in', "didn't"], ['✔ I didn\'t touch anything dangerous in the jungle.', '2번째', '3번째', '5번째', '1번째'], 2)
I.append(Q('우리말과 같도록 주어진 말을 배열할 때, 네 번째로 오는 것은?', o, a, "I / didn't / touch / anything / dangerous / in / the jungle", n, 'anything + 형용사(dangerous) 어순, 부정문이라 anything', cols=5,
    body='<div class="gk"><p>나는 그 정글에서 위험한 것은 아무것도 만지지 않았다.</p><p>(dangerous / touch / in / didn\'t / anything / the jungle)</p><p>→ I ______ ______ ______ ______ ______ ______.</p></div>', g=G21))

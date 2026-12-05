# 12/5 중산중1 '틀린 문장 개수' 유사 — 한 문장씩 고치기(오류 하나 있으면 고쳐 쓰기, 없으면 ○ 맞는 문장) 50문장 × 2 DAY → m1-donga-yoon-L6 DAY 40·41 (/* M1FIX-DAYS */)
# 같은 6주제(There is/are · 비교 · to부정사 명사적·동명사 · 접속사 that · to부정사 부사적 · 시간 부사절), bank1과 다른 새 문장. 틀린 문장 60 / 맞는 문장 40
# 형식: 앱 fixs 단계(1차 전체 → 틀린 문장만 3번 더 → 정답·해설, 점수 1차). 비교는 대소문자·마침표·쉼표 무시 → 다른 정답 표기도 a에 넣음
import json, re, sys, subprocess, random
# (주제, 바른 문장, 틀린 문장, 이유, [다른 정답 표기])
P = [
('There', 'There are four seasons in Korea.', 'There is four seasons in Korea.', 'four seasons(복수) → are', []),
('There', 'There is a lot of snow on the road.', 'There are a lot of snow on the road.', 'snow(셀 수 없음) → is', []),
('There', 'There were three apples in the basket.', 'There was three apples in the basket.', 'three apples(복수) + 과거 → were', []),
('There', 'Is there a library in your school?', 'Are there a library in your school?', 'a library(단수) → Is there', []),
('There', "There isn't much time left.", "There aren't much time left.", "time(셀 수 없음) → isn't", ['There is not much time left.']),
('There', 'There are many beautiful flowers in the garden.', 'There are much beautiful flowers in the garden.', 'flowers(셀 수 있음) → many', ['There are a lot of beautiful flowers in the garden.', 'There are lots of beautiful flowers in the garden.']),
('There', 'How many people are there in your family?', 'How many people is there in your family?', 'How many people(복수) → are there', []),
('There', 'There was an old house on the hill.', 'There were an old house on the hill.', 'an old house(단수) → was', []),
('There', 'There are some coins in my pocket.', 'There is some coins in my pocket.', 'some coins(복수) → are', []),
('There', 'There was a lot of noise last night.', 'There were a lot of noise last night.', 'noise(셀 수 없음) → was', []),
('There', 'Are there any questions?', 'Is there any questions?', 'any questions(복수) → Are there', []),
('There', 'There is a park near my house.', 'There are a park near my house.', 'a park(단수) → is', []),
('There', 'There were few students in the classroom.', 'There was few students in the classroom.', 'few students(복수) → were', []),
('There', 'There are ten boys in my class.', 'There is ten boys in my class.', 'ten boys(복수) → are', []),
('There', 'How much juice is there in the bottle?', 'How much juice are there in the bottle?', 'juice(셀 수 없음) → is there', []),
('There', "There aren't any chairs in the room.", "There isn't any chairs in the room.", "any chairs(복수) → aren't", ['There are not any chairs in the room.', 'There are no chairs in the room.']),
('There', 'There is some cheese in the fridge.', 'There are some cheese in the fridge.', 'cheese(셀 수 없음) → is', []),
('비교', 'This bridge is much longer than that one.', 'This bridge is very longer than that one.', '비교급 강조 much/even/far/a lot (very ✘)',
 ['This bridge is even longer than that one.', 'This bridge is far longer than that one.', 'This bridge is a lot longer than that one.', 'This bridge is still longer than that one.', 'This bridge is longer than that one.']),
('비교', 'Mt. Halla is the highest mountain in South Korea.', 'Mt. Halla is the most high mountain in South Korea.', 'high → highest (most high ✘)', []),
('비교', 'Math is more difficult than science for me.', 'Math is difficulter than science for me.', 'difficult → more difficult', []),
('비교', 'Tom is as smart as his sister.', 'Tom is as smarter as his sister.', 'as + 원급 + as', []),
('비교', 'She is one of the best players on the team.', 'She is one of the best player on the team.', 'one of the + 최상급 + 복수명사', []),
('비교', 'This is the most beautiful picture of all.', 'This is the beautifulest picture of all.', 'beautiful → the most beautiful', []),
('비교', 'I feel better today than yesterday.', 'I feel gooder today than yesterday.', 'good/well - better - best', []),
('비교', 'Your bag is bigger than mine.', 'Your bag is more bigger than mine.', 'bigger에 more를 또 붙이지 않음', []),
('비교', 'Which is the longest river in the world?', 'Which is the longer river in the world?', 'in the world(범위) → 최상급 the longest', []),
('비교', 'Seoul is not as cold as Moscow.', 'Seoul is not as cold than Moscow.', 'as ~ as 짝 (than ✘)', ['Seoul is not so cold as Moscow.']),
('비교', 'That was the worst game of the season.', 'That was the baddest game of the season.', 'bad - worse - worst', []),
('비교', 'Today is even hotter than yesterday.', 'Today is even hoter than yesterday.', 'hot → hotter (t를 한 번 더)', []),
('비교', 'My phone is newer than yours.', 'My phone is new than yours.', 'than 앞 → 비교급 newer', []),
('비교', 'Health is the most important thing in life.', 'Health is the importantest thing in life.', 'important → the most important', []),
('비교', 'She swims the fastest in her class.', 'She swims the most fast in her class.', 'fast → fastest', ['She swims fastest in her class.']),
('비교', 'The red dress is less expensive than the blue one.', 'The red dress is less expensiver than the blue one.', 'less + 원급', []),
('비교', 'My dog is smaller than your cat.', 'My dog is small than your cat.', 'than 앞 → 비교급 smaller', []),
('to명사', 'I hope to win the game.', 'I hope winning the game.', 'hope + to부정사', []),
('to명사', 'To read comic books is fun.', 'To reading comic books is fun.', 'to + 동사원형', ['Reading comic books is fun.']),
('to명사', 'Her dream is to be a singer.', 'Her dream is be a singer.', '보어 → to be', []),
('to명사', 'They decided to go hiking.', 'They decided going hiking.', 'decide + to부정사', []),
('to명사', 'He wants to buy a new phone.', 'He wants buying a new phone.', 'want + to부정사', []),
('to명사', 'We enjoyed swimming in the sea.', 'We enjoyed to swim in the sea.', 'enjoy + 동명사', []),
('to명사', 'Did you finish reading the book?', 'Did you finish to read the book?', 'finish + 동명사', []),
('to명사', 'I need to wash my hands.', 'I need wash my hands.', 'need + to부정사', []),
('to명사', 'She learned to play the violin.', 'She learned to played the violin.', 'to + 동사원형', []),
('to명사', 'My job is to teach children.', 'My job is to teaches children.', 'to + 동사원형', ['My job is teaching children.']),
('to명사', 'I plan to visit my grandparents.', 'I plan visiting my grandparents.', 'plan + to부정사', []),
('to명사', 'He gave up smoking.', 'He gave up to smoke.', 'give up + 동명사', []),
('to명사', 'Would you like to have some tea?', 'Would you like have some tea?', 'would like + to부정사', []),
('to명사', 'We agreed to meet at six.', 'We agreed meeting at six.', 'agree + to부정사', []),
('to명사', 'Minsu kept talking about the game.', 'Minsu kept to talk about the game.', 'keep + 동명사', []),
('to명사', 'I promise to come back soon.', 'I promise coming back soon.', 'promise + to부정사', []),
('to명사', 'Do you mind closing the door?', 'Do you mind to close the door?', 'mind + 동명사', []),
('that', 'I think that Mina is very smart.', 'I think that Mina are very smart.', 'Mina → is', []),
('that', 'He knows that I am busy today.', 'He knows that I is busy today.', 'I → am', []),
('that', 'I hope that we can meet again.', 'I hope that we can met again.', 'can + 동사원형', []),
('that', 'She believes that her dog understands her.', 'She believes that her dog understand her.', 'her dog(3인칭 단수) → understands', []),
('that', 'Do you think that it will snow tomorrow?', 'Do you think that it will snows tomorrow?', 'will + 동사원형', []),
('that', 'I heard that he moved to Canada.', 'I heard what he moved to Canada.', '목적어 명사절 → that (what ✘)', ['I heard he moved to Canada.']),
('that', 'I know that the store opens at nine.', 'I know that the store open at nine.', 'the store(단수) → opens', []),
('that', 'We think that the test was easy.', 'We think that the test easy.', 'that절에도 동사 → was(is)', ['We think that the test is easy.']),
('that', 'My dad says that exercise is good for us.', 'My dad says that exercise are good for us.', 'exercise(단수) → is', []),
('that', "I'm sure that you will do well.", "I'm sure that you will does well.", 'will + 동사원형', ['I am sure that you will do well.']),
('that', "She didn't know that I was sick.", "She didn't know that I were sick.", 'I → was', ['She did not know that I was sick.']),
('that', 'I believe that you can win.', 'I believe what you can win.', '목적어 명사절 → that (what ✘)', ['I believe you can win.']),
('that', 'Everyone knows that the sun rises in the east.', 'Everyone knows that the sun rise in the east.', 'the sun(단수) → rises', []),
('that', 'I hope that she likes my present.', 'I hope that she like my present.', 'she → likes', ['I hope that she will like my present.']),
('that', 'Do you know that Tom has a sister?', 'Do you know that Tom have a sister?', 'Tom(3인칭 단수) → has', []),
('that', 'They know that the bus is late.', 'They know that the bus are late.', 'the bus(단수) → is', ['They know that the bus was late.']),
('that', 'We learned that water boils at 100 degrees.', 'We learned that water boil at 100 degrees.', 'water(단수) → boils', []),
('to부사', 'I went to the market to buy some fruit.', 'I went to the market to bought some fruit.', 'to + 동사원형', []),
('to부사', 'She was surprised to see me there.', 'She was surprised see me there.', '감정의 원인 → to see', []),
('to부사', 'He exercises every day to stay healthy.', 'He exercises every day for stay healthy.', '목적 → to stay (for + 동사원형 ✘)', ['He exercises every day in order to stay healthy.']),
('to부사', 'We were glad to hear the good news.', 'We were glad to heard the good news.', 'to + 동사원형', []),
('to부사', 'I got up early to watch the sunrise.', 'I got up early to watching the sunrise.', 'to + 동사원형', []),
('to부사', 'Minji studied hard to get a good grade.', 'Minji studied hard get a good grade.', '목적 → to get', ['Minji studied hard in order to get a good grade.']),
('to부사', 'They were sad to say goodbye.', 'They were sad to said goodbye.', 'to + 동사원형', []),
('to부사', 'He went to the library to return the books.', 'He went to the library to returns the books.', 'to + 동사원형', []),
('to부사', "I'm happy to be here with you.", "I'm happy to am here with you.", 'to + 동사원형 be', ['I am happy to be here with you.']),
('to부사', 'She saved money to travel to Europe.', 'She saved money to traveled to Europe.', 'to + 동사원형', []),
('to부사', 'We turned off the lights to save energy.', 'We turned off the lights to saving energy.', 'to + 동사원형', []),
('to부사', 'I was excited to get a new bike.', 'I was excited to got a new bike.', 'to + 동사원형', []),
('to부사', 'He called me to ask a question.', 'He called me to asked a question.', 'to + 동사원형', []),
('to부사', 'They ran fast to catch the bus.', 'They ran fast to catches the bus.', 'to + 동사원형', []),
('to부사', 'I was sorry to miss your party.', 'I was sorry missed your party.', '감정의 원인 → to miss', ['I was sorry I missed your party.', 'I was sorry that I missed your party.']),
('to부사', 'She used a dictionary to find the word.', 'She used a dictionary to found the word.', 'to + 동사원형', []),
('시간절', 'When I grow up, I will be a pilot.', 'When I will grow up, I will be a pilot.', '시간 부사절은 미래도 현재 → When I grow up', []),
('시간절', 'Before you eat, wash your hands.', 'Before you will eat, wash your hands.', '시간 부사절 → Before you eat', []),
('시간절', "After the movie ends, let's get some pizza.", "After the movie will end, let's get some pizza.", '시간 부사절 → After the movie ends', ['After the movie ends, let us get some pizza.']),
('시간절', 'When he was a boy, he lived in Busan.', 'When he is a boy, he lived in Busan.', '지난 일 → When he was a boy', []),
('시간절', 'I will call you when I arrive at the airport.', 'I will call you when I will arrive at the airport.', '시간 부사절 → when I arrive', []),
('시간절', 'After I finished dinner, I took a walk.', 'After I finish dinner, I took a walk.', '지난 일 → After I finished', ['After I finish dinner, I take a walk.', 'After I finish dinner, I will take a walk.']),
('시간절', 'Turn off the lights before you leave.', 'Turn off the lights before you will leave.', '시간 부사절 → before you leave', []),
('시간절', 'When it snows, we make a snowman.', 'When it snow, we make a snowman.', 'it → snows', []),
('시간절', 'She will be happy when she sees the present.', 'She will be happy when she will see the present.', '시간 부사절 → when she sees', []),
('시간절', 'Before the game started, we sang the national anthem.', 'Before the game starts, we sang the national anthem.', '지난 일 → Before the game started', ['Before the game starts, we sing the national anthem.', 'Before the game starts, we will sing the national anthem.']),
('시간절', 'After he comes home, we will eat dinner.', 'After he will come home, we will eat dinner.', '시간 부사절 → After he comes', []),
('시간절', 'When I opened the door, the dog ran out.', 'When I open the door, the dog ran out.', '지난 일 → When I opened', ['When I open the door, the dog runs out.']),
('시간절', 'I always read a book before I go to sleep.', 'I always read a book before I goes to sleep.', 'I → go', []),
('시간절', 'When summer comes, we will go to the beach.', 'When summer will come, we will go to the beach.', '시간 부사절 → When summer comes', []),
('시간절', 'After she left, I cleaned the room.', 'After she leaves, I cleaned the room.', '지난 일 → After she left', ['After she leaves, I clean the room.', 'After she leaves, I will clean the room.']),
('시간절', "Let's start when everyone is ready.", "Let's start when everyone will be ready.", '시간 부사절 → when everyone is ready', ['Let us start when everyone is ready.']),
]
assert len(P) == 100 and all(c != w for _, c, w, _, _ in P)
import os; sys.path.insert(0, '/home/claude/srcrepo/gen/gcount'); import bank1
old = {x for b in bank1.B for x in (b[1], b[2])}
assert not [c for _, c, w, _, _ in P if c in old or w in old], [c for _, c, w, _, _ in P if c in old or w in old]
NAME = {'There': 'There is/are', '비교': '비교급·최상급', 'to명사': 'to부정사·동명사', 'that': '접속사 that', 'to부사': 'to부정사 부사적', '시간절': '시간 부사절'}
rnd = random.Random(1205)
by = {}
for p in P: by.setdefault(p[0], []).append(p)
items = []
for t, l in by.items():
    l = l[:]; rnd.shuffle(l)
    for j, p in enumerate(l): items.append((p, j % 5 < 3))   # 주제마다 60% 틀린 문장
print("틀린 문장", sum(1 for _, w in items if w))
# 두 DAY에 주제·틀림 비율 고르게: 주제별로 번갈아
halves = [[], []]
for t in by:
    l = [x for x in items if x[0][0] == t]; lw = [x for x in l if x[1]]; lc = [x for x in l if not x[1]]
    for k, x in enumerate(lw): halves[k % 2].append(x)
    for k, x in enumerate(lc): halves[(k + 1) % 2].append(x)
while len(halves[0]) != 50:   # 50:50 맞추기
    a, b = (0, 1) if len(halves[0]) > 50 else (1, 0); halves[b].append(halves[a].pop())
def step(lst, no0, title):
    out = []
    for k, (p, isw) in enumerate(lst):
        t, good, bad, why, alts = p
        if isw: out.append({'no': no0 + k, 's': bad, 'a': [good] + alts, 'ex': '%s · %s' % (NAME[t], why)})
        else: out.append({'no': no0 + k, 's': good, 'a': None, 'ex': '%s · 맞는 문장' % NAME[t]})
    return {'type': 'fixs', 'title': title, 'guide': '문장마다 틀린 곳이 하나 있으면 칸 안의 문장을 바르게 고쳐 쓰고, 틀린 곳이 없으면 ○ 맞는 문장을 누르세요. 채점하면 틀린 번호만 알려 줘요(정답은 끝나고).', 'items': out}
days = []
for d, h in enumerate(halves, 1):
    rnd.shuffle(h)
    nw = sum(1 for _, w in h if w)
    days.append({'id': 'gfx%d' % d, 'name': '', 'range': '문법 고치기 %d · 50문장' % d,
                 'story': "어제 '틀린 문장 개수'가 어려웠던 6주제(There is/are · 비교 · to부정사·동명사 · that · to부정사 부사적 · 시간 부사절) 한 문장씩 고치기 50 (틀린 문장 %d · 맞는 문장 %d)" % (nw, 50 - nw),
                 'passage': [['#', '문법 한 문장씩 고치기 %d — 정답은 다 풀고 나면 해설에 나와요' % d, '']],
                 'steps': [step(h[:25], 1, '한 문장씩 고치기 %d-1 (1~25)' % d), step(h[25:], 26, '한 문장씩 고치기 %d-2 (26~50)' % d)]})
for d in days: print(d['id'], [len(s['items']) for s in d['steps']], sum(1 for s in d['steps'] for i in s['items'] if i['a']))
if 'emit' in sys.argv:
    SRC = '/home/claude/proj/data/m1-donga-yoon-L6.js'; src = open(SRC, encoding='utf-8').read()
    src = re.sub(r'\n?/\* M1FIX-DAYS.*?/\* /M1FIX-DAYS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
    ids = json.dumps([d['id'] for d in days])
    src += ('/* M1FIX-DAYS: 12/5 문법 한 문장씩 고치기 50 × 2 DAY gfx1 gfx2 맨 끝 (gen/m1fix/build.py · 손으로 고치지 말 것) */\n'
            '(function(){var P=window.PKG,N=%s;P.days=P.days.filter(function(d){return %s.indexOf(d.id)<0;}).concat(N);P.days.forEach(function(d,i){d.name="DAY "+(i+1);});})();\n/* /M1FIX-DAYS */\n') % (json.dumps(days, ensure_ascii=False), ids)
    open(SRC, 'w', encoding='utf-8').write(src)
    print(subprocess.check_output(['node', '-e', "global.window={};require('%s');console.log(window.PKG.days.slice(-3).map(d=>d.name+' '+d.id).join(' | '))" % SRC]).decode())

# 12/5 (2차) 중산중1 문법 한 문장씩 고치기 — 선생님: "일반 데일리처럼 한 문제씩, 학교 주요 문법에서 벗어나지 않게, 30개씩 3개"
# → m1-donga-yoon-L6 DAY 40·41·42 = gfx1·gfx2·gfx3 (/* M1FIX-DAYS */ 교체, 옛 build.py 50×2는 폐기)
# 범위 = 학교 프린트 완전정복 6주제(pw5a~pw7b)에 적힌 규칙만. 주제마다 15문장(틀림 9·맞음 6) → DAY마다 주제당 5(틀림 3·맞음 2) = 30
# 형식: fixs 단계 one:true → 카드 한 장에 한 문장(틀린 곳 있으면 고쳐 쓰기, 없으면 ○ 맞는 문장), 틀리면 3번 더, 점수는 첫 시도
import json, re, sys, subprocess, random
# (바른 문장, 틀린 문장, 이유, [다른 정답])
B = {
'There is/are': [
 ('There are four seasons in Korea.', 'There is four seasons in Korea.', 'four seasons(복수) → are', []),
 ('There is a lot of snow on the road.', 'There are a lot of snow on the road.', 'snow(셀 수 없는 명사) → is', []),
 ('There were three apples in the basket.', 'There was three apples in the basket.', 'three apples(복수) + 과거 → were', []),
 ('Is there a library in your school?', 'Are there a library in your school?', 'a library(단수) → Is there', []),
 ('There was an old house on the hill.', 'There were an old house on the hill.', 'an old house(단수) + 과거 → was', []),
 ('There is some cheese in the fridge.', 'There are some cheese in the fridge.', 'cheese(셀 수 없는 명사) → is', []),
 ('There are ten boys in my class.', 'There is ten boys in my class.', 'ten boys(복수) → are', []),
 ('Are there any questions?', 'Is there any questions?', 'questions(복수) → Are there', []),
 ("There isn't a cup on the shelf.", "There aren't a cup on the shelf.", "a cup(단수) → isn't", ['There is not a cup on the shelf.', 'There is no cup on the shelf.']),
 ("There aren't any chairs in the room.", "There isn't any chairs in the room.", "chairs(복수) → aren't", ['There are not any chairs in the room.', 'There are no chairs in the room.']),
 ('Were there many people at the concert?', 'Was there many people at the concert?', 'many people(복수) + 과거 → Were there', []),
 ('There was a lot of water in the bottle.', 'There were a lot of water in the bottle.', 'water(셀 수 없는 명사) + 과거 → was', []),
 ('There is a cat under the table.', 'There are a cat under the table.', 'a cat(단수) → is', []),
 ('There were two cars in front of the house.', 'There was two cars in front of the house.', 'two cars(복수) + 과거 → were', []),
 ('There is some milk in the glass.', 'There are some milk in the glass.', 'milk(셀 수 없는 명사) → is', []),
],
'비교급·최상급': [
 ('My dog is smaller than your cat.', 'My dog is small than your cat.', 'than 앞 → 비교급 smaller', []),
 ('Mt. Halla is the highest mountain in South Korea.', 'Mt. Halla is the most high mountain in South Korea.', 'high → the highest (most ✘)', []),
 ('Math is more difficult than science.', 'Math is difficulter than science.', '3음절 difficult → more difficult', []),
 ('This is the most beautiful picture of all.', 'This is the beautifulest picture of all.', '3음절 beautiful → the most beautiful', []),
 ('I feel better today than yesterday.', 'I feel gooder today than yesterday.', 'good - better - best', []),
 ('Your bag is bigger than mine.', 'Your bag is more bigger than mine.', 'bigger에 more를 또 붙이지 않음', []),
 ('That was the worst game of the season.', 'That was the baddest game of the season.', 'bad - worse - worst', []),
 ('Today is hotter than yesterday.', 'Today is hoter than yesterday.', 'hot → hotter (t 한 번 더)', []),
 ('Health is the most important thing in life.', 'Health is the importantest thing in life.', '3음절 important → the most important', []),
 ('She runs the fastest in her class.', 'She runs the most fast in her class.', 'fast → the fastest', ['She runs fastest in her class.']),
 ('This test is easier than the last one.', 'This test is easyer than the last one.', 'easy → easier (y → i)', []),
 ('Jiho is the tallest student in his class.', 'Jiho is the taller student in his class.', 'in his class(범위) → 최상급 the tallest', []),
 ('The blue box is the biggest of the three.', 'The blue box is the bigest of the three.', 'big → biggest (g 한 번 더)', []),
 ('English is more interesting than math to me.', 'English is interestinger than math to me.', '긴 단어 interesting → more interesting', []),
 ('Ted is younger than Olivia.', 'Ted is more young than Olivia.', 'young → younger', []),
],
'to부정사 명사적': [
 ('I hope to win the game.', 'I hope winning the game.', 'hope + to부정사', []),
 ('To read comic books is fun.', 'To read comic books are fun.', 'to부정사 주어 → 단수 동사 is', ['Reading comic books is fun.']),
 ('Her dream is to be a singer.', 'Her dream is be a singer.', '보어 → to be', []),
 ('They decided to go hiking.', 'They decided going hiking.', 'decide + to부정사', []),
 ('He wants to buy a new phone.', 'He wants buying a new phone.', 'want + to부정사', []),
 ('We enjoyed swimming in the sea.', 'We enjoyed to swim in the sea.', 'enjoy + -ing', []),
 ('Did you finish reading the book?', 'Did you finish to read the book?', 'finish + -ing', []),
 ('I plan to visit my grandparents.', 'I plan visiting my grandparents.', 'plan + to부정사', []),
 ('My job is to teach children.', 'My job is to teaches children.', 'to + 동사원형', ['My job is teaching children.']),
 ('To wear a helmet can save your life.', 'To wearing a helmet can save your life.', 'to + 동사원형', ['Wearing a helmet can save your life.']),
 ('I love to play the guitar.', 'I love to played the guitar.', 'to + 동사원형', ['I love playing the guitar.']),
 ('Our goal is to improve our English.', 'Our goal is to improving our English.', 'to + 동사원형', ['Our goal is improving our English.']),
 ('To learn a new language is not easy.', 'To learn a new language are not easy.', 'to부정사 주어 → 단수 동사 is', ["To learn a new language isn't easy.", 'Learning a new language is not easy.']),
 ('She hopes to travel to Spain.', 'She hopes to travels to Spain.', 'to + 동사원형', []),
 ('They finished cleaning the classroom.', 'They finished to clean the classroom.', 'finish + -ing', []),
],
'접속사 that': [
 ('I think that the book is fun.', 'I think what the book is fun.', '생각 동사 + that + 주어 + 동사 (what ✘)', ['I think the book is fun.']),
 ('I heard that he moved to Canada.', 'I heard what he moved to Canada.', '목적어 → that (what ✘)', ['I heard he moved to Canada.']),
 ('I believe that you can win.', 'I believe what you can win.', '목적어 → that (what ✘)', ['I believe you can win.']),
 ('I want to go to the concert.', 'I want that I go to the concert.', 'want는 that절 ✘ → want to + 동사원형', []),
 ('We think that the test was easy.', 'We think that the test easy.', 'that 뒤 주어 + 동사 → was', ['We think the test was easy.', 'We think that the test is easy.', 'We think the test is easy.']),
 ('Good news is that Bryan got a job.', 'Good news is what Bryan got a job.', '보어 → that (what ✘)', []),
 ('They want to win the game.', 'They want that they win the game.', 'want는 that절 ✘ → want to + 동사원형', []),
 ('I know that the store opens at nine.', 'I know that the store open at nine.', 'that절 주어 the store(단수) → opens', ['I know the store opens at nine.']),
 ('Do you think that it will snow tomorrow?', 'Do you think what it will snow tomorrow?', '목적어 → that (what ✘)', ['Do you think it will snow tomorrow?']),
 ('We learned that water boils at 100 degrees.', 'We learned that water boil at 100 degrees.', 'that절 주어 water(단수) → boils', ['We learned water boils at 100 degrees.']),
 ('Everyone knows that the sun rises in the east.', 'Everyone knows that the sun rise in the east.', 'that절 주어 the sun(단수) → rises', ['Everyone knows the sun rises in the east.']),
 ('I hope that she likes my present.', 'I hope that she like my present.', 'that절 주어 she → likes', ['I hope she likes my present.', 'I hope that she will like my present.', 'I hope she will like my present.']),
 ('The problem is that we have no time.', 'The problem is what we have no time.', '보어 → that (what ✘)', []),
 ('They heard that the singer won a prize.', 'They heard that the singer winning a prize.', 'that 뒤 주어 + 동사 → won', ['They heard the singer won a prize.']),
 ('I believe that Mr. Kim is a good teacher.', 'I believe that Mr. Kim a good teacher.', 'that 뒤 주어 + 동사 → is', ['I believe Mr. Kim is a good teacher.']),
],
'to부정사 부사적': [
 ('I went to the market to buy some fruit.', 'I went to the market to bought some fruit.', '목적 → to + 동사원형', []),
 ('She was surprised to see me there.', 'She was surprised see me there.', '감정의 원인 → to see', []),
 ('He exercises every day to stay healthy.', 'He exercises every day for stay healthy.', '목적 → to stay (for ✘)', ['He exercises every day in order to stay healthy.']),
 ('We were glad to hear the good news.', 'We were glad to heard the good news.', 'to + 동사원형', []),
 ('I got up early to watch the sunrise.', 'I got up early to watching the sunrise.', 'to + 동사원형', ['I got up early in order to watch the sunrise.']),
 ('Minji studied hard to get a good grade.', 'Minji studied hard get a good grade.', '목적 → to get', ['Minji studied hard in order to get a good grade.']),
 ('He went to the library to return the books.', 'He went to the library to returns the books.', 'to + 동사원형', []),
 ('We recycle to reduce waste.', 'We recycle for reduce waste.', '목적 → to reduce (for ✘)', ['We recycle in order to reduce waste.']),
 ('They were excited to see the singer in person.', 'They were excited to saw the singer in person.', 'to + 동사원형', []),
 ('The boy grew up to be a great musician.', 'The boy grew up be a great musician.', '결과 → to be', []),
 ('The question was difficult to answer.', 'The question was difficult to answering.', '형용사 수식 → to + 동사원형', []),
 ('This book is easy to read.', 'This book is easy to reads.', 'to + 동사원형', []),
 ("I'm sorry to hear that.", "I'm sorry hear that.", '감정의 원인 → to hear', ['I am sorry to hear that.']),
 ('She saved money to travel to Europe.', 'She saved money to traveled to Europe.', 'to + 동사원형', ['She saved money in order to travel to Europe.']),
 ('We turned off the lights to save energy.', 'We turned off the lights to saving energy.', 'to + 동사원형', ['We turned off the lights in order to save energy.']),
],
'시간 부사절': [
 ('When I grow up, I will be a pilot.', 'When I will grow up, I will be a pilot.', '시간 부사절은 미래도 현재 → When I grow up', []),
 ('Before you eat, wash your hands.', 'Before you will eat, wash your hands.', '시간 부사절 → Before you eat', []),
 ('I will call you when I arrive at the airport.', 'I will call you when I will arrive at the airport.', '시간 부사절 → when I arrive', []),
 ('When he was a boy, he lived in Busan.', 'When he is a boy, he lived in Busan.', '지난 일 → When he was', []),
 ('After I finished dinner, I took a walk.', 'After I finish dinner, I took a walk.', '지난 일 → After I finished', ['After I finish dinner, I take a walk.', 'After I finish dinner, I will take a walk.']),
 ('Turn off the lights before you leave.', 'Turn off the lights before you will leave.', '시간 부사절 → before you leave', []),
 ('When Amy arrives, we will have dinner.', 'When Amy will arrive, we will have dinner.', '시간 부사절은 미래도 현재 → When Amy arrives', []),
 ('After Kevin did his homework, he played outside.', 'After Kevin does his homework, he played outside.', '지난 일 → After Kevin did', ['After Kevin does his homework, he plays outside.', 'After Kevin does his homework, he will play outside.']),
 ('She will be happy when she sees the present.', 'She will be happy when she will see the present.', '시간 부사절 → when she sees', []),
 ('When summer comes, we will go to the beach.', 'When summer will come, we will go to the beach.', '시간 부사절 → When summer comes', []),
 ('I read a book before I go to bed.', 'I read a book before I goes to bed.', '주어 I → go', []),
 ('After he comes home, we will eat dinner.', 'After he will come home, we will eat dinner.', '시간 부사절 → After he comes', []),
 ('When I opened the door, the dog ran out.', 'When I open the door, the dog ran out.', '지난 일 → When I opened', ['When I open the door, the dog runs out.']),
 ('My work begins after the shooting is over.', 'My work begins after the shooting will be over.', '시간 부사절 → after the shooting is over', []),
 ("Let's start when everyone is ready.", "Let's start when everyone will be ready.", '시간 부사절 → when everyone is ready', ['Let us start when everyone is ready.']),
],
}
assert all(len(v) == 15 for v in B.values()) and len(B) == 6
allg = [g for v in B.values() for g, *_ in v]; assert len(set(allg)) == 90
for v in B.values():
    for g, w, why, alts in v: assert g != w and w not in alts
rnd = random.Random(12052)
days = [[], [], []]
for t, v in B.items():
    v = v[:]; rnd.shuffle(v)
    for k, p in enumerate(v):   # DAY마다 주제당 5: 앞 3 틀림, 뒤 2 맞음
        d, j = k % 3, k // 3
        days[d].append((t, p, j < 3))
out = []
for di, lst in enumerate(days, 1):
    rnd.shuffle(lst)
    items = []
    for t, (g, w, why, alts), isw in lst:
        items.append({'s': w, 'a': [g] + alts, 'ex': '%s · %s' % (t, why)} if isw else {'s': g, 'a': None, 'ex': '%s · 맞는 문장 — 확인 포인트: %s' % (t, why)})
    nw = sum(1 for x in items if x['a'])
    out.append({'id': 'gfx%d' % di, 'name': '', 'range': '문법 한 문장씩 고치기 %d · 30문제' % di,
                'story': '학교 프린트 6가지 문법(There is/are · 비교급·최상급 · to부정사 명사적 · 접속사 that · to부정사 부사적 · 시간 부사절)만 · 한 문제씩 30 (틀린 문장 %d · 맞는 문장 %d)' % (nw, 30 - nw),
                'passage': [['#', '문법 한 문장씩 고치기 %d — 학교 프린트 6가지 문법' % di, ''], ['', 'There is/are · 비교급·최상급 · to부정사 명사적(enjoy/finish는 -ing) · 접속사 that(want는 ✘) · to부정사 부사적 · 시간 부사절(미래도 현재)', '']],
                'steps': [{'type': 'fixs', 'one': True, 'title': '한 문장씩 고치기 %d' % di,
                           'guide': '한 문제에 한 문장! 틀린 곳이 하나 있으면 칸 안의 문장을 바르게 고쳐 쓰고, 틀린 곳이 없으면 ○ 맞는 문장을 눌러요. 틀리면 3번 더 고칠 수 있고, 정답·해설은 그다음에 나와요.', 'items': items}]})
for d in out: print(d['id'], len(d['steps'][0]['items']), sum(1 for x in d['steps'][0]['items'] if x['a']), sorted({x['ex'].split(' · ')[0] for x in d['steps'][0]['items']}))
if 'emit' in sys.argv:
    SRC = '/home/claude/proj/data/m1-donga-yoon-L6.js'; src = open(SRC, encoding='utf-8').read()
    src = re.sub(r'\n?/\* M1FIX-DAYS.*?/\* /M1FIX-DAYS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
    ids = json.dumps([d['id'] for d in out])
    src += ('/* M1FIX-DAYS: 12/5 문법 한 문장씩 고치기 30 × 3 DAY gfx1~3 맨 끝 (gen/m1fix/build2.py · 손으로 고치지 말 것) */\n'
            '(function(){var P=window.PKG,N=%s;P.days=P.days.filter(function(d){return %s.indexOf(d.id)<0;}).concat(N);P.days.forEach(function(d,i){d.name="DAY "+(i+1);});})();\n/* /M1FIX-DAYS */\n') % (json.dumps(out, ensure_ascii=False), ids)
    open(SRC, 'w', encoding='utf-8').write(src)
    print(subprocess.check_output(['node', '-e', "global.window={};require('%s');console.log(window.PKG.days.slice(-4).map(d=>d.name+' '+d.id).join(' | '))" % SRC]).decode())

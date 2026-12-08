# 중산중1 Wrap-up 2회 — 5·6·7과, 20문항 × 5점
from common import *
S = []
N0 = dict(head='', parts=[])
# [1] 6과 대화 2 순서
chk("For here or to go?", "Oh, I see.", "I'm sorry, but we don't use single-use plastic cups inside the café.", "For here, please. And can you please put my smoothie in a plastic cup, not in a glass?")
G = dict(head='[1] 주어진 말에 이어질 대화의 순서로 가장 알맞은 것은?', parts=[('', '<p class="dl"><b>M</b> For here or to go?</p>' + SEQ(['(A) Oh, I see.', "(B) I'm sorry, but we don't use single-use plastic cups inside the café.", '(C) For here, please. And can you please put my smoothie in a plastic cup, not in a glass?']))])
o, n, a = place(['(C)-(B)-(A)', '(B)-(C)-(A)', '(A)-(C)-(B)', '(C)-(A)-(B)', '(B)-(A)-(C)'],
                ['✔ 매장에서요 + 플라스틱 컵에 부탁(C) → 매장 안에선 일회용 컵 안 써요(B) → 아, 그렇군요(A)', '(B) 거절이 부탁(C)보다 먼저 ✘', '(A)로 시작 ✘', '(A) Oh, I see 뒤에 거절 ✘', '(B)로 시작 ✘'], 1)
S.append(Q('', o, a, '부탁(can you please ~?) → 거절(I\'m sorry, but ~) → 수긍(Oh, I see.)', n, 'For here or to go?의 대답은 For here, please.', cols=5, g=G))
# [2] 5과 대화 4 빈칸
G = dict(head='[2] 다음 대화의 빈칸에 들어갈 말로 가장 알맞은 것은?', parts=[('', DLS(('B', 'May I take food into the museum?'), ('!W', '<span class="blank"></span> You must not bring any food inside.'), ('B', 'How about water?'), ('W', 'Only bottled water is OK.')))])
o, n, a = place(['No, you may not.', 'Yes, you may.', 'Of course.', "You don't have to.", 'Sure, go ahead.'],
                ['✔ 뒤 문장이 금지(must not) → 허락하지 않음', '허락 → 뒤 금지와 모순', '허락 → 모순', '"~할 필요 없다" — 질문(May I ~?)의 대답이 아님', '허락 → 모순'], 3)
S.append(Q('', o, a, 'May I ~? → 금지할 때 No, you may not.', n, '빈칸 뒤 문장(You must not ~)이 단서', g=G))
# [3] 7과 대화 1~5 인물·장래 희망
G = dict(head='[3] 다음 대화들을 읽고, 인물과 장래 희망의 연결이 바르지 <u>않은</u> 것을 고르시오.', parts=[('대화 1~4', DLG(D1, 'c7a')), ('대화 5', DLG(D1, 'c7b'))])
o, n, a = place(['Lucy — pilot', 'Minsu — sports reporter', 'David — world-famous chef', 'Hojin — songwriter', 'Jacob — fashion designer'],
                ['✔ 틀림 — 루시는 airplane engineer(만들기), pilot은 지호', '맞음', '맞음', '맞음', '맞음'], 4)
S.append(Q('', o, a, 'I\'m interested in making airplanes, not flying. I want to be an airplane engineer.', n, 'not flying — 조종이 아니라 만들기', g=G))
# [4] 5과 대화 1 의미
G = dict(head='[4] 다음 대화의 밑줄 친 말의 의미로 가장 알맞은 것은?', parts=[('', DLS(('W', "Excuse me, but you must not talk on the phone here."), ('B', "I'm terribly sorry. I'll turn off my phone."), ('!W', "<u>You don't have to.</u> Texting is OK."), ('B', "I see. Thank you.")))])
chk("You don't have to. Texting is OK.")
o, n, a = place(['전화기를 끌 필요는 없다.', '전화기를 꼭 꺼야 한다.', '문자를 보내면 안 된다.', '통화를 해도 된다.', '전화기를 맡겨야 한다.'],
                ['✔ don\'t have to (turn off) = ~할 필요 없다', '반대', '반대 — Texting is OK', '반대 — 통화는 금지', '글에 없음'], 0)
S.append(Q('', o, a, "don't have to = 할 필요 없다 (must not = ~하면 안 된다와 구별)", n, 'must not(금지) ↔ don\'t have to(불필요)', g=G))
# [5~8] 5과 본문 (Camila + 표)
pD = "<b>Camila Santos, the owner of Camila's Bakery</b><br>" + P("Last Friday, a young man came in.") + ' I spoke to him in Spanish, but he ' + BOX("didn't", "doesn't") + ' understand me. He spoke only English. We had a lot of different cakes, but he just wanted the ' + BOX('smallest', 'smaller') + ' one. We sold only one cake that day, <span class="blank"></span> I remember him clearly. Oh, he had blue eyes.'
pC = '<b>Diego Perez, a guard</b><br>' + P("I went to the crime scene, and there were pieces of cake all over the painting.") + ' There ' + BOX('was', 'were') + ' also a wheelchair near the painting, and I found a cake box next to the wheelchair. The box was from Camila\'s Bakery.'
chk("I spoke to him in Spanish, but he didn't understand me.", "We had a lot of different cakes, but he just wanted the smallest one.", "We sold only one cake that day, so I remember him clearly.", "There was also a wheelchair near the painting, and I found a cake box next to the wheelchair.")
TB = '<table class="tb"><tr><th></th><th>Height</th><th>Hair</th><th>Languages</th><th>Eyes</th></tr><tr><td>Andres Lozano</td><td>176 cm</td><td>long, black</td><td>Spanish, English</td><td>brown</td></tr><tr><td>Larry Johnson</td><td>173 cm</td><td>long, brown</td><td>English</td><td>blue</td></tr><tr><td>Tim Baker</td><td>182 cm</td><td>long, brown</td><td>English</td><td>green</td></tr><tr><td>Luca Ferez</td><td>166 cm</td><td>short, gray</td><td>Spanish</td><td>blue</td></tr></table>'
G = dict(head='[5~8] 다음 글을 읽고 물음에 답하시오. (앤: "I\'m about 170 cm tall, and he was a little taller than me." / 카를로스: "He was a young man with long brown hair.")', parts=[('', pC), ('', pD), ('[용의자]', TB)])
o, n, a = place(['so', 'but', 'because', 'or', 'if'], ['✔ 케이크를 하나만 팖(원인) → 그래서 기억함(결과)', '대조 ✘', '앞뒤가 뒤집힘 — because 뒤는 원인', '선택 ✘', '조건 ✘'], 2)
S.append(Q('윗글의 빈칸에 들어갈 말로 가장 알맞은 것은?', o, a, '원인, so 결과', n, 'so 앞 = 원인 / because 뒤 = 원인', cols=5, g=G))
o, n, a = place(['Tim Baker — 영어를 할 줄 모른다.', 'Andres Lozano — 눈이 갈색이다.', 'Tim Baker — 앤보다 훨씬 키가 크다.', 'Luca Ferez — 앤보다 키가 작다.', 'Andres Lozano — 스페인어를 할 줄 안다.'],
                ['✔ 틀림 — 팀은 영어를 함(Languages: English)', '맞음 — 범인은 파란 눈', '맞음 — 182cm, a little taller가 아님', '맞음 — 166cm', '맞음 — 범인은 스페인어를 못 알아들음'], 0)
S.append(Q('용의자가 범인이 <u>아닌</u> 이유로 바르지 <u>않은</u> 것은?', o, a, '증언 ↔ 표 대조: 키·머리·언어·눈', n, '표의 칸을 하나씩 확인', g=G))
o, n, a = place(["was — didn't — smallest", "were — didn't — smallest", "was — doesn't — smaller", "were — doesn't — smallest", "was — didn't — smaller"],
                ['✔', 'a wheelchair(단수) → was', '과거 이야기 → didn\'t / 여럿 중 가장 → smallest', '둘 다 틀림', '여러 케이크 중 하나 → 최상급'], 4)
S.append(Q('윗글의 네모 안에서 어법에 맞는 표현을 순서대로 바르게 고른 것은?', o, a, 'There was + 단수 / 과거시제 / a lot of cakes 중 → the smallest', n, '둘 비교 = 비교급, 여럿 중 = 최상급', g=G))
o, n, a = place(['젊은 남자가 케이크 값으로 얼마를 냈는지', '케이크 상자가 어느 빵집 것인지', '젊은 남자가 빵집에 온 날', '젊은 남자의 눈 색깔', '젊은 남자가 쓰는 언어'],
                ['✔ 알 수 없음', "Camila's Bakery", '지난 금요일(Last Friday)', '파란색', '영어만'], 3)
S.append(Q('윗글을 통해 알 수 <u>없는</u> 것은?', o, a, '상자·날짜·눈·언어는 나옴, 값은 없음', n, '하나씩 근거 찾기', g=G))
# [9~12] 6과 본문 (Emma, Minsu + 전체)
em = P("I often use food delivery services, but today I didn't.", "Instead, I walked to my favorite restaurant with a reusable container and picked up the food.") + ' I heard <u>that</u> plastic never goes away completely. I didn\'t use any single-use plastic today. I felt good!'
chk("I heard that plastic never goes away completely.", "Yesterday, I took some plastic and glass bottles to a recycling machine near my house.", "What can I do with those points?", "I put them into the machine one by one, and I got some points in return.", "Well, I can use them like money.", "Don't you think that's cool?")
G = dict(head='[9~12] 다음 글을 읽고 물음에 답하시오.', parts=[('Emma', em), ('Minsu', 'Yesterday, I took some plastic and glass bottles to a recycling machine near my house. ' + SEQ(['(A) What can I do with those points?', '(B) I put them into the machine one by one, and I got some points in return.', '(C) Well, I can use them like money.']) + "Don't you think that's cool?")])
o, n, a = place(['(B)-(A)-(C)', '(A)-(B)-(C)', '(A)-(C)-(B)', '(C)-(A)-(B)', '(B)-(C)-(A)'],
                ['✔ 병을 기계에 넣고 포인트를 받음(B) → 그 포인트로 뭘 할까?(A) → 돈처럼 쓸 수 있다(C)', '(A) those points가 나오기 전 ✘', '(A)로 시작 ✘', '(C) them = points 전에 ✘', '(C) 대답이 질문(A)보다 먼저 ✘'], 2)
S.append(Q('Minsu 글의 (A)~(C)를 흐름에 맞게 배열한 것은?', o, a, 'points 등장(B) → 질문(A) → 대답(C) → that\'s cool', n, 'those points는 앞에 points가 있어야', cols=5, g=G))
o, n, a = place(['proud', 'bored', 'angry', 'worried', 'sad'], ['✔ 일회용 플라스틱을 안 써서 기분이 좋음(I felt good!)', '', '', '', ''], 1)
S.append(Q('Emma의 심정으로 가장 알맞은 것은?', o, a, "I didn't use any single-use plastic today. I felt good!", ['✔ 뿌듯함', '지루함 ✘', '화남 ✘', '걱정 ✘', '슬픔 ✘'], '마지막 문장(I felt good!)', cols=5, g=G))
o, n, a = place(['I think that Minsu\'s idea is cool.', 'That machine gives points.', 'Who is that girl?', "That's a good idea.", 'I like that container.'],
                ['✔ 접속사(~라는 것을) — 뒤에 주어+동사', '지시형용사(저)', '지시형용사', '지시대명사(그것)', '지시형용사'], 3)
S.append(Q('Emma 글의 밑줄 친 that과 쓰임이 같은 것은?', o, a, 'heard that + 주어 + 동사 = 접속사 that', n, 'that 뒤에 완전한 문장(주어+동사)이 오면 접속사', g=G))
o, n, a = place(['Emma walked to the restaurant instead of using a delivery service.', 'Emma bought a new reusable container today.', 'Minsu got money directly from the machine.', 'Minsu took only glass bottles to the machine.', 'Emma thinks plastic disappears after a few years.'],
                ['✔ Instead, I walked to my favorite restaurant', '글에 없음 — 용기를 가져갔을 뿐', '돈이 아니라 포인트(돈처럼 씀)', 'plastic and glass bottles', '반대 — never goes away'], 0)
S.append(Q('윗글의 내용과 일치하는 것은?', o, a, '배달 대신 걸어가서 다회용 용기로 포장', n, 'instead = 대신에', g=G))
# [13~16] 7과 본문
em7 = "My name is Emma, and I'm a film editor. My work begins <span class=\"blank\"></span> the shooting is over. To create a better story, I can change the order of scenes or delete some of them."
ch = P("I'm Chris, and I'm a Foley artist.") + ' I create sound effects in my studio when recording on location is not easy. Listen carefully. Do you hear the sound of waves? I made that sound with rice and a plastic container. <u>Doesn\'t it sound real?</u>'
chk("I create sound effects in my studio when recording on location is not easy.", "Do you hear the sound of waves?", "I made that sound with rice and a plastic container.", "Doesn't it sound real?")
chk("My work begins after the shooting is over.", "To create a better story, I can change the order of scenes or delete some of them.")
G = dict(head='[13~14] 다음 글을 읽고 물음에 답하시오.', parts=[('Emma', em7), ('Chris', ch)])
o, n, a = place(['after', 'before', 'until', 'because', 'so'], ['✔ 촬영이 끝난 뒤(after) 편집 시작', '촬영 전엔 편집할 장면이 없음 ✘', 'begin과 until은 함께 쓰지 않음 ✘', '이유 ✘', '결과 ✘'], 4)
S.append(Q('Emma 글의 빈칸에 들어갈 말로 가장 알맞은 것은?', o, a, '시간의 부사절 after(~한 뒤에) — 편집자는 촬영이 끝나야 일을 시작', n, '7과 문법: when · before · after', cols=5, g=G))
o, n, a = place(['자기가 만든 소리가 진짜 파도 소리 같다는 것', '파도 소리가 너무 작다는 것', '현장에서 녹음한 소리가 더 좋다는 것', '쌀로는 소리를 만들 수 없다는 것', '소리를 다시 만들어야 한다는 것'],
                ['✔ 부정의문문 = "진짜 같지 않나요?" → 진짜 같다(자신감)', '글에 없음', '반대', '반대', '글에 없음'], 2)
S.append(Q('Chris 글의 밑줄 친 문장이 의미하는 바로 가장 알맞은 것은?', o, a, "Doesn't it ~? = 그렇지 않니? (동의를 구함)", n, '부정의문문 = 강조', g=G))
S.append(Q("7과 본문(Let's Make a Movie!)의 내용과 일치하는 것의 개수는?", CNT(1), 3, '(a)(c)(d)(f) → 4개', ['', '', '', '✔ 4개', ''], '(b) not easy (e) 촬영이 끝난 뒤(after)', cols=5,
           body=GK('(a) 짐 브라운은 「해피 데이즈」의 감독이다.', '(b) 애나는 자기 일이 쉽다고 말한다.', '(c) 피터는 드론을 사용할 것이다.', '(d) 맥스는 주변에 사람이 많으면 흥분할 때가 있다.', '(e) 엠마는 촬영이 시작되기 전에 일을 시작한다.', '(f) 크리스는 쌀과 플라스틱 용기로 파도 소리를 만들었다.'), g=N0))
S.append(Q('&lt;보기&gt;의 밑줄 친 to부정사와 쓰임이 같은 것의 개수는?', CNT(1), 1, '부사적(목적): (a)(c) → 2개', ['', '✔ 2개', '', '', ''], '(b)(d)(f) 명사적(~하는 것) (e) 형용사적(~할) — something to drink', cols=5,
           body=GV("&lt;보기&gt; <u>To capture</u> their happy moments, I'm going to use drones.") + GK('(a) I read a lot <u>to improve</u> my skills.', '(b) I like <u>to travel</u>.', '(c) She went to the studio <u>to record</u> sounds.', '(d) My job is <u>to edit</u> films.', '(e) I want something <u>to drink</u>.', '(f) He decided <u>to fix</u> his bag.'), g=N0))
# [17~20]
o, n, a = place(['Luca is the shortest of the four suspects.', 'Luca is the shorter of the four suspects.', 'Luca is shortest than the four suspects.', 'Luca is the most short of the four suspects.', 'Luca is the shortest than the four suspects.'],
                ['✔ 셋 이상 중 가장 → the + -est + of', '비교급 ✘', '최상급 + than ✘', 'short → shortest', 'than ✘ → of'], 4)
S.append(Q('주어진 문장과 의미가 같은 것은?', o, a, 'A is shorter than the other three = A is the shortest of the four', n, '최상급 = the -est + of(in) 범위', body=GV('Luca is shorter than the other three suspects.'), g=N0))
o, n, a = place(['After — before', 'Before — after', 'When — until', 'After — after', 'Before — before'],
                ['✔ 촬영이 끝난 뒤(After) 시작 / 자기 전에(before) 양치', '둘 다 반대', '(B) until ✘', '(B) 자기 전에', '(A) 촬영 끝난 뒤'], 1)
S.append(Q('빈칸 (A), (B)에 들어갈 말이 바르게 짝지어진 것은?', o, a, 'after(~한 뒤에) / before(~하기 전에)', n, '시간 순서 따지기', body=GV("• <b>(A)</b> ______ the shooting is over, Emma's work begins.", '• Brush your teeth <b>(B)</b> ______ you go to bed.'), g=N0))
o, n, a = place(["A: Can you please carry this box?|B: Yes, I can't.", 'A: Can you please close the door?|B: Sure. No problem.', "A: Can you please help me with this bag?|B: I'm sorry, but I'm busy now.", "A: Can you please turn off the water?|B: Sure. I'll do it right away.", "A: Can you please put my smoothie in a cup?|B: Of course."],
                ['✔ Yes와 can\'t가 모순', '수락', '거절 + 이유', '수락', '수락'], 2)
S.append(Q('다음 중 두 사람의 대화가 <u>어색한</u> 것은?', o, a, '부탁 수락: Sure. / No problem. — 거절: I\'m sorry, but ~', n, 'Yes + 부정 ✘', table='qa', g=N0))
o, n, a = place(['animal wrangler', 'Foley artist', 'film editor', 'location manager', 'director'], ['✔ trained and took care of Max', '효과음', '편집', '촬영 장소', '감독'], 0)
S.append(Q('다음 영영풀이에 해당하는 말은?', o, a, 'animal wrangler = 영화 속 동물을 훈련하고 돌보는 사람', n, '직업 이름 = 단골', cols=5, body=GV('a person who trains and takes care of animals for movies'), g=N0))

# 중산중1 Wrap-up 1회 — 5·6·7과, 20문항 × 5점 (종이 OMR에서 어려운 유형 위주)
from common import *
S = []
# [1] 5과 대화 5 순서
chk("Everybody, look over here, please. This is Sunflowers by Van Gogh.", "Yes, you may, but you must not use the flash.", "Why not? It's a little dark in here.", "Wow, this is my favorite painting. May I take a picture of it?", "I'm sorry, but using the flash can damage paintings.")
G = dict(head='[1] 주어진 말에 이어질 대화의 순서로 가장 알맞은 것은?', parts=[('', '<p class="dl"><b>M</b> Everybody, look over here, please. This is Sunflowers by Van Gogh.</p>' + SEQ(['(A) Yes, you may, but you must not use the flash.', "(B) Why not? It's a little dark in here.", '(C) Wow, this is my favorite painting. May I take a picture of it?', "(D) I'm sorry, but using the flash can damage paintings."]))])
o, n, a = place(['(C)-(A)-(B)-(D)', '(C)-(B)-(A)-(D)', '(A)-(C)-(D)-(B)', '(C)-(A)-(D)-(B)', '(B)-(C)-(A)-(D)'],
                ['✔ 그림 소개 → 사진 찍어도 돼요?(C) → 돼요, 플래시는 안 돼요(A) → 왜요? 어두운데(B) → 그림이 상해요(D)', '(B) Why not?은 금지(A) 뒤에', '(A) 허락이 질문(C)보다 먼저 ✘', '(D) 이유가 Why not?(B)보다 먼저 ✘', '(B) Why not?으로 시작 ✘'], 0)
S.append(Q('', o, a, '허락 요청(May I ~?) → 허락 + 금지(must not) → 이유 묻기(Why not?) → 이유', n, 'Why not?은 금지 바로 뒤', cols=3, g=G))
# [2] 어색한 대화
o, n, a = place(["A: May I use my phone here?|B: Yes, you may. You must not use it.", "A: May I take food into the museum?|B: No, you may not.", "A: Can you please carry this box?|B: I'm really sorry, but I'm late for my class.",
                 "A: Do you want to be a pilot?|B: Yes, I'm interested in flying airplanes.", "A: What do you want to be in the future?|B: I want to be a sports reporter."],
                ['✔ 허락(Yes, you may) 뒤에 금지(must not) → 모순', '자연스러움 — 금지', '자연스러움 — 거절 + 이유', '자연스러움', '자연스러움'], 3)
S.append(Q('다음 중 두 사람의 대화가 <u>어색한</u> 것은?', o, a, 'Yes, you may.(허락) ↔ You must not ~.(금지)이 함께 나올 수 없음', n, '허락(may)·금지(must not)·부탁(can you please)·장래 희망 표현', table='qa', g=dict(head='', parts=[])))
# [3] 6과 대화 5 플로깅 일치
G = dict(head='[3] 다음 대화의 내용과 일치하는 것은?', parts=[('', DLG(D1, 'c6b'))])
o, n, a = place(['유나는 동아리 회원들과 함께 플로깅을 하고 있다.', '유나의 동아리는 매주 일요일에 모인다.', '알렉스는 그 자리에서 동아리에 가입했다.', '플로깅은 쓰레기를 주우며 천천히 걷는 활동이다.', '알렉스는 유나의 부탁을 거절했다.'],
                ['✔ I\'m plogging with my club members.', '토요일 오전(every Saturday morning)', '생각해 보겠다(I\'ll think about it)', '조깅(jogging)하면서 줍기', 'Sure. No problem.'], 4)
S.append(Q('', o, a, '유나 = 동아리 회원들과 플로깅 중', n, '요일·결정 여부·활동 뜻·부탁 수락', g=G))
# [4] 7과 대화 5 답할 수 없는 질문
G = dict(head='[4] 다음 대화를 읽고 답할 수 <u>없는</u> 질문은?', parts=[('', DLG(D1, 'c7b'))])
o, n, a = place(['Where are Jiho and Lucy now?', 'What does Jiho want to be in the future?', 'What is Lucy interested in?', 'What will they do first?', 'What does Lucy want to do someday?'],
                ['✔ 답할 수 없음 — 장소는 나오지 않음', '조종사(pilot)', '비행기 만들기(making airplanes)', '비행기 조종(fly this airplane, and then …)', '비행기 만들기(make an airplane someday)'], 0)
S.append(Q('', o, a, '꿈·관심·순서는 나오지만 장소는 없음', n, '질문마다 근거 문장 찾기', g=G))
# [5~8] 5과 본문
pA = '<b>Ann Jones, a visitor</b><br>' + P("I was looking at the Monalisa, and someone threw a cake at the painting.", "I turned around and saw an old man.", "He was standing in front of a wheelchair.") + ' I\'m about 170 cm tall, and he was ' + U('ⓐ', 'a little taller') + ' than me.'
pB = '<b>Carlos Diaz, a janitor</b><br>' + 'An old man with gray hair was running away, and something ' + U('ⓑ', 'fell off') + ' his head. It was his wig. I ran after him, but I couldn\'t catch him. He was ' + U('ⓒ', 'fast') + ' than me. <u>In fact, the old man was not old.</u> He was a young man with long brown hair.'
pC = '<b>Diego Perez, a guard</b><br>' + 'I went to the crime scene, and ' + U('ⓓ', 'there were') + ' pieces of cake all over the painting. ' + U('ⓔ', 'There was') + ' also a wheelchair near the painting, and I found a cake box next to the wheelchair. The box was from Camila\'s Bakery.'
pD = "<b>Camila Santos, the owner of Camila's Bakery</b><br>" + P("Last Friday, a young man came in.", "I spoke to him in Spanish, but he didn't understand me.", "He spoke only English.", "We had a lot of different cakes, but he just wanted the smallest one.", "We sold only one cake that day, so I remember him clearly.", "Oh, he had blue eyes.")
chk("I'm about 170 cm tall, and he was a little taller than me.", "An old man with gray hair was running away, and something fell off his head.", "He was faster than me.", "I went to the crime scene, and there were pieces of cake all over the painting.", "There was also a wheelchair near the painting, and I found a cake box next to the wheelchair.")
TB = '<table class="tb"><tr><th></th><th>Height</th><th>Hair</th><th>Languages</th><th>Eyes</th></tr><tr><td>Andres Lozano</td><td>176 cm</td><td>long, black</td><td>Spanish, English</td><td>brown</td></tr><tr><td>Larry Johnson</td><td>173 cm</td><td>long, brown</td><td>English</td><td>blue</td></tr><tr><td>Tim Baker</td><td>182 cm</td><td>long, brown</td><td>English</td><td>green</td></tr><tr><td>Luca Ferez</td><td>166 cm</td><td>short, gray</td><td>Spanish</td><td>blue</td></tr><tr><td>Tom Hill</td><td>178 cm</td><td>short, brown</td><td>English</td><td>blue</td></tr></table>'
G = dict(head='[5~8] 다음 글을 읽고 물음에 답하시오.', parts=[('', 'Last Saturday, someone threw a cake at the Monalisa in the Botero Museum in Bogota, Colombia. There were four eyewitnesses.'), ('', pA), ('', pB), ('', pC), ('', pD), ('[용의자]', TB)])
S.append(Q('윗글의 밑줄 친 ⓐ~ⓔ 중 어법상 <u>틀린</u> 것은?', ['ⓐ', 'ⓑ', 'ⓒ', 'ⓓ', 'ⓔ'], 2, 'than 앞에는 비교급 → faster', ['비교급 + than ✔', 'fall off(떨어지다)의 과거 ✔', '✔ 틀림 → faster', 'There were + 복수(pieces) ✔', 'There was + 단수(a wheelchair) ✔'], '비교급 than / There is·are 수 일치', cols=5, g=G))
o, n, a = place(['범인은 노인으로 변장한 젊은 사람이었다.', '범인은 나이가 많지만 빨리 달렸다.', '노인은 범인이 아니었다.', '카를로스가 노인을 잘못 보았다.', '범인은 가발을 쓴 적이 없다.'],
                ['✔ 가발이 벗겨짐 → 긴 갈색 머리의 젊은이', '반대 — not old', '반대 — 노인처럼 보인 사람이 범인', '글에 없음', '반대 — It was his wig.'], 4)
S.append(Q('윗글의 밑줄 친 문장이 의미하는 바로 가장 알맞은 것은?', o, a, 'wig(가발) + young man with long brown hair → 노인 분장', n, '바로 앞(가발)과 뒤(젊은이) 문장이 근거', g=G))
o, n, a = place(['Larry Johnson', 'Andres Lozano', 'Tim Baker', 'Luca Ferez', 'Tom Hill'],
                ['✔ 170보다 조금 큼(173) · 긴 갈색 · 영어만 · 파란 눈', '스페인어도 함 · 검은 머리 · 갈색 눈', '182 — 조금 큰 게 아님 · 초록 눈', '앤보다 작음 · 짧은 회색(가발) · 스페인어만', '짧은 머리 · 178(조금 큰 게 아님)'], 1)
S.append(Q('윗글과 용의자 표를 보고, 케이크를 던진 사람으로 알맞은 것은?', o, a, '키(a little taller than 170) + 머리(long brown) + 언어(only English) + 눈(blue)', n, '증언 넷을 표의 칸 넷과 하나씩 맞추기', cols=3, g=G))
S.append(Q('윗글의 내용과 일치하는 것의 개수는?', CNT(1), 3, '(a)(c)(d)(f) → 4개', ['', '', '', '✔ 4개', ''], '(b) 남자가 앤보다 조금 큼 (e) 가장 작은 것(the smallest)', cols=5,
           body=GK('(a) 사건은 지난 토요일에 일어났다.', '(b) 앤은 자기가 본 남자보다 키가 크다.', '(c) 카를로스는 달아나는 남자를 잡지 못했다.', '(d) 휠체어 옆의 케이크 상자는 카밀라 빵집 것이었다.', '(e) 젊은 남자는 가장 큰 케이크를 원했다.', '(f) 빵집은 그날 케이크를 하나만 팔았다.'), g=G))
# [9~12] 6과 본문
o1 = ['My birthday was last Saturday, and my family and I ate out.', 'There were lots of leftovers, but we brought them home.', 'FYI, you can find great cooking ideas for leftovers on the Internet.']
d1 = ['My dog tore my bag.', 'I wanted to buy a new one, but I thought again.', 'I learned that reusing is important for zero-waste living.', 'So, I decided to fix it and reuse it.']
chk(*o1, *d1, 'The next day, I made a nice lunch out of them.', 'Every day, we produce lots of waste, and the Earth is getting sicker and sicker.', 'Then, join the zero-waste challenge, and share your stories.')
G = dict(head='[9~12] 다음 글을 읽고 물음에 답하시오.', parts=[('', 'Every day, we produce lots of waste, and the Earth is getting sicker and sicker. Do you want to save the Earth? Then, join the zero-waste challenge, and share your stories.'),
    ('Olivia', o1[0] + ' ( ① ) ' + o1[1] + ' ( ② ) ' + o1[2] + ' ( ③ )'), ('Domingo', d1[0] + ' ( ④ ) ' + d1[1].replace('I wanted to buy a new one', 'I <u>wanted to buy</u> a new one') + ' ( ⑤ ) ' + ' '.join(d1[2:]))])
S.append(Q('글의 흐름으로 보아, 다음 문장이 들어갈 위치로 가장 알맞은 곳은?', list(C), 1, '남은 음식을 집에 가져옴 → 다음 날 그것들(them = leftovers)로 점심을 만듦 → 팁(FYI)', ['남은 음식(them)이 아직 안 나옴', '✔ leftovers → them', '팁 뒤 — them이 ideas로 읽혀 어색', '도밍고 이야기', '도밍고 이야기'], 'them이 가리키는 말(leftovers) 바로 뒤', body=GV('The next day, I made a nice lunch out of them.'), cols=5, g=G))
S.append(Q('&lt;보기&gt;의 밑줄 친 that과 쓰임이 같은 것의 개수는?', CNT(1), 2, '접속사 that(~라는 것): (a)(c)(e) → 3개', ['', '', '✔ 3개', '', ''], '(b)(f) 지시대명사·지시형용사(저것/저) (d) 지시형용사 — 뒤에 주어+동사가 오면 접속사', cols=5,
           body=GV('&lt;보기&gt; I learned <u>that</u> reusing is important for zero-waste living.') + GK('(a) I think <u>that</u> the bag looks nice.', '(b) <u>That</u> is a cute bag.', '(c) Do you know <u>that</u> plastic never goes away?', '(d) I want <u>that</u> cake.', '(e) She said <u>that</u> she was hungry.', '(f) <u>That</u> man is my uncle.'), g=G))
o, n, a = place(['She wants to be a chef.', 'I went to the store to buy milk.', "I'm happy to see you again.", 'He came here to help me.', 'We use drones to capture happy moments.'],
                ['✔ 명사적 용법(목적어: ~하는 것을)', '부사적(목적: ~하려고)', '부사적(감정의 원인)', '부사적(목적)', '부사적(목적)'], 3)
S.append(Q('Domingo 글의 밑줄 친 wanted to buy와 to부정사의 쓰임이 같은 것은?', o, a, 'want to + 동사원형 = ~하는 것을 원하다(명사적 용법, 목적어)', n, '동사 뒤 목적어 자리(want/like/decide to ~) = 명사적', g=G))
o, n, a = place(['cut down on — sicker', 'produce more — sicker', 'cut down on — healthier', 'produce more — healthier', 'throw away — cleaner'],
                ['✔ 쓰레기를 많이 만들어 지구가 점점 아파짐 → 쓰레기 줄이기 챌린지', '(A) 반대', '(B) 반대', '둘 다 반대', '둘 다 글과 다름'], 0)
S.append(Q('윗글의 내용을 요약할 때, 빈칸 (A), (B)에 들어갈 말로 가장 알맞은 것은?', o, a, 'produce lots of waste → sicker and sicker → zero-waste challenge', n, 'cut down on = reduce(줄이다)',
           body=GV('People are asked to <b>(A)</b> ________ waste because the Earth is getting <b>(B)</b> ________.'), g=G))
# [13~16] 7과 본문
jn = ["I'm Jennifer.", 'I trained and took care of Max for a long time.', 'Max is a great actor, but he sometimes gets too excited when a lot of people are around.', 'Who am I?', "I'm an animal wrangler."]
chk(*jn, 'So, I use hand signals to calm him.', "My name is Emma, and I'm a film editor.", 'My work begins after the shooting is over.')
G = dict(head='[13] 글의 흐름으로 보아, 다음 문장이 들어갈 위치로 가장 알맞은 곳은?', parts=[('Jennifer', jn[0] + ' ( ① ) ' + jn[1] + ' ( ② ) ' + jn[2] + ' ( ③ ) ' + jn[3] + ' ( ④ ) ' + jn[4] + ' ( ⑤ )'), ('Emma', "My name is Emma, and I'm a film editor. My work begins after the shooting is over.")])
S.append(Q('', list(C), 2, '사람이 많으면 너무 흥분함 → 그래서(So) 손 신호로 진정시킴', ['자기소개 직후', '맥스 문제가 나오기 전 — So의 이유 없음', '✔ 흥분 → So → 진정', 'Who am I? 질문과 답 사이 ✘', '엠마 이야기 직전'], 'So 앞 = 원인(too excited), him = Max', body=GV('So, I use hand signals to calm him.'), cols=5, g=G))
o, n, a = place(['My job is <u>to find</u> perfect places for shooting.', "<u>To capture</u> their happy moments, I'm going to use drones.", 'I use hand signals <u>to calm</u> him.', '<u>To create</u> a better story, I can change the order of scenes.', 'I went to the beach <u>to film</u> a scene.'],
                ['✔ 명사적(보어: ~하는 것)', '부사적(목적)', '부사적(목적)', '부사적(목적)', '부사적(목적)'], 4)
S.append(Q('밑줄 친 to부정사의 쓰임이 나머지 넷과 <u>다른</u> 것은?', o, a, 'be동사 뒤 보어 = 명사적 / ~하기 위해 = 부사적(목적)', n, '7과 = 부사적(목적), 6과 = 명사적 — 섞어 내는 단골 유형', g=dict(head='', parts=[])))
o, n, a = place(['film editor — 촬영 전에 대본을 쓴다', 'location manager — 촬영하기 좋은 장소를 찾는다', 'director of photography — 모든 카메라를 책임진다', 'animal wrangler — 동물을 훈련하고 돌본다', 'Foley artist — 효과음을 만든다'],
                ['✔ 틀림 — 촬영이 끝난 뒤 장면 순서를 바꾸거나 지움', '맞음', '맞음', '맞음', '맞음'], 1)
S.append(Q("7과 본문(Let's Make a Movie!)의 직업과 하는 일의 연결이 바르지 <u>않은</u> 것은?", o, a, 'film editor: My work begins after the shooting is over.', n, '직업 5개 = 시험 단골', g=dict(head='', parts=[])))
S.append(Q('다음 중 어법상 옳은 문장의 개수는?', CNT(1), 2, '(a)(c)(d) 옳음 → 3개', ['', '', '✔ 3개', '', ''], '(b) 시간 부사절은 현재가 미래 대신 → When I finish (e) people(복수) → are (f) until he comes', cols=5,
           body=GK('(a) My work begins after the shooting is over.', "(b) When I will finish my homework, I'll call you.", '(c) Before you go out, close the window.', '(d) After she ate lunch, she took a walk.', '(e) He gets excited when a lot of people is around.', "(f) I'll wait here until he will come."), g=dict(head='', parts=[])))
# [17~20] 문법·어휘
G = dict(head='', parts=[])
o, n, a = place(['Ann is more tall than the man.', 'He was a little taller than me.', 'He was faster than me.', 'He just wanted the smallest one.', 'This is the most beautiful painting in the museum.'],
                ['✔ 틀림 — tall의 비교급 taller', '맞음 — a little + 비교급', '맞음', '맞음 — 최상급', '맞음 — 긴 형용사 most'], 4)
S.append(Q('다음 중 어법상 <u>틀린</u> 것은?', o, a, '짧은 형용사 -er / -est, 긴 형용사 more / most', n, 'more tall ✘, more beautiful ✔', g=G))
S.append(Q('다음 중 어법상 옳은 문장의 개수는?', CNT(1), 3, '(a)(b)(c)(e) 옳음 → 4개', ['', '', '', '✔ 4개', ''], '(d) a cake box(단수) → There is (f) many cakes(복수) → There are', cols=5,
           body=GK('(a) There were four eyewitnesses.', '(b) There was a lot of waste.', '(c) There is a wheelchair near the painting.', '(d) There are a cake box next to it.', '(e) There were pieces of cake all over the painting.', '(f) There is many cakes in the bakery.'), g=G))
o, n, a = place(['reusable: can be used only once', 'eyewitness: a person who sees something happen', 'leftover: food that is not eaten after a meal', 'director: a person who leads the making of a movie', 'challenge: something difficult that tests your ability'],
                ['✔ 틀림 — 여러 번 쓸 수 있는(re + use + able)', '맞음', '맞음', '맞음', '맞음'], 0)
S.append(Q('다음 중 단어의 영영풀이가 바르지 <u>않은</u> 것은?', o, a, 'reusable = 다시 쓸 수 있는', n, 're-(다시) + -able(~할 수 있는)', g=G))
o, n, a = place(['in', 'at', 'on', 'for', 'of'], ['✔ in charge of(~을 책임지는) / interested in(~에 관심 있는)', '', '', '', ''], 1)
S.append(Q('다음 빈칸에 공통으로 들어갈 말로 알맞은 것은?', o, a, 'in charge of / be interested in', ['✔ in charge of · interested in', 'good at(~을 잘하는)과 헷갈리지 않기', '', '', ''], '숙어는 덩어리로', cols=5,
           body=GV("• I'm ______ charge of all the cameras.", "• I'm interested ______ writing songs."), g=G))

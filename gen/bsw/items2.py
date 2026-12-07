# 발산중2 wrap-up 2회 — 30문항 (3점×20 + 4점×10)
from common import *
S = []
# ── [1~2] 7과 Watch & Present · 파에야
chk("What are you cooking, Lucy?", "It's a traditional Spanish rice dish with seafood and vegetables.", "Oh, what is paella?", "I'm making paella. I'm going to share it with my friends at school tomorrow.", "Would you like some?", "Yes, I'd like some. Wow, it tastes really good. I'm sure your friends will love this.", "Thanks. I hope so.")
G = dict(head='[1~2] 다음 대화를 읽고 물음에 답하시오.', parts=[('', '<p class="dl">B: What are you cooking, Lucy?</p>' + SEQ([
    "(A) It's a traditional Spanish rice dish with seafood and vegetables.", '(B) Oh, what is paella?', "(C) I'm making paella. I'm going to share it with my friends at school tomorrow.", '(D) Would you like some?']) +
    '<p class="dl">B: Yes, I\'d like some. Wow, it tastes really good. I\'m sure your friends will love this.</p><p class="dl">G: Thanks. I hope so.</p>')])
o, n, a = place(['(C)-(B)-(A)-(D)', '(B)-(C)-(A)-(D)', '(C)-(A)-(B)-(D)', '(B)-(A)-(C)-(D)', '(D)-(C)-(B)-(A)'],
                ['✔ 뭐 요리해? → 파에야 만들어 → 파에야가 뭔데? → 스페인 쌀 요리야 → 좀 먹을래? → 응, 맛있다', '(B) 파에야가 뭐냐는 질문이 파에야를 말하기 전', '(A) 설명이 질문(B)보다 먼저', '(B) 파에야가 뭐냐는 질문으로 시작 — 아직 파에야라는 말이 안 나옴', '(D)로 시작 ✘'], 0)
S.append(Q('B의 첫 말과 마지막 두 말 사이에 들어갈 대화의 순서로 가장 알맞은 것은?', o, a, '대답(C) → 질문(B) → 설명(A) → 권유(D) → 수락(Yes, I\'d like some)', n, 'Would you like some? ↔ Yes, I\'d like some. (마지막 대답과 짝)', cols=3, pts=4, g=G))
o, n, a = place(['Lucy is going to share the paella with her friends at school.', 'Paella is a traditional Italian noodle dish.', 'The boy refuses to try the paella.', 'Lucy bought the paella at a Spanish restaurant.', 'The boy thinks the paella tastes too salty.'],
                ['✔ I\'m going to share it with my friends at school tomorrow.', '반대 — Spanish rice dish', '반대 — Yes, I\'d like some', '반대 — 직접 만들고 있음(I\'m making)', '반대 — tastes really good'], 3)
S.append(Q('위 대화의 내용과 일치하는 것은?', o, a, '루시는 내일 학교 친구들과 파에야를 나눠 먹을 예정', n, '나라(Spanish)·재료(rice)·누가 만들었나', g=G))
# ── [3] 크림 떡볶이
G = dict(head='[3] 다음 대화를 읽고 물음에 답하시오.', parts=[('', DLS(('G', "Are you making spaghetti, Uncle David? It smells really good."), ('M', "No. I'm making tteokbokki."), ('G', "<u>Is it really tteokbokki?</u> The sauce is white."), ('M', "Yes. I've made a creamy one. Would you like some?"), ('G', "Okay, I'll try it.")))])
o, n, a = place(['소스가 빨간색이 아니라 하얀색이어서', '떡볶이가 너무 매워 보여서', '삼촌이 떡볶이를 처음 만들어서', '스파게티 냄새가 나지 않아서', '떡볶이를 먹어 본 적이 없어서'],
                ['✔ The sauce is white. → 크림 떡볶이', '반대 — 크림 소스', '글에 없음', '반대 — It smells really good(스파게티인 줄)', '글에 없음'], 1)
S.append(Q('G가 밑줄 친 말을 한 이유로 가장 알맞은 것은?', o, a, '바로 뒤 The sauce is white. (보통 떡볶이는 빨간 소스)', n, '밑줄 바로 뒤 문장이 이유', g=G))
# ── [4] 핫도그
G = dict(head='[4] 다음 대화를 읽고 물음에 답하시오.', parts=[('', DLS(('G', "Hi, Dad. I'm home."), ('M', "Hi, Susan. I've made some hot dogs for a snack. Would you like some?"), ('G', "Actually, I just had gimbap with my friends. <u>Can I have them later?</u>"), ('M', "Sure. I'll put them in the refrigerator."), ('G', "Thank you, Dad.")))])
o, n, a = place(['친구들과 김밥을 방금 먹어서', '핫도그를 좋아하지 않아서', '숙제를 먼저 해야 해서', '핫도그가 아직 덜 익어서', '아빠가 나중에 먹으라고 해서'],
                ['✔ Actually, I just had gimbap with my friends.', '글에 없음 — 나중에 먹겠다고 함', '글에 없음', '글에 없음', '반대 — 수잔이 먼저 부탁'], 4)
S.append(Q('Susan이 밑줄 친 말을 한 이유로 가장 알맞은 것은?', o, a, 'Actually(사실은) + 방금 김밥을 먹음 → 지금은 배부름', n, '권유 거절 이유는 Actually 뒤', g=G))
# ── [5] 8과 대화 · 도서관 카페 (흐름상 어색한 것)
G = dict(head='[5] 다음 대화의 ①~⑤ 중 흐름상 <u>어색한</u> 것은?', parts=[('', DLS(('W', "Excuse me, is it okay to eat snacks in the library?"), ('M', "① You can't eat in the study room, but you can eat in the cafe."), ('W', "② I see. Where is it?"), ('!M', "③ It opens at nine every morning."), ('!W', "④ Oh, I didn't know that. Thank you."), ('!M', "⑤ You're welcome. Enjoy your snacks.")))])
S.append(Q('', list(C), 2, 'Where is it?(어디 있어요?)에 위치로 답해야 함 → 원래 It\'s on the second floor.', ['자연스러움', '자연스러움', '✔ 장소 질문에 시간으로 답함', '자연스러움', '자연스러움'], '의문사(Where)와 대답(장소) 짝', cols=5, g=G))
# ── [6] 짧은 대화
G = dict(head='', parts=[])
o, n, a = place(["A: Is it okay to have snacks in here?|B: Yes, it's not. You can't eat food in here.", "A: Is it okay to drink water in here?|B: Yes, it's okay.", "A: Don't forget to take your library card.|B: I won't. Thank you.",
                 "A: Is it okay to borrow your jump rope?|B: Sure. But bring it back to me before my P.E. class.", "A: Don't forget to open the window before you start.|B: I won't, don't worry."],
                ['✔ 허락 안 함 → No, it\'s not. (Yes와 not이 섞임)', '자연스러움', '자연스러움', '자연스러움', '자연스러움'], 0)
S.append(Q('다음 중 두 사람의 대화가 <u>어색한</u> 것은?', o, a, '허락하지 않을 때: No, it\'s not. / No, you can\'t.', n, 'Is it okay to ~? → Yes, it\'s okay. / No, it\'s not.', table='qa', g=G))
# ── [7~10] 7과 본문 ❶❷❸
pM = mark(M1, [("before winter comes", "before winter " + BOX('comes', 'will come'))]) + ' ' + M2
pE = mark(E1, [("this kind of cultural tradition", "<u>this kind of cultural tradition</u>")]) + ' ' + mark(E2, [("we make it bigger", "we make it " + BOX('bigger', 'more big'))])
v = V1.replace("We all have different food tastes. ", "").replace("My friends and I are from different countries. ", "( ③ ) My friends and I are from different countries. ( ④ ) ").replace("Have you heard of hawker centers in Singapore? ", "Have you heard of hawker centers in Singapore? ( ① ) ").replace("food on the street. ", "food on the street. ( ② ) ").replace("we can always find something we like. ", "we can always find something we like. ( ⑤ ) ").replace("these centers have become", "these centers have " + BOX('become', 'became'))
G = dict(head='[7~10] 다음 글을 읽고 물음에 답하시오.', parts=[('(가)', pM), ('(나)', pE), ('(다)', v)])
S.append(Q('(다)의 글의 흐름으로 보아, ①~⑤ 중 다음 문장이 들어갈 위치로 가장 알맞은 곳은?', list(C), 3, '서로 다른 나라 출신 → 음식 취향도 다 다름 → But 호커 센터에서는 늘 좋아하는 걸 찾음',
           ['호커 소개 전', '호커 정의 직후', '친구 이야기 시작 전 — We all이 누구인지 아직 모름', '✔ 다른 나라 출신 → 다른 취향 → But …', 'But 문장 뒤 — 대조가 거꾸로'], 'But(역접) 앞에는 반대 내용(취향이 다 다름)', body='<div class="gv">We all have different food tastes.</div>', cols=5, pts=4, g=G))
o, n, a = place(['comes — bigger — become', 'will come — bigger — become', 'comes — more big — became', 'will come — more big — become', 'comes — bigger — became'],
                ['✔', '(가) 시간 부사절(before)은 현재가 미래 대신 → comes', '(나) big의 비교급 bigger / (다) have + p.p. → become', '셋 다 틀림', '(다) have 다음 과거분사 become'], 2)
S.append(Q('(가)~(다)의 각 네모 안에서 어법에 맞는 표현으로 가장 알맞은 것은? <span class="s">(순서대로)</span>', o, a, '시간 부사절 현재 / big → bigger / 현재완료 have become', n, 'become-became-become (과거분사 become)', g=G))
o, n, a = place(['사람들이 함께 모여 음식을 만드는 전통', '김치를 겨울 내내 아껴 먹는 전통', '결혼식에서 신부에게 선물을 주는 전통', '매 끼니 빵을 먹는 전통', '가족끼리 여행을 가는 전통'],
                ['✔ (가)의 김장 = 함께 모여 김치를 많이 만드는 문화 전통', '글에 없음', '부분 — 빵을 어깨에 얹는 것은 행운', '부분 — 특별한 날 함께 굽는 것이 핵심', '글에 없음'], 4)
S.append(Q('(나)의 밑줄 친 this kind of cultural tradition이 가리키는 것으로 가장 알맞은 것은?', o, a, 'also(우리도) → 앞 글의 김장(get together and make a lot of kimchi)과 같은 종류', n, 'this kind of = 앞에 나온 것과 같은 종류', g=G))
o, n, a = place(['How many people are there in Minchan\'s family?', 'When do Koreans do gimjang?', 'What is a flatbread made from?', 'What kinds of food are there at the hawker centers?', 'Why does Vivian love the hawker culture?'],
                ['✔ 답할 수 없음 — 가족 수는 없음', 'before winter comes', 'flour, salt, and water', '중국 국수·말레이시아 카레·인도네시아 사테', '좋은 사람들과 즐겁게 먹을 수 있어서'], 0)
S.append(Q('(가)~(다)를 읽고 답할 수 <u>없는</u> 질문은?', o, a, '시기·재료·음식 종류·이유는 나옴, 가족 수는 없음', n, '질문마다 근거 문장 찾기', g=G))
# ── [11~14] 8과 본문
r1 = mark(R1, [("what the most challenging race in the world is", U('ⓐ', 'what the most challenging race in the world is')), ("need not only strength but also teamwork", "need " + U('ⓑ', 'not only strength but also teamwork'))])
r2 = mark(R2a, [("it changes every year", "it " + U('ⓒ', 'change') + " every year")]) + ' ' + R2b
r3 = mark(R3, [("all teams must follow a few rules", "all teams must " + U('ⓓ', 'follow') + " a few rules"), ("to be ready for the challenges", '<span class="blank"></span>'), ("The first team to finish the race wins.", "The first team to finish the race " + U('ⓔ', 'win') + ".")])
r4 = R4.replace("moments that will last a lifetime", "<u>moments that will last a lifetime</u>")
G = dict(head='[11~14] 다음 글을 읽고 물음에 답하시오.', parts=[('', r1 + ' ' + r2), ('', r3), ('', r4)])
o, n, a = place(['be ready for the challenges', 'win every checkpoint', 'be stronger than other teams', 'change the course', 'leave the race early'],
                ['✔ 원문 everyone needs to be ready for the challenges', '글에 없음', '글에 없음 — 힘만이 아니라 팀워크도', '대회가 바꿈', '반대'], 1)
S.append(Q('윗글의 빈칸에 들어갈 말로 가장 알맞은 것은?', o, a, '경주가 매우 힘들다 → 모두 도전에 대비해야 → 그래서 시험(밧줄·지도·응급처치)이 중요', n, 'This is important because … → 시험을 보는 이유', g=G))
S.append(Q('윗글의 밑줄 친 ⓐ~ⓔ 중 어법상 옳은 것의 개수는?', CNT(1), 2, 'ⓐⓑⓓ 옳음 → 3개', ['', '', '✔ 3개', '', ''], 'ⓐ 간접의문문(의문사+주어+동사) ✔ ⓑ not only A but also B 병렬 ✔ ⓒ it(단수) → changes ⓓ must + 동사원형 ✔ ⓔ The first team(단수) → wins', cols=5, pts=4, g=G))
o, n, a = place(['팀들은 경주 하루 전에 코스를 알게 된다.', '경주 코스는 300킬로미터 정도이다.', '팀원은 네 명 모두 남자여도 된다.', '응급처치 시험은 경주가 끝난 뒤에 본다.', '가장 많은 체크포인트를 들른 팀이 우승한다.'],
                ['✔ Just a day before the race!', '반대 — more than 500 kilometers', '반대 — at least one man and one woman', '반대 — 참가하려면(To join) 먼저 통과', '반대 — 모든 체크포인트 + 가장 먼저 끝낸 팀'], 3)
S.append(Q('윗글의 내용과 일치하는 것은?', o, a, '코스는 경주 하루 전에 발표', n, '숫자(500)·조건(at least)·순서(To join / To finish)', g=G))
o, n, a = place(['평생 기억에 남을 순간들', '평생 동안 계속될 경주', '마지막까지 남은 팀들', '경주에 걸리는 긴 시간', '한 번뿐인 참가 기회'],
                ['✔ last a lifetime = 평생 지속되다(잊히지 않다)', 'moments(순간) ≠ race', '글에 없음', '글에 없음', '글에 없음'], 4)
S.append(Q('윗글의 밑줄 친 부분의 의미로 가장 알맞은 것은?', o, a, 'moments that will last a lifetime = 평생 간직할 순간', n, 'last = 계속되다(동사), lifetime = 평생', g=G))
# ── [15~16] 외부지문 1 · 삽입 (4점)
x1 = X1.replace(" Each person waits for their turn, just like bowlers.", "").replace("You can compare the different styles to sports. ", "You can compare the different styles to sports. ( ① ) ").replace("like bowling. ", "like bowling. ( ② ) ").replace("another person interrupts. ", "another person interrupts. ( ③ ) ").replace("steal the ball. ", "steal the ball. ( ④ ) ").replace("interrupt others frequently. ", "interrupt others frequently. ( ⑤ ) ").replace('"playing ball"', '<u>"playing ball"</u>')
G = dict(head='[15~16] 다음 글을 읽고 물음에 답하시오.', parts=[('', x1)])
S.append(Q('글의 흐름으로 보아, ①~⑤ 중 다음 문장이 들어갈 위치로 가장 알맞은 곳은?', list(C), 1, '일본 대화 = 볼링 → 볼링 선수처럼 각자 차례를 기다림 → 긴 침묵에도 끼어들지 않음',
           ['아직 볼링 이야기 전 — bowlers 비유가 갑자기 나옴', '✔ like bowling 바로 뒤, just like bowlers', '미국(농구) 이야기 중간 — 끼어드는 미국과 반대', '미국(농구) 이야기 끝', '이탈리아(럭비) 이야기'], 'bowling → bowlers (같은 비유 이어받기)', body='<div class="gv">Each person waits for their turn, just like bowlers.</div>', cols=5, pts=4, g=G))
o, n, a = place(['대화하는 방식', '함께 운동하는 습관', '공을 다루는 기술', '대화 주제를 고르는 법', '경기 규칙을 지키는 태도'],
                ['✔ 대화 방식을 스포츠(공놀이)에 비유', '비유를 글자 그대로 읽은 함정', '글자 그대로', '글에 없음', '글자 그대로'], 0)
S.append(Q('윗글의 밑줄 친 "playing ball"이 의미하는 것으로 가장 알맞은 것은?', o, a, 'conversation style을 sports에 비유 → "공놀이" = 대화하는 방식', n, '따옴표("") = 비유', cols=3, g=G))
# ── [17~18] 외부지문 2 · 순서 (4점)
X2a = "In the 1960s, going to space was a new venture. It was incredibly dangerous. Many of the young men who wanted to be the first astronauts had families."
X2A = "However, insurance companies did not want to give life insurance policies to these astronauts. It was simply too risky."
X2B = "Besides worrying about training, they were worried about their wives and children. They wanted to make sure if they died, their families would be taken care of."
X2C = "The astronauts decided to use a creative way to get money. They signed thousands of autographs for eager fans. They knew that people liked to collect famous things."
X2D = "They gave the autographs to their friends. On the day of the launch, the friends took them to the post office to have the envelopes stamped with the date. Then, the envelopes were given to the astronauts' families."
chk(X2a, X2A, X2B, X2C, X2D)
G = dict(head='[17~18] 다음 글을 읽고 물음에 답하시오.', parts=[('', X2a), ('(A)', X2A), ('(B)', X2B), ('(C)', X2C), ('(D)', X2D)])
o, n, a = place(['(B)-(A)-(C)-(D)', '(A)-(B)-(C)-(D)', '(B)-(C)-(A)-(D)', '(A)-(C)-(B)-(D)', '(B)-(A)-(D)-(C)'],
                ['✔ 가족이 있음 → (B) 가족 걱정 → (A) However, 보험사 거절 → (C) 창의적 방법: 사인 → (D) 사인을 친구에게 → 우체국 → 가족', '(A) these astronauts 앞에 가족 걱정(B)이 먼저', '(C) 창의적 방법이 보험 거절(A)보다 먼저 ✘', '(A)로 시작 ✘', '(D) 사인을 준 이야기가 사인을 한 이야기(C)보다 먼저 ✘'], 4)
S.append(Q('주어진 글 다음에 이어질 글의 순서로 가장 알맞은 것은?', o, a, '걱정(B) → However 보험 거절(A) → 해결책(C) → 실행(D)', n, 'However = 앞 바람(가족 보호)과 반대되는 현실', cols=3, pts=4, g=G))
o, n, a = place(['The friends took the envelopes to the post office on the day of the launch.', 'The astronauts sold their autographs to insurance companies.', 'The astronauts had no families to worry about.', 'Insurance companies were happy to insure the astronauts.', 'The envelopes were stamped with the astronauts\' names.'],
                ['✔ On the day of the launch, the friends took them to the post office', '글에 없음', '반대 — had families', '반대 — did not want to', '반대 — stamped with the date'], 2)
S.append(Q('윗글의 내용과 일치하는 것은?', o, a, '발사 당일 친구들이 우체국에서 날짜 도장을 받음', n, '누가(friends)·언제(day of the launch)·무엇(date)', g=G))
# ── [19~20] 외부지문 3 · 삽입 (4점)
x3 = X3.replace(" At that moment, Zeus happened to see them.", "").replace("There is a sad story behind these stars. ", "There is a sad story behind these stars. ( ① ) ").replace("Arcas was born. ", "Arcas was born. ( ② ) ").replace("into an ugly bear. ", "into an ugly bear. ( ③ ) ").replace("got ready to shoot her. ", "got ready to shoot her. ( ④ ) ").replace("into a bear, too. ", "into a bear, too. ( ⑤ ) ")
G = dict(head='[19~20] 다음 글을 읽고 물음에 답하시오.', parts=[('', x3)])
S.append(Q('글의 흐름으로 보아, ①~⑤ 중 다음 문장이 들어갈 위치로 가장 알맞은 곳은?', list(C), 3, '아르카스가 쏘려 함 → 그 순간 제우스가 봄 → 사랑하는 여인을 구하려고 아르카스도 곰으로',
           ['이야기 시작 전', '아르카스 탄생 직후 — them(두 사람)이 만나기 전', '칼리스토가 곰이 된 직후', '✔ 쏘려는 순간(At that moment) → 제우스가 구함', '이미 구한 뒤'], 'At that moment = 바로 앞 긴박한 순간 / them = 아르카스와 곰', body='<div class="gv">At that moment, Zeus happened to see them.</div>', cols=5, pts=4, g=G))
o, n, a = place(['제우스는 두 곰을 바닷속에 두었다.', '칼리스토는 사냥의 여신을 돕는 일을 했다.', '제우스에게는 아내가 있었다.', '아르카스는 강한 사냥꾼으로 자랐다.', '칼리스토는 아들을 보고 무척 기뻐했다.'],
                ['✔ 불일치 — up in the night sky', '일치', '일치 — even though he had a wife', '일치', '일치 — How happy she was'], 1)
S.append(Q('윗글의 내용과 일치하지 <u>않는</u> 것은?', o, a, '제우스는 둘을 밤하늘에 올려 둠', n, '장소(night sky) 바꿔치기', g=G))
# ── [21~22] 외부지문 4 · 순서 (4점)
X4a = "Wouldn't it be great to be a queen or king? Although many people wish for this, it is not always great. Take the example of Lady Jane Grey, a queen of England for only nine days. During Jane's lifetime, England was not stable. Powerful families fought one another over religion."
X4A = "Henry's only son, Edward VI, was raised Protestant. When Henry died, Edward became king. Edward was often sick, and he died at the age of fifteen. In his will, he nominated Jane as his successor."
X4B = "Jane's great uncle was King Henry VIII. Henry wanted to divorce his first wife. The Catholic religion did not allow this. So Henry rejected the Catholic religion. He made England a Protestant nation."
X4C = "One reason for this was that Mary, his half-sister, was Catholic, while Jane was a Protestant. Jane was named queen instead of Mary. However, Mary had a lot of support from powerful Catholic families. She was able to raise a large army."
chk(X4a, X4A, X4B, X4C)
G = dict(head='[21~22] 다음 글을 읽고 물음에 답하시오.', parts=[('', X4a), ('(A)', X4A), ('(B)', X4B), ('(C)', X4C)])
o, n, a = place(['(B)-(A)-(C)', '(A)-(B)-(C)', '(A)-(C)-(B)', '(B)-(C)-(A)', '(C)-(B)-(A)'],
                ['✔ 종교 갈등 → (B) 헨리 8세가 영국을 개신교 국가로 → (A) 아들 에드워드가 왕, 제인을 후계자로 → (C) 그 이유(this) + 메리의 군대', '(A) Henry\'s only son — 헨리가 먼저 소개돼야', '(A)로 시작 ✘', '(C) One reason for this의 this(제인 지명)가 (A)에 있음', '(C)로 시작 ✘'], 3)
S.append(Q('주어진 글 다음에 이어질 글의 순서로 가장 알맞은 것은?', o, a, '헨리(B) → 헨리의 아들 에드워드·제인 지명(A) → 지명 이유와 메리(C)', n, 'One reason for this = 바로 앞 사건(제인을 후계자로)', cols=3, pts=4, g=G))
o, n, a = place(['How many soldiers were in Mary\'s army?', 'Who was Jane\'s great uncle?', 'How old was Edward when he died?', 'Why did Henry reject the Catholic religion?', 'Why was Jane chosen instead of Mary?'],
                ['✔ 답할 수 없음 — a large army라고만 함', 'King Henry VIII', 'fifteen', '이혼을 가톨릭이 허락하지 않아서', '제인은 개신교, 메리는 가톨릭'], 0)
S.append(Q('윗글을 읽고 답할 수 <u>없는</u> 질문은?', o, a, '군대 규모는 large army뿐 — 숫자 없음', n, 'How many ~? → 숫자가 글에 있는지', g=G))
# ── [23~30] 문법·어휘
G = dict(head='', parts=[])
o, n, a = place(['<u>It</u> is so big that it covers her shoulder.', '<u>It</u> is fun to enjoy the food with good people.', '<u>It</u> is always good to get together.', '<u>It</u> is important to be ready for the challenges.', '<u>It</u> is not easy to finish the race.'],
                ['✔ 대명사 it(= 납작빵) — 뒤에 진주어 to부정사 없음', '가주어', '가주어', '가주어', '가주어'], 2)
S.append(Q('밑줄 친 It의 쓰임이 나머지 넷과 <u>다른</u> 것은?', o, a, '가주어 It … to부정사 vs 앞 명사를 가리키는 대명사 It', n, 'It 뒤에 to부정사(진주어)가 있는지', g=G))
S.append(Q('다음 중 어법상 옳은 문장의 개수는?', CNT(1), 3, '(a)(b)(e)(f) 옳음 → 4개', ['', '', '', '✔ 4개', ''], '(c) careless(성격) → of you / (d) interesting(성격 아님) → for her', cols=5, pts=4,
           body='<div class="gv"><p>(a) It is kind of you to help me.</p><p>(b) It is hard for me to be diligent all the time.</p><p>(c) It was careless for you to lose your umbrella.</p><p>(d) It is interesting of her to play the piano.</p><p>(e) It is exciting for us to join the race.</p><p>(f) It was wise of him to save money.</p></div>', g=G))
o, n, a = place(['These centers are so popular that they are always full of people.', 'These centers are so popular which they are always full of people.', 'These centers are such popular that they are always full of people.', 'These centers are very popular that they are always full of people.', 'These centers are so popular that they always full of people.'],
                ['✔ so + 형용사 + that + 주어 + 동사', 'that 자리에 which ✘', 'such 뒤에는 명사(구)', 'very ~ that ✘', 'that절에 동사(are) 빠짐'], 4)
S.append(Q('두 문장을 한 문장으로 바르게 바꾼 것은?', o, a, '원인(very popular) → 결과(always full) = so ~ that', n, 'so ~ that 절은 주어 + 동사를 갖춘 완전한 문장',
           body='<div class="gv">These centers are very popular. So, they are always full of people.</div>', g=G))
o, n, a = place(['I wonder. + Will she attend the meeting?<br>→ I wonder if she will attend the meeting.', 'Do you know? + Who invented the computer?<br>→ Do you know who did invent the computer?', 'Tell me. + When does it start?<br>→ Tell me when does it start.',
                 'Do you think? + What is it?<br>→ Do you think what it is?', "I don't know. + What did she do yesterday?<br>→ I don't know what did she do yesterday."],
                ['✔ 의문사 없는 의문문 → if + 주어 + 동사', '의문사가 주어 → who invented', '의문사 + 주어 + 동사 → when it starts', 'think류 → What do you think it is?', '→ what she did yesterday'], 1)
S.append(Q('두 문장을 한 문장으로 바르게 연결한 것은?', o, a, '간접의문문: 의문사(if) + 주어 + 동사 / 의문사 주어는 그대로 / think류는 의문사를 맨 앞으로', n, 'do/does/did 빼고 동사 모양 바꾸기(start → starts, did → 과거형)', pts=4, g=G))
S.append(Q('빈칸에 <u>is</u>가 들어갈 수 있는 문장의 개수는?', CNT(1), 2, '(a)(c)(f) → 3개', ['', '', '✔ 3개', '', ''], '(b) you → are (d) the players → are (e) I → am — not only A but also B는 B에 수 일치', cols=5,
           body='<div class="gv"><p>(a) Not only you but also Tom ____ ready.</p><p>(b) Not only Tom but also you ____ ready.</p><p>(c) Not only the players but also the coach ____ excited.</p><p>(d) Not only the coach but also the players ____ excited.</p><p>(e) Not only she but also I ____ a student.</p><p>(f) Not only my sisters but also my brother ____ tall.</p></div>', g=G))
o, n, a = place(['hawker', 'stranger', 'astronaut', 'successor', 'goddess'],
                ['✔ Hawkers are people who sell food on the street.', '모르는 사람', '우주비행사', '후계자', '여신'], 1)
S.append(Q('다음 영영풀이에 해당하는 단어는?', o, a, 'hawker = 거리에서 음식을 파는 사람', n, '본문·외부지문 어휘', cols=5, body='<div class="gv">a person who sells food on the street</div>', g=G))
o, n, a = place(['(a), (b), (d)', '(a), (c)', '(b), (c), (e)', '(a), (b), (d), (e)', '(c), (d), (e)'],
                ['✔', '(c) 틀림', '(c)(e) 틀림', '(e) 틀림', '(c)(e) 틀림'], 0)
S.append(Q('다음 중 어법상 옳은 것만을 있는 대로 고른 것은?', o, a, '(a) 수동태 (b) make + 목적어 + 명사 (d) turn A into B', n, '(c) grow up to be (to부정사) / (e) 주어는 Many(복수) → were', cols=3, pts=4,
           body='<div class="gv"><p>(a) The envelopes were given to the astronauts\' families.</p><p>(b) Henry made England a Protestant nation.</p><p>(c) Arcas grew up to being a strong hunter.</p><p>(d) She turned Callisto into an ugly bear.</p><p>(e) Many of the young men who wanted to be astronauts was married.</p></div>', g=G))
o, n, a = place(["No, I haven't.", "No, I didn't.", 'Yes, I did.', "I don't know.", "No, I'm not."],
                ['✔ Have you climbed ~? → 현재완료 대답 + 뒤에 Have you?', '현재완료 질문에 did로 답 ✘', 'did ✘', '흐름 ✘', 'be동사 ✘'], 4)
S.append(Q('대화의 빈칸에 들어갈 말로 가장 알맞은 것은?', o, a, 'Have you + p.p.? → Yes, I have. / No, I haven\'t.', n, '질문의 조동사(have)로 대답',
           body='<div class="gv"><p>A: Have you climbed Hallasan?</p><p>B: <span class="sb2"></span> Have you?</p><p>A: No, but I\'m going to go there with my uncle this weekend.</p></div>', cols=5, g=G))

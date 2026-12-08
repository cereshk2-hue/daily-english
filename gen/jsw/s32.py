# 심학중1 족보 바탕 기말 예상 2회 — 천재(소영순) 4·5·6과, 20문항 × 5점
from common import *
S = []
N0 = dict(head='', parts=[])
chk("These bags look pretty. Did you make them?", "Then visit our website. You can learn many things about upcycling.", "Yes, I made them with old jeans and shirts.", "That's cool. I'm interested in upcycling.")
G = dict(head='[1] 주어진 말에 이어질 대화의 순서로 가장 알맞은 것은?', parts=[('', '<p class="dl"><b>B</b> These bags look pretty. Did you make them?</p>' + SEQ(['(A) Then visit our website. You can learn many things about upcycling.', '(B) Yes, I made them with old jeans and shirts.', "(C) That's cool. I'm interested in upcycling."]))])
o, n, a = place(['(B)-(C)-(A)', '(C)-(B)-(A)', '(A)-(B)-(C)', '(B)-(A)-(C)', '(C)-(A)-(B)'],
                ['✔ 만들었어요?(질문) → 네, 헌 청바지로(B) → 멋져요, 업사이클링에 관심 있어요(C) → 그럼 웹사이트를 방문해요(A)', '(C) 대답(B)보다 먼저 ✘', '(A)로 시작 ✘', '(A) Then은 관심(C) 뒤', '(C)로 시작 ✘'], 2)
S.append(Q('', o, a, '관심(I\'m interested in ~) → 조언(Then visit ~)', n, 'Then(그럼) = 앞 말을 받아 제안', cols=5, g=G))
G = dict(head='[2] 다음 대화의 빈칸에 들어갈 말로 가장 알맞은 것은?', parts=[('', DLS(('G', 'Isaac, are you okay?'), ('B', "I'm worried about my dog. He isn't eating a lot these days."), ('!G', '<span class="blank"></span> He needs to go to the animal hospital.')))])
o, n, a = place(["I'm sorry to hear that.", "That's great!", 'Congratulations!', 'Would you like some?', "I'm interested in dogs."], ['✔ 걱정 → 위로', '흐름 ✘', '흐름 ✘', '권유 ✘', '흐름 ✘'], 0)
S.append(Q('', o, a, "I'm worried about ~ → I'm sorry to hear that.", n, '5과 걱정·위로 표현', g=G))
G = dict(head='[3] 다음 대화의 내용과 일치하는 것은?', parts=[('', DLG(D3, 'k4b', '제빵', '클립'))])
o, n, a = place(['Jason made apple pies and chocolate cookies.', 'Jason went to a cooking class on Sunday.', "Mina didn't like the cookies.", 'Jason ate all the cookies at the class.', 'Mina made apple pies with Jason.'],
                ['✔ I made apple pies and chocolate cookies.', '토요일 제빵 수업(baking class on Saturday)', "반대 — they're so good", '반대 — 가져와서 나눠 줌', '글에 없음'], 3)
S.append(Q('', o, a, '제빵 수업에서 사과파이와 초콜릿 쿠키를 만듦', n, '요일·수업 종류·누가 만들었나', g=G))
G = dict(head='[4] 다음 글을 읽고, Maria가 오늘 밤 걱정 인형에게 이야기할 내용으로 알맞은 것을 고르시오.', parts=[('', DLG(D3, 'k5b', '클립'))])
o, n, a = place(['다음 주 캠프 날의 날씨', '내일 농구 경기', '아픈 강아지', '깨진 화분', '동생의 게임 습관'], ['✔ I\'m worried about the weather on my camp day next week.', '다른 대화', '다른 대화', '다른 대화', '다른 대화'], 4)
S.append(Q('', o, a, 'So I\'ll tell her about it. (it = 캠프 날 날씨)', n, 'it이 가리키는 것', g=G))
# [5~8] 4과 본문 ❶❷
chk("We visited Tongyeong and went up the mountain by cable car.", "Near the sea, we found a local restaurant and ate chungmugimbap.", "It wasn't like other types of gimbap.", "There was only rice inside the seaweed.", "I heard about the history of this food.", "Long ago, fishermen in this town started to eat chungmugimbap because it did not go bad quickly.")
G = dict(head='[5~7] 다음 글을 읽고 물음에 답하시오.', parts=[('July 30', 'We ' + BOX('visited', 'visit') + ' Tongyeong and went up the mountain by cable car. Seeing the blue ocean and the green islands was fantastic! Near the sea, we ' + BOX('found', 'finded') + ' a local restaurant and ate chungmugimbap. <u>It wasn\'t like other types of gimbap.</u> There was only rice inside the seaweed. Kimchi and spicy squid were on the side. It was spicy but really delicious. I ' + BOX('heard', 'heared') + ' about the history of this food. Chungmu is an old name for Tongyeong. Long ago, fishermen in this town started to eat chungmugimbap <span class="blank"></span> it did not go bad quickly.')])
o, n, a = place(['because', 'but', 'so', 'or', 'until'], ['✔ 쉽게 상하지 않았기 때문에(이유)', '대조 ✘', '앞뒤 뒤집힘 ✘', '선택 ✘', '시간 ✘'], 1)
S.append(Q('윗글의 빈칸에 들어갈 말로 가장 알맞은 것은?', o, a, '종속접속사 because + 이유', n, '6과 종속접속사: because · when · after · that', cols=5, g=G))
o, n, a = place(['김 안에 밥만 들어 있고 반찬은 옆에 따로 있어서', '김밥이 아주 달아서', '김 대신 쌀종이로 싸서', '고기가 많이 들어 있어서', '도마 위에 담겨 나와서'],
                ['✔ There was only rice inside the seaweed. Kimchi and spicy squid were on the side.', '매움(spicy)', '글에 없음', '글에 없음', '돔베고기'], 3)
S.append(Q('윗글의 밑줄 친 문장의 이유로 가장 알맞은 것은?', o, a, '밑줄 바로 뒤 두 문장', n, '밑줄 다음 문장이 설명', g=G))
o, n, a = place(['visited — found — heard', 'visit — found — heard', 'visited — finded — heard', 'visited — found — heared', 'visit — finded — heared'],
                ['✔ 지난 일 → 과거형, find-found, hear-heard', '현재 ✘', 'find의 과거 found', 'hear의 과거 heard', '셋 다 ✘'], 0)
S.append(Q('윗글의 네모 안에서 어법에 맞는 표현을 순서대로 바르게 고른 것은?', o, a, '일기(지난 일) = 과거시제, 불규칙 동사 주의', n, 'find-found · hear-heard', g=G))
o, n, a = place(['Damyang → Tongyeong → Jeju-do', 'Tongyeong → Damyang → Jeju-do', 'Jeju-do → Damyang → Tongyeong', 'Damyang → Jeju-do → Tongyeong', 'Tongyeong → Jeju-do → Damyang'],
                ['✔ July 25 담양 → July 30 통영 → August 2 제주', '', '', '', ''], 2)
S.append(Q("다음 일기를 읽고, 윌리엄 가족이 여행한 순서로 알맞은 것을 고르시오.", o, a, '날짜: July 25 Damyang · July 30 Tongyeong · August 2 Jeju-do', ['✔', '날짜 순서 ✘', '', '', ''], '일기 날짜 머리글', cols=1,
           body=GV('<b>August 2</b> Jeju-do is a beautiful island in Korea. We went there on a very hot day, and we became tired.', '<b>July 25</b> We went to Damyang and visited Jungnogwon, a famous bamboo garden.', '<b>July 30</b> We visited Tongyeong and went up the mountain by cable car.'), g=N0))
# [9~12] 5과 본문 ❷
chk('On the last day of school, Mr. Diaz said, "Class, you can take a flower home and care for it over the summer."', "All the students ran to the window.", "El's classmates reached for the pots over tiny El.", "They took all the pots with colorful flowers.", "El took the last pot.",
    'Mr. Diaz looked at El and said, "That\'s an aster plant. In time, it\'ll grow and have beautiful flowers."', '"But it\'s just a little green plant," said El.', "She was not so sure.", '"You can have my zinnia plant," Jo said to El, "I\'ll be at my grandma\'s all summer."')
G = dict(head='[9~11] 다음 글을 읽고 물음에 답하시오.', parts=[('', 'On the last day of school, Mr. Diaz said, "Class, you can take a flower home and care for it over the summer." ' + SEQ(["(A) El's classmates reached for the pots over tiny El. They took all the pots with colorful flowers.", '(B) All the students ran to the window.', '(C) El took the last pot. It had the smallest plant with no flowers.'])),
    ('', 'Mr. Diaz looked at El and said, "That\'s an aster plant. In time, it\'ll grow and have beautiful flowers." "But it\'s just a little green plant," said El. <u>She was not so sure.</u> "You can have my zinnia plant," Jo said to El, "I\'ll be at my grandma\'s all summer."')])
o, n, a = place(['(B)-(A)-(C)', '(A)-(B)-(C)', '(B)-(C)-(A)', '(C)-(A)-(B)', '(A)-(C)-(B)'], ['✔ 창가로 달려감(B) → 친구들이 꽃 화분을 다 가져감(A) → 엘이 마지막 화분(C)', '(A) 창가로 가기 전 ✘', '(C) the last pot — 다른 화분이 먼저 사라져야', '(C)로 시작 ✘', '(A)로 시작 ✘'], 4)
S.append(Q('(A)~(C)를 흐름에 맞게 배열한 것은?', o, a, '달려감 → 다 가져감 → 마지막 남은 화분', n, 'the last pot = 다 가져간 뒤', cols=5, g=G))
o, n, a = place(['그 식물이 정말 아름다운 꽃을 피울지 확신하지 못했다.', '그 식물이 애스터라는 것을 몰랐다.', '여름 동안 할머니 댁에 갈지 정하지 못했다.', '선생님 말씀을 잘 듣지 못했다.', '조의 백일홍이 마음에 들지 않았다.'],
                ['✔ 선생님: 꽃이 필 거야 ↔ 엘: 그냥 작은 초록 식물인데', '선생님이 알려 줌', '할머니 댁은 조', '글에 없음', '글에 없음'], 1)
S.append(Q('밑줄 친 문장이 의미하는 바로 가장 알맞은 것은?', o, a, '"But it\'s just a little green plant" — 꽃이 필지 의심', n, '바로 앞 엘의 말', g=G))
o, n, a = place(['자기 백일홍 화분을 엘에게 주겠다고 했다.', '엘의 애스터를 가져갔다.', '여름 내내 엘과 함께 꽃을 돌봤다.', '선생님께 꽃을 돌려드렸다.', '창가에서 가장 큰 화분을 골랐다.'],
                ['✔ You can have my zinnia plant', '글에 없음', '반대 — 할머니 댁에 있음', '글에 없음', '글에 없음'], 4)
S.append(Q('윗글에서 조(Jo)가 한 일로 알맞은 것은?', o, a, "You can have my zinnia plant … I'll be at my grandma's all summer.", n, '말한 사람(Jo said to El) 확인', g=G))
o, n, a = place(['El and Jo were the smallest students in the class.', 'El and Jo were smaller students in the class.', 'El and Jo were the most small students in the class.', 'El and Jo were the smaller students than the class.', 'El and Jo were small than the class.'],
                ['✔ 셋 이상 중 가장 = the + -est + in', '비교급 ✘', 'small → smallest', '비교급 + than ✘', '✘'], 0)
S.append(Q('주어진 문장과 의미가 같은 것은?', o, a, '다른 누구도 ~보다 작지 않다 = 가장 작다', n, '최상급 the -est + in(범위)', body=GV('No other student in the class was smaller than El and Jo.'), g=N0))
# [13~16] 6과 본문
nr = 'I am Nari. I am a haenyeo in Geoje. I dive in the water and ' + U('ⓐ', 'collect') + ' seafood. In the morning, I check the tide and the weather. I wear a diving suit and swimming glasses ' + U('ⓑ', 'to work') + ' in the water. I love diving and ' + U('ⓒ', 'spends') + " time in the beautiful sea. I don't collect too much seafood. This is good for the ocean. These days, I see a lot of trash in the water, " + U('ⓓ', 'so') + ' I pick up the trash. I believe ' + U('ⓔ', 'that') + ' we should care about the ocean.'
chk('I dive in the water and collect seafood.', 'I wear a diving suit and swimming glasses to work in the water.', 'I love diving and spending time in the beautiful sea.', 'These days, I see a lot of trash in the water, so I pick up the trash.', 'I believe that we should care about the ocean.')
G = dict(head='[13~14] 다음 글을 읽고 물음에 답하시오.', parts=[('Nari', nr)])
S.append(Q('윗글의 밑줄 친 ⓐ~ⓔ 중 어법상 <u>틀린</u> 것은?', ['ⓐ', 'ⓑ', 'ⓒ', 'ⓓ', 'ⓔ'], 2, 'love diving and spending — 동명사 병렬', ['dive와 병렬 ✔', '목적 to부정사 ✔', '✔ 틀림 — 주어 I → spends ✘ (diving과 병렬 spending)', '결과 so ✔', '접속사 that ✔'], 'and 앞뒤 같은 모양', cols=5, g=G))
o, n, a = place(['그렇게 하는 것이 바다에 좋기 때문에', '해산물이 맛이 없기 때문에', '날씨가 나쁘기 때문에', '잠수복이 무겁기 때문에', '해산물을 팔 곳이 없기 때문에'], ['✔ This is good for the ocean.', '글에 없음', '글에 없음', '글에 없음', '글에 없음'], 4)
S.append(Q('나리가 해산물을 너무 많이 채취하지 않는 이유로 알맞은 것은?', o, a, "I don't collect too much seafood. This is good for the ocean.", n, 'This = 너무 많이 채취하지 않는 것', g=G))
o, n, a = place(['Jihan works at a zoo in Seoul.', 'Jihan takes care of sick wild animals.', 'Jihan sends the animals back to their homes.', 'Jihan often climbs the mountain to look after bears.', 'Jihan is proud of his job.'], ['✔ 불일치 — 지리산 야생동물 센터', '일치', '일치', '일치', '일치'], 3)
S.append(Q('다음 글의 내용과 일치하지 <u>않는</u> 것은?', o, a, 'I am a vet at the wild animal care center in Jirisan.', n, '장소 바꿔치기',
           body=GV('<b>Jihan</b> My name is Jihan. I am a vet at the wild animal care center in Jirisan. I take care of sick wild animals in the center and send them back to their homes. Also, I often climb the mountain to look after wild animals like bears. I\'m proud of my job.'), g=N0))
o, n, a = place(['We should keep an eye on them to live together.', 'I want to become an app designer.', 'I hope to visit the Arctic.', 'My dream is to be a vet.', 'I decided to pick up the trash.'], ['✔ 목적(~하기 위해) — 부사적', '명사적(목적어)', '명사적(목적어)', '명사적(보어)', '명사적(목적어)'], 1)
S.append(Q('밑줄 친 to부정사와 쓰임이 같은 것은? <span class="s">(&lt;보기&gt; I wear a diving suit <u>to work</u> in the water.)</span>', o, a, '~하기 위해(목적) = 부사적 용법', n, 'want·hope·decide to = 명사적', g=N0))
# [17~20]
S.append(Q('다음 중 어법상 옳은 문장의 개수는?', CNT(1), 2, '(a)(c)(e) 옳음 → 3개', ['', '', '✔ 3개', '', ''], '(b) 동명사 주어(단수) → was (d) finish + -ing → cleaning (f) 전치사 뒤 동명사 → helping', cols=5,
           body=GK('(a) I enjoyed walking in the garden.', '(b) Seeing the ocean were fantastic.', '(c) I love diving in the sea.', '(d) He finished to clean his room.', '(e) Collecting seafood is her job.', '(f) Thank you for help me.'), g=N0))
S.append(Q('빈칸에 <u>so</u>가 들어갈 문장의 개수는?', CNT(1), 1, '(b)(c) → 2개', ['', '✔ 2개', '', '', ''], '(a)(e) but(대조) (d) or(선택) (f) and', cols=5,
           body=GK('(a) It was spicy, ____ it was really delicious.', '(b) We became tired, ____ we took a rest.', '(c) I am interested in forests, ____ I became a forest ranger.', '(d) Would you like tea ____ juice?', "(e) He was hungry, ____ he didn't eat anything.", '(f) I like apples ____ bananas.'), g=N0))
o, n, a = place(['After — because', 'Before — so', 'After — but', 'When — so', 'Because — after'], ['✔ 둘러본 뒤에(After) 먹음 / 쉽게 상하지 않았기 때문에(because)', '(B) so는 결과 — 여기선 이유', '(B) 이유', '(B) 이유', '둘 다 ✘'], 3)
S.append(Q('빈칸 (A), (B)에 들어갈 말이 바르게 짝지어진 것은?', o, a, '종속접속사 after(~한 뒤에) · because(~ 때문에)', n, '시간·이유 접속사', body=GV('• <b>(A)</b> ______ we looked around, we ate two local dishes.', '• Fishermen started to eat it <b>(B)</b> ______ it did not go bad quickly.'), g=N0))
G = dict(head='[20] 다음 글의 빈칸에 들어갈 말로 가장 알맞은 것은?', parts=[('', "Hi, my name is Jake, and I'm a forest ranger. I'm interested in forests, so I became a forest ranger. Do you want to protect trees and animals in the forest? Then you should <span class=\"blank\"></span> them. And don't throw away trash in the forest.")])
chk("Hi, my name is Jake, and I'm a forest ranger.", "I'm interested in forests, so I became a forest ranger.", "Do you want to protect trees and animals in the forest?", "Then you should not touch them.", "And don't throw away trash in the forest.")
o, n, a = place(['not touch', 'touch', 'feed', 'take', 'throw away'], ['✔ 보호하려면 만지지 말아야(should not touch)', '반대', '글에 없음', '반대', '반대'], 0)
S.append(Q('', o, a, '조언 should not + 동사원형', n, '보호(protect) ↔ 만지기·쓰레기 버리기', cols=5, g=G))

# 발산중2 wrap-up 1회 — 30문항 (3점×20 + 4점×10)
from common import *
S = []
# ── [1~2] 7과 Watch & Guess · 원데이 클래스
G = dict(head='[1~2] 다음 대화를 읽고 물음에 답하시오.', parts=[('', DLS(
    ('B', "Excuse me, I'd like to sign up for a one-day class."), ('W', "<u>Have you taken a one-day class here before?</u>"), ('B', "No, this is my first time."),
    ('W', "Okay, I'll help you. What do you want to learn?"), ('B', "I'm interested in experiencing foreign cultures."),
    ('W', "Then, we have two Vietnamese culture classes. One is hat-making and the other is traditional cooking."), ('B', "Oh, I'd love to make a Vietnamese hat."),
    ('W', "That's a great choice! The hat-making class is a lot of fun.")))])
o, n, a = place(['소년은 베트남 모자 만들기 수업을 선택했다.', '소년은 전에 이곳에서 원데이 클래스를 들은 적이 있다.', '베트남 문화 수업은 세 가지가 있다.', '소년은 외국 요리를 배우는 데 가장 관심이 있다.', '여자는 요리 수업이 더 재미있다고 추천했다.'],
                ['✔ I\'d love to make a Vietnamese hat.', '반대 — this is my first time', '두 가지(two) — 모자 만들기·전통 요리', '외국 문화 체험에 관심, 요리를 고르지 않음', '모자 만들기 수업이 재미있다고 함'], 4)
S.append(Q('위 대화의 내용과 일치하는 것은?', o, a, '모자 만들기를 고름(I\'d love to make a Vietnamese hat) · 처음(first time) · 수업 두 가지', n, '숫자(two)·처음(first time)·누가 무엇을 골랐는지', g=G))
o, n, a = place(['경험 묻기', '계획 묻기', '허락 요청하기', '음식 권하기', '잊지 말라고 당부하기'],
                ['✔ Have you + 과거분사 ~ before? = ~해 본 적 있니?', 'What are you going to do ~?', 'Is it okay to ~?', 'Would you like some?', 'Don\'t forget to ~.'], 0)
S.append(Q('위 대화의 밑줄 친 말의 의도로 가장 알맞은 것은?', o, a, '현재완료(경험) 의문문 Have you taken ~ before?', n, '7과 경험 묻기 ↔ 8과 허락·당부 표현 구별', cols=3, g=G))
# ── [3] 7과 Listen & Number 3 · 순서 배열 (4점)
G = dict(head='[3] 주어진 말에 이어질 대화의 순서로 가장 알맞은 것은?', parts=[('', '<p class="dl">A: I\'m so hungry, but it\'s only 10 a.m.</p>' + SEQ(['(A) No. I woke up late, so I couldn\'t.', '(B) Oh, that would be great. Thank you.', '(C) Didn\'t you eat anything in the morning?', '(D) I brought some sandwiches. Would you like some?']))])
chk("I'm so hungry, but it's only 10 a.m.", "No. I woke up late, so I couldn't.", "Oh, that would be great. Thank you.", "Didn't you eat anything in the morning?", "I brought some sandwiches. Would you like some?")
o, n, a = place(['(C)-(A)-(D)-(B)', '(C)-(D)-(A)-(B)', '(D)-(B)-(C)-(A)', '(A)-(C)-(D)-(B)', '(D)-(C)-(A)-(B)'],
                ['✔ 배고파 → 아침 안 먹었어? → 늦게 일어나서 못 먹었어 → 샌드위치 줄까? → 좋아, 고마워', '(D) 권유 뒤에 (A) No. … 가 오면 거절이 되어 (B)와 모순', '(B) 고맙다는 말 뒤에 아침 이야기 ✘', '(A) No.는 (C) 질문의 대답', '(D) 권유 뒤 (C) 질문 ✘'], 3)
S.append(Q('', o, a, 'No.(A)는 Didn\'t you eat ~?(C)의 대답, that would be great(B)는 Would you like some?(D)의 대답', n, '질문-대답 짝 먼저 묶기: (C)-(A), (D)-(B)', cols=3, pts=4, g=G))
# ── [4] 어색한 대화
G = dict(head='', parts=[])
o, n, a = place(["A: I brought some sandwiches. Would you like some?|B: No, thanks. That would be great.", "A: Have you been to Sydney?|B: No, I haven't. Have you?", "A: I've made some hot dogs. Would you like some?|B: Actually, I just had gimbap. Can I have them later?",
                 "A: Is it okay to feed the animals?|B: Yes, you can feed the rabbits at the Rabbit House.", "A: Have you watched his show before?|B: Yes, I have. I really like his show."],
                ['✔ No, thanks.(거절) 뒤에 That would be great.(수락) → 모순', '자연스러움', '자연스러움 — 지금 말고 나중에', '자연스러움', '자연스러움'], 4)
S.append(Q('다음 중 두 사람의 대화가 <u>어색한</u> 것은?', o, a, '권유 Would you like some? → 수락 That would be great. / 거절 No, thanks. 둘 중 하나', n, '권유(Would you like some?) ↔ 수락·거절 / 경험(Have you ~?) ↔ Yes, I have. / No, I haven\'t.', table='qa', g=G))
# ── [5~6] 8과 대화 · 스키 캠프
G = dict(head='[5~6] 다음 대화를 읽고 물음에 답하시오.', parts=[('', DLS(
    ('M', "Is this your bag for the ski camp tomorrow, Kate?"), ('W', "Yes, Dad. I finished packing."), ('M', "This is your first ski camp, right?"), ('W', "Yeah, I'm so excited."),
    ('M', "How's the weather tomorrow?"), ('W', "It's going to be sunny, so I packed my sunglasses."), ('!M', 'Good, and <span class="blank"></span> when you ski.'), ('W', "Don't worry, Dad. I won't.")))])
o, n, a = place(["don't forget to put on sunscreen", 'is it okay to put on sunscreen', 'have you put on sunscreen', 'would you like some sunscreen', "I'm sure you'll put on sunscreen"],
                ['✔ 대답 I won\'t.가 근거', '허락 요청 — 아빠가 딸에게 허락을 구할 이유 없음, I won\'t와 안 맞음', '경험 질문 → Yes/No로 답해야', '권유 → Yes, please 등', 'I won\'t와 안 맞음'], 1)
S.append(Q('위 대화의 빈칸에 들어갈 말로 가장 알맞은 것은?', o, a, '빈칸 뒤 Don\'t worry, I won\'t. → Don\'t forget to ~', n, '대답이 단서: I won\'t ← Don\'t forget to', g=G))
o, n, a = place(['Kate has been to a ski camp before.', 'Kate has already finished packing.', 'The weather will be sunny tomorrow.', 'Kate packed her sunglasses.', 'The ski camp is tomorrow.'],
                ['✔ 불일치 — This is your first ski camp, right? Yeah.', '일치', '일치', '일치', '일치'], 4)
S.append(Q('위 대화의 내용과 일치하지 <u>않는</u> 것은?', o, a, '첫 스키 캠프(first ski camp)', n, 'first = 처음 ↔ has been before', g=G))
# ── [7~10] 7과 본문 ❶❷
p1 = mark(M1, [("to get together and make", "to get together and " + U('ⓐ', 'making')), ("before winter comes", "before winter " + U('ⓑ', 'comes'))])
p2 = mark(E1, [("that putting the bread", "that " + U('ⓒ', 'putting') + " the bread")])
p3 = mark(E2, [("A flatbread is made only", "A flatbread " + U('ⓓ', 'is made') + " only"), ("we make it bigger", "we make it " + U('ⓔ', 'bigger')), ("So, everyone in the community gets together and helps out.", "<u>So, everyone in the community gets together and helps out.</u>")])
G = dict(head='[7~10] 다음 글을 읽고 물음에 답하시오.', parts=[('', p1 + ' ' + M2), ('', p2 + ' ' + p3)])
S.append(Q('윗글의 밑줄 친 ⓐ~ⓔ 중 어법상 <u>틀린</u> 것은?', ['ⓐ', 'ⓑ', 'ⓒ', 'ⓓ', 'ⓔ'], 0, 'to get together and (to) make — to부정사 병렬 → make',
           ['✔ 틀림 → make', '시간 부사절은 현재가 미래 대신 ✔', '동명사 주어(putting …) ✔', '만들어진다 → 수동태 ✔', 'make + 목적어 + 형용사 비교급 ✔'], 'and 앞뒤 병렬 / 시간 부사절 현재시제', cols=5, g=G))
o, n, a = place(['납작빵은 밀가루, 소금, 물로만 만든다.', '김장은 겨울이 끝난 뒤에 한다.', '사진 속 이모는 빵을 머리 위에 얹고 있다.', '납작빵은 특별한 날에만 먹는다.', '민찬이는 친구들과 함께 김장을 하고 있다.'],
                ['✔ made only from flour, salt, and water', '반대 — before winter comes', '반대 — on her shoulder', '반대 — at every meal', '반대 — my family'], 2)
S.append(Q('윗글의 내용과 일치하는 것은?', o, a, '납작빵 재료 = 밀가루·소금·물', n, '장소(shoulder)·시기(before winter)·빈도(every meal)', g=G))
o, n, a = place(['특별한 날에는 빵을 더 크게 만들기 때문에', '빵이 행운을 가져다준다고 믿기 때문에', '매 끼니 빵을 먹기 때문에', '빵의 재료가 비싸기 때문에', '결혼식이 마을 전체의 행사이기 때문에'],
                ['✔ 바로 앞 we make it bigger on special days → So', '결혼식에서 어깨에 얹는 이유', '그래서 모두 모이는 이유는 아님', '글에 없음', '글에 없음'], 4)
S.append(Q('밑줄 친 문장처럼 사람들이 모여 돕는 이유로 가장 알맞은 것은?', o, a, 'So(그래서) 바로 앞 문장이 원인: 특별한 날에는 빵을 더 크게 만든다', n, '접속사 So 앞 = 원인', g=G))
o, n, a = place(['together — stronger', 'apart — stronger', 'together — weaker', 'alone — busier', 'apart — weaker'],
                ['✔ get together / makes our community stronger', '(A) 반대', '(B) 반대', '둘 다 다름', '둘 다 반대'], 1)
S.append(Q('윗글의 내용을 요약할 때, 빈칸 (A), (B)에 들어갈 말로 가장 알맞은 것은?', o, a, '김장(가족이 함께 모임)·납작빵(공동체가 함께 구움) → 사람을 모으고 공동체를 강하게', n, 'get together = together / makes … stronger', pts=4,
           body='<div class="gv">Gimjang in Korea and baking flatbread in Azerbaijan are food traditions that bring people <span class="sb">(A)</span> and make communities <span class="sb">(B)</span>.</div>', g=G))
# ── [11~12] 7과 본문 ❸
G = dict(head='[11~12] 다음 글을 읽고 물음에 답하시오.', parts=[('', V1.replace('with strangers', 'with <u>strangers</u>'))])
o, n, a = place(['좋은 사람들과 음식을 즐기며 낯선 사람과도 친구가 될 수 있어서', '모든 친구가 같은 음식 취향을 가지고 있어서', '음식이 싱가포르 음식 한 가지뿐이어서', '항상 사람이 적어 조용해서', '음식을 공짜로 먹을 수 있어서'],
                ['✔ end up becoming friends / It is fun to enjoy the food with good people. That\'s why …', '반대 — different food tastes', '반대 — 중국·말레이시아·인도네시아 음식', '반대 — always full of people', '글에 없음'], 3)
S.append(Q('비비안이 호커 문화를 좋아하는 이유로 가장 알맞은 것은?', o, a, 'That\'s why I love this hawker culture. ← 바로 앞 두 문장', n, 'That\'s why = 그래서 → 앞 문장이 이유', g=G))
o, n, a = place(['people you do not know', 'people who cook food', 'people from the same country', 'people who sell food', 'people you meet every day'],
                ['✔ stranger = 낯선 사람', '요리사', '반대에 가까움', 'hawker의 뜻', '매일 만나는 사람 ≠ 낯선 사람'], 0)
S.append(Q('윗글의 밑줄 친 strangers의 의미로 가장 알맞은 것은?', o, a, 'strangers와 테이블을 같이 쓰다 친구가 됨 → 모르는 사람', n, 'hawkers(파는 사람)와 헷갈리지 않기', g=G))
# ── [13~16] 8과 본문
r3 = R3.replace(" For example, a team of four must have at least one man and one woman.", "").replace("What Are the Rules of the Race? ", "What Are the Rules of the Race? ( ① ) ").replace("follow a few rules. ", "follow a few rules. ( ② ) ").replace("they are healthy. ", "they are healthy. ( ③ ) ").replace("giving first aid. ", "giving first aid. ( ④ ) ").replace("for the challenges. ", "for the challenges. ( ⑤ ) ")
G = dict(head='[13~16] 다음 글을 읽고 물음에 답하시오.', parts=[('', R1), ('', R2a + ' ' + R2b), ('', r3), ('', R4)])
S.append(Q('글의 흐름으로 보아, ①~⑤ 중 다음 문장이 들어갈 위치로 가장 알맞은 곳은?', list(C), 1, '규칙을 따라야 한다(follow a few rules) → For example(규칙의 첫 예) → 건강 → Also, 시험',
           ['규칙(rules)이 아직 안 나옴 — For example의 대상 없음', '✔ a few rules → For example, 첫 번째 규칙', '건강 규칙의 예가 아님 — 팀 구성은 건강과 무관', '시험 이야기 뒤, This is important 앞 — This가 가리키는 것이 꼬임', '규칙 설명이 끝난 뒤'], 'For example = 바로 앞 일반적인 말(a few rules)의 예시', body='<div class="gv">For example, a team of four must have at least one man and one woman.</div>', cols=5, pts=4, g=G))
o, n, a = place(['The race course stays the same every year.', 'The race takes place in Southern Patagonia, Chile.', 'Teams must not leave trash during the race.', 'Teams find out the course a day before the race.', 'The first team to finish the race wins.'],
                ['✔ 불일치 — it changes every year', '일치', '일치', '일치 — Just a day before the race!', '일치'], 2)
S.append(Q('윗글의 내용과 일치하지 <u>않는</u> 것은?', o, a, '코스는 해마다 바뀜', n, 'changes every year ↔ stays the same', g=G))
o, n, a = place(['teamwork', 'money', 'luck', 'fast bikes', 'a guide'],
                ['✔ For this race, you need not only strength but also teamwork.', '글에 없음', '글에 없음', '글에 없음', '글에 없음'], 3)
S.append(Q('윗글의 내용으로 보아, 다음 빈칸에 들어갈 말로 가장 알맞은 것은?', o, a, '힘(strength)뿐 아니라 팀워크(teamwork)도', n, 'not only A but also B', cols=5,
           body='<div class="gv">To finish "The Last Wild Race," you need strength. You also need <span class="sb2"></span>.</div>', g=G))
o, n, a = place(['경주 참가를 권유하려고', '경주의 우승 팀을 축하하려고', '경주 규칙의 변경을 알리려고', '자연 보호 단체를 소개하려고', '경주 참가를 취소하라고 알리려고'],
                ['✔ You should join us / Join Us! / Sign up today', '글에 없음', '글에 없음', '글에 없음', '반대'], 0)
S.append(Q('윗글을 쓴 목적으로 가장 알맞은 것은?', o, a, '광고문: 첫 단락 You should join us · 마지막 Sign up today', n, '처음과 끝 문장이 목적', g=G))
# ── [17~18] 외부지문 1 · 순서 (4점)
X1a = "Every country has its own unique conversation style. You can compare the different styles to sports."
X1A = "On the other hand, American conversations are like basketball. When someone hesitates, another person interrupts. It's like when basketball players steal the ball."
X1B = "Japanese conversations are like bowling. Each person waits for their turn, just like bowlers. Even if there are long pauses during conversation, others never break in."
X1C = "Italian conversations are like rugby. Just like rugby players, Italians use a lot of hand gestures and interrupt others frequently. Interestingly, Italians tend to take interruptions as a sign of interest in the conversation rather than a lack of thoughtfulness."
chk(X1a, X1A, X1B, X1C)
G = dict(head='[17~18] 다음 글을 읽고 물음에 답하시오.', parts=[('', X1a), ('(A)', X1A), ('(B)', X1B), ('(C)', X1C)])
o, n, a = place(['(B)-(A)-(C)', '(A)-(B)-(C)', '(A)-(C)-(B)', '(C)-(A)-(B)', '(B)-(C)-(A)'],
                ['✔ 스포츠에 비유 → (B) 일본(볼링) → (A) On the other hand, 미국(농구) → (C) 이탈리아(럭비)', '(A) On the other hand는 앞에 대조할 내용(일본)이 있어야', '(A)로 시작 ✘', '(C) 이탈리아 뒤 (A) On the other hand — 둘 다 끼어들어 대조 ✘', '(A) On the other hand 바로 앞이 이탈리아(끼어들기 많음) → 미국도 끼어들어 대조가 안 됨'], 4)
S.append(Q('주어진 글 다음에 이어질 글의 순서로 가장 알맞은 것은?', o, a, 'On the other hand(반면에) → 끼어들지 않는 일본 다음에 끼어드는 미국', n, '연결어 On the other hand가 대조하는 앞 내용 찾기', cols=3, pts=4, g=G))
o, n, a = place(['미국인들은 상대가 머뭇거리면 끼어들어 말한다.', '일본인들은 대화 중 긴 침묵이 생기면 바로 끼어든다.', '이탈리아인들은 손짓을 거의 쓰지 않는다.', '이탈리아인들은 끼어들기를 무례함의 표시로 여긴다.', '글쓴이는 외국인 친구에게 우리 방식을 따르게 하라고 말한다.'],
                ['✔ When someone hesitates, another person interrupts.', '반대 — others never break in', '반대 — a lot of hand gestures', '반대 — a sign of interest', '반대 — 그들의 방식에 맞추라(match them)'], 3)
S.append(Q('윗글의 내용과 일치하는 것은?', o, a, '미국(농구): 머뭇거리면 끼어든다', n, '나라와 행동 짝 맞추기', g=G))
# ── [19~20] 외부지문 2 · 삽입 (4점)
x2 = X2.replace(" They gave the autographs to their friends.", "").replace("It was simply too risky. ", "It was simply too risky. ( ① ) ").replace("for eager fans. ", "for eager fans. ( ② ) ").replace("collect famous things. ", "collect famous things. ( ③ ) ").replace("stamped with the date. ", "stamped with the date. ( ④ ) ").replace("in the form of autographs. ", "<u>in the form of autographs</u>. ( ⑤ ) ").replace("It was life insurance <u>", "It was <u>life insurance ")
G = dict(head='[19~20] 다음 글을 읽고 물음에 답하시오.', parts=[('', x2)])
S.append(Q('글의 흐름으로 보아, ①~⑤ 중 다음 문장이 들어갈 위치로 가장 알맞은 곳은?', list(C), 2, '사인을 친구들에게 줌 → On the day of the launch, the friends took them(친구들이 처음 등장하려면 바로 앞)',
           ['사인 이야기 전', '사람들이 유명한 것을 모으는 걸 안다는 설명 전', '✔ 사인을 친구에게 줌 → 친구들이 우체국에 가져감', 'the friends가 이미 나온 뒤', '가족에게 전달된 뒤'], 'the friends(정관사 the) = 앞에 이미 나온 친구들', body='<div class="gv">They gave the autographs to their friends.</div>', cols=5, pts=4, g=G))
o, n, a = place(['사인이 가족을 위한 생명 보험 역할을 했다.', '사인을 팔아 보험에 가입했다.', '보험 회사가 사인을 대신 받아 주었다.', '사인을 모으는 것이 우주비행사의 취미였다.', '사인이 있으면 우주에 갈 수 있었다.'],
                ['✔ 돌아오지 못하면 가족이 사인을 팔 수 있었음', '반대 — 팔지 않았음(필요 없었음)', '글에 없음', '글에 없음', '글에 없음'], 1)
S.append(Q('윗글의 밑줄 친 부분이 의미하는 바로 가장 알맞은 것은?', o, a, 'If the astronauts did not return …, their families could sell them.', n, '비유(보험) → 실제 역할(가족의 대비책)', g=G))
# ── [21~22] 외부지문 3 · 순서 (4점)
X3a = "Every night, we can see the Great Bear and the Little Bear in the north sky. How did the bears end up among the stars? There is a sad story behind these stars."
X3A = "One day, <u>ⓑ she</u> happened to see Callisto in the forest. She thought this was the perfect moment to get back at Callisto for stealing her husband. So she turned Callisto into an ugly bear. Poor Callisto! <u>ⓒ She</u> became a huge bear."
X3B = "According to a Greek myth, there was a beautiful woman called Callisto whose job was to help the hunting goddess. Callisto was so beautiful that Zeus, the king of the gods, fell in love with <u>ⓐ her</u> even though he had a wife. From them, Arcas was born. As Arcas grew, the anger of Zeus' wife also grew."
X3C = "Many years passed. Arcas grew up to be a strong hunter. One day while hunting in the forest, he ran into a huge bear. How happy <u>ⓓ she</u> was to see her son! But Arcas didn't recognize his mother and got ready to shoot <u>ⓔ her</u>."
chk(X3a, X3A, X3B, X3C)
G = dict(head='[21~22] 다음 글을 읽고 물음에 답하시오.', parts=[('', X3a), ('(A)', X3A), ('(B)', X3B), ('(C)', X3C)])
o, n, a = place(['(B)-(A)-(C)', '(A)-(B)-(C)', '(A)-(C)-(B)', '(B)-(C)-(A)', '(C)-(A)-(B)'],
                ['✔ 슬픈 이야기가 있다 → (B) 칼리스토 소개·제우스 아내의 분노 → (A) 칼리스토를 곰으로 → (C) 세월이 흘러 아르카스와 곰', '(A) she가 누구인지 나오기 전', '(A)로 시작 ✘', '(C) 곰이 된 이야기(A)가 먼저', '(C)로 시작 ✘'], 0)
S.append(Q('주어진 글 다음에 이어질 글의 순서로 가장 알맞은 것은?', o, a, '인물 소개(B) → 사건(A) → 세월이 흐른 뒤(C, Many years passed)', n, '대명사 she(A)는 Zeus\' wife가 먼저 나와야 / Many years passed = 뒤쪽', cols=3, pts=4, g=G))
S.append(Q('윗글의 밑줄 친 ⓐ~ⓔ 중 가리키는 대상이 나머지 넷과 <u>다른</u> 것은?', ['ⓐ', 'ⓑ', 'ⓒ', 'ⓓ', 'ⓔ'], 1, 'ⓑ = 제우스의 아내, 나머지 = 칼리스토',
           ['칼리스토', '✔ 제우스의 아내 — 칼리스토를 숲에서 우연히 봄', '칼리스토(곰이 됨)', '칼리스토(아들을 보고 기뻐함)', '칼리스토(아르카스가 쏘려 함)'], '대명사 she가 누구인지 문장마다 확인', cols=5, g=G))
# ── [23~24] 외부지문 4 · 삽입 (4점)
x4 = X4.replace(" So Henry rejected the Catholic religion.", "").replace("fought one another over religion. ", "fought one another over religion. ( ① ) ").replace("divorce his first wife. ", "divorce his first wife. ( ② ) ").replace("did not allow this. ", "did not allow this. ( ③ ) ").replace("a Protestant nation. ", "a Protestant nation. ( ④ ) ").replace("Edward became king. ", "Edward became king. ( ⑤ ) ")
G = dict(head='[23~24] 다음 글을 읽고 물음에 답하시오.', parts=[('', x4)])
S.append(Q('글의 흐름으로 보아, ①~⑤ 중 다음 문장이 들어갈 위치로 가장 알맞은 곳은?', list(C), 2, '가톨릭이 이혼을 허락하지 않음 → 그래서 헨리는 가톨릭을 거부 → 영국을 개신교 국가로',
           ['헨리 이야기 전', '가톨릭이 허락하지 않는다는 원인이 아직 안 나옴', '✔ 원인(허락 안 함) → So 결과(거부) → 개신교 국가', '이미 개신교 국가가 된 뒤', '에드워드 이야기 중간'], 'So 앞 = 원인 / He made England a Protestant nation = 거부의 결과', body='<div class="gv">So Henry rejected the Catholic religion.</div>', cols=5, pts=4, g=G))
o, n, a = place(['에드워드 6세는 가톨릭 신자로 자랐다.', '제인이 살던 시기에 영국은 안정적이지 않았다.', '에드워드 6세는 열다섯 살에 죽었다.', '메리는 강력한 가톨릭 가문들의 지지를 받았다.', '제인은 열일곱 살이었다.'],
                ['✔ 불일치 — was raised Protestant', '일치', '일치', '일치', '일치'], 3)
S.append(Q('윗글의 내용과 일치하지 <u>않는</u> 것은?', o, a, '에드워드 6세 = 개신교(Protestant)로 자람', n, '가톨릭(Catholic) ↔ 개신교(Protestant) 인물 짝: 메리=가톨릭, 에드워드·제인=개신교', g=G))
# ── [25~30] 문법·어휘
G = dict(head='', parts=[])
o, n, a = place(['It is interesting ____ me to play with her.', 'It is very kind ____ you to help me.', 'It was careless ____ you to lose your umbrella.', 'It is wise ____ him to save money.', 'It is nice ____ you to say so.'],
                ['✔ for — interesting은 사람 성격이 아님', 'of — kind(성격)', 'of — careless(성격)', 'of — wise(성격)', 'of — nice(성격)'], 4)
S.append(Q('빈칸에 들어갈 말이 나머지 넷과 <u>다른</u> 것은?', o, a, '성격·태도 형용사(kind, careless, wise, nice) + of / 그 밖의 형용사 + for', n, '가주어 의미상 주어 for / of', g=G))
o, n, a = place(['The sandwiches were so delicious that they sold out in one hour.', 'The sandwiches were such delicious that they sold out in one hour.', 'The sandwiches were so delicious which they sold out in one hour.', 'The sandwiches were so delicious that they sell out in one hour.', 'The sandwiches were too delicious that they sold out in one hour.'],
                ['✔ so + 형용사 + that + 주어 + 동사', 'such + (a) 형용사 + 명사 — 명사 없음', 'that 자리에 which ✘', '시제 — 과거(sold)', 'too ~ that ✘ (too ~ to)'], 2)
S.append(Q('두 문장을 한 문장으로 바르게 바꾼 것은?', o, a, '원인(very delicious) + 결과(sold out) → so ~ that', n, 'so ~ that / such ~ that / too ~ to 구별', pts=4,
           body='<div class="gv">The sandwiches were very delicious. So, they sold out in one hour.</div>', g=G))
o, n, a = place(['Not only the teams but also the leader has to take care of nature.', 'Not only you but also he are ready for the race.', 'Not only Minchan but also his parents likes kimchi.', 'This journey is not only exciting but also meaningfully.', 'You need not only strength but also to teamwork.'],
                ['✔ not only A but also B 주어 → 동사는 B(the leader)에 맞춤 → has', 'B(he) → is', 'B(his parents) → like', 'exciting과 병렬 → meaningful', 'strength와 병렬 → teamwork'], 0)
S.append(Q('다음 중 어법상 옳은 것은?', o, a, '수 일치는 B에 / A와 B는 같은 모양(병렬)', n, 'not only A but also B = B as well as A (동사는 B)', g=G))
S.append(Q('다음 중 어법상 옳은 문장의 개수는?', CNT(1), 2, '(a)(c)(e) 옳음 → 3개',
           ['', '', '✔ 3개', '', ''], '(b) when dinner will be ready (간접의문문 어순) / (d) think류 → Why do you think she cried? / (f) where she lives (do/does 빼고 동사에 -s)', cols=5, pts=4,
           body='<div class="gv"><p>(a) Do you know when the teams find out the course?</p><p>(b) I\'m not sure when will dinner be ready.</p><p>(c) When do you think he will arrive?</p><p>(d) Do you think why she cried last night?</p><p>(e) I don\'t know if she will attend the meeting.</p><p>(f) Can you tell me where does she live?</p></div>', g=G))
o, n, a = place(['stranger: a person you know very well', 'tradition: a belief or custom passed down for a long time', 'community: a group of people living in the same area', 'checkpoint: a place where people must stop during a race', 'challenge: something new and difficult that needs effort'],
                ['✔ 틀림 — 낯선 사람 = a person you do not know', '✔ 맞음', '맞음', '맞음', '맞음'], 3)
S.append(Q('다음 중 단어의 영영풀이가 바르지 <u>않은</u> 것은?', o, a, 'stranger = 모르는 사람', n, '7·8과 핵심 어휘 뜻 확인', g=G))
S.append(Q('다음 중 어법상 <u>틀린</u> 문장의 개수는?', CNT(1), 1, '(b)(f) 틀림 → 2개',
           ['', '✔ 2개', '', '', ''], '(b) last year(과거 시점) + 현재완료 ✘ → visited / (f) 동명사 주어 단수 → makes', cols=5, pts=4,
           body='<div class="gv"><p>(a) Have you ever climbed Hallasan?</p><p>(b) I have visited Sydney last year.</p><p>(c) It is fun to enjoy the food with good people.</p><p>(d) Is it okay to borrow your jump rope?</p><p>(e) The bread is so big that it covers her shoulder.</p><p>(f) Baking the bread together make our community stronger.</p></div>', g=G))

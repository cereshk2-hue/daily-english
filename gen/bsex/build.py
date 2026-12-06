# 12/6 발산중2 기말 예상문제 (지난 예상문제 시험지 모양: 지문 묶음 [1~4]…[17~20] 통합, 난이도 그대로) 1·2회 — 서술형 없음, 20문항 × 5점
# 범위: 비상(황종배) 7·8과 본문 + 8과 대화문 + 외부지문 1~4. 본문은 원문 그대로(src.txt 대조), 어법 문항만 일부러 바꾼 곳(BAD) 있음
#  python3 build.py [emit] [pdf]
import json, re, sys, os, html
H = os.path.dirname(os.path.abspath(__file__))
SRC = re.sub(r'\s+', ' ', open(H + '/src.txt', encoding='utf-8').read())
C = '①②③④⑤'
def chk(*ss):
    for s in ss:
        for piece in re.split(r'\s*\(\s*[A-E①-⑤]\s*\)\s*|\s*…\s*', s):
            piece = piece.strip()
            if piece and piece not in SRC: raise SystemExit('NOT IN TEXT: ' + piece[:90])
def mark(text, reps):
    for a, b2 in reps:
        assert text.count(a) == 1, a
        text = text.replace(a, b2)
    return text
U = lambda tag, w: '<u>%s %s</u>' % (tag, w)
BOX = lambda a, b2: '<span class="bx">%s / %s</span>' % (a, b2)

# ───── 원문 ─────
M1 = "Hello, I'm Minchan! Today, my family and I are at my grandmother's house to do gimjang. What is gimjang? It is a Korean cultural tradition to get together and make a lot of kimchi before winter comes."
M2 = "Gimjang is more than making kimchi. It's also about spending time with family. It is always good to get together. Do you also have any special food traditions?"
E1 = "Hi, I'm Emil! We also have this kind of cultural tradition in Azerbaijan. Here's a picture from my aunt's wedding. Do you see the thing on her shoulder? It's a flatbread. It is so big that it covers her shoulder. We believe that putting the bread over the shoulder brings good luck."
E2 = "A flatbread is made only from flour, salt, and water. We eat this bread at every meal, but we make it bigger on special days. So, everyone in the community gets together and helps out. Baking the bread together makes our community stronger."
V1 = "I'm Vivian! Have you heard of hawker centers in Singapore? Hawkers are people who sell food on the street. They formed the hawker centers and these centers have become a huge food community. These centers are so popular that they are always full of people. There are all kinds of food, from Chinese noodles to Malaysian curry to Indonesian satay. My friends and I are from different countries. We all have different food tastes. But at the hawker centers, we can always find something we like. Sometimes, we share the tables with strangers and end up becoming friends. It is fun to enjoy the food with good people. That's why I love this hawker culture."
R1 = "Do you know what the most challenging race in the world is? It is \"The Last Wild Race\"! You should join us in Southern Patagonia, Chile. It is one of the last wild areas on Earth! Every year, many teams from all over the world join the race. For this race, you need not only strength but also teamwork."
R2a = "What Is the Race Like? The race course is more than 500 kilometers long and it changes every year. Do you know when the teams find out the course for the year? Just a day before the race! During the race, each team goes through the wild by doing different activities. They walk on rough ground, ride bikes on tough roads, and row boats on rapid water."
R2b = "The race is not just about sports. The teams also need to take care of nature. They must not make fires or leave trash behind during the race. Everyone should protect the natural environment of Southern Patagonia."
R3 = "What Are the Rules of the Race? To join the event, all teams must follow a few rules. For example, a team of four must have at least one man and one woman. Every member must show that they are healthy. Also, each team must pass some tests that check their skills in using ropes, reading maps, and giving first aid. This is important because the race is very tough, and everyone needs to be ready for the challenges. To finish the race, each team must reach every checkpoint. The first team to finish the race wins."
R4 = "Join Us! Are you ready to experience \"The Last Wild Race\"? Don't miss out on this amazing adventure! This wild journey is not only exciting but also meaningful. Sign up today and enjoy moments that will last a lifetime."
X1 = "Every country has its own unique conversation style. You can compare the different styles to sports. Japanese conversations are like bowling. Each person waits for their turn, just like bowlers. Even if there are long pauses during conversation, others never break in. On the other hand, American conversations are like basketball. When someone hesitates, another person interrupts. It's like when basketball players steal the ball. Italian conversations are like rugby. Just like rugby players, Italians use a lot of hand gestures and interrupt others frequently. Interestingly, Italians tend to take interruptions as a sign of interest in the conversation rather than a lack of thoughtfulness. The next time you talk with foreign friends, remember that they have their ways of \"playing ball\" and try to match them."
X2 = "In the 1960s, going to space was a new venture. It was incredibly dangerous. Many of the young men who wanted to be the first astronauts had families. Besides worrying about training, they were worried about their wives and children. They wanted to make sure if they died, their families would be taken care of. However, insurance companies did not want to give life insurance policies to these astronauts. It was simply too risky. The astronauts decided to use a creative way to get money. They signed thousands of autographs for eager fans. They knew that people liked to collect famous things. They gave the autographs to their friends. On the day of the launch, the friends took them to the post office to have the envelopes stamped with the date. Then, the envelopes were given to the astronauts' families. It was life insurance in the form of autographs. People really wanted their autographs. If the astronauts did not return from the moon, their families could sell them. Thankfully, however, life insurance autographs were not needed. They walked on the moon and came home safely. They probably signed tens of thousands more autographs for free."
X3 = "Every night, we can see the Great Bear and the Little Bear in the north sky. How did the bears end up among the stars? There is a sad story behind these stars. According to a Greek myth, there was a beautiful woman called Callisto whose job was to help the hunting goddess. Callisto was so beautiful that Zeus, the king of the gods, fell in love with her even though he had a wife. From them, Arcas was born. As Arcas grew, the anger of Zeus' wife also grew. One day, she happened to see Callisto in the forest. She thought this was the perfect moment to get back at Callisto for stealing her husband. So she turned Callisto into an ugly bear. Poor Callisto! She became a huge bear. Many years passed. Arcas grew up to be a strong hunter. One day while hunting in the forest, he ran into a huge bear. How happy she was to see her son! But Arcas didn't recognize his mother and got ready to shoot her. At that moment, Zeus happened to see them. To save the woman he loved, Zeus turned Arcas into a bear, too. He placed both of them up in the night sky. If you ever see the Great Bear and the Little Bear in the night sky, remember this sad story and wish them happiness."
X4 = "Wouldn't it be great to be a queen or king? Although many people wish for this, it is not always great. Take the example of Lady Jane Grey, a queen of England for only nine days. During Jane's lifetime, England was not stable. Powerful families fought one another over religion. Jane's great uncle was King Henry VIII. Henry wanted to divorce his first wife. The Catholic religion did not allow this. So Henry rejected the Catholic religion. He made England a Protestant nation. Henry's only son, Edward VI, was raised Protestant. When Henry died, Edward became king. Edward was often sick, and he died at the age of fifteen. In his will, he nominated Jane as his successor. One reason for this was that Mary, his half-sister, was Catholic, while Jane was a Protestant. Jane was named queen instead of Mary. However, Mary had a lot of support from powerful Catholic families. She was able to raise a large army. Jane's supporters left her out of fear. Jane was quickly abandoned in nine days, and Mary was proclaimed queen. At first, Mary did not want to harm Jane. But Jane's father fought against Queen Mary's army. Mary had no choice but to execute Jane and her father. Jane was only seventeen years old."
chk(M1, M2, E1, E2, V1, R1, R2a, R2b, R3, R4, X1, X2, X3, X4)

# 문항: dict(g=묶음 번호, stem, body(문항 고유 보기), opts, ans, core, notes(선지별), point, kind)
def Q(stem, opts, ans, core, notes, point, body='', table=None, cols=1):
    assert len(opts) == 5 and len(set(opts)) == 5 and 0 <= ans < 5 and len(notes) == 5
    return dict(stem=stem, opts=opts, ans=ans, core=core, notes=notes, point=point, body=body, table=table, cols=cols)
def place(opts, notes, pos):  # 정답을 첫째로 쓴 선지를 pos 자리로
    o, n = list(opts), list(notes); a, an = o.pop(0), n.pop(0); o.insert(pos, a); n.insert(pos, an); return o, n, pos
ABC = lambda *x: ''.join('<p class="ab"><span>%s</span><span>A: %s</span><span></span><span>B: %s</span></p>' % (C[i], q, a) for i, (q, a) in enumerate(x))

# ════════ 1회 ════════
S1 = []
# [1~4] 7과 본문 — 단락 순서 + ⓐ~ⓔ
pA = M1
pB = mark(E1, [("It is so big that it", "It is so big " + U('ⓑ', 'which') + " it")])
pC = mark(V1, [("people who sell", "people " + U('ⓓ', 'who') + " sell"), ("end up becoming friends", "end up " + U('ⓔ', 'to become') + " friends")])
pD = mark(M2, [("It's also about spending", "It's also about " + U('ⓐ', 'spend')), ("It is always good to get together.", "<u class=\"ul\">(가) Gimjang is more than making kimchi.</u>" if False else "It is always good to get together.")])
pD = pD.replace("Gimjang is more than making kimchi.", "<u>(가) Gimjang is more than making kimchi.</u>", 1)
pE = mark(E2, [("together makes our", "together " + U('ⓒ', 'make') + " our")])
G1 = dict(head='[1~4] 다음 글을 읽고 물음에 답하시오.', parts=[('(A)', pA), ('(B)', pB), ('(C)', pC), ('(D)', pD), ('(E)', pE)])
o, n, a = place(['(D)-(B)-(E)-(C)', '(B)-(D)-(E)-(C)', '(B)-(E)-(D)-(C)', '(D)-(E)-(B)-(C)', '(C)-(D)-(B)-(E)'],
                ['✔ (A) 김장 소개 → (D) 김장의 의미 + "너희도 특별한 음식 전통 있니?" → (B) 에밀: We also have … → (E) 납작빵 이야기 이어짐 → (C) 비비안', '(A) 끝에 바로 에밀이 답할 수 없음 — 질문(D)이 먼저', '(E) 납작빵 설명이 (D)보다 앞설 수 없음', '(E) A flatbread … 는 (B) It\'s a flatbread 다음', '(A)의 김장 설명 직후 비비안이 끼어들 수 없음'], 0)
S1.append(dict(Q('주어진 글 (A)에 이어질 내용을 순서에 맞게 배열한 것으로 가장 적절한 것은?', o, a, '질문 Do you also have any special food traditions? → We also have this kind … 로 이어지고, A flatbread … 는 It\'s a flatbread 뒤', n, '연결 고리: 질문 → also로 답 / 명사(flatbread) 소개 → 설명', cols=2), g=G1))
S1.append(dict(Q('윗글의 ⓐ~ⓔ 중 어법상 옳은 것은?', ['ⓐ', 'ⓑ', 'ⓒ', 'ⓓ', 'ⓔ'], 3, '사람 선행사(people) + 주격 관계대명사 who ✔',
               ['about은 전치사 → spending', 'so ~ that 구문 → that', '동명사 주어(Baking …)는 단수 → makes', '✔ people who sell', 'end up + -ing → becoming'], 'so 형용사 that / end up -ing / 전치사 + -ing / 동명사 주어 단수', cols=5), g=G1))
o, n, a = place(['Q: Why does Vivian love the hawker culture?|A: Because everyone there has the same food tastes.',
                 'Q: What does Minchan\'s family do at his grandmother\'s house?|A: They do gimjang.',
                 'Q: What is a flatbread made from?|A: It is made only from flour, salt, and water.',
                 'Q: Why do people put the bread over the shoulder at a wedding?|A: Because they believe it brings good luck.',
                 'Q: What are hawkers?|A: They are people who sell food on the street.'],
                ['✔ 불일치 — We all have different food tastes.', '일치', '일치', '일치', '일치'], 4)
S1.append(dict(Q('윗글에 대한 내용과 일치하지 <u>않는</u> 것은?', o, a, '비비안과 친구들은 서로 다른 음식 취향(different food tastes)을 가졌지만 호커 센터에서는 늘 좋아하는 걸 찾는다', n, 'same ↔ different 바꿔치기', table='qa'), g=G1))
o, n, a = place(['김장은 김치를 만드는 일 이상으로 가족과 함께 시간을 보내는 의미가 있다.', '김장은 가족 행사가 더 중요해서 김치는 조금만 만든다.', '김장은 가족이 각자 집에서 김치를 만들어 나누는 일이다.', '김장은 겨울 동안 김치를 아껴 먹는 전통이다.', '김장은 할머니께 김치 만드는 법을 배우는 수업이다.'],
                ['✔ more than making kimchi → It\'s also about spending time with family', '반대 — make a lot of kimchi', '반대 — get together(함께 모여)', '반대 — 겨울이 오기 전에 만드는 것', '글에 없음'], 1)
S1.append(dict(Q('밑줄 친 (가)가 의미하는 바로 가장 알맞은 것은?', o, a, 'more than ~ = ~ 이상의 것, 바로 뒤 문장이 그 내용(가족과 함께 보내는 시간)', n, 'more than making kimchi ⇒ 김치 만들기 + 가족과의 시간', table='ko'), g=G1))
# [5~8] 8과 본문
r2 = R2a.replace("Just a day before the race! ", "Just a day before the race! ( A ) ").replace("by doing different activities. ", "by doing different activities. ( B ) ").replace("rapid water.", "rapid water. ( C )")
r2b = R2b.replace("The race is not just about sports. ", "").replace("take care of nature. ", "take care of nature. ( D ) ").replace("during the race. ", "during the race. ( E ) ")
r3 = R3.replace("each team must reach every checkpoint.", "each team must <span class=\"blank\"></span>.")
G2 = dict(head='[5~8] 다음 글을 읽고 물음에 답하시오.', parts=[('', R1), ('', r2 + ' ' + r2b), ('', r3), ('', R4)])
S1.append(dict(Q('글의 흐름으로 보아 (A)~(E) 중 아래 문장이 들어갈 위치로 가장 알맞은 곳은?', ['( A )', '( B )', '( C )', '( D )', '( E )'], 2, '"경주는 운동만의 것이 아니다" → 바로 뒤 The teams also need to take care of nature(also = 운동 말고 또)',
               ['코스 발표 이야기 중간', '활동 소개 바로 앞 — 활동 나열이 먼저', '✔ 운동(걷기·자전거·보트) 나열 뒤, also 자연 보호 앞', 'also 문장 뒤라 순서가 뒤집힘', '규칙 설명 중간'], 'not just about sports … also → 운동 다음, also 앞', body='<div class="gv">The race is not just about sports.</div>', cols=5), g=G2))
o, n, a = place(['reach every checkpoint', 'win every sport in the race', 'make a fire every night', 'change the course every year', 'pass the tests after the race'],
                ['✔ 원문 To finish the race, each team must reach every checkpoint.', '글에 없음', '반대 — must not make fires', '대상 다름 — 코스는 대회가 해마다 바꿈', '반대 — 시험은 참가하려고(To join) 미리 봄'], 3)
S1.append(dict(Q('윗글의 빈칸에 들어갈 말로 가장 알맞은 것은?', o, a, '경주를 끝내려면(To finish) 모든 체크포인트에 도착해야 하고, 가장 먼저 끝낸 팀이 우승', n, 'To join(참가 조건: 시험) ↔ To finish(완주 조건: 체크포인트)'), g=G2))
o, n, a = place(['The Most Challenging and Meaningful Race on Earth', 'Rules for Protecting Nature in Patagonia', 'How Teams Find Out the Race Course', 'Tests That Every Race Leader Must Take', 'A Sports Race Where Only Strength Matters'],
                ['✔ most challenging + exciting but also meaningful', '부분 — 자연 보호는 한 단락', '부분 — 코스 발표는 한 문장', '글에 없음 — 리더가 아니라 팀 전체', '반대 — not only strength but also teamwork'], 4)
S1.append(dict(Q('윗글의 제목으로 가장 알맞은 것은?', o, a, '세계에서 가장 힘든 경주 + 신나면서도 의미 있는 여정 → 참가 권유', n, '처음(most challenging)과 끝(not only exciting but also meaningful)을 함께 담은 제목'), g=G2))
o, n, a = place(['4인 팀에는 적어도 남자 한 명과 여자 한 명이 있어야 한다.', '경주 코스는 해마다 똑같다.', '팀들은 경주 일주일 전에 코스를 알게 된다.', '밧줄 사용·지도 읽기·응급처치 시험은 경주가 끝난 뒤에 본다.', '가장 많은 종류의 활동을 해낸 팀이 우승한다.'],
                ['✔ at least one man and one woman', '반대 — changes every year', '반대 — Just a day before', '반대 — 참가하려면 먼저 통과', '반대 — 가장 먼저 끝낸 팀'], 0)
S1.append(dict(Q('윗글의 내용과 일치하는 것은?', o, a, '팀 구성 규칙: 4인 팀, 남녀 각각 최소 한 명', n, 'at least = 적어도 / a day before = 하루 전', table='ko'), g=G2))
# [9~10] 외부지문 1
x1 = X1.replace("others never break in", "others never (A) " + BOX('break in', 'wait')).replace("When someone hesitates", "When someone (B) " + BOX('hesitates', 'finishes')).replace("a sign of interest", "a sign of (C) " + BOX('interest', 'rudeness')).replace("It's like when basketball players steal the ball.", "It's like when basketball players <u>steal the ball</u>.")
G3 = dict(head='[9~10] 다음 글을 읽고 물음에 답하시오.', parts=[('', x1)])
o, n, a = place(['상대가 머뭇거리는 틈에 말할 차례를 가로채는 것', '공을 빼앗아 경기에서 이기는 것', '상대의 말이 끝날 때까지 기다리는 것', '손짓을 많이 써서 말하는 것', '대화 주제를 절대 바꾸지 않는 것'],
                ['✔ When someone hesitates, another person interrupts', '비유를 글자 그대로 읽은 함정', '반대 — 그건 일본(볼링)', '대상 다름 — 이탈리아(럭비)', '글에 없음'], 3)
S1.append(dict(Q('밑줄 친 steal the ball이 의미하는 것으로 가장 알맞은 것은?', o, a, '농구에서 공을 가로채듯, 미국인은 누가 머뭇거리면 끼어들어 말한다', n, '비유(스포츠) → 대화 행동으로 바꿔 읽기', table='ko'), g=G3))
o, n, a = place(['break in – hesitates – interest', 'wait – hesitates – interest', 'break in – finishes – rudeness', 'wait – finishes – interest', 'break in – hesitates – rudeness'],
                ['✔', '(A) 일본: 긴 침묵에도 끼어들지 않음 → break in', '(B) 머뭇거릴 때 끼어듦 / (C) rather than a lack of thoughtfulness와 대조 → interest', '(A)(B) 모두 틀림', '(C) rudeness = lack of thoughtfulness와 같은 말 → rather than과 안 맞음'], 4)
S1.append(dict(Q('윗글의 (A), (B), (C)의 각 네모 안에서 문맥에 맞는 낱말로 가장 적절한 것은? <span class="s">(순서대로 (A) – (B) – (C))</span>', o, a, '볼링(차례 기다림) – 농구(머뭇거리면 끼어듦) – 럭비(끼어듦을 관심의 표시로)', n, 'A rather than B: A와 B는 반대 → interest ↔ lack of thoughtfulness'), g=G3))
# [11~12] 외부지문 2
G4 = dict(head='[11~12] 다음 글을 읽고 물음에 답하시오.', parts=[('', X2)])
o, n, a = place(['insure – autographs', 'train – autographs', 'insure – savings', 'pay – photographs', 'train – savings'],
                ['✔ 보험사가 보험 들어 주기를 거절 → 사인을 생명 보험처럼', '(A) 훈련 거절 이야기 아님', '(B) 저축 아님 — 사인', '(A)(B) 모두 다름', '(A)(B) 모두 다름'], 0)
S1.append(dict(Q('윗글의 내용을 요약할 때, 빈칸 (A), (B)에 들어갈 말로 가장 알맞은 것은?', o, a, '보험사가 거절 → 우주비행사들은 사인을 남겨 가족의 생명 보험으로 삼음', n, 'did not want to give life insurance policies → refused to insure',
               body='<div class="gv">Because insurance companies refused to <span class="sb">(A)</span> them, the astronauts used their <span class="sb">(B)</span> as a kind of life insurance for their families.</div>'), g=G4))
o, n, a = place(['The astronauts sold their autographs to fans before the launch.', 'Going to space in the 1960s was very dangerous.', 'Insurance companies thought insuring the astronauts was too risky.', 'The envelopes were stamped with the date of the launch.', 'The astronauts came home safely from the moon.'],
                ['✔ 불일치 — 판 게 아니라 친구에게 줌, 못 돌아오면 가족이 팔 수 있었음', '일치 — incredibly dangerous', '일치 — too risky', '일치', '일치'], 1)
S1.append(dict(Q('윗글의 내용과 일치하지 <u>않는</u> 것은?', o, a, '사인은 친구 → 우체국 날짜 도장 → 가족에게 전달, 실제로 팔 필요는 없었다', n, 'signed / gave / could sell — 동사를 정확히'), g=G4))
# [13~14] 외부지문 3
x3 = X3.replace("even though he had a wife", "<span class=\"sb\">(A)</span> he had a wife").replace("But Arcas didn't", "<span class=\"sb\">(B)</span> Arcas didn't")
G5 = dict(head='[13~14] 다음 글을 읽고 물음에 답하시오.', parts=[('', x3)])
o, n, a = place(['even though – But', 'because – So', 'even though – So', 'because – But', 'so that – And'],
                ['✔ 아내가 있었는데도(양보) / 기뻐했지만 알아보지 못함(대조)', '(A) 아내가 있어서 사랑에 빠진 게 아님', '(B) 반가워했는데 → 쏘려 함: 대조', '(A) 이유 아님', '둘 다 흐름과 다름'], 4)
S1.append(dict(Q('윗글의 빈칸 (A), (B)에 들어갈 말로 가장 알맞은 것은?', o, a, '(A) 아내가 있었음에도 / (B) 아들을 보고 기뻤지만 아들은 알아보지 못함', n, '양보(even though) · 대조(But)'), g=G5))
o, n, a = place(['칼리스토는 사냥의 여신을 돕는 일을 했다.', '제우스가 칼리스토를 추한 곰으로 바꾸었다.', '아르카스는 곰이 어머니라는 것을 알아보았다.', '제우스의 아내가 아르카스를 곰으로 바꾸었다.', '큰곰자리와 작은곰자리는 남쪽 하늘에서 볼 수 있다.'],
                ['✔ whose job was to help the hunting goddess', '대상 다름 — 제우스의 아내', '반대 — didn\'t recognize', '대상 다름 — 제우스', '반대 — north sky'], 2)
S1.append(dict(Q('윗글의 내용과 일치하는 것은?', o, a, '칼리스토 → 아내가 곰으로 / 아르카스 → 제우스가 곰으로', n, '누가 누구를 바꿨는지(주어) 확인', table='ko'), g=G5))
# [15~16] 외부지문 4
x4 = mark(X4, [("wish for this", U('ⓐ', 'wish for') + " this"), ("Henry wanted to divorce", "Henry wanted " + U('ⓑ', 'divorcing')), ("was raised Protestant", U('ⓒ', 'was raised') + " Protestant"), ("no choice but to execute", "no choice but " + U('ⓔ', 'to execute')), ("Mary was proclaimed queen", "Mary " + U('ⓓ', 'was proclaimed') + " queen")])
G6 = dict(head='[15~16] 다음 글을 읽고 물음에 답하시오.', parts=[('', x4)])
o, n, a = place(['A Short and Sad Reign: The Nine-Day Queen', 'Why Edward VI Named Jane His Successor', 'The Fight Between Catholics and Protestants', 'How Mary Raised a Large Army', 'A Brave Queen Who Saved England'],
                ['✔ 9일 만에 버려지고 처형된 제인', '부분 — 이유 한 가지일 뿐', '부분 — 배경', '부분', '반대 — 9일 만에 버림받음'], 3)
S1.append(dict(Q('윗글의 제목으로 가장 알맞은 것은?', o, a, '왕이 되는 게 늘 좋은 건 아니다 → 9일 여왕 제인의 짧고 슬픈 이야기', n, '예시(Take the example of …)가 글의 중심'), g=G6))
S1.append(dict(Q('윗글의 ⓐ~ⓔ 중 어법상 <u>틀린</u> 것은?', ['ⓐ', 'ⓑ', 'ⓒ', 'ⓓ', 'ⓔ'], 1, 'want는 to부정사를 목적어로 → wanted to divorce',
               ['wish for ✔', '✔ 틀림 → to divorce', '길러졌다 → 수동 was raised ✔', '선포되었다 → 수동 ✔', 'have no choice but to + 동사원형 ✔'], 'want to V / have no choice but to V / 수동태', cols=5), g=G6))
# [17~20] 통합
G7 = dict(head='', parts=[])
o, n, a = place(['what – that – at – to', 'what – which – at – for', 'that – that – on – to', 'that – which – on – for', 'what – that – on – for'],
                ['✔', '(B) so ~ that / (D) forget to', '(A) 간접의문문 의문사 what / (C) get back at', '모두 다름', '(C)(D) 다름'], 0)
S1.append(dict(Q('(A)~(D)에 들어갈 알맞은 말로 짝지어진 것은? <span class="s">(순서대로)</span>', o, a, '간접의문문 what / so ~ that / get back at(~에게 복수하다) / forget to V', n, '교과서 문장 그대로 외우기',
               body='<div class="gv"><p>Do you know <span class="sb">(A)</span> the most challenging race in the world is?</p><p>Callisto was so beautiful <span class="sb">(B)</span> Zeus, the king of the gods, fell in love with her.</p><p>She thought this was the perfect moment to get back <span class="sb">(C)</span> Callisto for stealing her husband.</p><p>Don\'t forget <span class="sb">(D)</span> put on sunscreen when you ski.</p></div>'), g=G7))
S1.append(dict(Q('다음 중 어법상 옳은 문장의 개수는?', ['1개', '2개', '3개', '4개', '5개'], 2, '(a)(b)(d) 옳음',
               ['', '', '✔ 3개', '', ''], '(c) 간접의문문 어순 when the teams find / (e) not only A but also B 병렬 → meaningful', cols=5,
               body='<div class="gv"><p>(a) It is a Korean cultural tradition to get together and make a lot of kimchi.</p><p>(b) These centers are so popular that they are always full of people.</p><p>(c) Do you know when do the teams find out the course?</p><p>(d) Have you heard of hawker centers in Singapore?</p><p>(e) This wild journey is not only exciting but also meaningfully.</p></div>'), g=G7))
o, n, a = place(['Each team must pass some tests <u>that</u> check their skills.', 'Every member must show <u>that</u> they are healthy.', 'They knew <u>that</u> people liked to collect famous things.', 'We believe <u>that</u> putting the bread over the shoulder brings good luck.', 'Remember <u>that</u> they have their ways of "playing ball."'],
                ['✔ 주격 관계대명사(tests를 꾸밈)', '명사절 접속사(show의 목적어)', '명사절 접속사', '명사절 접속사', '명사절 접속사'], 1)
S1.append(dict(Q('다음 밑줄 친 부분 중 쓰임이 나머지 넷과 <u>다른</u> 것은?', o, a, '①~⑤ 중 하나만 앞 명사를 꾸미는 관계대명사, 나머지는 동사의 목적어절을 이끄는 접속사', n, 'that 뒤가 완전한 문장 → 접속사 / 주어가 빠짐 → 관계대명사'), g=G7))
o, n, a = place(['(a), (c), (e)', '(a), (b)', '(b), (d)', '(c), (d), (e)', '(a), (c), (d), (e)'],
                ['✔', '(b) 틀림', '둘 다 틀림', '(d) 틀림', '(d) 틀림'], 2)
S1.append(dict(Q('7·8과 본문과 외부지문의 내용과 일치하는 것만을 있는 대로 고른 것은?', o, a, '(a)(c)(e) 일치', n, '(b) 중국 국수·말레이시아 카레·인도네시아 사테 등 여러 나라 / (d) 손짓을 많이 씀', cols=3,
               body='<div class="gk"><p>(a) 에밀의 공동체는 특별한 날에 빵을 더 크게 만든다.</p><p>(b) 호커 센터에서는 한 나라의 음식만 판다.</p><p>(c) 경주 중에는 불을 피우거나 쓰레기를 남기면 안 된다.</p><p>(d) 이탈리아 사람들은 대화 중 손짓을 거의 쓰지 않는다.</p><p>(e) 메리는 처음에는 제인을 해치고 싶어 하지 않았다.</p></div>'), g=G7))

# ════════ 2회 (심화) ════════
S2 = []
e1 = E1.replace("Hi, I'm Emil! ", "").replace("in Azerbaijan. ", "in Azerbaijan. ( ① ) ").replace("It's a flatbread. ", "It's a flatbread. ( ② ) ").replace("brings good luck.", "brings good luck. ( ③ )")
e2 = E2.replace(" Baking the bread together makes our community stronger.", "").replace("salt, and water. ", "salt, and water. ( ④ ) ").replace("helps out.", "helps out. ( ⑤ )")
v1 = V1.replace("and end up becoming friends", "and <span class=\"blank\"></span>")
H1 = dict(head='[1~3] 다음 글을 읽고 물음에 답하시오.', parts=[('', "Hi, I'm Emil! " + e1 + ' ' + e2), ('', v1)])
S2.append(dict(Q('글의 흐름으로 보아, ①~⑤ 중 다음 문장이 들어갈 위치로 가장 알맞은 곳은?', C[:5] and list(C), 4, '모두 모여 돕는다(gets together and helps out) → 함께 빵을 굽는 것이 공동체를 더 강하게',
               ['아직 빵 이야기 전', '빵 크기·행운 설명 전', '결혼식 행운 이야기', '재료 설명 직후 — 함께 굽는 이야기가 아직 없음', '✔ 모두 모여 돕는다 → 함께 굽기가 공동체를 강하게'], 'Baking the bread together ← everyone … gets together and helps out', body='<div class="gv">Baking the bread together makes our community stronger.</div>', cols=5), g=H1))
o, n, a = place(['end up becoming friends', 'learn how to cook their food', 'end up arguing about the best dish', 'teach them about the history of Singapore', 'find out that we all have the same tastes'],
                ['✔ 다음 문장 It is fun to enjoy the food with good people', '글에 없음', '반대 — good people과 즐거움', '글에 없음', '반대 — different food tastes'], 0)
S2.append(dict(Q('윗글의 빈칸에 들어갈 말로 가장 알맞은 것은?', o, a, '낯선 사람과 테이블을 함께 쓰다가 친구가 된다 → 좋은 사람들과 즐기는 게 재미있다', n, '빈칸 뒤 문장(good people)이 단서'), g=H1))
o, n, a = place(['Food brings people together and builds a community.', 'Each culture should keep its food traditions to itself.', 'Special food should be eaten only on special days.', 'Trying new food is the best way to stay healthy.', 'Big families need more food than small ones.'],
                ['✔ 함께 빵 굽기 → 공동체 강화 / 호커 센터 → 낯선 사람과 친구', '반대 — 서로 나눔', '반대 — 납작빵은 every meal', '글에 없음', '글에 없음'], 1)
S2.append(dict(Q('윗글의 두 사람이 공통으로 말하려는 것으로 가장 알맞은 것은?', o, a, '음식이 사람을 모으고 공동체를 만든다', n, 'community / get together / friends → 공통 주제'), g=H1))
pB2 = mark(R2a, [("Do you know when the teams", "Do you know when " + U('ⓐ', 'do the teams')), ("by doing different", "by " + U('ⓑ', 'doing') + " different")])
pB2 = pB2.replace(U('ⓐ', 'do the teams') + " find", U('ⓐ', 'do the teams find'))
R3a, R3b = R3.split(" Also, ")
R3b = "Also, " + R3b
pD2 = mark(R2b, [("or leave trash", "or " + U('ⓒ', 'leave') + " trash"), ("The race is not just about sports.", "<u>(가) The race is not just about sports.</u>")])
pA2 = R3a
pC3 = mark(R3b, [("tests that check their", "tests that " + U('ⓓ', 'checks') + " their")])
pC2 = mark(R4, [("but also meaningful", "but also " + U('ⓔ', 'meaningful'))])
H2 = dict(head='[4~6] 다음 글을 읽고 물음에 답하시오.', parts=[('', R1 + ' ' + pB2), ('(A)', pA2), ('(B)', pD2), ('(C)', pC3), ('(D)', pC2)])
o, n, a = place(['(B)-(A)-(C)-(D)', '(A)-(C)-(D)-(B)', '(B)-(C)-(A)-(D)', '(C)-(A)-(B)-(D)', '(B)-(A)-(D)-(C)'],
                ['✔ 운동(걷기·자전거·보트) → (B) 운동만이 아님, 자연 보호 → (A) 규칙 소제목 + 규칙들 → (C) Also, 규칙 이어짐 → (D) 참가 권유', '(B)가 참가 권유(D) 뒤에 올 수 없음', '(C)의 Also는 규칙(A) 다음', '(C) Also로 글을 시작할 수 없음', '(C) 규칙이 참가 권유(D) 뒤에 올 수 없음'], 3)
S2.append(dict(Q('주어진 글 다음에 이어질 글의 순서로 가장 알맞은 것은?', o, a, '주어진 글 끝 운동 나열 → (B) not just about sports → (A) What Are the Rules? → (C) Also, … → (D) Join Us!', n, 'not just about sports ← 운동 나열 / Also ← 앞 규칙 / Join Us! = 마무리', cols=2), g=H2))
o, n, a = place(['ⓑ, ⓒ, ⓔ', 'ⓐ, ⓑ', 'ⓑ, ⓓ', 'ⓐ, ⓒ, ⓔ', 'ⓒ, ⓓ, ⓔ'],
                ['✔', 'ⓐ 틀림', 'ⓓ 틀림', 'ⓐ 틀림', 'ⓓ 틀림'], 2)
S2.append(dict(Q('윗글의 ⓐ~ⓔ 중 어법상 옳은 것만을 있는 대로 고른 것은?', o, a, 'ⓑ by + -ing ✔ ⓒ must not make or leave(병렬) ✔ ⓔ not only exciting but also meaningful ✔ (ⓐⓑ는 주어진 글, ⓒ (B), ⓓ (C), ⓔ (D))',
               n, 'ⓐ 간접의문문 어순 → when the teams find / ⓓ 선행사 tests(복수) → check', cols=3), g=H2))
o, n, a = place(['경주에서는 운동 실력뿐 아니라 자연을 지키는 일도 중요하다.', '경주의 순위는 운동보다 자연 보호 점수로 정해진다.', '경주에는 운동 실력이 전혀 필요하지 않다.', '경주의 진짜 목적은 관광객을 모으는 것이다.', '참가자들은 운동 대신 자연을 연구하는 활동을 한다.'],
                ['✔ 뒤 문장 The teams also need to take care of nature', '글에 없음 — 우승은 가장 먼저 끝낸 팀', '반대 — 걷기·자전거·보트', '글에 없음', '반대 — 운동도 함'], 0)
S2.append(dict(Q('밑줄 친 (가)가 의미하는 바로 가장 알맞은 것은?', o, a, 'not just A → A만이 아니라 (also) B도', n, 'not just about sports ⇒ 운동 + 자연 보호', table='ko'), g=H2))
x1b = X1.replace("like bowling. ", "like bowling. ( ① ) ").replace("never break in. ", "never break in. ( ② ) ").replace("steal the ball. ", "steal the ball. ( ③ ) ").replace(" Interestingly, Italians tend to take interruptions as a sign of interest in the conversation rather than a lack of thoughtfulness.", "").replace("interrupt others frequently. ", "interrupt others frequently. ( ④ ) ").replace("try to match them.", "try to match them. ( ⑤ )")
H3 = dict(head='[7~8] 다음 글을 읽고 물음에 답하시오.', parts=[('', x1b)])
o, n, a = place(['sport – match', 'sport – ignore', 'sport – change', 'meal – match', 'meal – change'],
                ['✔ compare … to sports / try to match them', '(B) 반대', '(B) 바꾸게 하라는 게 아니라 맞추라는 것', '(A) 음식 비유 아님', '둘 다 다름'], 1)
S2.append(dict(Q('윗글의 내용을 한 문장으로 요약할 때, 빈칸 (A), (B)에 들어갈 말로 가장 알맞은 것은?', o, a, '나라마다 대화 방식이 스포츠처럼 다르니 상대의 방식에 맞춰라', n, 'match = 맞추다',
               body='<div class="gv">Each country has its own conversation style, like a <span class="sb">(A)</span>, so we should try to <span class="sb">(B)</span> the style of the people we talk with.</div>'), g=H3))
S2.append(dict(Q('글의 흐름으로 보아, ①~⑤ 중 다음 문장이 들어갈 위치로 가장 알맞은 곳은?', list(C), 3, '이탈리아인이 자주 끼어든다 → 흥미롭게도 그 끼어듦을 관심의 표시로 여긴다',
               ['일본 이야기 시작', '일본 → 미국 사이', '미국 이야기 끝', '✔ interrupt others frequently 바로 뒤 interruptions', '마무리 문장 뒤'], 'interrupt → interruptions (같은 말 이어받기)', body='<div class="gv">Interestingly, Italians tend to take interruptions as a sign of interest in the conversation rather than a lack of thoughtfulness.</div>', cols=5), g=H3))
x2 = mark(X2, [("training, they were worried", "training, " + U('ⓐ', 'they') + " were worried"), ("They wanted to make sure", U('ⓑ', 'They') + " wanted to make sure"), ("They signed thousands", U('ⓒ', 'They') + " signed thousands"), ("They knew that people", U('ⓓ', 'They') + " knew that people"), ("the friends took them", "the friends took " + U('ⓔ', 'them'))])
x2 = mark(x2, [("Besides worrying", "① Besides worrying"), ("However, insurance", "② However, insurance"), ("The astronauts decided", "③ Today, many companies sell space travel tickets to rich people. The astronauts decided"), ("Then, the envelopes", "④ Then, the envelopes"), ("Thankfully, however", "⑤ Thankfully, however")])
H4 = dict(head='[9~10] 다음 글을 읽고 물음에 답하시오.', parts=[('', x2)])
S2.append(dict(Q('윗글의 밑줄 친 ⓐ~ⓔ 중 가리키는 대상이 나머지 넷과 <u>다른</u> 것은?', ['ⓐ', 'ⓑ', 'ⓒ', 'ⓓ', 'ⓔ'], 4, 'ⓐ~ⓓ = 우주비행사들, ⓔ them = 사인(autographs)',
               ['우주비행사', '우주비행사', '우주비행사', '우주비행사', '✔ 친구들이 우체국에 가져간 것 = 사인'], '대명사는 바로 앞 문장의 복수 명사부터', cols=5), g=H4))
S2.append(dict(Q('윗글의 ①~⑤ 중 전체 흐름과 관계<u>없는</u> 문장은?', list(C), 2, '1960년대 우주비행사의 사인 보험 이야기 중간에 오늘날 우주여행 티켓 판매 이야기',
               ['', '', '✔ 오늘날 우주여행 판매 — 흐름과 무관', '', ''], '시대(1960s)와 중심 소재(사인 보험) 확인', cols=5), g=H4))
H5 = dict(head='[11~12] 다음 글을 읽고 물음에 답하시오.', parts=[('', X3)])
o, n, a = place(['jealousy – save', 'kindness – save', 'jealousy – punish', 'fear – find', 'kindness – punish'],
                ['✔ 남편을 빼앗았다는 분노(질투) / 사랑하는 여인을 구하려고', '(A) 친절 아님', '(B) 벌주려는 게 아니라 구하려고(To save)', '둘 다 다름', '둘 다 다름'], 0)
S2.append(dict(Q('윗글의 내용을 요약할 때, 빈칸 (A), (B)에 들어갈 말로 가장 알맞은 것은?', o, a, '아내의 질투 → 칼리스토가 곰 / 제우스는 칼리스토를 구하려 아르카스도 곰으로', n, 'get back at … for stealing her husband = 질투·복수 / To save = 구하려고',
               body='<div class="gv"><span class="sb">(A)</span> made Zeus\' wife turn Callisto into a bear, and Zeus turned Arcas into a bear to <span class="sb">(B)</span> Callisto.</div>'), g=H5))
o, n, a = place(['Callisto was turned into a bear because she stole the hunting goddess\'s bow.', 'Zeus\' wife was angry because Zeus loved another woman.', 'Callisto recognized her son in the forest.', 'Arcas did not know that the bear was his mother.', 'Zeus wanted to protect Callisto from her son.'],
                ['✔ 옳지 않음 — 활을 훔친 게 아니라 아내가 남편을 빼앗았다고 생각해서', '추론 가능 — stealing her husband', '추론 가능 — How happy she was to see her son!', '추론 가능 — didn\'t recognize', '추론 가능 — To save the woman he loved'], 3)
S2.append(dict(Q('윗글을 바탕으로 추론한 내용으로 옳지 <u>않은</u> 것은?', o, a, '칼리스토가 곰이 된 이유 = 제우스 아내의 복수', n, 'stealing her husband(남편) ↔ stole the bow(활) 바꿔치기'), g=H5))
x4b = mark(X4, [("Wouldn't it be great to be", "Wouldn't it be great " + U('ⓐ', 'to be')), ("for only nine days", U('ⓑ', 'during') + " only nine days"), ("was raised Protestant", U('ⓒ', 'raised') + " Protestant"), ("for this was that Mary", "for this was " + U('ⓓ', 'that') + " Mary"), ("left her out of fear", "left her " + U('ⓔ', 'out of') + " fear")])
H6 = dict(head='[13~14] 다음 글을 읽고 물음에 답하시오.', parts=[('', x4b)])
o, n, a = place(['ⓑ, ⓒ', 'ⓐ, ⓑ', 'ⓒ, ⓓ', 'ⓓ, ⓔ', 'ⓐ, ⓔ'],
                ['✔', 'ⓐ 가주어 it … to be ✔', 'ⓓ 보어절 that ✔', '둘 다 옳음', '둘 다 옳음'], 1)
S2.append(dict(Q('윗글의 ⓐ~ⓔ 중 어법상 <u>틀린</u> 것끼리 짝지어진 것은?', o, a, 'ⓑ 기간(숫자) → for only nine days / ⓒ 길러진 것 → was raised', n, 'for + 기간 숫자 · during + 특정 기간 명사 / 수동태 be + p.p.', cols=5), g=H6))
o, n, a = place(['Jane became queen because Mary was too young.', 'England was not stable during Jane\'s lifetime.', 'Henry VIII rejected the Catholic religion to divorce his wife.', 'Jane\'s supporters left her because they were afraid.', 'One reason Edward chose Jane was that she was a Protestant.'],
                ['✔ 불일치 — 이유는 메리가 가톨릭, 제인이 개신교였기 때문', '일치', '일치', '일치 — out of fear', '일치'], 4)
S2.append(dict(Q('윗글의 내용과 일치하지 <u>않는</u> 것은?', o, a, '에드워드가 제인을 후계자로 정한 이유 = 종교(메리 가톨릭 ↔ 제인 개신교)', n, 'One reason for this was that … → 이유 문장 찾기'), g=H6))
H7 = dict(head='', parts=[])
o, n, a = place(['proclaim : to keep something secret', 'execute : to kill someone as a legal punishment', 'nominate : to officially suggest someone for a job or position', 'successor : a person who takes a position after someone else', 'stable : not likely to change or fail'],
                ['✔ 틀림 — proclaim = 공식적으로 선언하다(to announce publicly)', '맞음', '맞음', '맞음', '맞음'], 0)
S2.append(dict(Q('다음 단어와 영영 풀이의 연결이 바르지 <u>않은</u> 것은?', o, a, 'Mary was proclaimed queen = 여왕으로 선포되었다', n, '본문 속 뜻으로 확인'), g=H7))
S2.append(dict(Q('다음 중 어법상 옳은 문장의 개수는?', ['2개', '3개', '4개', '5개', '6개'], 2, '(a)(d)(e)(f) 옳음',
               ['', '', '✔ 4개', '', ''], '(b) 간접의문문 어순 → when the tennis match starts / (c) 동명사 주어 단수 → makes', cols=5,
               body='<div class="gv"><p>(a) It is so big that it covers her shoulder.</p><p>(b) Do you know when does the tennis match start?</p><p>(c) Baking the bread together make our community stronger.</p><p>(d) Have you watched his show before?</p><p>(e) I brought some sandwiches. Would you like some?</p><p>(f) Callisto was so beautiful that Zeus fell in love with her.</p></div>'), g=H7))
o, n, a = place(['Working together helps people achieve goals and grow stronger.', 'Strong people do not need help from others.', 'People should follow traditions without asking why.', 'The hardest challenge is always the most meaningful.', 'Good luck is more important than hard work.'],
                ['✔ 팀워크가 필요한 경주 + 함께 빵 굽기가 공동체를 강하게', '반대 — teamwork', '글에 없음', '글에 없음(과장)', '글에 없음'], 3)
S2.append(dict(Q('The Last Wild Race(8과)와 에밀의 이야기(7과)에서 공통으로 얻을 수 있는 교훈으로 가장 알맞은 것은?', o, a, 'not only strength but also teamwork / Baking the bread together makes our community stronger', n, '두 글의 공통 단어: together · team'), g=H7))
S2.append(dict(Q('밑줄 친 부분이 가리키는 것이 바르게 연결된 것은?', [
    '"I\'ve made a creamy <u>one</u>." → 스파게티', '"You can use <u>it</u>, but don\'t forget to turn off the lights." → 음악실', '"I\'ll put <u>them</u> in the refrigerator." → 김밥', '"I forgot to bring <u>mine</u>." → 체육복', '"He placed both of <u>them</u> up in the night sky." → 제우스와 그의 아내'], 1,
    'Can my friends and I use the music room …? → You can use it(음악실)', ['떡볶이(tteokbokki)', '✔ 음악실', '핫도그(hot dogs)', '줄넘기(jump rope)', '칼리스토와 아르카스'], '대명사는 앞 대화·문장의 명사 찾기', table='ko'), g=H7))
o, n, a = place(['at', 'on', 'for', 'with', 'in'], ['✔ at the sports center / at 2 p.m. / at the Rabbit House / at the shop', '', '', '', ''], 4)
S2.append(dict(Q('다음 빈칸에 공통으로 들어갈 말로 알맞은 것은?', o, a, 'at = 장소의 한 지점 · 시각', n, '본문 전치사 덩어리째 외우기', cols=5,
               body='<div class="gv"><p>• There is a tennis match this Friday <span class="sb2"></span> the sports center.</p><p>• It starts <span class="sb2"></span> 2 p.m.</p><p>• You can feed the rabbits <span class="sb2"></span> the Rabbit House.</p><p>• You can buy their food <span class="sb2"></span> the shop in the Rabbit House.</p></div>'), g=H7))
o, n, a = place(['(a), (b), (d), (f)', '(a), (b), (c)', '(a), (d), (e)', '(b), (c), (f)', '(a), (c), (d), (e)'], ['✔', '(c) 틀림', '(e) 틀림', '(c) 틀림', '(c)(e) 틀림'], 2)
S2.append(dict(Q('7·8과 본문·대화문과 외부지문의 내용과 일치하는 것만을 있는 대로 고른 것은?', o, a, '(a)(b)(d)(f) 일치', n, '(c) 하루 전(Just a day before) / (e) 사인은 친구에게 주었고 판 적 없음', cols=2,
               body='<div class="gk"><p>(a) 민찬이네 가족은 할머니 댁에서 김장을 한다.</p><p>(b) 에밀의 나라 납작빵은 밀가루·소금·물로만 만든다.</p><p>(c) 경주 코스는 경주 일주일 전에 발표된다.</p><p>(d) 미국인들은 상대가 머뭇거리면 말을 끊고 들어온다.</p><p>(e) 우주비행사들은 보험사에 사인을 팔아 돈을 마련했다.</p><p>(f) 제인은 열일곱 살에 처형되었다.</p></div>'), g=H7))

SETS = [('bsex-1', '1회', S1, [0, 3, 4, 1, 2, 3, 4, 0, 3, 4, 0, 1, 4, 2, 3, 1, 0, 2, 1, 2]),
        ('bsex-2', '2회 · 심화', S2, [4, 0, 1, 3, 2, 0, 1, 3, 4, 2, 0, 3, 1, 4, 0, 2, 3, 1, 4, 2])]
for sid, nm, S, plan in SETS:
    assert len(S) == 20, (sid, len(S))
    key = [x['ans'] for x in S]
    assert key == plan, (sid, key, plan)
    assert all(key.count(j) == 4 for j in range(5)) and all(key[i] != key[i + 1] for i in range(19)), (sid, key)
    for x in S:
        if x['body']: chk(*[p for p in re.findall(r'<p>(?:\([a-f]\) )?([^<]*?)</p>', x['body']) if False])
    print(sid, ''.join(C[k] for k in key))

TITLE = {'bsex-1': '족보 OMR · 발산중 2학년 2학기 2차(기말) 예상문제 1회 · 지난 예상문제 시험지 모양 (선택형 20 · 서술형 없음) · 비상(황종배) 7·8과 본문·대화 + 외부지문 1~4',
         'bsex-2': '족보 OMR · 발산중 2학년 2학기 2차(기말) 예상문제 2회 심화 · 지난 예상문제 시험지 모양 (선택형 20 · 서술형 없음) · 비상(황종배) 7·8과 본문·대화 + 외부지문 1~4'}
SHORT = {'bsex-1': '기말 예상문제 1회 (시험지 모양)', 'bsex-2': '기말 예상문제 2회 심화 (시험지 모양)'}
def ex_of(x):
    return '핵심 ▶ %s\n선지별 ▶\n%s\n포인트 ▶ %s' % (re.sub('<[^>]+>', '', x['core']), '\n'.join('%s %s' % (C[i], v) for i, v in enumerate(x['notes']) if v), x['point'])
def test_of(sid, S):
    return {'id': sid, 'kind': 'exam', 'retry': 1, 'title': TITLE[sid], 'short': SHORT[sid], 'school': '발산중 2학년', 'minutes': 45,
            'note': '종이 시험지로 풀고 여기엔 답만 입력해요. 지난 예상문제 시험지와 같은 모양·난이도(지문 묶음 + 통합 문제), 서술형은 빼고 선택형 20문항 × 5점이에요.',
            'items': [{'n': k, 'src': '', 'stem': '%d번' % k, 'body': '', 'opts': list(C), 'en': False, 'ans': x['ans'], 'ex': ex_of(x), 'ctx': '', 'pts': 5, 'words': [], 'kos': []} for k, x in enumerate(S, 1)]}
PATH = '/home/claude/proj/data/m2-visang-hwang-L7.js'
if 'emit' in sys.argv:
    T = [test_of(sid, S) for sid, nm, S, plan in SETS]
    src = open(PATH, encoding='utf-8').read()
    src = re.sub(r'\n?/\* BSEX-TESTS.*?/\* /BSEX-TESTS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
    blk = '/* BSEX-TESTS: 12/6 기말 예상문제 시험지 모양 (gen/bsex/build.py · 손으로 고치지 말 것) */\n(function(){var P=window.PKG,N=%s;P.tests=(P.tests||[]).filter(function(t){return ["bsex-1","bsex-2"].indexOf(t.id)<0;}).concat(N);})();\n/* /BSEX-TESTS */\n' % json.dumps(T, ensure_ascii=False)
    if '/* JB-NAMES' in src: i = src.index('/* JB-NAMES'); src = src[:i] + blk + src[i:]
    else: src += blk
    open(PATH, 'w', encoding='utf-8').write(src); print('emit ok')

# ───── 종이 ─────
CSS = '''@page { size: A4; margin: 10mm 10mm 12mm }
body { font-family: 'Noto Serif CJK KR', 'Noto Serif', serif; color: #1c1b19; font-size: 9.4pt; margin: 0 }
.hd { display: grid; grid-template-columns: 1fr 62mm; border: 1.5px solid #1c1b19 } .hd > div { padding: 2mm 3mm } .hd .t { text-align: center; border-right: 1.5px solid #1c1b19 }
.hd .t b { font-size: 12.5pt; display: block } .hd .t span { font-size: 8.6pt } .info { border: 1px solid #1c1b19; border-top: 0; padding: 1.4mm 3mm; font-size: 8.4pt; margin-bottom: 3mm }
.cols { column-count: 2; column-gap: 6mm; column-rule: 1px solid #1c1b19 }
.grp { margin-bottom: 3mm } .gh { font-weight: 700; margin: 0 0 1.5mm } .lb { text-align: center; font-weight: 600; margin: 1.5mm 0 .5mm }
.psg { border: 1px solid #1c1b19; padding: 1.8mm 2.4mm; font-family: 'Noto Serif', serif; line-height: 1.5; text-align: justify; margin-bottom: 1.5mm; break-inside: avoid-column }
.q { break-inside: avoid; margin: 0 0 3.2mm } .qs { font-weight: 400; margin: 0 0 1mm; line-height: 1.45 } .qs b { font-weight: 700 } .s { font-size: 8pt; color: #444 }
.op { font-family: 'Noto Serif', 'Noto Serif CJK KR', serif; line-height: 1.5 } .op p { margin: .3mm 0 .3mm 0; padding-left: 4mm; text-indent: -4mm }
.op.c2 { display: grid; grid-template-columns: 1fr 1fr } .op.c3 { display: grid; grid-template-columns: 1fr 1fr 1fr } .op.c5 { display: flex; justify-content: space-between; padding-right: 3mm } .op.c5 p, .op.c2 p, .op.c3 p { padding-left: 0; text-indent: 0 }
.gv, .gk { border: 1px solid #1c1b19; padding: 1.4mm 2.4mm; margin: 0 0 1.2mm; line-height: 1.5; font-family: 'Noto Serif', serif } .gk { font-family: 'Noto Serif CJK KR', serif; font-size: 9pt } .gv p, .gk p { margin: 0 }
.bx { border: 1px solid #1c1b19; padding: 0 1mm; white-space: nowrap; font-size: 9pt } .sb { text-decoration: underline; padding: 0 2mm } .sb2 { display: inline-block; width: 12mm; border-bottom: 1px solid #1c1b19 }
.blank { display: inline-block; width: 34mm; border-bottom: 1px solid #1c1b19 } u { text-underline-offset: 2px }
.ab { display: grid; grid-template-columns: 5mm 1fr; margin: .5mm 0; font-family: 'Noto Serif', serif; line-height: 1.4 }
.key { border: 1.5px solid #c2410c; padding: 2mm 3mm; margin-bottom: 3mm; font-weight: 700 } .ex { font-size: 8.4pt; line-height: 1.5; background: #f8fafc; border-left: 3px solid #c2410c; padding: 1.2mm 2mm; margin-top: 1mm } .ex p { margin: .3mm 0 } .ok { color: #15803d; font-weight: 700 }'''
def opts_html(x):
    if x['table'] == 'qa':
        return '<div class="op">' + ''.join('<p class="ab"><span>%s</span><span>%s<br>%s</span></p>' % (C[i], html.escape(o.split('|')[0]), html.escape(o.split('|')[1])) for i, o in enumerate(x['opts'])) + '</div>'
    cls = {1: '', 2: ' c2', 3: ' c3', 5: ' c5'}[x['cols']]
    return '<div class="op%s">%s</div>' % (cls, ''.join('<p>%s %s</p>' % (C[i], o) for i, o in enumerate(x['opts'])))
def paper(sid, nm, S, keyp):
    out, last = [], None
    for k, x in enumerate(S, 1):
        g = x['g']
        if g is not last:
            last = g
            if g['head'] or g['parts']:
                out.append('<div class="grp"><p class="gh">%s</p>%s</div>' % (g['head'], ''.join(('<p class="lb">%s</p>' % lb if lb else '') + '<div class="psg">%s</div>' % p for lb, p in g['parts'])))
        ex = ''
        if keyp:
            ex = '<div class="ex"><p><b>정답 %s</b> · 핵심 %s</p>%s<p>포인트 · %s</p></div>' % (C[x['ans']], x['core'], ''.join('<p class="%s">%s %s</p>' % ('ok' if i == x['ans'] else '', C[i], v) for i, v in enumerate(x['notes']) if v), x['point'])
        out.append('<div class="q"><p class="qs"><b>%d.</b> %s (5점)</p>%s%s%s</div>' % (k, x['stem'], x['body'], opts_html(x), ex))
    hd = '<div class="hd"><div class="t"><b>2026학년도 2학기 2차 정기시험 대비 예상문제 %s%s</b><span>영어과 2학년 · 범위 : 비상(황종배) 7·8과 본문·대화문 + 외부지문 1~4</span></div><div><b>발산중학교</b><br>2학년 ____반 ____번 이름 ________</div></div>' % (nm, ' · 정답 및 해설' if keyp else '')
    info = '<div class="info">○ 총 20문항 : 선택형 20문항 (각 5점, 서술형 없음) &nbsp;○ 시간 45분 &nbsp;○ OMR 답안지에 표기하시오.</div>'
    top = '<div class="key">빠른 정답 ▶ ' + ' · '.join('%d %s' % (k, C[x['ans']]) for k, x in enumerate(S, 1)) + '</div>' if keyp else ''
    return '<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body>%s%s%s<div class="cols">%s</div></body></html>' % (CSS, hd, info, top, ''.join(out))
if 'pdf' in sys.argv:
    from playwright.sync_api import sync_playwright
    OUT = '/home/claude/out/bsex'; os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for sid, nm, S, plan in SETS:
            for keyp, tag in ((False, '시험지'), (True, '정답해설')):
                hp = '%s/%s_%d.html' % (OUT, sid, keyp); open(hp, 'w', encoding='utf-8').write(paper(sid, nm, S, keyp))
                pg.goto('file://' + hp); pg.wait_for_timeout(500)
                pg.pdf(path='%s/발산중2_기말예상_%s_%s.pdf' % (OUT, nm.split(' ')[0], tag), format='A4', print_background=True, display_header_footer=True, header_template='<div></div>',
                       footer_template='<div style="width:100%%;text-align:center;font-size:8pt">발산중 2학년 예상문제 %s · <span class="pageNumber"></span>/<span class="totalPages"></span></div>' % nm, margin={'top': '10mm', 'bottom': '13mm', 'left': '10mm', 'right': '10mm'})
        b.close()
    print('pdf ok')

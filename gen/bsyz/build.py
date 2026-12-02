# 12/2 발산중2 비상(황종배) 7·8과 + 외부지문 1·2·3 기말 예상문제 1·2세트 (각 25문항 × 4점, 종이 시험지 + 앱 OMR)
# 선생님: 삽입·순서 약함, 함축 의미 약함, 문법 정말 약함 → 세트마다 문법 10~11 · 삽입 3 · 순서 3 · 함축 3 + 대화·일치·빈칸
# 본문 인용은 원문 그대로(check()로 대조), 어법 밑줄 문항만 일부러 바꾼 곳 있음(VAR). 해설 = 핵심 / 선지별 / 포인트
# → m2-visang-hwang-L7 맨 끝 /* BSYZ-TESTS */ (BSJB 뒤), kind exam + retry 1
import json, re, sys
from collections import Counter
path = '/home/claude/proj/data/m2-visang-hwang-L7.js'
C = '①②③④⑤'
def W(*ps): return '<div class="wbox">' + ''.join('<p>%s</p>' % p for p in ps) + '</div>'
ORD = lambda a, b, c: '(%s)-(%s)-(%s)' % (a, b, c)

# item = dict(src, stem, body, opts=[(텍스트, 해설)], fix=None|정답 위치(opts는 인쇄 순서), core, point, orig=[원문 대조할 본문 조각])
S1, S2 = [], []
def it(S, src, stem, body, opts, core, point, fix=None, orig=None, en=True):
    S.append(dict(src=src, stem=stem, body=body, opts=opts, fix=fix, core=core, point=point, orig=orig or [], en=en))

# ───────────────────────── 1세트 ─────────────────────────
D_class = W('A: Excuse me, I\'d like to sign up for a one-day class.', 'B: Have you taken a one-day class here before?', 'A: No, this is my first time.',
            'B: Okay, I\'ll help you. What do you want to learn?', 'A: I\'m interested in experiencing foreign cultures.',
            'B: Then, we have two Vietnamese culture classes. One is hat-making and the other is traditional cooking.', 'A: Oh, I\'d love to make a Vietnamese hat.',
            'B: That\'s a great choice! The hat-making class is a lot of fun.')
it(S1, '7과 대화', '다음 대화의 내용과 일치하는 것은?', D_class,
   [('A has never taken a one-day class at this place.', 'No, this is my first time. = 여기서 처음 → 일치'),
    ('A wants to learn traditional Vietnamese cooking.', '✘ 모자 만들기(make a Vietnamese hat)를 고름'),
    ('There are three Vietnamese culture classes.', '✘ two(두 개) — 모자 만들기·전통 요리'),
    ('A is interested in learning foreign languages.', '✘ 외국어가 아니라 외국 문화 체험(experiencing foreign cultures)'),
    ('B says the hat-making class is boring.', '✘ a lot of fun(아주 재미있다)')],
   '원데이 클래스 대화: 처음 옴 → 외국 문화 체험에 관심 → 베트남 수업 두 개 → 모자 만들기 선택.', '숫자(two)·종류(hat-making / cooking)를 바꾼 선지 주의',
   orig=['I\'d like to sign up for a one-day class.', 'Have you taken a one-day class here before?', 'One is hat-making and the other is traditional cooking.'])
it(S1, '7과 대화', '다음 대화의 빈칸에 들어갈 말로 알맞지 <u>않은</u> 것은?',
   W('A: Hi, Dad. I\'m home.', 'B: Hi, Susan. I\'ve made some hot dogs for a snack. Would you like some?', 'A: ______________________ Can I have them later?', 'B: Sure. I\'ll put them in the refrigerator.'),
   [('Yes, please. I\'m really hungry.', '✘ 지금 먹겠다는 말 → 뒤의 \'나중에 먹어도 돼요?\'와 맞지 않음'),
    ('Actually, I just had gimbap with my friends.', '본문 그대로 — 방금 먹어서 나중에 먹겠다 ✔'),
    ('No, thanks. I\'m full now.', '지금은 배불러서 사양 ✔'),
    ('Thanks, but I already ate something.', '이미 먹어서 사양 ✔'),
    ('Sorry, Dad. I\'m not hungry right now.', '지금은 배가 안 고파서 사양 ✔')],
   'Would you like some?(좀 먹을래?)에 사양하고 \'나중에 먹어도 돼요?\'로 이어지는 말이 와야 해요.', '빈칸 뒤 문장(Can I have them later?)이 결정적 단서',
   orig=['I\'ve made some hot dogs for a snack.', 'Actually, I just had gimbap with my friends.', 'I\'ll put them in the refrigerator.'])
it(S1, '7과 문법 · so ~ that', '다음 중 두 문장의 의미가 서로 <u>다른</u> 것은?', '',
   [('The water was so cold that we couldn\'t swim in it.<br>= The water was cold enough to swim in.', '✘ 수영할 수 없었다 → too cold to swim in 이어야 함 (enough to는 \'~할 만큼 충분히\')'),
    ('The bread is so big that it covers her shoulder.<br>= The bread is big enough to cover her shoulder.', 'so ~ that + 할 수 있다(긍정) = 형용사 + enough to ✔'),
    ('He was so tired that he couldn\'t walk.<br>= He was too tired to walk.', 'so ~ that + can\'t(부정) = too ~ to ✔'),
    ('The box is so heavy that I can\'t lift it.<br>= The box is too heavy for me to lift.', '주어가 다르면 for + 목적격, 목적어 it은 생략 ✔'),
    ('She is so smart that she can solve the problem.<br>= She is smart enough to solve the problem.', '긍정 → enough to ✔')],
   'so ~ that + 부정(can\'t) = too ~ to / so ~ that + 긍정(can) = enough to.', 'too ~ to에는 이미 \'못 한다\'는 뜻이 들어 있어요')
it(S1, '7과 문법 · so ~ that', '다음 중 어법상 올바른 문장의 개수는?',
   W('ⓐ These centers are so popular that they are always full of people.', 'ⓑ It is so a big bread that it covers her shoulder.', 'ⓒ The race was too tough for them to finish it.',
     'ⓓ He ran so fast that nobody could catch him.', 'ⓔ The flatbread is enough big to cover her shoulder.'),
   [('1개', '✘'), ('2개', '옳은 것 ⓐ·ⓓ = 2개 ✔'), ('3개', '✘'), ('4개', '✘'), ('5개', '✘')],
   'ⓐ ✔ so + 형용사 + that / ⓑ ✘ so a big bread → so big a bread(such a big bread) / ⓒ ✘ 주어(the race)와 같은 목적어 it은 빼야 함 / ⓓ ✔ / ⓔ ✘ enough big → big enough',
   'so + 형용사 + a + 명사 · 형용사 + enough(뒤에) · too ~ to에서 주어와 같은 목적어는 생략', fix=1)
it(S1, '7과 문법 · 가주어 it', '다음 밑줄 친 <u>It</u>의 쓰임이 나머지 넷과 <u>다른</u> 것은?', '',
   [('<u>It</u> is one of the last wild areas on Earth!', '✘ 앞의 Southern Patagonia를 가리키는 지시대명사 — 뒤에 to부정사 없음'),
    ('<u>It</u> is always good to get together.', '가주어 — 진주어 to get together ✔'),
    ('<u>It</u> is fun to enjoy the food with good people.', '가주어 — 진주어 to enjoy ~ ✔'),
    ('<u>It</u> is important to protect the natural environment.', '가주어 — 진주어 to protect ~ ✔'),
    ('<u>It</u> is not easy to row boats on rapid water.', '가주어 — 진주어 to row ~ ✔')],
   '가주어 it = 뒤의 to부정사(진짜 주어)를 대신. 앞에 나온 명사를 가리키면 지시대명사 it.', 'It is + 형용사 + to부정사 → 가주어',
   orig=['It is one of the last wild areas on Earth!', 'It is always good to get together.', 'It is fun to enjoy the food with good people.'])
it(S1, '7과 문법 · 가주어 it', '다음 우리말을 영어로 바르게 옮긴 것은?', W('낯선 사람들과 친구가 되는 것은 재미있다.'),
   [('It is fun to become friends with strangers.', 'It(가주어) + is + fun + to become(진주어) ✔'),
    ('It is fun become friends with strangers.', '✘ to가 빠짐'),
    ('That is fun to become friends with strangers.', '✘ 가주어는 That이 아니라 It'),
    ('It is fun to becoming friends with strangers.', '✘ to + 동사원형'),
    ('To become friends with strangers are fun.', '✘ to부정사 주어는 단수 → is')],
   '~하는 것은 …하다 = It is + 형용사 + to + 동사원형.', 'to부정사 주어는 단수 취급, 가주어는 It')
it(S1, '8과 문법 · 수 일치', '다음 빈칸 (A)~(C)에 들어갈 말이 바르게 짝지어진 것은?',
   W('• Not only the students but also their teacher ___(A)___ ready for the race.', '• Both strength and teamwork ___(B)___ needed for this race.', '• Either you or your brother ___(C)___ to sign up today.'),
   [('is – are – has', '(A) B(teacher)에 맞춤 is (B) Both A and B는 복수 are (C) B(brother)에 맞춤 has ✔'),
    ('are – are – has', '✘ (A) not only A but also B는 B(their teacher)에 맞춤 → is'),
    ('is – is – have', '✘ (B) Both A and B → are / (C) brother → has'),
    ('are – is – have', '✘ 셋 다 반대'),
    ('is – are – have', '✘ (C) Either A or B는 B(your brother)에 맞춤 → has')],
   'not only A but also B · either A or B · neither A nor B → 동사는 B에 / both A and B → 복수.', 'B as well as A는 A에 맞춤(반대!)')
it(S1, '8과 문법 · not only ~ but also', '다음 문장과 의미가 같은 것은?', W('This wild journey is not only exciting but also meaningful.'),
   [('This wild journey is meaningful as well as exciting.', 'not only A but also B = B as well as A ✔'),
    ('This wild journey is neither exciting nor meaningful.', '✘ 둘 다 아니다'),
    ('This wild journey is either exciting or meaningful.', '✘ 둘 중 하나'),
    ('This wild journey is exciting but not meaningful.', '✘ 의미 있지 않다'),
    ('This wild journey is not exciting but meaningful.', '✘ 신나지 않다(not A but B = A가 아니라 B)')],
   'not only A but also B(A뿐만 아니라 B도) = B as well as A.', 'not A but B(A가 아니라 B)와 헷갈리지 않기',
   orig=['This wild journey is not only exciting but also meaningful.'])
it(S1, '8과 문법 · 간접의문문', '다음 우리말과 뜻이 같도록 바르게 영작한 것은?', W('너는 팀들이 언제 그 해의 코스를 알게 되는지 아니?'),
   [('Do you know when the teams find out the course for the year?', '간접의문문 = 의문사 + 주어 + 동사 ✔ (본문 문장)'),
    ('Do you know when do the teams find out the course for the year?', '✘ 간접의문문에는 do를 쓰지 않음'),
    ('Do you know when the teams finds out the course for the year?', '✘ 주어 the teams(복수) → find'),
    ('Do you know the teams when find out the course for the year?', '✘ 의문사가 맨 앞'),
    ('When do you know the teams find out the course for the year?', '✘ \'언제 너는 아니?\' — 뜻이 다름')],
   'Do you know + 의문사 + 주어 + 동사 ~? (do/does/did 없이 평서문 어순)', '간접의문문은 \'의문사 + 주어 + 동사\'',
   orig=['Do you know when the teams find out the course for the year?'])
it(S1, '8과 문법 · 간접의문문', '다음 중 어법상 올바른 문장은?', '',
   [('What do you think the most challenging race is?', 'think·believe·guess는 의문사를 맨 앞으로 → What do you think + 주어 + 동사 ✔'),
    ('Do you think who will win the race?', '✘ think → Who do you think will win the race?'),
    ('Can you tell me where does the race start?', '✘ where the race starts'),
    ('I wonder if will they join the race.', '✘ if they will join'),
    ('I don\'t know why did she leave the path.', '✘ why she left')],
   '간접의문문은 \'의문사 + 주어 + 동사\'. 주절 동사가 think류면 의문사를 문장 맨 앞으로.', 'Do you know 의문사 ~? ↔ 의문사 do you think ~?')
it(S1, '8과 문법 · if / whether', '다음 빈칸에 들어갈 말이 나머지 넷과 <u>다른</u> 것은?', '',
   [('Tell me ________ you want to learn in the class.', '✘ \'무엇을\' 배우고 싶은지 → what (learn의 목적어가 없음)'),
    ('I wonder ________ he can come to the party.', 'if(whether) — \'~인지 아닌지\''),
    ('Do you know ________ the hawker center is open today?', 'if(whether)'),
    ('I\'m not sure ________ they will join the race.', 'if(whether)'),
    ('Can you tell me ________ the race course changes every year?', 'if(whether)')],
   '의문사 없는 의문문을 간접의문문으로 → if / whether(~인지 아닌지). 뒤 문장에 빠진 말이 있으면 의문사(what).', '뒤가 완전한 문장이면 if/whether, 목적어가 빠지면 what')
it(S1, '8과 본문 · 어법', '다음 글의 밑줄 친 ⓐ~ⓔ 중 어법상 <u>틀린</u> 것은?',
   W('To join the event, all teams must ⓐ<u>follow</u> a few rules. For example, a team of four must have at least one man and one woman. Every member must show that they ⓑ<u>are</u> healthy. Also, each team must pass some tests that ⓒ<u>checks</u> their skills in ⓓ<u>using</u> ropes, reading maps, and giving first aid. This is important because the race is very tough, and everyone ⓔ<u>needs</u> to be ready for the challenges.'),
   [('ⓐ', 'must + 동사원형 follow ✔'), ('ⓑ', 'they → are ✔'), ('ⓒ', '✘ 선행사 tests(복수) → check'), ('ⓓ', '전치사 in + 동명사 using ✔'), ('ⓔ', 'everyone은 단수 → needs ✔')],
   '주격 관계대명사 that 뒤 동사는 선행사(some tests)에 수를 맞춰요.', '관계대명사 앞 명사가 단수인지 복수인지 먼저 확인', fix=2)
it(S1, '8과 본문 · 함축', '다음 글의 밑줄 친 부분이 의미하는 바로 가장 적절한 것은?',
   W('During the race, each team goes through the wild by doing different activities. They walk on rough ground, ride bikes on tough roads, and row boats on rapid water. <u>The race is not just about sports.</u> The teams also need to take care of nature. They must not make fires or leave trash behind during the race.'),
   [('The teams must also protect nature during the race.', '바로 뒤 \'자연도 돌봐야 한다\' → 스포츠만이 아니라 자연 보호도 ✔'),
    ('The race has no sports activities at all.', '✘ 걷기·자전거·보트 같은 활동이 있음(not just = ~만이 아니다)'),
    ('Only the fastest team can enjoy the race.', '✘ 언급 없음'),
    ('The teams can make fires to stay warm.', '✘ 불을 피우면 안 됨(must not make fires)'),
    ('The race is too dangerous for beginners.', '✘ 언급 없음')],
   'not just about A = A만의 문제가 아니다 → 뒤에 also(자연 보호)가 이어져요.', 'not just A → also B 구조에서 B가 숨은 뜻',
   orig=['During the race, each team goes through the wild by doing different activities.', 'The race is not just about sports.', 'They must not make fires or leave trash behind during the race.'])
it(S1, '외부지문 1 · 함축', '다음 글의 밑줄 친 "playing ball"이 의미하는 바로 가장 적절한 것은?',
   W('Japanese conversations are like bowling. Each person waits for their turn, just like bowlers. ... American conversations are like basketball. ... Italian conversations are like rugby. ... The next time you talk with foreign friends, remember that they have their ways of <u>"playing ball"</u> and try to match them.'),
   [('their own style of taking turns in a conversation', '대화를 스포츠에 비유 → \'공 주고받기\' = 대화에서 말 차례를 주고받는 방식 ✔'),
    ('their favorite sports to play with friends', '✘ 실제 스포츠가 아님(비유)'),
    ('their way of winning a game against others', '✘ 이기는 방법이 아님'),
    ('their habit of using only hand gestures', '✘ 손짓은 이탈리아의 특징 하나일 뿐'),
    ('their rule of never talking during sports', '✘ 언급 없음')],
   '나라마다 대화 방식이 다르다 → 볼링·농구·럭비 비유 → "playing ball" = 각자의 대화 방식.', '비유 표현은 글 전체가 무엇을 무엇에 빗댔는지로 풀기',
   orig=['Japanese conversations are like bowling.', 'Each person waits for their turn, just like bowlers.', 'remember that they have their ways of "playing ball" and try to match them.'])
it(S1, '외부지문 2 · 함축', '다음 글의 밑줄 친 부분이 의미하는 바로 가장 적절한 것은?',
   W('They signed thousands of autographs for eager fans. ... On the day of the launch, the friends took them to the post office to have the envelopes stamped with the date. Then, the envelopes were given to the astronauts\' families. <u>It was life insurance in the form of autographs.</u> People really wanted their autographs. If the astronauts did not return from the moon, their families could sell them.'),
   [('The families could sell the autographs for money if the astronauts died.', '돌아오지 못하면 가족이 사인을 팔 수 있음 = 사인이 생명 보험 역할 ✔'),
    ('The astronauts sold autographs to buy life insurance.', '✘ 보험을 산 게 아니라 사인 자체가 보험 역할'),
    ('Insurance companies collected the astronauts\' autographs.', '✘ 보험 회사는 보험을 주지 않음'),
    ('Fans paid for the astronauts\' trip to the moon.', '✘ 언급 없음'),
    ('The autographs protected the astronauts in space.', '✘ 몸을 지켜 준 게 아님')],
   '보험 회사가 거절 → 사인을 남김 → 만약의 경우 가족이 팔아 돈을 마련 = 사인 형태의 생명 보험.', '바로 뒤 문장(their families could sell them)이 뜻풀이',
   orig=['They signed thousands of autographs for eager fans.', 'It was life insurance in the form of autographs.', 'If the astronauts did not return from the moon, their families could sell them.'])
it(S1, '7과 본문 · 삽입', '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?',
   W('<b>So, everyone in the community gets together and helps out.</b>') + W('Here\'s a picture from my aunt\'s wedding. ( ① ) Do you see the thing on her shoulder? It\'s a flatbread. ( ② ) It is so big that it covers her shoulder. ( ③ ) We believe that putting the bread over the shoulder brings good luck. ( ④ ) A flatbread is made only from flour, salt, and water. We eat this bread at every meal, but we make it bigger on special days. ( ⑤ ) Baking the bread together makes our community stronger.'),
   [('①', '아직 빵 이야기 전'), ('②', '빵이 무엇인지 소개하는 중'), ('③', '크기 설명 뒤 — 행운 이야기로 이어짐'), ('④', '빵 재료 설명 앞'),
    ('⑤', '특별한 날엔 더 크게 만든다 → 그래서(So) 모두 모여 돕는다 → 함께 굽는 것이 공동체를 강하게 ✔')],
   '주어진 문장의 So(그래서): 앞에 \'혼자 하기 힘든 이유(빵을 더 크게 만든다)\'가 와야 해요.', '연결어 So·But·Also 앞뒤 내용이 이어지는지 확인', fix=4,
   orig=['Here\'s a picture from my aunt\'s wedding.', 'We eat this bread at every meal, but we make it bigger on special days.', 'So, everyone in the community gets together and helps out.', 'Baking the bread together makes our community stronger.'])
it(S1, '외부지문 2 · 삽입', '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?',
   W('<b>However, insurance companies did not want to give life insurance policies to these astronauts.</b>') + W('Besides worrying about training, they were worried about their wives and children. ( ① ) They wanted to make sure if they died, their families would be taken care of. ( ② ) It was simply too risky. ( ③ ) The astronauts decided to use a creative way to get money. ( ④ ) They signed thousands of autographs for eager fans. ( ⑤ ) They knew that people liked to collect famous things.'),
   [('①', '가족 걱정 → 아직 보험 이야기 전'), ('②', '가족을 지키고 싶었다 → 하지만(However) 보험 회사가 거절 → It was simply too risky(그건 너무 위험했다) ✔'), ('③', '\'It(보험을 주는 것)\'이 가리킬 말이 앞에 없어짐'),
    ('④', '이미 다른 방법을 찾기로 한 뒤'), ('⑤', '사인 이야기 중')],
   'However(하지만) → 앞은 \'보험이 필요했다\', 뒤의 It was simply too risky의 It = 보험을 주는 것.', '주어진 문장 바로 뒤 문장의 대명사(It)가 단서', fix=1,
   orig=['Besides worrying about training, they were worried about their wives and children.', 'However, insurance companies did not want to give life insurance policies to these astronauts.', 'It was simply too risky.'])
it(S1, '외부지문 3 · 삽입', '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?',
   W('<b>But Arcas didn\'t recognize his mother and got ready to shoot her.</b>') + W('Arcas grew up to be a strong hunter. ( ① ) One day while hunting in the forest, he ran into a huge bear. ( ② ) How happy she was to see her son! ( ③ ) At that moment, Zeus happened to see them. ( ④ ) To save the woman he loved, Zeus turned Arcas into a bear, too. ( ⑤ ) He placed both of them up in the night sky.'),
   [('①', '아직 곰을 만나기 전'), ('②', '엄마가 기뻐하기 전 — But이 뒤집을 내용이 없음'),
    ('③', '엄마는 아들을 보고 기뻤다 → 하지만(But) 아들은 못 알아보고 쏘려 함 → 그 순간 제우스가 봄 ✔'), ('④', '제우스가 본 뒤에 쏘려 하면 순서가 어색'), ('⑤', '이미 곰으로 바뀐 뒤')],
   'But: 앞의 \'엄마의 기쁨\'과 반대되는 \'아들은 못 알아봄\'. 뒤의 At that moment(그 순간) = 쏘려던 순간.', 'But(반대)·At that moment(바로 그때)가 앞뒤를 묶어 줘요', fix=2,
   orig=['Arcas grew up to be a strong hunter.', 'How happy she was to see her son!', 'But Arcas didn\'t recognize his mother and got ready to shoot her.', 'At that moment, Zeus happened to see them.'])
it(S1, '7과 본문 · 순서', '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?',
   W('Hello, I\'m Minchan! Today, my family and I are at my grandmother\'s house to do gimjang.') +
   W('(A) It is a Korean cultural tradition to get together and make a lot of kimchi before winter comes.', '(B) What is gimjang?', '(C) Gimjang is more than making kimchi. It\'s also about spending time with family.'),
   [(ORD('B', 'A', 'C'), '질문(B 김장이 뭐지?) → 답(A 김치를 만드는 전통) → 더 나아가(C 김치 만들기 이상, 가족과 함께) ✔'),
    (ORD('A', 'C', 'B'), '✘ 질문(B)이 맨 끝'), (ORD('A', 'B', 'C'), '✘ 답(A)이 질문(B)보다 먼저'),
    (ORD('C', 'B', 'A'), '✘ \'김치 만들기 이상\'이 정의보다 먼저'), (ORD('C', 'A', 'B'), '✘ 질문이 맨 끝')],
   '질문 → 답(정의) → 덧붙임(more than ~) 순서.', '\'What is ~?\' 같은 질문 바로 뒤에 그 답',
   orig=['Today, my family and I are at my grandmother\'s house to do gimjang.', 'What is gimjang?', 'Gimjang is more than making kimchi.'])
it(S1, '8과 본문 · 순서', '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?',
   W('The race course is more than 500 kilometers long and it changes every year.') +
   W('(A) Just a day before the race!', '(B) During the race, each team goes through the wild by doing different activities. They walk on rough ground, ride bikes on tough roads, and row boats on rapid water.', '(C) Do you know when the teams find out the course for the year?'),
   [(ORD('C', 'A', 'B'), '코스가 매년 바뀜 → (C) 언제 알게 될까? → (A) 바로 하루 전! → (B) 경주 중 하는 활동 ✔'),
    (ORD('A', 'C', 'B'), '✘ (A) 답이 질문(C)보다 먼저'), (ORD('B', 'C', 'A'), '✘ 코스 이야기가 끊김'),
    (ORD('B', 'A', 'C'), '✘ (A)가 무엇의 답인지 모름'), (ORD('C', 'B', 'A'), '✘ 질문과 답 사이에 다른 내용')],
   '질문(C) 바로 뒤에 그 답(A). 코스 이야기 → 경주 중 활동(B) 순서.', '짧은 대답 문장(Just a day before ~!)은 질문 바로 뒤',
   orig=['The race course is more than 500 kilometers long and it changes every year.', 'Just a day before the race!', 'Do you know when the teams find out the course for the year?'])
it(S1, '외부지문 1 · 순서', '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?',
   W('Every country has its own unique conversation style. You can compare the different styles to sports.') +
   W('(A) On the other hand, American conversations are like basketball. When someone hesitates, another person interrupts.', '(B) Japanese conversations are like bowling. Each person waits for their turn, just like bowlers.', '(C) Italian conversations are like rugby. Just like rugby players, Italians use a lot of hand gestures and interrupt others frequently.'),
   [(ORD('B', 'A', 'C'), '(B) 차례를 기다림(일본) → On the other hand(반면에) (A) 끼어듦(미국) → (C) 더 자주 끼어듦(이탈리아) ✔'),
    (ORD('A', 'B', 'C'), '✘ On the other hand로 시작할 수 없음'), (ORD('B', 'C', 'A'), '✘ 끼어드는 이탈리아 뒤에 \'반면에 끼어드는 미국\'은 대조가 안 됨'),
    (ORD('C', 'A', 'B'), '✘ 끼어드는 이탈리아(C) 뒤에 \'반면에 끼어드는 미국(A)\'은 대조가 안 됨'), (ORD('A', 'C', 'B'), '✘ On the other hand로 시작할 수 없음(대조할 앞 내용이 없음)')],
   'On the other hand(반면에) = 앞과 반대 → \'기다림(일본)\' 뒤에 \'끼어듦(미국)\'.', 'On the other hand·However 앞에는 반대되는 내용',
   orig=['You can compare the different styles to sports.', 'On the other hand, American conversations are like basketball.', 'Japanese conversations are like bowling.'])
it(S1, '8과 본문 · 내용 불일치', 'The Last Wild Race에 관한 내용으로 일치하지 <u>않는</u> 것은?', '',
   [('경주 코스는 해마다 같다.', '✘ it changes every year(해마다 바뀐다)'),
    ('칠레 남부 파타고니아에서 열린다.', 'Southern Patagonia, Chile ✔'),
    ('4명인 팀에는 남자와 여자가 적어도 한 명씩 있어야 한다.', 'at least one man and one woman ✔'),
    ('경주 중에 불을 피우거나 쓰레기를 남기면 안 된다.', 'must not make fires or leave trash ✔'),
    ('모든 체크포인트에 도착해야 경주를 마칠 수 있다.', 'must reach every checkpoint ✔')],
   '8과 본문 전체(장소·코스·규칙·완주 조건)를 확인해요.', 'every year(해마다 바뀜) ↔ 해마다 같다', en=False)
it(S1, '외부지문 3 · 내용 일치', '다음 글의 내용과 일치하는 것은?',
   W('According to a Greek myth, there was a beautiful woman called Callisto whose job was to help the hunting goddess. Callisto was so beautiful that Zeus, the king of the gods, fell in love with her even though he had a wife. From them, Arcas was born. As Arcas grew, the anger of Zeus\' wife also grew. One day, she happened to see Callisto in the forest. She thought this was the perfect moment to get back at Callisto for stealing her husband. So she turned Callisto into an ugly bear.'),
   [('Zeus\' wife turned Callisto into a bear because she was angry.', '분노가 커짐 → 복수 → 곰으로 바꿈 ✔'),
    ('Callisto was the hunting goddess.', '✘ 사냥의 여신을 돕는(help) 사람'),
    ('Callisto was Zeus\' wife.', '✘ 제우스에겐 이미 아내가 있었음'),
    ('Zeus turned Callisto into a bear.', '✘ 제우스의 아내가 바꿈'),
    ('Arcas was born before Zeus met Callisto.', '✘ 둘 사이에서(From them) 태어남')],
   '칼리스토: 사냥의 여신을 돕는 여인 → 제우스와 사이에서 아르카스 → 제우스 아내의 분노 → 곰으로 변함.', '누가(제우스 / 제우스의 아내) 했는지 주어를 바꾼 선지 주의',
   orig=['According to a Greek myth, there was a beautiful woman called Callisto whose job was to help the hunting goddess.', 'As Arcas grew, the anger of Zeus\' wife also grew.', 'So she turned Callisto into an ugly bear.'])
it(S1, '외부지문 1 · 빈칸', '다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?',
   W('Italian conversations are like rugby. Just like rugby players, Italians use a lot of hand gestures and interrupt others frequently. Interestingly, Italians tend to take interruptions as a sign of ____________ in the conversation rather than a lack of thoughtfulness.'),
   [('interest', '끼어드는 것을 \'배려 부족\'이 아니라 대화에 \'관심\'이 있다는 표시로 여김 ✔'),
    ('boredom', '✘ 지루함 — 끼어드는 건 오히려 열심히 참여하는 것'),
    ('anger', '✘ 화'), ('rudeness', '✘ 무례함 — rather than a lack of thoughtfulness와 같은 쪽'), ('silence', '✘ 침묵 — 오히려 말을 많이 함')],
   'A rather than B(B라기보다 A): B = 배려 부족(부정) → A는 긍정적인 \'관심\'.', 'rather than 앞뒤는 반대 의미',
   orig=['Just like rugby players, Italians use a lot of hand gestures and interrupt others frequently.', 'in the conversation rather than a lack of thoughtfulness.'])
it(S1, '외부지문 2 · 제목', '다음 글의 제목으로 가장 적절한 것은?',
   W('In the 1960s, going to space was a new venture. It was incredibly dangerous. Many of the young men who wanted to be the first astronauts had families. ... However, insurance companies did not want to give life insurance policies to these astronauts. It was simply too risky. The astronauts decided to use a creative way to get money. They signed thousands of autographs for eager fans. ... It was life insurance in the form of autographs.'),
   [('Autographs: A Creative Life Insurance', '보험을 못 받은 우주 비행사들이 사인으로 가족을 지킬 방법을 만듦 ✔'),
    ('How to Become an Astronaut', '✘ 우주 비행사가 되는 법이 아님'),
    ('Why Fans Love Collecting Stamps', '✘ 우표 수집 이야기가 아님'),
    ('The Dangers of Space Training', '✘ 훈련의 위험은 일부'),
    ('Insurance Companies Help Astronauts', '✘ 보험 회사는 거절함')],
   '위험한 우주 비행 → 보험 거절 → 창의적 방법(사인) → 사인 형태의 생명 보험.', '제목은 글의 결론(life insurance in the form of autographs)을 담아야',
   orig=['In the 1960s, going to space was a new venture.', 'The astronauts decided to use a creative way to get money.', 'It was life insurance in the form of autographs.'])

# ───────────────────────── 2세트 ─────────────────────────
it(S2, '7과 대화', '다음 대화를 읽고 답할 수 <u>없는</u> 질문은?',
   W('A: What are you going to do this winter?', 'B: I\'m going to travel to Sydney. Have you been there?', 'A: No, I haven\'t. What are your plans there?', 'B: I\'m going to visit the Sydney Opera House with my family.', 'A: Sounds exciting!'),
   [('How long will B stay in Sydney?', '✘ 얼마나 머물지는 나오지 않음'),
    ('Where will B travel this winter?', 'Sydney ✔'),
    ('Has A been to Sydney before?', 'No, I haven\'t. ✔'),
    ('What will B visit in Sydney?', 'the Sydney Opera House ✔'),
    ('Who will B travel with?', 'with my family ✔')],
   '대화에 나온 정보(어디·누구와·무엇)와 안 나온 정보(얼마나 오래)를 구분해요.', 'How long·How much처럼 숫자를 묻는 질문은 근거부터 확인',
   orig=['I\'m going to travel to Sydney.', 'I\'m going to visit the Sydney Opera House with my family.'])
it(S2, '7과 대화 · 순서', '주어진 말에 이어질 대화의 순서로 가장 적절한 것은?',
   W('A: What are you cooking, Lucy?') + W('(A) Oh, what is paella?', '(B) I\'m making paella. I\'m going to share it with my friends at school tomorrow.', '(C) It smells nice.', '(D) It\'s a traditional Spanish rice dish with seafood and vegetables.'),
   [('(B)-(A)-(D)-(C)', '무엇을 요리해? → (B) 파에야 → (A) 파에야가 뭐야? → (D) 스페인 쌀 요리 → (C) 냄새 좋다 ✔'),
    ('(B)-(D)-(A)-(C)', '✘ 설명(D)이 질문(A)보다 먼저'), ('(A)-(B)-(D)-(C)', '✘ 파에야라는 말이 나오기 전에 물음'),
    ('(D)-(A)-(B)-(C)', '✘ 무엇을 요리하냐는 물음에 바로 설명'), ('(A)-(D)-(B)-(C)', '✘ 대답(B)이 맨 뒤로 밀림')],
   '질문 → 대답 → 되묻기 → 설명 → 반응 순서.', '되묻는 말(what is ~?) 바로 뒤에 그 설명',
   orig=['What are you cooking, Lucy?', 'I\'m going to share it with my friends at school tomorrow.', 'It\'s a traditional Spanish rice dish with seafood and vegetables.'])
it(S2, '7과 문법 · so ~ that', '다음 우리말을 영어로 옮길 때, 다섯 번째로 오는 단어는?', W('그 센터들은 매우 인기가 있어서 항상 사람들로 가득 차 있다.', '(These centers로 시작할 것)'),
   [('popular', 'These(1) centers(2) are(3) so(4) popular(5) that(6) they ~ ✔'),
    ('so', '✘ 4번째'), ('that', '✘ 6번째'), ('they', '✘ 7번째'), ('always', '✘ 9번째')],
   'These centers are so popular that they are always full of people.', 'so + 형용사 + that + 주어 + 동사')
it(S2, '7과 문법 · too ~ to / enough to', '다음 중 어법상 <u>틀린</u> 문장은?', '',
   [('He is enough strong to row boats on rapid water.', '✘ enough는 형용사 뒤 → strong enough to'),
    ('The road was too rough for us to ride bikes on.', 'too ~ for 목적격 to ~ ✔ (ride bikes on the road의 on)'),
    ('The bread is big enough to cover her shoulder.', '형용사 + enough to ✔'),
    ('She was too tired to walk any more.', 'too ~ to(너무 ~해서 …할 수 없다) ✔'),
    ('This box is light enough for a child to carry.', 'for + 의미상 주어 + to ✔')],
   '형용사·부사 + enough to / too + 형용사 + to.', 'enough는 형용사 \'뒤\', too는 형용사 \'앞\'')
it(S2, '7과 문법 · that 구별', '다음 &lt;보기&gt;의 밑줄 친 that과 쓰임이 같은 것은?', W('&lt;보기&gt; It is so big <u>that</u> it covers her shoulder.'),
   [('These centers are so popular <u>that</u> they are always full of people.', 'so ~ that(너무 ~해서 …하다)의 that ✔'),
    ('We believe <u>that</u> putting the bread over the shoulder brings good luck.', '✘ believe의 목적어절 that(~라는 것)'),
    ('Every member must show <u>that</u> they are healthy.', '✘ show의 목적어절 that'),
    ('Look at <u>that</u> card magic.', '✘ \'저\' — 지시형용사'),
    ('This is the hat <u>that</u> I made in the class.', '✘ 관계대명사(앞의 the hat을 꾸밈)')],
   'so + 형용사 + that + 주어 + 동사 = 결과(그래서 ~하다).', 'that 앞에 so + 형용사가 있으면 결과의 that',
   orig=['These centers are so popular that they are always full of people.', 'We believe that putting the bread over the shoulder brings good luck.', 'Every member must show that they are healthy.'])
it(S2, '7과 문법 · 가주어 it', '다음 문장을 가주어 it을 사용하여 바르게 바꾼 것은?', W('To protect the natural environment of Southern Patagonia is important.'),
   [('It is important to protect the natural environment of Southern Patagonia.', 'It(가주어) is important to protect(진주어) ~ ✔'),
    ('It is important protect the natural environment of Southern Patagonia.', '✘ to가 빠짐'),
    ('It is important to protecting the natural environment of Southern Patagonia.', '✘ to + 동사원형'),
    ('That is important to protect the natural environment of Southern Patagonia.', '✘ 가주어는 It'),
    ('It is to protect the natural environment of Southern Patagonia important.', '✘ 어순 — It is + 형용사 + to부정사')],
   'To부정사 주어 → It is + 형용사 + to부정사 (긴 주어를 뒤로).', '가주어 문장 어순: It + is + 형용사 + to + 동사원형 ~')
it(S2, '7·8과 문법 · It 구별', '다음 밑줄 친 <u>It</u> 중 가주어로 쓰인 것은?', '',
   [('<u>It</u> is fun to enjoy the food with good people.', '가주어 — 진주어 to enjoy ~ ✔'),
    ('<u>It</u>\'s a flatbread.', '✘ 어깨 위의 물건을 가리키는 지시대명사'),
    ('<u>It</u> is "The Last Wild Race"!', '✘ 가장 힘든 경주를 가리킴'),
    ('<u>It</u> is so big that it covers her shoulder.', '✘ 빵을 가리킴(so ~ that 문장)'),
    ('<u>It</u> was incredibly dangerous.', '✘ 우주에 가는 것(going to space)을 가리키는 지시대명사')],
   '가주어 it은 뒤에 진짜 주어(to부정사)가 따로 있어요.', '뒤에 to부정사가 없으면 가주어가 아님',
   orig=['It is fun to enjoy the food with good people.', 'It\'s a flatbread.', 'It is "The Last Wild Race"!', 'It is so big that it covers her shoulder.', 'It was incredibly dangerous.'])
it(S2, '8과 문법 · 수 일치', '다음 중 어법상 올바른 문장은?', '',
   [('Not only the leader but also the members have to read maps.', 'B(the members, 복수)에 맞춤 → have ✔'),
    ('Both Minchan and Emil likes cultural traditions.', '✘ Both A and B → 복수 like'),
    ('The teams as well as the leader needs strength.', '✘ A as well as B는 A(The teams)에 맞춤 → need'),
    ('Neither the students nor the teacher were tired.', '✘ B(the teacher)에 맞춤 → was'),
    ('Either Vivian or her friends wants to visit the hawker center.', '✘ B(her friends)에 맞춤 → want')],
   'not only A but also B · either A or B · neither A nor B → B에 / A as well as B → A에 / both A and B → 복수.', '상관접속사는 동사에 가까운 쪽(B)에 맞추고, as well as만 예외')
it(S2, '8과 문법 · 병렬', '다음 중 어법상 <u>틀린</u> 문장은?', '',
   [('The journey is not only exciting but also meaningfully.', '✘ 형용사 exciting과 나란히 → 형용사 meaningful (부사 ✘)'),
    ('She not only sings but also dances.', '동사 + 동사 ✔'),
    ('He is good at not only swimming but also running.', '동명사 + 동명사 ✔'),
    ('This race needs not only strength but also teamwork.', '명사 + 명사 ✔'),
    ('They walk on rough ground and ride bikes on tough roads.', '동사 + 동사 ✔')],
   'not only A but also B에서 A와 B는 같은 품사·형태(병렬).', 'A가 형용사면 B도 형용사')
it(S2, '8과 문법 · 간접의문문', '다음 두 문장을 한 문장으로 바르게 연결한 것은?', W('I wonder. + Where do the teams find the checkpoints?'),
   [('I wonder where the teams find the checkpoints.', '의문사 + 주어 + 동사 ✔'),
    ('I wonder where do the teams find the checkpoints.', '✘ do를 빼야 함'),
    ('I wonder where the teams finds the checkpoints.', '✘ the teams(복수) → find'),
    ('I wonder where find the teams the checkpoints.', '✘ 주어 + 동사 순서'),
    ('I wonder if where the teams find the checkpoints.', '✘ 의문사가 있으면 if를 쓰지 않음')],
   '의문사 있는 의문문 → 의문사 + 주어 + 동사(do/does/did는 없애고 동사에 시제·수 반영).', 'Where do they find → where they find')
it(S2, '8과 문법 · if / whether', '다음 두 문장을 한 문장으로 바르게 연결한 것은?', W('Do you know? + Is the hawker center open today?'),
   [('Do you know if the hawker center is open today?', '의문사 없음 → if + 주어 + 동사 ✔'),
    ('Do you know is the hawker center open today?', '✘ 접속사 if(whether)가 필요하고 어순도 주어 + 동사'),
    ('Do you know if is the hawker center open today?', '✘ if 뒤 주어 + 동사'),
    ('Do you know whether the hawker center open today?', '✘ 동사 is가 빠짐'),
    ('Do you know what the hawker center is open today?', '✘ what은 빠진 말이 있을 때 — 여기는 완전한 문장')],
   '의문사 없는 의문문 → if / whether + 주어 + 동사(~인지 아닌지).', 'Is it ~? → if it is ~')
it(S2, '8과 문법 · 간접의문문', '대화의 빈칸에 들어갈 말로 가장 알맞은 것은?', W('A: _______________________________', 'B: I think the Japanese style is the most polite.'),
   [('Which style do you think is the most polite?', 'think가 있으면 의문사를 맨 앞으로 → Which style do you think + 동사 ✔'),
    ('Do you think which style is the most polite?', '✘ 의문사(which style)를 맨 앞으로'),
    ('Which style you think is the most polite?', '✘ do가 빠짐'),
    ('Which style do you think the most polite is?', '✘ which style이 주어 → 바로 동사 is'),
    ('What do you think which style is the most polite?', '✘ 의문사가 두 번')],
   '의문사 + do you think + (주어) + 동사? — 의문사가 주어면 바로 동사.', 'Do you think 의문사 ~? ✘ → 의문사 do you think ~? ✔')
it(S2, '외부지문 3 · 어법', '다음 글의 밑줄 친 ⓐ~ⓔ 중 어법상 <u>틀린</u> 것의 개수는?',
   W('Callisto was ⓐ<u>so</u> beautiful that Zeus, the king of the gods, fell in love with her even though he had a wife. From them, Arcas was born. As Arcas grew, the anger of Zeus\' wife also ⓑ<u>grown</u>. One day, she happened ⓒ<u>seeing</u> Callisto in the forest. ... So she turned Callisto ⓓ<u>in</u> an ugly bear. ... Arcas grew up ⓔ<u>to be</u> a strong hunter.'),
   [('1개', '✘'), ('2개', '✘'), ('3개', 'ⓑ·ⓒ·ⓓ 3개 ✔'), ('4개', '✘'), ('5개', '✘')],
   'ⓐ ✔ so ~ that / ⓑ ✘ 과거 동사 grew / ⓒ ✘ happen to + 동사원형 → to see / ⓓ ✘ turn A into B(A를 B로 바꾸다) / ⓔ ✔ grow up to be(자라서 ~가 되다)',
   'happen to(우연히 ~하다) · turn A into B · grow up to be', fix=2)
it(S2, '8과 본문 · 함축', '다음 글의 밑줄 친 부분이 의미하는 바로 가장 적절한 것은?',
   W('Are you ready to experience "The Last Wild Race"? Don\'t miss out on this amazing adventure! This wild journey is not only exciting but also meaningful. Sign up today and <u>enjoy moments that will last a lifetime.</u>'),
   [('You will remember this experience for the rest of your life.', '평생 갈 순간 = 평생 기억에 남을 경험 ✔'),
    ('The race takes a whole lifetime to finish.', '✘ 경주가 평생 걸린다는 뜻이 아님'),
    ('You have to join the race every year.', '✘ 언급 없음'),
    ('The race is too short to enjoy.', '✘ 반대'),
    ('Only young people can enjoy the race.', '✘ 언급 없음')],
   'last a lifetime = 평생 지속되다 → 그 순간이 평생 기억에 남는다.', 'last(동사) = 지속되다',
   orig=['Are you ready to experience "The Last Wild Race"?', 'Sign up today and enjoy moments that will last a lifetime.'])
it(S2, '외부지문 1 · 함축', '다음 글의 밑줄 친 부분이 의미하는 바로 가장 적절한 것은?',
   W('Every country has its own unique conversation style. You can compare the different styles to sports. <u>Japanese conversations are like bowling.</u> Each person waits for their turn, just like bowlers. Even if there are long pauses during conversation, others never break in.'),
   [('People speak one at a time and wait for their turn.', '볼링처럼 한 사람씩 차례 → 끼어들지 않음 ✔'),
    ('People often go bowling while talking.', '✘ 실제 볼링이 아님(비유)'),
    ('People interrupt others when they hesitate.', '✘ 미국(농구)의 특징'),
    ('People use many hand gestures.', '✘ 이탈리아(럭비)의 특징'),
    ('People talk very fast without pauses.', '✘ 오히려 긴 멈춤이 있어도 기다림')],
   '볼링 = 자기 차례가 올 때까지 기다리는 경기 → 대화에서 차례를 지킴.', '비유의 뜻은 바로 뒤 설명 문장(Each person waits ~)에',
   orig=['Every country has its own unique conversation style.', 'Japanese conversations are like bowling.', 'Even if there are long pauses during conversation, others never break in.'])
it(S2, '7과 본문 · 함축', '다음 글의 밑줄 친 부분이 의미하는 바로 가장 적절한 것은?',
   W('A flatbread is made only from flour, salt, and water. We eat this bread at every meal, but we make it bigger on special days. So, everyone in the community gets together and helps out. <u>Baking the bread together makes our community stronger.</u>'),
   [('Working together brings people in the community closer.', '함께 빵을 구우며 서로 도움 → 공동체가 더 끈끈해짐 ✔'),
    ('Baking makes the bread harder and stronger.', '✘ 빵이 단단해진다는 뜻이 아님'),
    ('Only strong people can bake the flatbread.', '✘ 언급 없음'),
    ('People should buy bread from the community.', '✘ 언급 없음'),
    ('The bread is too big for one family to eat.', '✘ 먹는 양 이야기가 아님')],
   'stronger = 공동체(사람들의 관계)가 더 강해짐 = 더 가까워짐.', 'make + 목적어 + 형용사(stronger) — 무엇이 강해지는지 확인',
   orig=['A flatbread is made only from flour, salt, and water.', 'So, everyone in the community gets together and helps out.', 'Baking the bread together makes our community stronger.'])
it(S2, '7과 본문 · 삽입', '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?',
   W('<b>But at the hawker centers, we can always find something we like.</b>') + W('There are all kinds of food, from Chinese noodles to Malaysian curry to Indonesian satay. ( ① ) My friends and I are from different countries. ( ② ) We all have different food tastes. ( ③ ) Sometimes, we share the tables with strangers and end up becoming friends. ( ④ ) It is fun to enjoy the food with good people. ( ⑤ ) That\'s why I love this hawker culture.'),
   [('①', '아직 친구 이야기 전'), ('②', '나라가 다르다 → 입맛 이야기 전'),
    ('③', '입맛이 모두 다르다 → 하지만(But) 호커 센터에선 늘 좋아하는 걸 찾음 ✔'), ('④', '낯선 사람과 친구가 되는 이야기 뒤 — But의 대조가 안 맞음'), ('⑤', '결론 바로 앞 — 흐름 끊김')],
   'But(하지만): 앞의 \'입맛이 다 다르다(문제)\' ↔ 뒤의 \'늘 좋아하는 걸 찾는다(해결)\'.', 'But 앞에는 반대되는 상황',
   fix=2, orig=['There are all kinds of food, from Chinese noodles to Malaysian curry to Indonesian satay.', 'We all have different food tastes.', 'But at the hawker centers, we can always find something we like.'])
it(S2, '8과 본문 · 삽입', '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?',
   W('<b>They must not make fires or leave trash behind during the race.</b>') + W('The race course is more than 500 kilometers long and it changes every year. ( ① ) During the race, each team goes through the wild by doing different activities. ( ② ) They walk on rough ground, ride bikes on tough roads, and row boats on rapid water. ( ③ ) The race is not just about sports. ( ④ ) The teams also need to take care of nature. ( ⑤ ) Everyone should protect the natural environment of Southern Patagonia.'),
   [('①', '활동 이야기 전'), ('②', '활동 소개 중'), ('③', '스포츠 활동 바로 뒤 — 자연 이야기가 나오기 전'),
    ('④', '\'자연도 돌봐야 한다\'가 나오기 전이라 금지 규칙이 어색'), ('⑤', '자연을 돌봐야 한다 → 불·쓰레기 금지(구체적 예) → 모두 자연을 지켜야 ✔')],
   '주어진 문장(불·쓰레기 금지)은 \'자연을 돌봐야 한다\'의 구체적인 예 → 바로 뒤.', '일반적인 말 → 구체적인 예 순서', fix=4,
   orig=['The race course is more than 500 kilometers long and it changes every year.', 'The teams also need to take care of nature.', 'They must not make fires or leave trash behind during the race.', 'Everyone should protect the natural environment of Southern Patagonia.'])
it(S2, '외부지문 1 · 삽입', '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?',
   W('<b>It\'s like when basketball players steal the ball.</b>') + W('Each person waits for their turn, just like bowlers. ( ① ) Even if there are long pauses during conversation, others never break in. ( ② ) On the other hand, American conversations are like basketball. ( ③ ) When someone hesitates, another person interrupts. ( ④ ) Italian conversations are like rugby. ( ⑤ ) Just like rugby players, Italians use a lot of hand gestures and interrupt others frequently.'),
   [('①', '일본(볼링) 설명 중'), ('②', '아직 농구 이야기 전'), ('③', '\'It(끼어드는 것)\'이 가리킬 내용이 아직 없음'),
    ('④', '누군가 머뭇거리면 끼어듦 → 그건 농구 선수가 공을 가로채는 것과 같다 ✔'), ('⑤', '럭비 이야기 중')],
   'It\'s like ~ = 앞의 \'끼어드는 행동\'을 농구에 빗댐 → interrupts 바로 뒤.', '대명사 It이 가리키는 행동이 바로 앞에 있어야',
   fix=3, orig=['Even if there are long pauses during conversation, others never break in.', 'When someone hesitates, another person interrupts.', 'It\'s like when basketball players steal the ball.'])
it(S2, '8과 본문 · 순서', '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?',
   W('To join the event, all teams must follow a few rules.') +
   W('(A) Also, each team must pass some tests that check their skills in using ropes, reading maps, and giving first aid.', '(B) For example, a team of four must have at least one man and one woman. Every member must show that they are healthy.', '(C) This is important because the race is very tough, and everyone needs to be ready for the challenges.'),
   [(ORD('B', 'A', 'C'), '규칙 → For example(B 팀 구성·건강) → Also(A 기술 테스트) → This(C 테스트가 중요한 이유) ✔'),
    (ORD('A', 'B', 'C'), '✘ Also로 시작할 수 없음(앞에 예가 먼저)'), (ORD('A', 'C', 'B'), '✘ For example이 맨 끝'),
    (ORD('B', 'C', 'A'), '✘ This가 가리킬 테스트(A)가 뒤에 옴'), (ORD('C', 'B', 'A'), '✘ This로 시작할 수 없음')],
   'For example → Also(또한) → This(앞 내용 정리) 순서.', '연결어(For example·Also)와 지시어(This)로 순서 잡기',
   orig=['To join the event, all teams must follow a few rules.', 'Also, each team must pass some tests that check their skills in using ropes, reading maps, and giving first aid.', 'This is important because the race is very tough, and everyone needs to be ready for the challenges.'])
it(S2, '외부지문 3 · 순서', '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?',
   W('Many years passed. Arcas grew up to be a strong hunter.') +
   W('(A) How happy she was to see her son! But Arcas didn\'t recognize his mother and got ready to shoot her.', '(B) At that moment, Zeus happened to see them. To save the woman he loved, Zeus turned Arcas into a bear, too.', '(C) One day while hunting in the forest, he ran into a huge bear.'),
   [(ORD('C', 'A', 'B'), '(C) 숲에서 큰 곰을 만남 → (A) 엄마는 기쁘지만 아들은 쏘려 함 → (B) 그 순간 제우스가 봄 ✔'),
    (ORD('A', 'B', 'C'), '✘ 곰을 만나기 전에 엄마가 기뻐함'), (ORD('A', 'C', 'B'), '✘ 만나기 전에 \'아들을 봐서 기쁨\''),
    (ORD('B', 'C', 'A'), '✘ \'그 순간\'이 무엇인지 모름'), (ORD('C', 'B', 'A'), '✘ 쏘려는 장면(A) 전에 \'그 순간\'(B)')],
   '사건 순서: 만남(C) → 못 알아보고 쏘려 함(A) → 그 순간 제우스(B).', 'At that moment는 \'결정적인 장면\' 바로 뒤',
   orig=['Arcas grew up to be a strong hunter.', 'How happy she was to see her son!', 'At that moment, Zeus happened to see them.', 'One day while hunting in the forest, he ran into a huge bear.'])
it(S2, '7과 본문 · 내용 일치', 'Emil이 소개한 내용과 일치하는 것은?',
   W('Hi, I\'m Emil! We also have this kind of cultural tradition in Azerbaijan. Here\'s a picture from my aunt\'s wedding. Do you see the thing on her shoulder? It\'s a flatbread. It is so big that it covers her shoulder. We believe that putting the bread over the shoulder brings good luck. A flatbread is made only from flour, salt, and water. We eat this bread at every meal, but we make it bigger on special days. So, everyone in the community gets together and helps out. Baking the bread together makes our community stronger.'),
   [('플랫브레드는 밀가루, 소금, 물로만 만든다.', 'only from flour, salt, and water ✔'),
    ('사진은 이모의 생일 파티 사진이다.', '✘ 결혼식(wedding)'),
    ('아제르바이잔에서는 이 빵을 특별한 날에만 먹는다.', '✘ 매 끼니(at every meal) 먹음'),
    ('특별한 날에는 빵을 더 작게 만든다.', '✘ 더 크게(bigger)'),
    ('빵은 가족끼리만 모여서 굽는다.', '✘ 공동체 모두(everyone in the community)')],
   'Emil: 결혼식 사진 → 어깨를 덮는 큰 빵 → 행운 → 재료 → 특별한 날엔 크게 → 공동체가 함께 구움.', '반대말(bigger ↔ 작게, every meal ↔ 특별한 날에만) 함정',
   en=False, orig=['We also have this kind of cultural tradition in Azerbaijan.', 'Here\'s a picture from my aunt\'s wedding.', 'We believe that putting the bread over the shoulder brings good luck.'])
it(S2, '외부지문 2 · 내용 불일치', '다음 글의 내용과 일치하지 <u>않는</u> 것은?',
   W('Many of the young men who wanted to be the first astronauts had families. ... However, insurance companies did not want to give life insurance policies to these astronauts. ... They gave the autographs to their friends. On the day of the launch, the friends took them to the post office to have the envelopes stamped with the date. Then, the envelopes were given to the astronauts\' families. ... Thankfully, however, life insurance autographs were not needed. They walked on the moon and came home safely.'),
   [('The astronauts\' families sold the autographs after the launch.', '✘ 사인은 필요 없었음(not needed) — 무사히 돌아옴'),
    ('Insurance companies refused to give the astronauts life insurance.', 'did not want to give ✔'),
    ('The friends had the envelopes stamped on the day of the launch.', 'On the day of the launch ~ stamped ✔'),
    ('Many of the young men who wanted to be astronauts had families.', '✔'),
    ('The astronauts came home safely from the moon.', 'came home safely ✔')],
   '사인 보험은 \'만약을 위한\' 것 → 다행히 쓸 일이 없었음.', 'could sell(팔 수 있었다) ≠ sold(팔았다)',
   orig=['Many of the young men who wanted to be the first astronauts had families.', 'On the day of the launch, the friends took them to the post office to have the envelopes stamped with the date.', 'Thankfully, however, life insurance autographs were not needed.'])
it(S2, '외부지문 1 · 요약', '다음 글의 내용을 한 문장으로 요약할 때, 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?',
   W('Japanese conversations are like bowling. Each person waits for their turn, just like bowlers. ... American conversations are like basketball. When someone hesitates, another person interrupts. ... Italian conversations are like rugby. Just like rugby players, Italians use a lot of hand gestures and interrupt others frequently.') +
   W('→ In Japanese conversations, people ____(A)____ for their turn, while in American and Italian conversations, people often ____(B)____ others.'),
   [('wait – interrupt', '(A) 일본: 차례를 기다림 (B) 미국·이탈리아: 끼어듦 ✔'),
    ('interrupt – wait for', '✘ 반대'), ('wait – listen to', '✘ (B) 끼어든다'), ('talk – wait for', '✘ (A) 기다린다'), ('hesitate – agree with', '✘ 둘 다 글과 다름')],
   '일본 = 기다림(볼링) / 미국·이탈리아 = 끼어듦(농구·럭비).', 'while(반면에) 앞뒤는 대조',
   orig=['Each person waits for their turn, just like bowlers.', 'When someone hesitates, another person interrupts.'])
it(S2, '7과 본문 · 세부 내용', '다음 글에서 Vivian이 hawker culture를 좋아하는 이유로 가장 적절한 것은?',
   W('There are all kinds of food, from Chinese noodles to Malaysian curry to Indonesian satay. My friends and I are from different countries. We all have different food tastes. But at the hawker centers, we can always find something we like. Sometimes, we share the tables with strangers and end up becoming friends. It is fun to enjoy the food with good people. That\'s why I love this hawker culture.'),
   [('다양한 음식을 좋은 사람들과 함께 즐길 수 있어서', 'all kinds of food + It is fun to enjoy the food with good people → That\'s why ✔'),
    ('음식 값이 아주 싸서', '✘ 가격 이야기 없음'),
    ('자기가 길에서 음식을 팔 수 있어서', '✘ 호커는 음식을 파는 사람일 뿐, Vivian이 판다는 말 없음'),
    ('항상 자리가 비어 있어서', '✘ 늘 사람들로 가득함'),
    ('한 나라의 음식만 팔아서', '✘ 여러 나라 음식')],
   'That\'s why(그래서 ~하다) 바로 앞 문장들이 이유.', 'That\'s why 앞 = 이유, 뒤 = 결과',
   en=False, orig=['My friends and I are from different countries.', 'Sometimes, we share the tables with strangers and end up becoming friends.', 'That\'s why I love this hawker culture.'])

# ───────────────────────── 검사·조립 ─────────────────────────
PASS = re.sub(r'\s+', ' ', open('/home/claude/work/bs_pass.txt').read())
def check(S, sid):
    bad = 0
    for k, x in enumerate(S, 1):
        for s in x['orig']:
            if s not in PASS: print(sid, k, 'NOT IN TEXT:', s); bad += 1
        assert len(x['opts']) == 5 and len(set(o for o, _ in x['opts'])) == 5, (sid, k)
    return bad
def build(S, sid, title, short, order):
    assert len(S) == 25
    fixed = Counter(x['fix'] for x in S if x['fix'] is not None)
    pool = sum([[k] * (5 - fixed[k]) for k in range(5)], [])
    items = []
    for n, x in enumerate(S, 1):
        if x['fix'] is not None: o, a = list(x['opts']), x['fix']
        else:
            a = next(k for k in order[n - 1:] + order + list(range(5)) if k in pool); pool.remove(a)
            o = list(x['opts']); right = o.pop(0); o.insert(a, right)
        ex = '핵심 ▶ %s\n%s\n포인트 ▶ %s' % (x['core'], '\n'.join(c + ' ' + nt for c, (t, nt) in zip(C, o)), x['point'])
        items.append({'n': n, 'src': x['src'], 'stem': x['stem'] + ' [4점]', 'body': x['body'], 'opts': [t for t, _ in o], 'en': x['en'], 'ans': a,
                      'ex': ex, 'ctx': '', 'pts': 4, 'words': [], 'kos': []})
    cnt = Counter(i['ans'] for i in items); assert sorted(cnt.values()) == [5] * 5, cnt
    return {'id': sid, 'kind': 'exam', 'retry': 1, 'title': title, 'short': short, 'school': '발산중 2학년', 'minutes': 45,
            'note': '비상(황종배) 7·8과 본문·대화 + 외부지문 1·2·3에서 낸 기말 예상문제예요(삽입·순서·함축·문법 집중). 문제는 종이로 풀고 여기엔 답만 입력해요.', 'items': items}
bad = check(S1, 'bsyz-1') + check(S2, 'bsyz-2')
if bad: sys.exit('원문 대조 실패 %d' % bad)
T = [build(S1, 'bsyz-1', '기말 예상문제 1회 · 7·8과 + 외부지문 1·2·3 · 25문항 (삽입·순서·함축·문법 집중)', '예상문제 1회', [1, 3, 0, 4, 2, 4, 0, 3, 1, 2, 0, 3, 4, 1, 2, 3, 0, 4, 1, 2, 3, 0, 4, 1, 2]),
     build(S2, 'bsyz-2', '기말 예상문제 2회 · 7·8과 + 외부지문 1·2·3 · 25문항 (삽입·순서·함축·문법 집중)', '예상문제 2회', [3, 0, 2, 4, 1, 0, 4, 2, 3, 1, 4, 0, 3, 2, 1, 0, 3, 4, 2, 1, 4, 3, 0, 2, 1])]
src = open(path, encoding='utf-8').read()
src = re.sub(r'/\* BSYZ-TESTS.*?/\* /BSYZ-TESTS \*/\n?', '', src, flags=re.S)
ids = [t['id'] for t in T]
src = src.rstrip('\n') + '\n/* BSYZ-TESTS: 기말 예상문제 (gen/bsyz/build.py 로 만듦 · 손으로 고치지 말 것) */\nwindow.PKG.tests = (window.PKG.tests || []).filter(function (t) { return %s.indexOf(t.id) < 0; }).concat(%s);\n/* /BSYZ-TESTS */\n' % (json.dumps(ids), json.dumps(T, ensure_ascii=False))
open(path, 'w', encoding='utf-8').write(src)
for t in T: print(t['id'], ''.join(C[i['ans']] for i in t['items']), Counter(i['ans'] for i in t['items']))

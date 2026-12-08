# 중산중1 학교 프린트(No.14 비교·최상급 · No.9 There is/are · No.3 to부정사·접속사·시간 부사절) 적중 — 25문항 × 4점, 정답 문장 = 프린트 문장 그대로
from common import Q, place, CNT, GK, GV, C
from prt import P1, inp
S = []
N0 = dict(head='', parts=[])
def A(stem, opts, pos, core, notes, point, body='', cols=1, pr=None):
    if pr: inp(P1, *pr)
    o, n, a = place(opts, notes, pos); S.append(Q(stem, o, a, core, n, point, body=body, cols=cols, pts=4, g=N0))
def K(stem, body, cnt, core, point):
    S.append(Q(stem, CNT(1), cnt - 1, core, ['✔ %d개' % cnt if i == cnt - 1 else '' for i in range(5)], point, body=body, cols=5, pts=4, g=N0))
# ── No.14 비교급·최상급
A('우리말과 같도록 바르게 영작한 것은?', ['My backpack is heavier than your backpack.', 'My backpack is more heavy than your backpack.', 'My backpack is heavyer than your backpack.', 'My backpack is the heaviest than your backpack.', 'My backpack heavier than your backpack.'], 0,
  'heavy → heavier (자음 + y → i + er)', ['✔', '짧은 형용사 more ✘', '철자 heavier', '최상급 + than ✘', '동사 is 빠짐'], '자음+y → -ier', body=GV('내 배낭은 네 배낭보다 더 무겁다.'), pr=['My backpack is heavier than your backpack.'])
A('다음 중 어법상 <u>틀린</u> 것은?', ['That movie is the goodest of the year.', 'Mark is the tallest student in his class.', 'She is the smartest of all.', 'They arrived the earliest of all.', 'This restaurant is the most expensive in town.'], 4,
  'good - better - best (불규칙)', ['✔ 틀림 → the best', '맞음', '맞음', '맞음 — early → earliest', '맞음 — 긴 형용사 most'], '불규칙: good/well-better-best, bad-worse-worst', pr=['That movie is the best of the year.', 'Mark is the tallest student in his class.', 'She is the smartest of all.', 'They arrived the earliest of all.', 'This restaurant is the most expensive in town.'])
A('빈칸에 들어갈 말로 알맞은 것은?', ['worse', 'badder', 'more bad', 'worst', 'bad'], 1, 'bad - worse - worst', ['✔ than 앞 비교급', '✘', '✘', '최상급 ✘', '원급 ✘'], 'than이 보이면 비교급', body=GV('The air was ______ than last week.'), cols=5, pr=['The air was worse than last week.'])
K('다음 중 어법상 옳은 문장의 개수는?', GK('(a) Eating fruits is better than eating candies.', '(b) She sings gooder than her sister.', '(c) This question is easier than that one.', '(d) The blue box is the bigest of the three.', '(e) John speaks louder than his brother.', '(f) I got the most high score in my class.'), 3,
  '(a)(c)(e) 옳음 → 3개', '(b) better (d) biggest (f) the highest')
inp(P1, 'Eating fruits is better than eating candies.', 'This question is easier than that one.', 'John speaks louder than his brother.')
# ── No.9 There is / are
A('다음 중 어법상 <u>틀린</u> 것은?', ["There is five members in Yuna's family.", 'There is some water in the bottle.', 'There are a lot of people on the subway.', "There isn't much cheese on the pizza.", 'Were there any mistakes in my report?'], 3,
  'five members(복수) → There are', ['✔ 틀림 → There are', '셀 수 없는 water → is ✔', 'a lot of people → are ✔', "much cheese → isn't ✔", '의문문 Were there ✔'], 'There is + 단수/셀 수 없는 명사, There are + 복수', pr=["There are five members in Yuna's family.", 'There is some water in the bottle.', 'There are a lot of people on the subway.', "There isn't much cheese on the pizza.", 'Were there any mistakes in my report?'])
A('대화의 빈칸에 들어갈 대답으로 알맞은 것은?', ["No, there isn't.", "No, it isn't.", "No, there aren't.", 'Yes, it is.', "No, I don't."], 0, 'Is there ~? → Yes, there is. / No, there isn\'t.', ['✔', 'it ✘ — there로 답함', 'a library(단수) → isn\'t', 'it ✘', '조동사 do ✘'], 'There 의문문은 there로 답함',
  body=GV('A: Is there a library near your house?', "B: ________ But there is a big bookstore."), pr=['Is there a library near your house?', "No, there isn't."])
K('빈칸에 <u>are</u>가 들어갈 문장의 개수는?', GK('(a) There ____ pandas in the zoo.', '(b) There ____ some water in the bottle.', '(c) ____ there old computers on the desk?', '(d) There ____ some students in the library.', '(e) There ____ not many books on the shelf.', '(f) There ____ a beautiful park near my house.'), 4,
  '(a)(c)(d)(e) → 4개', '(b) water(셀 수 없음) → is (f) a park → is')
inp(P1, 'There are pandas in the zoo.', 'Are there old computers on the desk?', 'There are some students in the library.', 'There are not many books on the shelf.', 'There is a beautiful park near my house.')
A('우리말과 같도록 바르게 영작한 것은?', ["There aren't enough chairs for everyone.", "There isn't enough chairs for everyone.", "There don't enough chairs for everyone.", "It aren't enough chairs for everyone.", "There aren't enough chair for everyone."], 1,
  'chairs(복수) → There aren\'t + enough + 명사', ['✔', '복수 → aren\'t', 'be동사 자리', 'There 구문', 'chairs(복수)'], 'There aren\'t + 복수 명사', body=GV('모두를 위한 충분한 의자가 없다.'), pr=["There aren't enough chairs for everyone."])
# ── No.3 to부정사 명사적
A('밑줄 친 to부정사의 쓰임이 나머지 넷과 <u>다른</u> 것은?', ['We read books <u>to learn</u>.', 'My dream is <u>to live</u> a happy life.', '<u>To watch</u> dramas is fun.', 'They decided <u>to clean</u> the room.', 'His hobby is <u>to draw</u> pictures.'], 2,
  '배우기 위해(목적) = 부사적 / 나머지 = 명사적(~하는 것)', ['✔ 부사적', '명사적(보어)', '명사적(주어)', '명사적(목적어)', '명사적(보어)'], '주어·목적어·보어 자리 = 명사적', pr=['We read books to learn.', 'My dream is to live a happy life.', 'To watch dramas is fun.', 'They decided to clean the room.', 'His hobby is to draw pictures.'])
A('밑줄 친 to가 to부정사가 <u>아닌</u> 것은?', ['They went <u>to</u> Paris last summer.', 'I love <u>to</u> play the guitar.', 'He decided <u>to</u> stay home.', 'Kate wanted <u>to</u> write a book.', 'I hope <u>to</u> see you again.'], 3,
  'to + 장소(명사) = 전치사 / to + 동사원형 = to부정사', ['✔ 전치사', 'to부정사', 'to부정사', 'to부정사', 'to부정사'], 'to 뒤가 동사원형인지 명사인지', pr=['They went to Paris last summer.', 'I love to play the guitar.', 'He decided to stay home.', 'Kate wanted to write a book.', 'I hope to see you again.'])
A('다음 중 어법상 옳은 것은?', ['I decided to go to the concert.', 'Kate wanted write a book.', 'To help others bring happiness.', 'My goal is become a doctor.', 'They plan join the tennis club.'], 4,
  'decide + to부정사', ['✔', 'to write', 'to부정사 주어(단수) → brings', 'to become', 'to join'], 'to부정사 주어 = 단수 취급', pr=['I decided to go to the concert.', 'Kate wanted to write a book.', 'To help others brings happiness.', 'My goal is to become a doctor.', 'They plan to join the tennis club.'])
A('빈칸에 들어갈 말로 알맞은 것은?', ['washing', 'to wash', 'wash', 'washed', 'to washing'], 1, 'finish + 동명사(-ing) — to부정사 ✘ (프린트 주의 문장)', ['✔', 'finish는 to부정사 ✘', '✘', '✘', '✘'], 'want·decide·plan + to / finish·enjoy + -ing', body=GV('Did she finish ______ the dishes?'), cols=5, pr=['Did she finish washing the dishes?'])
# ── No.3 접속사 that · and
A('&lt;보기&gt;의 밑줄 친 that과 쓰임이 같은 것은?', ['They heard <u>that</u> the scientist won a Nobel Prize.', 'Who is <u>that</u> boy next to Mina?', 'Everybody knows about <u>that</u>.', '<u>That</u> shirt looks very comfortable.', "She doesn't like horror movies <u>that</u> much."], 2,
  '접속사 that(~라는 것) — 뒤에 주어 + 동사', ['✔ 접속사', '지시형용사(저)', '지시대명사(그것)', '지시형용사', '부사(그렇게)'], 'that 뒤에 완전한 문장이 오면 접속사', body=GV('&lt;보기&gt; I think <u>that</u> the book is fun.'),
  pr=['They heard that the scientist won a Nobel Prize.', 'Who is that boy next to Mina?', 'Everybody knows about that.', 'That shirt looks very comfortable.', "She doesn't like horror movies that much.", 'I think that the book is fun.'])
K('밑줄 친 that이 접속사인 문장의 개수는?', GK('(a) I didn\'t know <u>that</u> you were sick.', '(b) Can you believe <u>that</u> story?', '(c) Do you think <u>that</u> she will join us?', '(d) <u>That</u> is my favorite book.', '(e) He said <u>that</u> he had a headache.', '(f) I hope <u>that</u> he will get better soon.'), 4,
  '(a)(c)(e)(f) → 4개', '(b) that story(지시형용사) (d) 지시대명사')
inp(P1, "I didn't know that you were sick.", 'Can you believe that story?', 'Do you think that she will join us?', 'That is my favorite book.', 'He said that he had a headache.', 'I hope that he will get better soon.')
A('밑줄 친 that을 생략할 수 있는 것은?', ['I believe <u>that</u> we can meet soon.', '<u>That</u> jacket is too small for you.', 'Do you see <u>that</u> car over there?', "We didn't know about <u>that</u>.", '<u>That</u> cute puppy is playing with a ball.'], 1,
  '목적어절을 이끄는 접속사 that은 생략 가능', ['✔', '지시형용사 — 생략 ✘', '지시형용사', '지시대명사', '지시형용사'], '생략 가능 = 접속사', pr=['I believe that we can meet soon.', 'That jacket is too small for you.', 'Do you see that car over there?', "We didn't know about that.", 'That cute puppy is playing with a ball.'])
A('다음 중 어법상 옳은 것은?', ['She is good at playing tennis and drawing pictures.', 'She is good at playing tennis and draw pictures.', 'I think that swimming are a good exercise.', 'Good news are that Bryan finally got a job.', 'Do you believe what the answer is correct?'], 4,
  'and 앞뒤 같은 모양(playing · drawing)', ['✔', 'drawing(병렬)', 'swimming(단수) → is', 'news(단수) → is', 'what → that'], '병렬 · 수 일치 · 접속사 that', pr=['She is good at playing tennis and drawing pictures.', 'I think that swimming is a good exercise.', 'Good news is that Bryan finally got a job.', 'Do you believe that the answer is correct?'])
# ── No.3 to부정사 부사적
A("밑줄 친 to부정사의 의미가 '~하기 위해'가 <u>아닌</u> 것은?", ["I'm so glad <u>to meet</u> you.", 'We recycle <u>to reduce</u> waste.', 'We hurried <u>to arrive</u> on time.', 'He came home early <u>to see</u> his kids.', 'They left early <u>to get</u> good seats.'], 0,
  '기쁜 이유(감정의 원인) = ~해서', ['✔ 감정의 원인', '목적', '목적', '목적', '목적'], 'glad·happy·excited + to = 감정의 원인', pr=["I'm so glad to meet you.", 'We recycle to reduce waste.', 'We hurried to arrive on time.', 'He came home early to see his kids.', 'They left early to get good seats.'])
A('다음 문장의 해석으로 알맞은 것은?', ['그 소년은 자라서 훌륭한 음악가가 되었다.', '그 소년은 훌륭한 음악가가 되기 위해 자랐다.', '그 소년은 훌륭한 음악가가 되고 싶었다.', '그 소년은 훌륭한 음악가를 만나서 기뻤다.', '그 소년은 훌륭한 음악가처럼 자랐다.'], 4,
  'grow up to be ~ = 자라서 ~이 되다(결과)', ['✔ 결과', '목적 ✘', '희망 ✘', '감정 ✘', '✘'], 'grew up to be / lived to be = 결과', body=GV('The boy grew up to be a great musician.'), pr=['The boy grew up to be a great musician.'])
A('밑줄 친 to부정사 중 용법이 같은 것끼리 짝지은 것은?', ['ⓑ, ⓓ', 'ⓐ, ⓒ', 'ⓒ, ⓔ', 'ⓐ, ⓓ', 'ⓑ, ⓒ'], 2,
  'ⓑ 먹을 것 ⓓ 말할 것 = 형용사적(명사 꾸밈)', ['✔', 'ⓐ 명사적 ⓒ 부사적', 'ⓒ 부사적 ⓔ 명사적', 'ⓐ 명사적 ⓓ 형용사적', 'ⓑ 형용사적 ⓒ 부사적'], '앞 명사(anything·something)를 꾸미면 형용사적',
  body=GK('ⓐ I want <u>to play</u> soccer.', 'ⓑ Do you have anything <u>to eat</u>?', 'ⓒ We read books <u>to learn</u>.', 'ⓓ I have something <u>to tell</u> you.', 'ⓔ My dream is <u>to help</u> children in Africa.'), cols=5,
  pr=['I want to play soccer.', 'Do you have anything to eat?', 'We read books to learn.', 'I have something to tell you.', 'My dream is to help children in Africa.'])
A('두 문장을 to부정사를 써서 한 문장으로 바르게 바꾼 것은?', ['She went to the library to return the book.', 'She went to the library for return the book.', 'She went to the library to returning the book.', 'She went to the library return the book.', 'She went to the library to returned the book.'], 3,
  '목적 = to + 동사원형', ['✔', 'for + 동사 ✘', 'to + -ing ✘', 'to 빠짐', 'to + 과거형 ✘'], '~하기 위해 = to + 동사원형', body=GV('She went to the library. She wanted to return the book.'), pr=['She went to the library to return the book.'])
# ── No.3 시간 부사절
A('다음 중 어법상 <u>틀린</u> 것은?', ['When Amy will arrive, we will have dinner.', 'After I finish my homework, I will play computer games.', "Let's go out after it stops raining.", 'Before you leave, close all the windows.', "She takes a nap when she's tired."], 1,
  '시간 부사절은 미래라도 현재시제 → When Amy arrives', ['✔ 틀림 → arrives', '맞음', '맞음', '맞음', '맞음'], 'when·after·before 절 = 현재가 미래 대신', pr=['When Amy arrives, we will have dinner.', 'After I finish my homework, I will play computer games.', "Let's go out after it stops raining.", 'Before you leave, close all the windows.', "She takes a nap when she's tired."])
A('밑줄 친 When의 쓰임이 나머지 넷과 <u>다른</u> 것은?', ['<u>When</u> did she first meet him?', '<u>When</u> I feel tired, I take a nap.', '<u>When</u> he heard the news, he was very excited.', '<u>When</u> he opened the gift, he was surprised.', '<u>When</u> I hear that song, I feel happy.'], 0,
  '의문사 When(언제) vs 접속사 when(~할 때)', ['✔ 의문사', '접속사', '접속사', '접속사', '접속사'], '물음표 + 조동사 도치 = 의문사', pr=['When did she first meet him?', 'When I feel tired, I take a nap.', 'When he heard the news, he was very excited.', 'When he opened the gift, he was surprised.', 'When I hear that song, I feel happy.'])
A('주어진 문장과 의미가 같은 것은?', ['After I had breakfast, I started studying.', 'Before I had breakfast, I started studying.', 'After I started studying, I had breakfast.', 'When I started studying, I had breakfast.', 'I started studying before breakfast.'], 2,
  'A, and then B = After A, B', ['✔', '순서 반대', '순서 반대', '동시 ✘', '순서 반대'], 'and then(그다음에) = after', body=GV('I had breakfast, and then I started studying.'), pr=['After I had breakfast, I started studying.', 'I had breakfast, and then I started studying.'])
A('빈칸 (A), (B)에 들어갈 말이 바르게 짝지어진 것은?', ['before — after', 'after — before', 'when — before', 'before — before', 'after — when'], 0,
  '수영하기 전에(before) 준비운동 / 약을 먹은 후에(after) 나아짐', ['✔', '둘 다 반대', '(A) 시간 순서', '(B) 약 먹은 뒤', '(A) 수영 전'], '시간 순서 따지기', body=GV('• You need to warm up <b>(A)</b> ______ you swim.', '• He got better <b>(B)</b> ______ he took the medicine.'), pr=['You need to warm up before you swim.', 'He got better after he took the medicine.'])
K('다음 중 어법상 옳은 문장의 개수는?', GK('(a) Leo runs faster than Sam.', '(b) There are some mistakes in the report.', '(c) To eat healthy is important.', '(d) I believe that Mr. Kim is the best teacher in our school.', '(e) The question was difficult to answer.', '(f) Brush your teeth first after you will wake up.'), 5,
  '(a)(b)(c)(d)(e) 옳음 → 5개', '(f) 시간 부사절은 현재 → after you wake up')
inp(P1, 'Leo runs faster than Sam.', 'There are some mistakes in the report.', 'To eat healthy is important.', 'I believe that Mr. Kim is the best teacher in our school.', 'The question was difficult to answer.', 'Brush your teeth first after you wake up.')

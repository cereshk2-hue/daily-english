# 12/1 중산중1 동아(윤정미) 5·6·7과 학교 프린트(No.14·9·3) 문법 → 영작 워크시트 PDF
#  학생 말: 시험 범위 = 프린트 No.1·2·3·5·7·8·9·11·12·14·15·17 → 문법 = No.14(5과) · No.9(6과) · No.3(7과)
#  주제마다 A 프린트 예문 영작 / B 본문 속 문법 문장 영작 / C 서술형 실전(고쳐 쓰기·문장 전환·조건 영작)
import html
E_ = lambda s: html.escape(s, quote=False)
T = []  # (번호, 제목, 과·프린트, 핵심[], A[(ko, hint, ans)], B[...], C[(지시, 문제, ans)])
T.append(('1', '비교급과 최상급', '5과 · 프린트 No.14', [
  '비교급: 형용사·부사 + -er + than (~보다 더 …한/하게) · 3음절 이상(그리고 -ful, -ous 등)은 more ~ than',
  '최상급: the + 형용사·부사 + -est + in(장소·범위) / of(비교 대상) (가장 …한) · 3음절 이상은 the most ~',
  '만드는 법: tall-taller-tallest · nice-nicer · hot-hotter(단모음+단자음 → 자음 한 번 더) · easy-easier(y → i) · expensive-more expensive',
  '불규칙: good/well-better-best · bad/ill-worse-worst · many/much-more-most · little-less-least'],
 [('Ted는 Olivia보다 더 어립니다.', 'young', 'Ted is younger than Olivia.'),
  ('Leo는 Sam보다 더 빨리 달립니다.', 'run, fast', 'Leo runs faster than Sam.'),
  ('Mark는 그의 반에서 가장 키가 큰 학생입니다.', 'tall, student', 'Mark is the tallest student in his class.'),
  ('그녀는 모두 중에서 가장 똑똑합니다.', 'smart, all', 'She is the smartest of all.'),
  ('과일을 먹는 것이 사탕을 먹는 것보다 더 좋다.', 'eating, good, candies', 'Eating fruits is better than eating candies.'),
  ('날씨는 아침에 가장 나빴다.', 'bad, the morning', 'The weather was the worst in the morning.'),
  ('파란색 상자가 셋 중에서 제일 크다.', 'big, the three', 'The blue box is the biggest of the three.'),
  ('이 퍼즐은 지난번 것보다 더 어렵다.', 'difficult, the last one', 'This puzzle is more difficult than the last one.'),
  ('오늘 날씨는 어제보다 더 나쁘다.', 'bad, yesterday', 'The weather today is worse than yesterday.'),
  ('나는 우리 반에서 가장 높은 점수를 받았다.', 'get, high, score', 'I got the highest score in my class.')],
 [('저는 키가 170cm 정도인데, 그는 저보다 조금 더 컸어요.', 'about, a little, tall', "I'm about 170 cm tall, and he was a little taller than me."),
  ('그는 저보다 더 빨랐거든요.', 'fast', 'He was faster than me.'),
  ('그는 단지 가장 작은 것을 원했어요.', 'just, want, small, one', 'He just wanted the smallest one.'),
  ('지구는 점점 더 병들고 있다.', 'get, sick (비교급 and 비교급)', 'The Earth is getting sicker and sicker.')],
 [('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'He runs <u>the fastest</u> than the other players.', 'He runs faster than the other players.'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'This restaurant is <u>the more expensive</u> in town.', 'This restaurant is the most expensive in town.'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'My dog is <u>more smarter</u> than my friend\'s dog.', "My dog is smarter than my friend's dog."),
  ('표를 보고 괄호 안의 말을 이용해 영작하시오.<br><span class="tb">Ed: 9살 · 155cm &nbsp;|&nbsp; Tom: 10살 · 150cm &nbsp;|&nbsp; Mike: 12살 · 160cm</span>', '(1) Tom은 Ed보다 나이가 많다. (old)<br>(2) Mike는 셋 중에서 가장 키가 크다. (tall)<br>(3) Tom은 셋 중에서 가장 키가 작다. (short)',
   '(1) Tom is older than Ed. (2) Mike is the tallest of the three. (3) Tom is the shortest of the three.'),
  ('용의자 정보를 보고 영작하시오.<br><span class="tb">Andres 176cm · Larry 173cm · Tim 182cm · Luca 166cm</span>', '(1) Tim은 Larry보다 키가 더 크다. (tall)<br>(2) Luca는 네 명 중에서 가장 키가 작다. (short, the four)',
   '(1) Tim is taller than Larry. (2) Luca is the shortest of the four.')]))
T.append(('2', 'There is / There are', '5과 · 프린트 No.14', [
  '형태: There + be동사 + 주어 ~ (~이(가) 있다) — there는 해석하지 않아요',
  'be동사는 뒤의 주어에 맞춰요: 단수·셀 수 없는 명사 → is / was, 복수 → are / were',
  '부정문: There is not(isn\'t) ~ / There are not(aren\'t) ~ · 의문문: Is there ~? / Are there ~?',
  '대답: Yes, there is(are). / No, there isn\'t(aren\'t).'],
 [('나무에 새 한 마리가 있습니다.', 'a bird, the tree', 'There is a bird in the tree.'),
  ('벽에 사진들이 있습니다.', 'pictures, the wall', 'There are pictures on the wall.'),
  ('그 상자 안에는 귀여운 인형이 있었다.', 'a cute doll, the box', 'There was a cute doll in the box.'),
  ('선반 위에 컵이 없습니다. (축약형으로)', 'a cup, the shelf', "There isn't a cup on the shelf."),
  ('정원에 꽃이 없습니다. (축약형으로)', 'flowers, the garden', "There aren't flowers in the garden."),
  ('A: 당신의 집 근처에 도서관이 있나요? &nbsp; B: 네, 있어요.', 'a library, near', 'A: Is there a library near your house? B: Yes, there is.'),
  ('A: 제 보고서에 실수가 있었나요? &nbsp; B: 아니요, 없었어요.', 'any mistakes, my report', "A: Were there any mistakes in my report? B: No, there weren't."),
  ('Yuna의 가족은 다섯 명이다. (There로 시작)', 'five members, Yuna\'s family', "There are five members in Yuna's family."),
  ('병에 물이 조금 있다.', 'some water, the bottle', 'There is some water in the bottle.')],
 [('네 명의 목격자가 있었다.', 'four eyewitnesses', 'There were four eyewitnesses.'),
  ('그림 곳곳에 케이크 조각들이 있었어요.', 'pieces of cake, all over', 'There were pieces of cake all over the painting.'),
  ('그림 근처에 휠체어도 있었어요.', 'also, a wheelchair, near', 'There was also a wheelchair near the painting.'),
  ('남은 음식이 많았다.', 'lots of leftovers', 'There were lots of leftovers.')],
 [('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', '<u>Is there</u> old computers on the desk?', 'Are there old computers on the desk?'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'There <u>aren\'t</u> much cheese on the pizza.', "There isn't much cheese on the pizza."),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'There <u>is</u> two cats over there.', 'There are two cats over there.'),
  ('질문에 알맞은 대답을 쓰시오. (긍정)', 'Is there a good restaurant around here?', 'Yes, there is.'),
  ('우리말에 맞게 There로 시작하는 문장 세 개를 쓰시오.', '우리 집 근처에 아름다운 공원이 있다. 그 공원에는 작은 호수가 있다. 호수 주변에는 꽃들이 있다.',
   'There is a beautiful park near my house. There is a small lake in the park. There are flowers around the lake.')]))
T.append(('3', 'to부정사의 명사적 용법', '6과 · 프린트 No.9', [
  'to + 동사원형이 명사처럼 쓰여 \'~하는 것, ~하기\'로 해석해요',
  '주어: To watch dramas is fun. — to부정사 주어는 단수 취급 → 동사는 is / brings / can',
  '목적어: want, hope, decide, plan + to부정사 (finish, enjoy는 -ing!)',
  '보어: My dream is to live a happy life. (~하는 것이다)'],
 [('요리하는 것은 즐거운 활동이 될 수 있다.', 'cook, can, a fun activity', 'To cook can be a fun activity.'),
  ('나는 기타 치는 것을 정말 좋아한다.', 'love, play', 'I love to play the guitar.'),
  ('내 꿈은 행복한 삶을 사는 것이다.', 'dream, live, a happy life', 'My dream is to live a happy life.'),
  ('드라마를 보는 것은 재밌다.', 'watch, dramas, fun', 'To watch dramas is fun.'),
  ('다른 사람들을 돕는 것은 행복을 가져다준다.', 'help, others, bring, happiness', 'To help others brings happiness.'),
  ('헬멧을 쓰는 것은 당신의 목숨을 구할 수 있다.', 'wear, a helmet, save', 'To wear a helmet can save your life.'),
  ('그들은 방을 청소하기로 결정했다.', 'decide, clean', 'They decided to clean the room.'),
  ('Kate는 책을 쓰기를 원했다.', 'want, write', 'Kate wanted to write a book.'),
  ('우리의 목표는 우리의 영어 실력을 향상하는 것이다.', 'goal, improve', 'Our goal is to improve our English.'),
  ('그의 취미는 그림을 그리는 것이다.', 'hobby, draw', 'His hobby is to draw pictures.')],
 [('여러분은 지구를 구하고 싶나요?', 'want, save, the Earth', 'Do you want to save the Earth?'),
  ('나는 새것을 사고 싶었다.', 'want, buy, a new one', 'I wanted to buy a new one.'),
  ('그래서 나는 그것을 수선해서 재사용하기로 결심했다.', 'decide, fix, reuse', 'So, I decided to fix it and reuse it.'),
  ('내 일은 촬영을 위한 완벽한 장소를 찾는 거예요. (7과)', 'job, find, perfect places, shooting', 'My job is to find perfect places for shooting.'),
  ('나는 여행하는 것을 좋아하고 도전을 즐긴다. (7과)', 'like, travel, enjoy, challenges', 'I like to travel and enjoy challenges.')],
 [('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'She loves <u>play</u> the piano.', 'She loves to play the piano.'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'He decided <u>staying</u> home.', 'He decided to stay home.'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'To watch dramas <u>are</u> fun.', 'To watch dramas is fun.'),
  ('&lt;보기&gt;에서 골라 to부정사로 영작하시오. &nbsp;&lt;보기&gt; ride · go · take', '(1) 친구들과 나는 놀이동산에 갈 계획이다. (plan)<br>(2) 우리는 롤러코스터 타기를 희망한다. (hope)<br>(3) 우리는 사진을 많이 찍고 싶다. (want, lots of)',
   '(1) My friends and I plan to go to the amusement park. (2) We hope to ride the roller coaster. (3) We want to take lots of pictures.'),
  ('to부정사를 주어로 써서 영작하시오.', '친구들에게 친절한 것은 중요하다. (be kind to, important)', 'To be kind to your friends is important.')]))
T.append(('4', '접속사 that', '6과 · 프린트 No.9', [
  'that + 주어 + 동사 = \'~라는 것, ~라고\' — 문장 속에서 목적어나 보어',
  '목적어: I think (that) the book is fun. — 동사(think, believe, know, hear, hope, learn) 뒤의 that은 생략 가능',
  '보어: Good news is that Bryan finally got a job. (~라는 것이다)',
  '헷갈림 주의: That is my book.(지시대명사) / that car(지시형용사)는 접속사가 아니에요'],
 [('나는 그 책이 재미있다고 생각한다.', 'think, the book, fun', 'I think (that) the book is fun.'),
  ('좋은 소식은 Bryan이 마침내 취직을 했다는 것이다.', 'good news, finally, get a job', 'Good news is that Bryan finally got a job.'),
  ('나는 김 선생님이 우리 학교에서 최고의 선생님이라고 믿는다.', 'believe, the best teacher', 'I believe (that) Mr. Kim is the best teacher in our school.'),
  ('우리는 그가 거짓말을 하고 있다고 생각한다.', 'think, lie', 'We think (that) he is lying.'),
  ('그들은 그 과학자가 노벨상을 받았다는 것을 들었다.', 'hear, win, a Nobel Prize', 'They heard (that) the scientist won a Nobel Prize.'),
  ('그는 모든 것이 좋아질 거라고 생각한다.', 'think, everything, will be okay', 'He thinks (that) everything will be okay.'),
  ('나는 우리가 곧 만날 수 있다고 믿는다.', 'believe, can, soon', 'I believe (that) we can meet soon.'),
  ('나는 네가 아팠다는 것을 몰랐다.', 'know, sick', "I didn't know (that) you were sick."),
  ('나는 그가 곧 나아지기를 바란다.', 'hope, get better', 'I hope (that) he will get better soon.')],
 [('나는 재사용이 제로 웨이스트 생활에 중요하다고 배웠다.', 'learn, reusing, zero-waste living', 'I learned that reusing is important for zero-waste living.'),
  ('나는 가방이 완벽해 보인다고 생각하진 않는다.', "don't think, look perfect", "I don't think that the bag looks perfect."),
  ('나는 플라스틱은 절대로 완전히 없어지지 않는다고 들었다.', 'hear, never, go away, completely', 'I heard that plastic never goes away completely.')],
 [('두 문장을 that을 이용해 한 문장으로 쓰시오.', 'I think. + Swimming is a good exercise.', 'I think that swimming is a good exercise.'),
  ('두 문장을 that을 이용해 한 문장으로 쓰시오.', 'Do you believe? + The answer is correct.', 'Do you believe that the answer is correct?'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'She believes that her children <u>is</u> smart.', 'She believes that her children are smart.'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'He wants <u>that</u> visit there again.', 'He wants to visit there again.'),
  ('우리말에 맞게 영작하시오.', '그녀는 비가 곧 그치기를 바란다. (hope, stop)', 'She hopes (that) the rain will stop soon.')]))
T.append(('5', 'to부정사의 부사적 용법', '7과 · 프린트 No.3', [
  '목적 (~하기 위해): We recycle to reduce waste. / To stay healthy, eat fruits.',
  '감정의 원인 (~해서): glad / happy / excited / sad + to부정사',
  '결과 ((…해서) ~하다): The boy grew up to be a great musician. / Greg lived to be ninety.',
  '형용사 수식 (~하기에): fun / difficult / easy + to부정사'],
 [('나는 아침 식사를 준비하기 위해 일찍 일어났다.', 'get up, prepare', 'I got up early to prepare breakfast.'),
  ('더 많이 배우기 위해, 나는 질문을 한다.', 'learn, ask questions', 'To learn more, I ask questions.'),
  ('우리는 쓰레기를 줄이기 위해 재활용한다.', 'recycle, reduce, waste', 'We recycle to reduce waste.'),
  ('건강을 유지하기 위해, 과일을 먹어라.', 'stay healthy, eat', 'To stay healthy, eat fruits.'),
  ('당신을 만나서 정말 기뻐요.', 'so glad, meet', "I'm so glad to meet you."),
  ('그들은 그 가수를 직접 봐서 신났다.', 'excited, see, in person', 'They were excited to see the singer in person.'),
  ('그 소년은 자라서 훌륭한 음악가가 되었다.', 'grow up, be, musician', 'The boy grew up to be a great musician.'),
  ('Greg는 90살까지 살았다.', 'live, be, ninety', 'Greg lived to be ninety.'),
  ('그 퀴즈는 풀기에 재미있다.', 'fun, solve', 'The quiz is fun to solve.'),
  ('그 질문은 대답하기에 어려웠다.', 'difficult, answer', 'The question was difficult to answer.')],
 [('많은 사람들이 이 영화를 만들기 위해 열심히 일하고 있다.', 'a lot of, work hard, create', 'A lot of people are working hard to create this movie.'),
  ('그들의 행복한 순간을 포착하기 위해, 나는 드론을 사용할 것이다.', 'capture, moments, be going to, drones', "To capture their happy moments, I'm going to use drones."),
  ('나는 그를 진정시키기 위해 수신호를 사용한다.', 'hand signals, calm', 'I use hand signals to calm him.'),
  ('더 좋은 이야기를 만들기 위해서, 나는 장면의 순서를 바꿀 수 있다.', 'create, better, change, the order of scenes', 'To create a better story, I can change the order of scenes.')],
 [('to부정사를 이용해 질문에 답하시오.<br><span class="tb">They are going to the gym. They\'ll exercise for an hour.</span>', 'Q: Why are they going to the gym?<br>A: They are going to the gym ____________ for an hour.', 'They are going to the gym to exercise for an hour.'),
  ('괄호 안의 말을 이용해 영작하시오.', '건강을 유지하기 위해 그녀는 매일 요가를 한다. (stay healthy, do yoga)', 'To stay healthy, she does yoga every day. (= She does yoga every day to stay healthy.)'),
  ('괄호 안의 말을 이용해 영작하시오.', '그는 아이들을 보기 위해 집에 일찍 왔다. (his kids, see)', 'He came home early to see his kids.'),
  ('괄호 안의 말을 이용해 영작하시오.', '나는 사진을 찍기 위해 스마트폰을 사용한다. (take, pictures)', 'I use my smartphone to take pictures.'),
  ('&lt;보기&gt;에서 골라 목적의 의미가 되도록 영작하시오. &nbsp;&lt;보기&gt; catch · get · go', '(1) 그는 공을 잡기 위해 빨리 달렸다.<br>(2) 그들은 좋은 자리를 얻기 위해 일찍 떠났다.<br>(3) 우리는 여행을 가기 위해 돈을 모았다.',
   '(1) He ran fast to catch the ball. (2) They left early to get good seats. (3) We saved money to go on a trip.')]))
T.append(('6', '시간의 부사절 (when · before · after)', '7과 · 프린트 No.3', [
  'when(~할 때) · before(~하기 전에) · after(~한 후에) + 주어 + 동사',
  '부사절이 앞에 오면 콤마(,): When I hear that song, I feel happy. / 뒤에 오면 콤마 없이: I listen to music when I\'m free.',
  '시간의 부사절에서는 미래의 일도 현재시제: When Amy arrives(✘ will arrive), we will have dinner.',
  '의문사 When?(언제)과 구별: When did she meet him?(의문사) ↔ When he opened the gift, …(접속사)'],
 [('나는 시간이 날 때 음악을 듣는다.', 'listen to, free', "I listen to music when I'm free."),
  ('내가 그 노래를 들을 때, 나는 행복하다.', 'hear, that song, feel happy', 'When I hear that song, I feel happy.'),
  ('내가 피곤할 때, 나는 낮잠을 잔다.', 'feel tired, take a nap', 'When I feel tired, I take a nap.'),
  ('나는 자기 전에 책을 읽는다.', 'read, go to bed', 'I read a book before I go to bed.'),
  ('Kevin은 숙제를 한 후에, 밖에서 놀았다.', 'do his homework, play outside', 'After Kevin did his homework, he played outside.'),
  ('Amy가 도착할 때, 우리는 저녁을 먹을 것이다.', 'arrive, have dinner', 'When Amy arrives, we will have dinner.'),
  ('나는 숙제를 끝내고 나서 컴퓨터 게임을 할 것이다.', 'finish, play computer games', 'After I finish my homework, I will play computer games.'),
  ('너는 수영하기 전에 준비운동을 해야 한다.', 'need to, warm up, swim', 'You need to warm up before you swim.'),
  ('도움이 필요했을 때 그녀는 내게 전화했다.', 'call, need help', 'She called me when she needed help.'),
  ('그는 숙제를 끝낸 뒤에 핸드폰 게임을 했다.', 'finish, play a mobile game', 'After he finished his homework, he played a mobile game.')],
 [('내 일은 촬영이 끝나고 나서 시작된다.', 'work, begin, the shooting, over', 'My work begins after the shooting is over.'),
  ('Max는 주변에 사람들이 많을 때 가끔 너무 흥분한다.', 'sometimes, get excited, a lot of people, around', 'Max sometimes gets too excited when a lot of people are around.'),
  ('나는 야외 촬영장에서 녹음하는 게 쉽지 않을 때 작업실에서 음향 효과를 만든다.', 'create, sound effects, studio, recording on location', 'I create sound effects in my studio when recording on location is not easy.')],
 [('두 문장의 뜻이 같도록 After로 시작하는 문장을 쓰시오.', 'I had breakfast, and then I started studying.', 'After I had breakfast, I started studying.'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', '<u>Before I will go home</u>, I will check my homework.', 'Before I go home, I will check my homework.'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', '<u>After school will be over</u>, I\'ll go to the gym.', "After school is over, I'll go to the gym."),
  ('알맞은 접속사(when, before, after)를 넣어 영작하시오.', '(1) 그녀는 피곤할 때 낮잠을 잔다.<br>(2) 떠나기 전에 모든 창문을 닫아라.<br>(3) 그는 약을 먹은 후에 나아졌다.',
   "(1) She takes a nap when she's tired. (2) Before you leave, close all the windows. (3) He got better after he took the medicine."),
  ('우리말에 맞게 영작하시오.', '비가 그친 후에 밖에 나가자. (let\'s, go out, stop raining)', "Let's go out after it stops raining.")]))
import re as _re
from inv import INV
def norm(x): return _re.sub(r"[^a-z0-9' ]", ' ', x.lower().replace('’', "'").replace('(that)', 'that')).split()
def covered(en, pool): return ' '.join(norm(en)) in pool
DX = {}
for _i, t in enumerate(T):
    pool = ' '.join(' '.join(norm(a[2])) for a in t[4] + t[5] + t[6])
    DX[_i] = [x for x in INV[_i + 1] if not covered(x[0], pool)]
    for x in INV[_i + 1]: assert covered(x[0], pool + ' ' + ' '.join(' '.join(norm(d[0])) for d in DX[_i])), x
def L(n=1): return '<div class="ln"></div>' * n
def page(part=1):
    out = []
    for no, ti, src, core, A, B, C in T:
        if part == 2:
            D = DX[int(no) - 1]
            s = '<section class="topic"><h2><span class="no">%s</span>%s <small>%s · 2차</small></h2><div class="core"><b>핵심</b><ul>%s</ul></div>' % (no, ti, src, ''.join('<li>%s</li>' % c for c in core))
            s += '<h3>프린트 문장 영작 2차 <small>1차에서 다루지 않은 프린트 문장 전부예요 (Exercise의 틀린 선지는 바르게 고친 문장).</small></h3><ol class="q d">'
            for en, ko, hint in D: s += '<li><span class="ko">%s</span>%s%s</li>' % (ko, (' <span class="hint">(%s)</span>' % E_(hint)) if hint else '', L(1 if len(en) < 62 else 2))
            out.append(s + '</ol></section>'); continue
        s = '<section class="topic"><h2><span class="no">%s</span>%s <small>%s</small></h2><div class="core"><b>핵심</b><ul>%s</ul></div>' % (no, ti, src, ''.join('<li>%s</li>' % c for c in core))
        s += '<h3>A. 프린트 예문 영작 <small>학교 프린트에 나온 문장이에요. 우리말을 보고 영어로 쓰세요.</small></h3><ol class="q">'
        for ko, hint, ans in A: s += '<li><span class="ko">%s</span> <span class="hint">(%s)</span>%s</li>' % (ko, E_(hint), L(1 if len(ans) < 60 else 2))
        s += '</ol><h3>B. 본문 속 문법 문장 영작 <small>교과서 본문에서 이 문법이 쓰인 문장이에요. 시험에 그대로 나와요!</small></h3><ol class="q">'
        for ko, hint, ans in B: s += '<li><span class="ko">%s</span> <span class="hint">(%s)</span>%s</li>' % (ko, E_(hint), L(1 if len(ans) < 60 else 2))
        s += '</ol><h3>C. 서술형 실전</h3><ol class="q">'
        for ins, prob, ans in C:
            n = 3 if ans.startswith('(1)') or len(ans) > 90 else (2 if len(ans) > 55 else 1)
            s += '<li><span class="ins">%s</span><div class="prob">%s</div>%s</li>' % (ins, prob, L(n))
        s += '</ol></section>'
        out.append(s)
    return ''.join(out)
def key(part=1):
    if part == 2:
        o = ['<section class="key"><h1>2차 정답 (선생님·채점용)</h1><p class="kn">※ 축약형·that 생략은 써도 되고 안 써도 돼요.</p>']
        for k, t in enumerate(T): o.append('<h2 class="kh">%s. %s</h2><div class="kc">%s</div>' % (t[0], t[1], ' '.join('%d) %s' % (i + 1, E_(d[0])) for i, d in enumerate(DX[k]))))
        return ''.join(o) + '</section>'
    out = ['<section class="key"><h1>정답 (선생님·채점용)</h1><p class="kn">※ that 생략, 축약형(I\'m / isn\'t) 등 괄호 속 표현은 써도 되고 안 써도 돼요. 부사절·to부정사(목적)는 문장 앞·뒤 어디에 와도 정답이에요(앞에 오면 콤마).</p>']
    for k, (no, ti, src, core, A, B, C) in enumerate(T):
        out.append('<h2 class="kh">%s. %s</h2><div class="kc"><b>A</b> %s<br><b>B</b> %s<br><b>C</b> %s%s</div>' % (no, ti,
            ' '.join('%d) %s' % (i + 1, E_(a[2])) for i, a in enumerate(A)), ' '.join('%d) %s' % (i + 1, E_(b[2])) for i, b in enumerate(B)), ' '.join('%d) %s' % (i + 1, E_(c[2])) for i, c in enumerate(C)), ''))
    out.append('</section>')
    return ''.join(out)
CSS = '''<style>
@page { size: A4; margin: 12mm 13mm 14mm }
body { font-family: 'Noto Sans KR', sans-serif; font-size: 10pt; color: #111; margin: 0; line-height: 1.45 }
.hd { border: 2px solid #111; padding: 6px 10px; display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px }
.hd h1 { font-size: 14pt; margin: 0 } .hd .nm { font-size: 9.5pt } .hd small { display: block; font-weight: 400; font-size: 8.8pt; color: #333 }
.topic { break-before: page } .topic:first-of-type { break-before: auto }
h2 { font-size: 13pt; margin: 2px 0 6px; border-bottom: 2px solid #111; padding-bottom: 3px }
h2 .no { display: inline-block; background: #111; color: #fff; width: 1.5em; text-align: center; margin-right: 6px; border-radius: 3px }
h2 small { font-size: 9pt; font-weight: 500; color: #555; margin-left: 6px }
.core { background: #f2f4f7; border: 1px solid #c9cfd8; border-radius: 5px; padding: 5px 10px; font-size: 9.2pt; margin-bottom: 6px }
.core ul { margin: 2px 0 0 16px; padding: 0 } .core li { margin: 1px 0 }
h3 { font-size: 10.5pt; margin: 9px 0 3px; break-after: avoid } h3 small { font-weight: 400; color: #555; font-size: 8.6pt; margin-left: 4px }
ol.q { margin: 0; padding-left: 20px } ol.q li { margin: 0 0 5px; break-inside: avoid } ol.d li { margin-bottom: 3px }
.ko { font-weight: 500 } .hint { color: #555; font-size: 9pt; font-family: 'Noto Sans', 'Noto Sans KR', sans-serif }
.ins { font-size: 9.3pt; color: #222 } .prob { font-family: 'Noto Serif', 'Noto Sans KR', serif; margin: 2px 0 0 } .tb { display: inline-block; border: 1px solid #888; padding: 1px 6px; margin-top: 2px; font-size: 9pt }
.ln { border-bottom: 1px solid #777; height: 1.9em }
.key { break-before: page; font-size: 9pt } .key h1 { font-size: 13pt; margin: 0 0 4px } .kn { color: #444; margin: 0 0 6px }
.kh { font-size: 10.5pt; border-bottom: 1px solid #111; margin: 8px 0 3px } .kc { line-height: 1.55 }
</style>'''
def HTMLF(part):
  return ('<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>중산중1 5·6·7과 문법 영작 워크시트</title>'
        '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700&family=Noto+Serif:wght@400;700&family=Noto+Sans:wght@400&display=swap" rel="stylesheet">' + CSS + '</head><body>'
        '<div class="hd"><h1>중산중1 동아(윤정미) 5·6·7과 문법 영작 워크시트 ' + ('1차' if part == 1 else '2차') + '<small>학교 프린트 No.14(5과) · No.9(6과) · No.3(7과) 문법 — ' + ('개념 예문 · 본문 문장 · 서술형' if part == 1 else '1차에 없던 프린트 문장 전부 (1차 + 2차 = 프린트 문장 237개 모두)') + '</small></h1><div class="nm">학년 &nbsp;&nbsp; 반 &nbsp;&nbsp; 번 &nbsp; 이름: ____________</div></div>'
        + page(part) + key(part) + '</body></html>')
if __name__ == '__main__':
    import os
    os.makedirs('/home/claude/work/m1gw', exist_ok=True)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for part, fn in ((1, '중산중1_5-7과_문법영작_워크시트.pdf'), (2, '중산중1_5-7과_문법영작_워크시트_2차.pdf')):
            open('/home/claude/work/m1gw/ws%d.html' % part, 'w').write(HTMLF(part))
            pg.goto('file:///home/claude/work/m1gw/ws%d.html' % part); pg.wait_for_timeout(1200)
            pg.pdf(path='/home/claude/work/m1gw/' + fn, format='A4', print_background=True, prefer_css_page_size=True, display_header_footer=True,
                   header_template='<div></div>', footer_template='<div style="width:100%%;text-align:center;font-size:8pt;font-family:sans-serif">중산중1 5·6·7과 문법 영작 워크시트 %d차 · <span class="pageNumber"></span>/<span class="totalPages"></span></div>' % part,
                   margin={'top': '12mm', 'bottom': '14mm', 'left': '13mm', 'right': '13mm'})
        b.close()
    print('1차', sum(len(t[4]) + len(t[5]) + len(t[6]) for t in T), '2차', sum(len(DX[i]) for i in DX), [len(DX[i]) for i in DX], '프린트 문장', sum(len(v) for v in INV.values()), '전부 포함 OK')

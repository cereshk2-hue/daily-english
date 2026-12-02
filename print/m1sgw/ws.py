# 12/2 심학중1 천재(소영순) 4·5·6과 학교 프린트 문법 → 영작 완벽 대비 워크시트 (중산중1 print/m1gw 형식)
#  업로드 프린트 32쪽: 4과 Grammar(동명사·과거시제) + 4과 문법 Check Up + 동사 원형·과거형 50문항 + 3단 변화표,
#  5과 Grammar(비교급·최상급), 6과 Grammar(to부정사 부사적 용법·접속사) + 맨 뒤 '6과 문법확인 문제'
#  선생님 말씀: 등위접속사 · 종속접속사 + 맨 뒤 문법 프린트를 잘 보라 → 접속사 2주제 + 문법확인 문제 완전 대비 주제를 따로 둠
#  주제마다 핵심 · A 프린트 예문 영작 · B 본문 속 문법 문장 영작(교과서 원문 그대로, check()) · C 서술형 실전
import html, re, sys, os
E_ = lambda s: html.escape(s, quote=False)
T = []  # (번호, 제목, 출처, 핵심[], A[(ko, hint, ans)], B[(ko, hint, ans)], C[(지시, 문제, ans)])
T.append(('1', '동명사', '4과 Grammar A · 4과 문법 Check Up', [
  '형태·의미: 동사원형 + -ing → \'~하는 것, ~하기\' (draw-drawing · make-making(e 빼고) · lie-lying(ie → y) · cut-cutting(자음 한 번 더))',
  '역할 3가지: 주어(Watching movies <b>is</b> fun. — 단수 취급) · 목적어(Peter likes singing.) · 보어(My hobby is playing tennis.) + 전치사 뒤(good at drawing)',
  '동명사만 목적어로: enjoy · finish · stop · practice · mind ↔ plan · want · hope · decide는 to부정사 (I planned to visit Canada.)',
  'and로 이어지면 같은 형태: singing and dancing (dance ✘)'],
 [('액션 영화를 보는 것은 재미있다.', 'watch, action movies, fun', 'Watching action movies is fun.'),
  ('Peter는 노래하는 것과 춤추는 것을 좋아한다.', 'like, sing, dance', 'Peter likes singing and dancing.'),
  ('내 취미는 테니스를 치는 것이다.', 'hobby, play tennis', 'My hobby is playing tennis.'),
  ('그는 책 읽는 것을 즐긴다.', 'enjoy, read books', 'He enjoys reading books.'),
  ('나는 기타 치는 것을 연습했다.', 'practice, play the guitar', 'I practiced playing the guitar.'),
  ('나는 캐나다를 방문할 계획을 세웠다.', 'plan, visit Canada', 'I planned to visit Canada.'),
  ('나는 축구하기, 자전거 타기, 수영하기를 아주 좋아한다.', 'love, play soccer, ride a bicycle, swim', 'I love playing soccer, riding a bicycle, and swimming.'),
  ('이 활동들을 하는 것은 나를 활동적이고 건강하게 해 준다.', 'do these activities, keep, active and healthy', 'Doing these activities keeps me active and healthy.'),
  ('내가 가장 좋아하는 활동은 수영하는 것이다.', 'favorite activity, swim', 'My favorite activity is swimming.'),
  ('수영하는 것은 건강에 좋다.', 'swim, good for your health', 'Swimming is good for your health.'),
  ('우리는 오후 5시에 일하는 것을 멈췄다.', 'stop, work, at 5 p.m.', 'We stopped working at 5 p.m.'),
  ('그들은 살사 춤을 추는 것에 관심이 있다.', 'be interested in, dance salsa', 'They are interested in dancing salsa.'),
  ('나는 몇 분 동안 기다리는 것은 상관없다.', 'don\'t mind, wait, for a few minutes', 'I don\'t mind waiting for a few minutes.'),
  ('그 아이는 매일 피아노 치는 것을 연습했다.', 'practice, play the piano, every day', 'The child practiced playing the piano every day.'),
  ('문을 닫아 주시겠어요? (Do you mind로)', 'mind, close the door', 'Do you mind closing the door?'),
  ('Jack은 벽을 칠하는 것을 잘한다.', 'be good at, paint walls', 'Jack is good at painting walls.')],
 [('우리는 정원에서 걷는 것을 즐겼다.', 'enjoy, walk, in the garden', 'We enjoyed walking in the garden.'),
  ('파란 바다와 초록 섬들을 보는 것은 환상적이었다!', 'see, the blue ocean, the green islands, fantastic', 'Seeing the blue ocean and the green islands was fantastic!'),
  ('저는 잠수하는 것과 아름다운 바다에서 시간을 보내는 것을 아주 좋아합니다. (6과)', 'love, dive, spend time', 'I love diving and spending time in the beautiful sea.'),
  ('나는 자연에 관한 영화를 만드는 데 관심이 있어. (6과 대화)', 'be interested in, make movies, about nature', 'I\'m interested in making movies about nature.')],
 [('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'He enjoys <u>to read</u> comic books.', 'He enjoys reading comic books.'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'Playing with friends <u>make</u> me happy.', 'Playing with friends makes me happy.'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'He is good at <u>draw</u> pictures.', 'He is good at drawing pictures.'),
  ('다음 동사의 동명사(-ing)를 쓰시오.', '(1) stop &nbsp; (2) lie &nbsp; (3) swim &nbsp; (4) write &nbsp; (5) travel &nbsp; (6) make', '(1) stopping (2) lying (3) swimming (4) writing (5) traveling (6) making'),
  ('밑줄 친 동명사의 쓰임을 (주어 / 목적어 / 보어)로 쓰시오.', '(1) My hobby is <u>drawing</u>. &nbsp; (2) <u>Dancing</u> is great fun. &nbsp; (3) We stopped <u>working</u> at 5 p.m.', '(1) 보어 (2) 주어 (3) 목적어'),
  ('&lt;조건&gt;에 맞게 영작하시오. &lt;조건&gt; finish, do를 쓸 것 · 과거시제', '나는 숙제하는 것을 끝냈다.', 'I finished doing my homework.')]))
T.append(('2', '과거시제 (be동사 · 일반동사 · 부정문 · 의문문)', '4과 Grammar B · Check Up · 동사 원형·과거형 50문항', [
  'be동사: am/is → was, are → were · 부정 wasn\'t/weren\'t · 의문 Was/Were + 주어 ~?',
  '일반동사 규칙: -ed(talked) · -d(baked) · 자음+y → ied(studied) · 단모음+단자음 → 자음 한 번 더 + ed(stopped)',
  '불규칙: go-went · eat-ate · break-broke · leave-left · write-wrote · fall-fell · tell-told · fly-flew · forget-forgot · sell-sold · begin-began · cut-cut · get-got',
  '부정문: didn\'t + 동사원형 (didn\'t went ✘) · 의문문: Did + 주어 + 동사원형 ~? (Did you saw ✘)'],
 [('나는 어젯밤 배가 고팠다.', 'hungry, last night', 'I was hungry last night.'),
  ('그때 우리는 젊었다.', 'young, then', 'We were young then.'),
  ('그는 행복하지 않았다. (축약형으로)', 'happy', 'He wasn\'t happy.'),
  ('나는 그곳에 가지 않았다. (축약형으로)', 'go, there', 'I didn\'t go there.'),
  ('너는 어제 피곤했니?', 'tired, yesterday', 'Were you tired yesterday?'),
  ('그는 설거지를 했니?', 'wash the dishes', 'Did he wash the dishes?'),
  ('그는 어제 그의 방을 청소했다.', 'clean, room', 'He cleaned his room yesterday.'),
  ('그녀는 지난주에 다리가 부러졌다.', 'break, leg', 'She broke her leg last week.'),
  ('너는 지난 주말에 무엇을 했니?', 'do, last weekend', 'What did you do last weekend?'),
  ('내 남동생은 10분 전에 떠났다.', 'little brother, leave, ago', 'My little brother left 10 minutes ago.'),
  ('그 유명한 작가는 2020년에 이 책을 썼다.', 'famous writer, write', 'The famous writer wrote this book in 2020.'),
  ('그는 어제 피아노를 치지 않았다.', 'play the piano', 'He didn\'t play the piano yesterday.'),
  ('그녀는 어제 자기 방을 청소했니?', 'clean, room', 'Did she clean her room yesterday?'),
  ('Tom은 어제 학교에 가지 않았다. (did not으로)', 'go to school', 'Tom did not go to school yesterday.'),
  ('나는 어젯밤에 늦게 잤다.', 'go to bed, late, last night', 'I went to bed late last night.'),
  ('너는 그 영화를 봤니?', 'see, that movie', 'Did you see that movie?'),
  ('어젯밤 나무에서 많은 잎들이 떨어졌다.', 'many leaves, fall, from the tree', 'Many leaves fell from the tree last night.'),
  ('그녀는 어젯밤 우리에게 무서운 이야기를 해 주었다.', 'tell, a scary story', 'She told us a scary story last night.'),
  ('그 새는 하늘 높이 날아갔다.', 'fly, high, in the sky', 'The bird flew high in the sky.'),
  ('나는 그녀의 이름을 잊어버렸다.', 'forget, name', 'I forgot her name.')],
 [('여름 방학 동안, William은 가족과 함께 한국 여기저기를 여행했다.', 'during, travel around Korea', 'During the summer vacation, William traveled around Korea with his family.'),
  ('그것은 다른 종류의 김밥과 달랐다. (축약형으로)', 'like, other types of gimbap', 'It wasn\'t like other types of gimbap.'),
  ('나는 이 음식의 역사에 관해 들었다.', 'hear about, the history', 'I heard about the history of this food.'),
  ('나중에, 나는 돔베의 의미에 대해 배웠다.', 'later, learn about, the meaning', 'Later, I learned about the meaning of dombe.'),
  ('토요일에 제빵 수업을 들으러 갔어. (4과 대화)', 'go to, a baking class', 'I went to a baking class on Saturday.'),
  ('나는 사과 파이와 초콜릿 쿠키를 만들었어. (4과 대화)', 'make, apple pies', 'I made apple pies and chocolate cookies.')],
 [('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'I <u>am</u> very tired last night.', 'I was very tired last night.'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'The class <u>begined</u> at nine o\'clock yesterday.', 'The class began at nine o\'clock yesterday.'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'She <u>cutted</u> the paper with scissors yesterday.', 'She cut the paper with scissors yesterday.'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'Did you <u>knew</u> the answer?', 'Did you know the answer?'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'He didn\'t <u>paid</u> for the ice cream.', 'He didn\'t pay for the ice cream.'),
  ('다음 문장을 (1) 부정문 (2) 의문문으로 바꿔 쓰시오.', 'They won the soccer game last Friday.', '(1) They didn\'t win the soccer game last Friday. (2) Did they win the soccer game last Friday?'),
  ('주어진 단어를 배열하시오. (필요하면 어형을 바꿀 것)', '( yesterday / Tom / not / go / do / to school )', 'Tom did not go to school yesterday.')]))
T.append(('3', '비교급', '5과 Grammar A', [
  '의미·형태: 두 대상 비교 → 주어 + 동사 + 비교급 + than + 비교 대상 (~보다 더 …한)',
  '만드는 법: high-higher · nice-nicer · dry-drier(y → i) · hot-hotter · big-bigger(자음 한 번 더)',
  '3음절 이상, -ous·-ful·-ly·-ish: more + 원급 (more interesting · more curious · more helpful · more slowly)',
  '불규칙: good/well-better · bad/ill-worse · many/much-more · little-less · far-farther/further'],
 [('이 체육관은 우리 운동장보다 더 크다.', 'gym, large, playground', 'This gym is larger than our playground.'),
  ('수박은 오렌지보다 더 무겁다.', 'a watermelon, heavy, an orange', 'A watermelon is heavier than an orange.'),
  ('과학 시험은 수학 시험보다 더 어려웠다.', 'science exam, difficult, math exam', 'The science exam was more difficult than the math exam.'),
  ('새 극장은 옛 극장보다 더 넓은 화면을 가지고 있다.', 'the new theater, wide, screens, the old one', 'The new theater has wider screens than the old one.'),
  ('나는 내 남동생보다 더 바쁘다.', 'busy, brother', 'I am busier than my brother.'),
  ('이 셔츠는 저 티셔츠보다 더 비싸다.', 'shirt, expensive, that T-shirt', 'This shirt is more expensive than that T-shirt.'),
  ('그 폭풍은 어제보다 더 약하다.', 'the storm, weak, yesterday', 'The storm is weaker than yesterday.')],
 [('Jo는 El보다 키가 더 컸고, 그래서 Jo는 혼자서 식물에 물을 줄 수 있었다.', 'tall, so, water the plants, alone', 'Jo was taller than El, so Jo could water the plants alone.'),
  ('El은 매일 더 작아지는 기분이었다.', 'feel, small, every day', 'El felt smaller every day.'),
  ('이 배는 다른 배들보다 더 튼튼합니다. (6과)', 'ship, strong, other ships', 'This ship is stronger than other ships.'),
  ('너는 이번에는 더 잘할 거야. (5과 대화)', 'do, well, this time', 'You\'ll do better this time.')],
 [('다음 단어의 비교급을 쓰시오.', '(1) high (2) nice (3) dry (4) hot (5) curious (6) good (7) bad (8) many (9) little (10) far', '(1) higher (2) nicer (3) drier (4) hotter (5) more curious (6) better (7) worse (8) more (9) less (10) farther[further]'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'My bag is <u>more heavy</u> than yours.', 'My bag is heavier than yours.'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'The math exam was <u>difficulter</u> than the English exam.', 'The math exam was more difficult than the English exam.'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'Today is <u>hoter</u> than yesterday.', 'Today is hotter than yesterday.'),
  ('표를 보고 괄호 안의 말을 이용해 비교급 문장을 쓰시오.<br><span class="tb">Mina: 13살 · 150cm &nbsp;|&nbsp; Jun: 14살 · 158cm</span>', '(1) Jun은 Mina보다 키가 더 크다. (tall)<br>(2) Mina는 Jun보다 더 어리다. (young)', '(1) Jun is taller than Mina. (2) Mina is younger than Jun.')]))
T.append(('4', '최상급', '5과 Grammar B', [
  '의미·형태: 셋 이상 중 가장 → 주어 + 동사 + the + 최상급 + 범위(in + 장소·집단 / of + 비교 대상)',
  '만드는 법: high-highest · nice-nicest · dry-driest · hot-hottest · big-biggest',
  '3음절 이상, -ous·-ful·-ly: the most + 원급 (the most interesting · the most beautiful · the most slowly)',
  '불규칙: good-best · bad-worst · many/much-most · little-least · 최상급 앞 the 빠뜨리지 않기!'],
 [('Tom은 그의 반에서 키가 가장 크다.', 'tall, class', 'Tom is the tallest in his class.'),
  ('한국에서는 겨울이 가장 건조한 계절이다.', 'winter, dry, season', 'Winter is the driest season in Korea.'),
  ('트롤은 그 영화에서 가장 이상한 괴물이었다.', 'the troll, strange, monster', 'The troll was the strangest monster of[in] the movie.'),
  ('그는 그의 팀에서 가장 힘이 센 선수이다.', 'strong, player, team', 'He is the strongest player in his team.'),
  ('이것은 이 가게에서 가장 아름다운 꽃이다.', 'beautiful, flower, store', 'This is the most beautiful flower in this store.')],
 [('El과 Jo는 반에서 가장 작은 학생들이었다.', 'small, students, in the class', 'El and Jo were the smallest students in the class.'),
  ('그 화분에는 꽃이 없는 가장 작은 식물이 있었다.', 'small, plant, with no flowers', 'It had the smallest plant with no flowers.')],
 [('다음 단어의 최상급을 쓰시오.', '(1) long (2) large (3) cute (4) funny (5) big (6) beautiful (7) slowly (8) good (9) bad (10) many', '(1) longest (2) largest (3) cutest (4) funniest (5) biggest (6) most beautiful (7) most slowly (8) best (9) worst (10) most'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'She is the <u>most smart</u> girl in our school.', 'She is the smartest girl in our school.'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'This is the <u>bigest</u> pizza in the shop.', 'This is the biggest pizza in the shop.'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'He is <u>tallest</u> boy in my class.', 'He is the tallest boy in my class.'),
  ('표를 보고 영작하시오.<br><span class="tb">Ann: 12살 · 145cm &nbsp;|&nbsp; Ben: 14살 · 160cm &nbsp;|&nbsp; Cathy: 13살 · 152cm</span>', '(1) Ben은 셋 중에서 가장 키가 크다. (tall, the three)<br>(2) Ann은 셋 중에서 가장 어리다. (young)<br>(3) Cathy는 Ann보다 나이가 더 많다. (old)', '(1) Ben is the tallest of the three. (2) Ann is the youngest of the three. (3) Cathy is older than Ann.')]))
T.append(('5', 'to부정사의 부사적 용법 (목적 · 결과 · 감정의 원인 · 판단의 근거)', '6과 Grammar A · 6과 문법확인 문제 1·4·5', [
  'to + 동사원형이 명사(He likes to dance.) · 형용사(something to drink) · 부사처럼 쓰여요',
  '부사적 용법: 목적 ★(~하기 위해) · 결과(grew up to be ~ 자라서 ~가 되다) · 감정의 원인(happy to hear ~해서) · 판단의 근거(must be angry to say so ~하다니)',
  '목적의 to부정사 = in order to = so as to',
  '구별: want/need/like + to부정사 = 명사적(목적어) — We need to go. (목적 ✘)'],
 [('그는 춤추는 것을 좋아한다. (명사적 용법)', 'like, dance', 'He likes to dance.'),
  ('그녀는 마실 것이 필요하다. (형용사적 용법)', 'need, something, drink', 'She needs something to drink.'),
  ('나는 시험에 통과하기 위해 열심히 공부했다.', 'study hard, pass the exam', 'I studied hard to pass the exam.'),
  ('그는 공을 잡기 위해 글러브를 낀다.', 'wear a glove, catch', 'He wears a glove to catch the ball.'),
  ('그녀는 자라서 교사가 되었다.', 'grow up, be, a teacher', 'She grew up to be a teacher.'),
  ('나는 그 소식을 들어서 기쁘다.', 'happy, hear the news', 'I\'m happy to hear the news.'),
  ('그가 그렇게 말하다니 화난 게 틀림없다.', 'must be angry, say so', 'He must be angry to say so.'),
  ('우리는 저녁을 먹기 위해 식당에 갔다.', 'go to the restaurant, eat dinner', 'We went to the restaurant to eat dinner.'),
  ('할아버지는 야구 경기를 보기 위해 TV를 켜셨다.', 'turn on the TV, watch a baseball game', 'My grandfather turned on the TV to watch a baseball game.'),
  ('너는 일찍 일어나기 위해 알람을 맞춰야 한다.', 'should, set an alarm, get up early', 'You should set an alarm to get up early.'),
  ('아빠는 빵을 좀 사기 위해 빵집에 가셨다.', 'go to a bakery, buy some bread', 'My dad went to a bakery to buy some bread.'),
  ('우리는 교통 체증을 피하기 위해 서둘러야 한다.', 'need to hurry, avoid a traffic jam', 'We need to hurry to avoid a traffic jam.'),
  ('그녀는 책을 빌리기 위해 도서관에 갔다.', 'go to the library, borrow a book', 'She went to the library to borrow a book.'),
  ('그는 신선한 공기를 쐬기 위해 창문을 열었다.', 'open the window, get some fresh air', 'He opened the window to get some fresh air.'),
  ('나는 사진을 찍기 위해 내 휴대 전화를 사용한다.', 'use my phone, take pictures', 'I use my phone to take pictures.'),
  ('그는 버스를 타기 위해 달렸다.', 'run, catch the bus', 'He ran to catch the bus.')],
 [('저는 물속에서 일하기 위해 잠수복을 입고 수경을 씁니다.', 'wear, a diving suit, swimming glasses, work', 'I wear a diving suit and swimming glasses to work in the water.'),
  ('또한, 저는 곰과 같은 야생 동물을 돌보기 위해 자주 산을 오릅니다.', 'often, climb, look after, like bears', 'Also, I often climb the mountain to look after wild animals like bears.'),
  ('우리는 함께 살아가기 위해 그들과 그들의 서식처를 계속 지켜보아야 합니다.', 'should, keep an eye on, live together', 'We should keep an eye on them and their homes to live together.'),
  ('그 말을 들으니 안됐구나. (5과 대화 · 감정의 원인)', 'sorry, hear that', 'I\'m sorry to hear that.')],
 [('밑줄 친 부분을 in order to를 써서 다시 쓰시오.', 'I studied hard <u>to pass</u> the exam.', 'I studied hard in order to pass the exam.'),
  ('두 문장을 to부정사를 써서 한 문장으로 쓰시오.', 'Mina went to the library. She wanted to borrow some books.', 'Mina went to the library to borrow some books.'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'He ran fast <u>catch</u> the bus.', 'He ran fast to catch the bus.'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'She went to the store <u>to buying</u> some milk.', 'She went to the store to buy some milk.'),
  ('밑줄 친 to부정사의 의미를 (목적 / 결과 / 감정의 원인 / 판단의 근거)로 쓰시오.', '(1) She grew up <u>to be</u> a teacher. (2) I\'m happy <u>to hear</u> the news. (3) He must be angry <u>to say</u> so. (4) He wears a glove <u>to catch</u> the ball.', '(1) 결과 (2) 감정의 원인 (3) 판단의 근거 (4) 목적')]))
T.append(('6', '등위접속사 and · but · or (· so)', '6과 Grammar B 접속사 ★ 선생님 강조', [
  '접속사 = 단어와 단어, 구와 구, 절과 절을 연결하는 말',
  '등위접속사: 대등한(같은 성격의) 것끼리 연결 — and(그리고) · but(그러나) · or(또는) · so(그래서, 결과)',
  '★ 같은 형태로 연결(병렬): singing and dancing / to swim and (to) play / cleaned and washed',
  '셋 이상은 A, B, and C (the soil, seawater, and ice)'],
 [('Peter는 노래하는 것과 춤추는 것을 좋아한다.', 'like, sing, dance — and', 'Peter likes singing and dancing.'),
  ('나는 축구하기, 자전거 타기, 수영하기를 아주 좋아한다.', 'love, play soccer, ride a bicycle, swim', 'I love playing soccer, riding a bicycle, and swimming.'),
  ('그는 가난하지만 행복하다.', 'poor, happy — but', 'He is poor, but he is happy.'),
  ('너는 차를 원하니, 아니면 커피를 원하니?', 'want, tea, coffee — or', 'Do you want tea or coffee?')],
 [('우리는 담양에 갔고 유명한 대나무 정원인 죽녹원을 방문했다.', 'go to Damyang, visit Jungnogwon, a famous bamboo garden', 'We went to Damyang and visited Jungnogwon, a famous bamboo garden.'),
  ('그것은 매웠지만 정말 맛있었다.', 'spicy, really delicious', 'It was spicy but really delicious.'),
  ('나는 그것을 특별한 생선 소스와 함께 먹었는데, 그 소스도 훌륭했다.', 'have, a special fish sauce, great, too', 'I had it with a special fish sauce, and the sauce was great, too.'),
  ('그들은 바다, 산, 심지어 북극에서도 일한다.', 'work, the sea, mountains, even, the Arctic', 'They work in the sea, mountains, or even in the Arctic.'),
  ('저는 물에 잠수해서 해산물을 채집합니다.', 'dive, collect seafood', 'I dive in the water and collect seafood.'),
  ('저는 북극의 토양, 바닷물, 얼음을 연구합니다.', 'study, the soil, seawater, ice', 'I study the soil, seawater, and ice in the Arctic.'),
  ('요즘은 물속에 쓰레기가 많이 보여서 쓰레기를 줍습니다.', 'these days, see, a lot of trash, so, pick up', 'These days, I see a lot of trash in the water, so I pick up the trash.'),
  ('El과 Jo는 정원으로 달려가다가 갑자기 멈췄다. (5과)', 'run to the garden, suddenly, stop', 'El and Jo ran to the garden and suddenly stopped.')],
 [('빈칸에 알맞은 등위접속사(and, but, or, so)를 쓰시오.', '(1) I was very tired, ____ I went to bed early.<br>(2) The dish was spicy, ____ I liked it.<br>(3) Which do you want, juice ____ milk?<br>(4) She can sing ____ dance well.', '(1) so (2) but (3) or (4) and'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'Peter likes singing and <u>dance</u>.', 'Peter likes singing and dancing.'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'She cleaned her room and <u>washes</u> the dishes yesterday.', 'She cleaned her room and washed the dishes yesterday.'),
  ('두 문장을 알맞은 등위접속사로 연결하시오.', '(1) It was spicy. It was really delicious.<br>(2) I see a lot of trash in the water. I pick up the trash.', '(1) It was spicy but really delicious. (2) I see a lot of trash in the water, so I pick up the trash.')]))
T.append(('7', '종속접속사 that(명사절) · when · because · after', '6과 Grammar B 접속사 ★ 선생님 강조 · 문법확인 문제 2·6', [
  '종속접속사: 한 절을 다른 절에 붙여 명사(that) 또는 부사(when, because, after) 역할',
  '명사절 that: that + 주어 + 동사 (완전한 절) · \'~라는 것, ~라고\' · 주어·목적어·보어로 쓰임',
  '목적어 that절을 가장 많이 씀: think · hope · know · believe + that ~ · 목적어로 쓰인 that은 생략 가능 (I think (that) he is brave.)',
  '시제: 과거 문장이면 that절도 과거 (She thought that the test was difficult.) · 부사절: when(~할 때) · because(~때문에) · after(~한 후에)'],
 [('나는 내 가족이 나를 사랑한다는 것을 안다.', 'know, family, love', 'I know (that) my family loves me.'),
  ('그녀는 그녀가 조종사가 될 수 있다고 믿는다.', 'believe, can, a pilot', 'She believes (that) she can be a pilot.'),
  ('나는 그가 용감하다고 생각한다.', 'think, brave', 'I think (that) he is brave.'),
  ('나는 네가 올 수 있기를 바란다.', 'hope, come', 'I hope (that) you can come.'),
  ('엄마는 내 고양이가 똑똑하다는 것을 아신다.', 'know, cat, smart', 'My mom knows (that) my cat is smart.'),
  ('내 남동생은 트롤이 숲에 산다고 믿는다.', 'believe, trolls, live in the forest', 'My brother believes (that) trolls live in the forest.'),
  ('나는 그가 지루해한다는 것을 안다.', 'know, bored', 'I know (that) he is bored.'),
  ('네 남동생은 하와이안 피자가 맛있다고 생각하니?', 'think, Hawaiian pizza, delicious', 'Does your brother think (that) Hawaiian pizza is delicious?'),
  ('내 친구는 우리가 축구 경기에서 이길 거라고 믿는다.', 'believe, win, the soccer game', 'My friend believes (that) we will win the soccer game.'),
  ('그녀는 그 시험이 어렵다고 생각했다.', 'think, the test, difficult — 과거', 'She thought (that) the test was difficult.'),
  ('선생님이 들어오셨을 때 학생들은 이야기하는 것을 멈췄다.', 'stop, talk, when, come in', 'The students stopped talking when the teacher came in.')],
 [('저는 우리가 바다에 신경을 써야 한다고 믿습니다.', 'believe, should, care about the ocean', 'I believe that we should care about the ocean.'),
  ('저는 야생 동물을 보호하는 것이 중요하다고 생각합니다.', 'think, protect, wild animals, important', 'I think that protecting wild animals is important.'),
  ('저는 제 일이 지구를 도울 수 있기를 바랍니다.', 'hope, my work, help the Earth', 'I hope that my work can help the Earth.'),
  ('주변을 둘러본 후에, 우리는 두 가지 지역 음식을 먹었다. (4과)', 'after, look around, two local dishes', 'After we looked around, we ate two local dishes, daetongbap and tteokgalbi.'),
  ('그들은 혼자서는 화분에 손이 닿지 않았기 때문에 교실에서 식물에 물도 함께 주었다. (5과)', 'even, water the plants, because, reach the pots, alone', 'They even watered the plants together in the class because they could not reach the pots alone.'),
  ('저는 숲에 관심이 있어서 산림 경비원이 되었습니다. (6과 대화 · 등위 so)', 'be interested in, forests, so, become, a forest ranger', 'I\'m interested in forests, so I became a forest ranger.')],
 [('밑줄 친 접속사가 등위접속사인지 종속접속사인지 쓰시오.', '(1) It was spicy <u>but</u> delicious. (2) I think <u>that</u> he is kind. (3) I was sad <u>when</u> I lost my dog. (4) Do you want tea <u>or</u> coffee? (5) I stayed home <u>because</u> I was sick.', '(1) 등위 (2) 종속 (3) 종속 (4) 등위 (5) 종속'),
  ('that이 들어갈 위치를 찾아 that을 넣어 다시 쓰시오.', 'I hope you will get well soon.', 'I hope that you will get well soon.'),
  ('&lt;조건&gt;에 맞게 영작하시오. &lt;조건&gt; • the movie를 쓸 것 • 과거시제 • that을 써서 7단어', '그는 그 영화가 재미있다고 생각했다.', 'He thought that the movie was interesting.'),
  ('괄호 안의 말과 that을 이용해 문장을 완성하시오.', '(1) I ________________________. (know, she, tired)<br>(2) Do you ________________________? (think, the movie, boring)<br>(3) My teacher ________________________. (believe, I, can do it)', '(1) I know that she is tired. (2) Do you think that the movie is boring? (3) My teacher believes that I can do it.'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'I think <u>what</u> he is honest.', 'I think that he is honest.')]))
T.append(('8', '맨 뒤 \'6과 문법확인 문제\' 완전 대비 (같은 유형 · 새 문장)', '6과 문법확인 문제 1~6 ★ 선생님 강조', [
  '1번 유형: &lt;보기&gt;에서 골라 \'~하기 위해\' to부정사로 빈칸 채우기 → to + 동사원형',
  '2번 유형: 그림 + 괄호 단어 + that으로 문장 완성 → think/know/believe + that + 주어 + 동사 (3인칭 단수 -s!)',
  '3번 유형: 어법상 맞는 문장 모두 → 동명사 주어 단수 · 전치사 뒤 -ing · and 병렬 · 목적의 to부정사',
  '4·5번 유형: 목적(~하기 위해)이 아닌 to부정사 찾기 (want/need to = 명사적, something to do = 형용사적) · 6번: 조건 영작(과거 + that + 단어 수)'],
 [('그녀는 버스를 타기 위해 빨리 달렸다.', 'run fast, catch the bus', 'She ran fast to catch the bus.'),
  ('그는 진찰을 받기 위해 병원에 갔다.', 'go to the hospital, see the doctor', 'He went to the hospital to see the doctor.'),
  ('나는 사진을 찍기 위해 카메라를 샀다.', 'buy a camera, take pictures', 'I bought a camera to take pictures.'),
  ('우리는 엄마를 위한 선물을 사기 위해 쇼핑몰에 갔다.', 'go to the mall, buy a gift, for Mom', 'We went to the mall to buy a gift for Mom.'),
  ('그는 돈을 모으기 위해 외식을 하지 않는다.', 'doesn\'t eat out, save money', 'He doesn\'t eat out to save money.'),
  ('나는 우리가 그 경기에서 이길 수 있다고 믿는다.', 'believe, can win, the game', 'I believe (that) we can win the game.')],
 [],
 [('&lt;보기&gt;에서 알맞은 표현을 골라 빈칸에 알맞은 형태로 쓰시오.<br><span class="tb">&lt;보기&gt; catch the train · see the doctor · learn Chinese · save money · buy a gift</span>', '(1) My sister went to China ______________.<br>(2) He went to the hospital ______________.<br>(3) I don\'t buy snacks ______________.<br>(4) She ran to the station ______________.<br>(5) We went to the mall ______________ for Mom.',
   '(1) to learn Chinese (2) to see the doctor (3) to save money (4) to catch the train (5) to buy a gift'),
  ('괄호 안의 표현과 that을 이용하여 문장을 완성하시오.', '(1) I ________________________. (know, she, sad)<br>(2) Does your sister ________________________? (think, the soup, salty)<br>(3) My friend ________________________. (believe, we, win the game — 미래)', '(1) I know that she is sad. (2) Does your sister think that the soup is salty? (3) My friend believes that we will win the game.'),
  ('다음 중 어법상 맞는 문장의 기호를 모두 쓰고, 틀린 문장은 바르게 고쳐 쓰시오.', 'ⓐ Swimming in the sea are fun.<br>ⓑ He finished cleaning his room.<br>ⓒ She went to the store buy some eggs.<br>ⓓ I hope that you will get well soon.<br>ⓔ Jake is good at play the drums.<br>ⓕ Reading books is my hobby.<br>ⓖ Mike likes running and swim.<br>ⓗ He studied hard to pass the test.',
   '맞는 것: ⓑ, ⓓ, ⓕ, ⓗ / 고치기: ⓐ are → is, ⓒ buy → to buy, ⓔ play → playing, ⓖ swim → swimming'),
  ('밑줄 친 to부정사 중 \'~하기 위해(목적)\'의 뜻이 <u>아닌</u> 것을 찾아 기호를 쓰고, 그렇게 생각한 이유를 쓰시오.', 'ⓐ I went out <u>to walk</u> my dog.<br>ⓑ She wants <u>to become</u> a nurse.<br>ⓒ He saved money <u>to buy</u> a bike.<br>ⓓ We got up early <u>to see</u> the sunrise.', 'ⓑ — want의 목적어로 쓰인 명사적 용법(~하는 것)이라서'),
  ('밑줄 친 to부정사 중 쓰임이 나머지와 <u>다른</u> 것을 찾아 기호를 쓰고 해석하시오.', 'ⓐ He went to Busan <u>to visit</u> his aunt.<br>ⓑ I turned on the light <u>to read</u> a book.<br>ⓒ I have a lot of homework <u>to do</u>.<br>ⓓ She ran <u>to catch</u> the train.', 'ⓒ — 해야 할 숙제가 많다 (앞의 homework를 꾸미는 형용사적 용법)'),
  ('&lt;조건&gt;에 맞게 영작하시오. &lt;조건&gt; • the test를 쓸 것 • 과거시제 • 총 7단어', '나는 그 시험이 쉬웠다고 생각했다.', 'I thought that the test was easy.'),
  ('&lt;조건&gt;에 맞게 영작하시오. &lt;조건&gt; • know, the dog를 쓸 것 • 과거시제 • 총 7단어', '우리는 그 개가 배고프다는 것을 알았다.', 'We knew that the dog was hungry.')]))
ORIG = [('1번', '1) eat 2) watch 3) get up 4) pass 5) buy 6) avoid'), ('2번', '1) know that he is bored 2) think that Hawaiian pizza is delicious 3) believes that we will win[won] the soccer game'),
        ('3번', '③ b, c, e, h (a make → makes, d draw → drawing, f dance → dancing, g eat → to eat)'), ('4번', '③ We need to go ~ (명사적: need의 목적어)'), ('5번', '② I want to take care of ~ (명사적: want의 목적어)'), ('6번', 'She thought that the test was difficult.')]
# ── 교과서 원문 대조 ──
PASS = re.sub(r'\s+', ' ', open('/home/claude/work/sjgram/pass.txt').read().replace('’', "'"))
bad = 0
for t in T:
    for ko, hint, ans in t[5]:
        a = ans.replace(' (that)', ' that') if ' (that)' in ans else ans
        if a not in PASS: print('본문에 없음:', t[0], a); bad += 1
if bad: sys.exit('원문 대조 실패')
def word_count(s): return len(re.findall(r"[A-Za-z']+", s))
assert word_count('He thought that the movie was interesting.') == 7 and word_count('I thought that the test was easy.') == 7 and word_count('We knew that the dog was hungry.') == 7
def L(n=1): return '<div class="ln"></div>' * n
def page():
    out = []
    for no, ti, src, core, A, B, C in T:
        s = '<section class="topic"><h2><span class="no">%s</span>%s <small>%s</small></h2><div class="core"><b>핵심</b><ul>%s</ul></div>' % (no, ti, src, ''.join('<li>%s</li>' % c for c in core))
        s += '<h3>A. 프린트 예문 영작 <small>%s</small></h3><ol class="q">' % ('학교 프린트·Check Up에 나온 문장이에요. 우리말을 보고 영어로 쓰세요.' if no != '8' else '문법확인 문제와 같은 꼴의 새 문장이에요.')
        for ko, hint, ans in A: s += '<li><span class="ko">%s</span> <span class="hint">(%s)</span>%s</li>' % (ko, E_(hint), L(1 if len(ans) < 60 else 2))
        s += '</ol>'
        if B:
            s += '<h3>B. 본문 속 문법 문장 영작 <small>교과서 본문·대화에서 이 문법이 쓰인 문장이에요. 시험에 그대로 나와요!</small></h3><ol class="q">'
            for ko, hint, ans in B: s += '<li><span class="ko">%s</span> <span class="hint">(%s)</span>%s</li>' % (ko, E_(hint), L(1 if len(ans) < 60 else 2))
            s += '</ol>'
        s += '<h3>%s</h3><ol class="q">' % ('C. 서술형 실전' if no != '8' else 'B. 문법확인 문제 1~6번 같은 유형 실전')
        for ins, prob, ans in C:
            n = 4 if prob.count('<br>') >= 4 else 3 if ans.startswith('(1)') or len(ans) > 90 else (2 if len(ans) > 55 else 1)
            s += '<li><span class="ins">%s</span><div class="prob">%s</div>%s</li>' % (ins, prob, L(n))
        out.append(s + '</ol></section>')
    return ''.join(out)
def key():
    out = ['<section class="key"><h1>정답 (선생님·채점용)</h1><p class="kn">※ (that)은 써도 되고 안 써도 돼요. 축약형(I\'m / didn\'t / wasn\'t)과 풀어 쓴 형태 모두 정답. 목적의 to부정사·부사절은 문장 앞에 와도 정답(앞에 오면 콤마).</p>']
    for no, ti, src, core, A, B, C in T:
        rows = '<b>A</b> ' + ' '.join('%d) %s' % (i + 1, E_(a[2])) for i, a in enumerate(A))
        if B: rows += '<br><b>B</b> ' + ' '.join('%d) %s' % (i + 1, E_(b[2])) for i, b in enumerate(B))
        rows += '<br><b>%s</b> ' % ('C' if no != '8' else 'B') + ' '.join('%d) %s' % (i + 1, E_(c[2])) for i, c in enumerate(C))
        out.append('<h2 class="kh">%s. %s</h2><div class="kc">%s</div>' % (no, ti, rows))
    out.append('<h2 class="kh">참고 · 학교 프린트 \'6과 문법확인 문제\' 원본 정답</h2><div class="kc">%s</div>' % ' &nbsp; '.join('<b>%s</b> %s' % (a, E_(b)) for a, b in ORIG))
    return ''.join(out) + '</section>'
CSS = open('/home/claude/srcrepo/print/m1gw/ws.py').read().split("CSS = '''")[1].split("'''")[0]
TITLE = '심학중1 천재(소영순) 4·5·6과 문법 영작 완벽 대비'
HTML = ('<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>%s</title>' % TITLE +
        '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700&family=Noto+Serif:wght@400;700&family=Noto+Sans:wght@400&display=swap" rel="stylesheet">' + CSS + '</head><body>'
        '<div class="hd"><h1>' + TITLE + '<small>학교 프린트 4과(동명사·과거시제) · 5과(비교급·최상급) · 6과(to부정사 부사적 용법·등위/종속접속사) + 6과 문법확인 문제 — 개념 예문 · 본문 문장 · 서술형</small></h1><div class="nm">학년 &nbsp;&nbsp; 반 &nbsp;&nbsp; 번 &nbsp; 이름: ____________</div></div>'
        + page() + key() + '</body></html>')
if __name__ == '__main__':
    OUT = '/home/claude/out/m1sgw/'; os.makedirs(OUT, exist_ok=True)
    from playwright.sync_api import sync_playwright
    open(OUT + 'ws.html', 'w').write(HTML)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(); pg.goto('file://' + OUT + 'ws.html'); pg.wait_for_timeout(1500)
        pg.pdf(path=OUT + '심학중1_4-6과_문법영작_완벽대비.pdf', format='A4', print_background=True, prefer_css_page_size=True, display_header_footer=True,
               header_template='<div></div>', footer_template='<div style="width:100%;text-align:center;font-size:8pt;font-family:sans-serif">심학중1 4·5·6과 문법 영작 완벽 대비 · <span class="pageNumber"></span>/<span class="totalPages"></span></div>',
               margin={'top': '12mm', 'bottom': '14mm', 'left': '13mm', 'right': '13mm'})
        b.close()
    print('문항', sum(len(t[4]) + len(t[5]) + len(t[6]) for t in T), [len(t[4]) + len(t[5]) + len(t[6]) for t in T])

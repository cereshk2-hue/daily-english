# 12/2 중산중2 동아(윤정미) 2학기 2회 정기시험 — 학교 학습지 문법 → 영작 완벽 대비 워크시트 (print/m1gw 형식)
#  업로드 35쪽: 나만의 학습노트(범위: 6과 듣기, 7·8과 전체) · 단원평가 6~8 · Words/Voca · Reading · Grammar 7과(가주어 it·call A B) · 8과(현재완료·-thing+형용사) · Listening
#  학습노트 중요 내용: 7과 가주어·진주어(논술형 나옴), call 목적어 + 명사(별명/애칭), L&S Which do you like more/better + 비교급 강조 much / 8과 현재완료(부정·의문), something cold / 6과 What kinds of ~? Can you recommend ~?
#  주제마다 핵심 · A 학습지 예문 영작 · B 본문·대화 속 문장 영작(교과서 원문 그대로, check()) · C 서술형 실전
import html, re, sys, os
E_ = lambda s: html.escape(s, quote=False)
T = []
T.append(('1', '가주어 It – 진주어 to부정사', '7과 Grammar 1 · 학습지 A·B ★ 학습노트 \'논술형 나옴\'', [
  'To부정사 주어가 길면 → 주어 자리에 가(짜)주어 It, 진(짜)주어 to부정사는 맨 뒤로: To fall asleep ~ is not easy. → It is not easy to fall asleep ~.',
  '형태: It + be동사 + 형용사(easy · difficult · possible · important · necessary · fun · exciting · boring · dangerous · nice) + to + 동사원형',
  '가주어 It은 \'그것\'이라고 해석하지 않아요 (의미 ✘) · to 뒤는 꼭 동사원형',
  'that절 안에도 올 수 있어요: They believe that it is important to remember dead people.'],
 [('밤늦게 더운 여름날 잠드는 것은 쉽지 않다.', 'not easy, fall asleep, in the late night, on a hot summer day', 'It is not easy to fall asleep in the late night on a hot summer day.'),
  ('학원 도움 없이 혼자 영어를 공부하는 것은 가능하다.', 'possible, study English, by oneself, without any help from academy', 'It is possible to study English by oneself without any help from academy.'),
  ('방학 내내 소셜 미디어를 확인하지 않고 휴대 전화를 멀리하는 것은 정말 어렵다.', 'really hard, stay away from my phone, during the whole vacation, without checking social media', 'It is really hard to stay away from my phone during the whole vacation without checking social media.'),
  ('새 친구를 사귀는 것은 어렵다.', 'difficult, make new friends', 'It is difficult to make new friends.'),
  ('수학여행을 가는 것은 신난다.', 'exciting, go on a school trip', 'It is exciting to go on a school trip.'),
  ('오랫동안 기다리는 것은 지루하다.', 'boring, wait for a long time', 'It is boring to wait for a long time.'),
  ('헬멧 없이 자전거를 타는 것은 위험하다.', 'dangerous, ride a bike, without a helmet', 'It is dangerous to ride a bike without a helmet.'),
  ('다른 사람을 도와주는 것은 기분 좋은 일이다.', 'nice, help others', 'It is nice to help others.'),
  ('규칙적으로 운동하는 것은 필요하다.', 'necessary, exercise regularly', 'It is necessary to exercise regularly.'),
  ('무언가 새로운 것을 배우는 것은 재미있다.', 'fun, learn something new', 'It is fun to learn something new.')],
 [('그들은 고인을 기억하는 것이 중요하다고 믿는다.', 'believe, important, remember dead people', 'They believe it is important to remember dead people.'),
  ('과연 그럴 수 있을까? (가주어 It으로)', 'possible, do so', 'Is it possible to do so?')],
 [('다음 문장을 가주어 It을 사용한 문장으로 바꿔 쓰시오.', '(1) To keep a diary every day is not easy.<br>(2) To remember dead people is important.<br>(3) To run faster than reindeer is impossible.', '(1) It is not easy to keep a diary every day. (2) It is important to remember dead people. (3) It is impossible to run faster than reindeer.'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'It is fun <u>enjoy</u> the festival all night long.', 'It is fun to enjoy the festival all night long.'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', '<u>That</u> is exciting to watch the fireworks.', 'It is exciting to watch the fireworks.'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'It is important to <u>protecting</u> the environment.', 'It is important to protect the environment.'),
  ('&lt;조건&gt;에 맞게 영작하시오. &lt;조건&gt; • 가주어 It · 진주어 to부정사 • dangerous, swim, in the river를 쓸 것', '강에서 수영하는 것은 위험하다.', 'It is dangerous to swim in the river.'),
  ('괄호 안의 말을 바르게 배열하시오. (가주어 It으로 시작)', '퍼레이드에서 해골처럼 분장하는 것은 재미있다. ( fun / dress up / like skeletons / to / is / in the parade )', 'It is fun to dress up like skeletons in the parade.')]))
T.append(('2', '동사 call + 목적어 + 목적격 보어 (call A B)', '7과 Grammar 2 · 학습지 A·B', [
  'call A B: A를 B라고 부르다 → 주어 + call + 목적어(A) + 목적격 보어(B: 명사 — 이름·별명·애칭)',
  '목적어 자리 대명사는 목적격: call <b>her</b> Sunny (she ✘) · call <b>him</b> a liar (to him ✘ — 전치사 없이)',
  '\'뭐라고 부르니?\' = <b>What</b> do you call ~? (How ✘ — 보어가 명사라서)',
  'call 뒤 목적어 하나만 있으면 \'전화하다\' (I called him.) — 목적어 + 명사가 있어야 \'부르다\''],
 [('지금부터 나는 너를 내 거라고 부를 거야.', 'from now on, call, mine', 'From now on, I call you mine.'),
  ('나는 우리 집 강아지를 코코라고 부른다.', 'call, my dog, Coco', 'I call my dog Coco.'),
  ('그는 매우 똑똑했다. 그래서 우리 모두는 그를 아인슈타인이라고 불렀다.', 'very intelligent, so, all, call, Einstein', 'He was very intelligent, so we all called him Einstein.'),
  ('학교에서 그들은 너를 Sam이라고 부르니?', 'call, Sam, at school', 'Do they call you Sam at school?'),
  ('그는 파티에서 나를 친구라고 부르지 않았다.', 'didn\'t, call, his friend, at the party', 'He didn\'t call me his friend at the party.'),
  ('이 새를 영어로 뭐라고 부르나요?', 'what, call, this bird, in English', 'What do you call this bird in English?'),
  ('그녀의 친구들은 그녀를 Sunny라고 부른다.', 'friends, call, Sunny', 'Her friends call her Sunny.'),
  ('그녀는 화가 나서 그를 거짓말쟁이라고 불렀다.', 'call, a liar, in anger', 'She called him a liar in anger.')],
 [('그들은 이 축제를 한여름 축제라고 부른다.', 'call, the Midsummer festival', 'They call it the Midsummer festival.'),
  ('그들은 이날을 망자의 날이라고 부른다.', 'call, this day, the Day of the Dead', 'They call this day the Day of the Dead.')],
 [('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'Her friends call <u>she</u> Sunny.', 'Her friends call her Sunny.'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'She called <u>to him</u> a liar in anger.', 'She called him a liar in anger.'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', '<u>How</u> do you call this flower in English?', 'What do you call this flower in English?'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'People call <u>as</u> the city the Big Apple.', 'People call the city the Big Apple.'),
  ('밑줄 친 call의 뜻을 (전화하다 / 부르다)로 쓰시오.', '(1) I <u>called</u> him last night. (2) We <u>call</u> our cat Nabi. (3) Please <u>call</u> me after school. (4) They <u>call</u> this day the Day of the Dead.', '(1) 전화하다 (2) 부르다 (3) 전화하다 (4) 부르다'),
  ('&lt;조건&gt;에 맞게 영작하시오. &lt;조건&gt; • call을 쓸 것 • 과거시제 • 7단어', '사람들은 그 거대한 나무 조각상들을 파야라고 불렀다.', 'People called the giant wooden statues fallas.')]))
T.append(('3', '현재완료 (have/has + 과거분사)', '8과 Grammar 1 · 학습지 A·B ★ 학습노트 \'부정·의문\'', [
  '의미: 과거의 일이 현재까지 영향 → have/has + 과거분사 (완료 · 경험 · 계속 · 결과)',
  '완료(막 ~했다): just · already · yet / 경험(~한 적 있다): ever · never · once · twice · before / 계속(~해 왔다): for + 기간 · since + 시작 시점 / 결과(~해 버렸다)',
  '부정문: have/has not(never) + p.p. · 의문문: Have/Has + 주어 + p.p. ~? → Yes, I have. / No, I haven\'t.',
  '★ yesterday · last year · ago · in 2020 · When ~? 같은 \'과거 시점\'과는 함께 못 써요 (과거시제로) · has been to(가 본 적 있다) ↔ has gone to(가 버리고 없다)'],
 [('나는 이미 숙제를 끝냈다.', 'already, finish, homework', 'I have already finished my homework.'),
  ('그들은 전에 캐나다에 방문한 적이 있다.', 'visit, Canada, before', 'They have visited Canada before.'),
  ('나는 2012년부터 영어를 공부해 왔다.', 'study English, since 2012', 'I have studied English since 2012.'),
  ('그는 그의 가방을 잃어버렸다. (그래서 지금 없다)', 'lose, bag', 'He has lost his bag.'),
  ('나는 그 새로운 학생의 이름을 잊어버렸다.', 'forget, the new student\'s name', 'I have forgotten the new student\'s name.'),
  ('유진이는 벌써 파티를 떠났니?', 'Yujin, already, leave, the party', 'Has Yujin already left the party?'),
  ('너는 전에 파리에 가 본 적이 있니?', 'ever, be, to Paris, before', 'Have you ever been to Paris before?'),
  ('지수는 3일 동안 아팠다. (지금까지)', 'be sick, for three days', 'Jisu has been sick for three days.'),
  ('너는 뮤지컬을 본 적이 있니?', 'ever, see, a musical', 'Have you ever seen a musical?'),
  ('우리 조부모님은 2000년부터 제주도에 사셨다.', 'grandparents, live, in Jeju-do, since 2000', 'My grandparents have lived in Jeju-do since 2000.'),
  ('나는 전에 스페인 음식을 먹어 본 적이 없다.', 'never, eat, Spanish food, before', 'I\'ve never eaten Spanish food before.'),
  ('우리는 아직 저녁을 먹지 않았다.', 'eat, dinner, yet', 'We haven\'t eaten dinner yet.'),
  ('나는 제주도에 두 번 가 본 적이 있다.', 'be, to Jeju-do, twice', 'I have been to Jeju-do twice.'),
  ('그녀는 막 자신의 숙제를 끝냈다.', 'just, finish, homework', 'She has just finished her homework.')],
 [('저는 항상 공룡을 보고 싶었어요.', 'always, want, see a dinosaur', 'I\'ve always wanted to see a dinosaur.'),
  ('우리는 이제 막 6천만 년 전 정글에 도착했습니다.', 'just, arrive, in the jungle of 60 million years ago', 'We\'ve just arrived in the jungle of 60 million years ago.'),
  ('저렇게 거대한 것을 본 적이 없어요.', 'never, see, such a huge thing', 'I\'ve never seen such a huge thing.'),
  ('오, 나는 그거 안 봤어. (6과 대화 · 과거시제 — 현재완료와 비교)', 'didn\'t, see', 'Oh, I didn\'t see it.')],
 [('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'I <u>have seen</u> the movie yesterday.', 'I saw the movie yesterday.'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'She has lived here <u>since</u> five years.', 'She has lived here for five years.'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', '<u>Did</u> you ever seen a musical?', 'Have you ever seen a musical?'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'I\'ve <u>eaten never</u> Spanish food before.', 'I\'ve never eaten Spanish food before.'),
  ('두 문장을 현재완료 한 문장으로 쓰시오.', '(1) Mina started to study Spanish three years ago. She still studies Spanish.<br>(2) Tom went to London. He is not here now.', '(1) Mina has studied Spanish for three years. (2) Tom has gone to London.'),
  ('다음 문장을 (1) 부정문 (2) 의문문으로 바꾸고 (3) 의문문에 No로 답하시오.', 'He has finished his homework.', '(1) He hasn\'t finished his homework. (2) Has he finished his homework? (3) No, he hasn\'t.'),
  ('밑줄 친 현재완료의 용법을 (완료 / 경험 / 계속 / 결과)로 쓰시오.', '(1) We\'ve <u>just arrived</u> in the jungle. (2) I\'ve <u>never seen</u> such a huge thing. (3) I <u>have studied</u> English since 2012. (4) He <u>has lost</u> his bag.', '(1) 완료 (2) 경험 (3) 계속 (4) 결과')]))
T.append(('4', '-thing + 형용사 (+ to부정사)', '8과 Grammar 2 · 학습지 A·B ★ 학습노트 \'something cold\'', [
  '형용사는 보통 명사 앞(a big sign · a huge dinosaur)이지만, -thing으로 끝나는 부정대명사는 뒤에서 꾸며요: something funny · anything strange · nothing special',
  '-thing + 형용사 + to부정사 순서: something cold to drink (차가운 마실 것) · anything interesting to read',
  'something: 긍정문·권유 / anything: 부정문·의문문 / nothing: 그 자체로 부정(아무것도 ~ 않다)',
  '본문 표현: something unthinkable · anything foolish · didn\'t kill anything'],
 [('나는 마실 차가운 것이 필요해.', 'need, something, cold, drink', 'I need something cold to drink.'),
  ('너는 읽을 재미있는 것이 있니?', 'have, anything, interesting, read', 'Do you have anything interesting to read?'),
  ('너는 어둠 속에서 이상한 것을 봤니?', 'see, anything, strange, in the dark', 'Did you see anything strange in the dark?'),
  ('오늘 밤 TV에 재미있는 게 있니?', 'there, anything, fun, on TV tonight', 'Is there anything fun on TV tonight?'),
  ('나는 단것을 먹고 싶다.', 'want, eat, something, sweet', 'I want to eat something sweet.'),
  ('그녀는 신비한 무언가에 대해 이야기하고 있다.', 'talk about, something, mysterious', 'She\'s talking about something mysterious.'),
  ('이 가게에는 특별한 것이 아무것도 없다.', 'there, nothing, special, in this store', 'There is nothing special in this store.'),
  ('그들은 우리를 위해 맛있는 무언가를 가져왔다.', 'bring, something, delicious, for us', 'They brought something delicious for us.'),
  ('그는 회의에서 중요한 무언가를 말했니?', 'say, anything, important, at the meeting', 'Did he say anything important at the meeting?'),
  ('나는 그 웹사이트에서 도움이 되는 것을 아무것도 찾지 못했다.', 'find, nothing, helpful, on that website', 'I found nothing helpful on that website.')],
 [('이곳에서의 작은 변화가 미래에 상상할 수 없는 일을 초래할 수 있습니다.', 'a little change, cause, something, unthinkable, in the future', 'A little change here can cause something unthinkable in the future.'),
  ('당신이 어리석은 어떤 행동도 하지 않기를 바랍니다.', 'don\'t want, you, do, anything, foolish', 'I don\'t want you to do anything foolish.'),
  ('미안해요, 그렇지만 난 어떤 것도 죽이지 않았어요.', 'sorry, didn\'t, kill, anything', 'I\'m sorry, but I didn\'t kill anything.'),
  ('나는 보통 사과 소다를 마시는데, 오늘은 다른 것을 마셔 보고 싶어. (6과 대화)', 'usually, apple soda, today, try, something else', 'I usually drink apple soda, but today, I want to try something else.')],
 [('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'I want to eat <u>sweet something</u>.', 'I want to eat something sweet.'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'Do you have <u>to read anything interesting</u>?', 'Do you have anything interesting to read?'),
  ('밑줄 친 부분을 바르게 고쳐 문장 전체를 다시 쓰시오.', 'I didn\'t buy <u>special something</u> at the store.', 'I didn\'t buy anything special at the store.'),
  ('괄호 안의 단어를 바르게 배열하시오.', '(1) They ( something / brought / us / for / delicious ). <br>(2) Did ( anything / he / important / say ) at the meeting?<br>(3) I ( something / need / to / warm / wear ).', '(1) They brought something delicious for us. (2) Did he say anything important at the meeting? (3) I need something warm to wear.'),
  ('&lt;조건&gt;에 맞게 영작하시오. &lt;조건&gt; • nothing, there를 쓸 것 • 과거시제 • 5단어', '그는 그곳에서 이상한 것을 아무것도 보지 못했다.', 'He saw nothing strange there.' ),
  ('본문을 읽고 질문에 영어로 답하시오. (-thing + 형용사를 쓸 것)', 'Q: What can a little change in the past cause in the future?', 'It can cause something unthinkable (in the future).')]))
T.append(('5', '대화 표현 (7과 선호 묻기 · 6과 종류 묻기·추천)', '7과·6과 Listening ★ 학습노트 \'Which do you like more/better · much · What kinds of ~ · Can you recommend ~\'', [
  '선호 묻기: Which do you like more[better], A or B? / Which of the two do you like better? → I like A more[better]. · 이유: Why do you like A more?',
  '★ 비교급 강조: much · even · far · a lot (훨씬) — I like tteokbokki much better. (very ✘)',
  '6과 종류 묻기: What kinds[kind] of ~ do you like? · 추천 요청: Can you recommend ~ (for me)? → How about ~? / Try ~. / I strongly recommend it.',
  'A or B 질문에 Yes/No로 대답하지 않아요'],
 [('우리는 페이스 페인팅을 하거나 VR 게임을 할 수 있어. 너는 어느 것이 더 좋니?', 'face painting, play VR games, which, like more', 'We can do face painting or play VR games. Which do you like more?'),
  ('나는 떡볶이가 훨씬 더 좋아. 매운 음식을 좋아하거든.', 'much better, spicy food', 'I like tteokbokki much better. I like spicy food.'),
  ('티셔츠와 모자 중에서 어느 것이 더 좋으니?', 'which, like better, the T-shirt, the cap', 'Which do you like better, the T-shirt or the cap?'),
  ('왜 노란 꽃이 더 좋은데?', 'why, like, them, more', 'Why do you like them more?'),
  ('나는 도서관보다 집에서 공부하는 게 더 좋아.', 'like, study at home, more than, at the library', 'I like studying at home more than at the library.'),
  ('너는 어떤 종류의 영화를 좋아하니?', 'what kinds of, movies', 'What kinds of movies do you like?'),
  ('좋은 공상 과학 소설 하나 추천해 줄래?', 'can, recommend, a good sci-fi novel, for me', 'Then, can you recommend a good sci-fi novel for me?'),
  ('정말 재미있어. 강력히 추천해.', 'really fun, strongly recommend', 'It\'s really fun. I strongly recommend it.')],
 [],
 [('대화의 빈칸에 알맞은 말을 &lt;조건&gt;에 맞게 쓰시오. &lt;조건&gt; which, like, better를 쓸 것', 'A: There are pizza and spaghetti. ________________________________?<br>B: I like pizza better.', 'Which do you like better, pizza or spaghetti?'),
  ('밑줄 친 부분을 바르게 고쳐 쓰시오.', 'I like the yellow flowers <u>very</u> more.', 'I like the yellow flowers much more.'),
  ('대화가 자연스럽도록 B의 대답을 고쳐 쓰시오.', 'A: Which do you like more, winter or summer?<br>B: Yes, I do. I like winter.', 'I like winter more.'),
  ('우리말에 맞게 영작하시오. (much를 쓸 것)', '보트 타러 가는 것이 자전거 타는 것보다 훨씬 더 재미있을 거야.', 'Going for a boat ride will be much more fun than riding bikes.'),
  ('우리말에 맞게 영작하시오.', '나는 과학에 정말 관심이 있어. 과학 잡지 하나 추천해 줄래?', 'I\'m really interested in science. Can you recommend a science magazine for me?')]))
T.append(('6', '학습지 Exercise 완전 대비 (같은 유형 · 새 문장)', '7과·8과 Grammar 학습지 A·B ★ 시험 직전 점검', [
  '7과 A: 가주어 It 문장으로 바꾸기 · B: 괄호 배열(It is + 형용사 + to ~) · call A/B 빈칸 · 틀린 곳 고치기(she → her, to him → him)',
  '8과 현재완료 A: 괄호 고르기(left / been / has been / Have / have lived / never eaten) · B: 조건 영작(yet / twice / just)',
  '8과 -thing A: 괄호 고르기(anything strange …) · B: 배열(brought something delicious for us …)',
  '학습노트 덧붙임: 감정 형용사(terrified · shocked · confused · scared · excited) / appear는 수동태 ✘ / by accident · except'],
 [('수학여행을 가는 것은 신난다. (To부정사 주어 → It으로)', 'To go on a school trip is exciting.', 'It is exciting to go on a school trip.'),
  ('남을 돕는 것은 좋은 일이다.', 'help / nice / to / others', 'It is nice to help others.'),
  ('우리는 그 축제를 수확 축제라고 부른다.', 'call, the festival, the Harvest Festival', 'We call the festival the Harvest Festival.'),
  ('그녀는 이미 집을 떠났니?', 'already, leave home', 'Has she already left home?'),
  ('나는 그 책을 두 번 읽은 적이 있다.', 'read, the book, twice', 'I have read the book twice.'),
  ('그는 마실 따뜻한 것을 원했다.', 'want, something, warm, drink', 'He wanted something warm to drink.'),
  ('그는 너무 겁에 질려서 실수로 길을 벗어났다. (8과 본문)', 'so terrified that, leave the path, by accident', 'He was so terrified that he left the path by accident.'),
  ('티라노사우루스가 서서히 나타났다. (appear — 수동태 ✘)', 'a T. rex, slowly, appear', 'A T. rex slowly appeared.')],
 [],
 [('괄호 안에서 알맞은 것을 고르시오.', '(1) Has Mina already (leaves / left) the room?<br>(2) I have (be / been) to Busan three times.<br>(3) They (lived / have lived) here since 2018.<br>(4) Did you hear (anything strange / strange anything)?<br>(5) There is (nothing special / special nothing) today.<br>(6) Eckels was (confusing / confused).',
   '(1) left (2) been (3) have lived (4) anything strange (5) nothing special (6) confused'),
  ('다음 문장을 가주어 It을 사용하여 바꿔 쓰시오.', '(1) To learn a new language is difficult.<br>(2) To protect wild animals is important.', '(1) It is difficult to learn a new language. (2) It is important to protect wild animals.'),
  ('어법상 틀린 부분을 찾아 바르게 고쳐 쓰시오.', '(1) My friends call I Mimi.<br>(2) We called to her our leader.<br>(3) A huge dinosaur was appeared.<br>(4) She has gone to Paris last year.',
   '(1) I → me (2) to her → her (3) was appeared → appeared (4) has gone → went'),
  ('현재완료를 사용하여 &lt;조건&gt;에 맞게 영작하시오. (괄호 안의 단어를 활용)', '(1) 나는 아직 그 영화를 보지 않았다. (see, the movie, yet)<br>(2) 그는 일본에 두 번 가 본 적이 있다. (be, Japan, twice)<br>(3) 우리는 막 점심을 먹었다. (just, have, lunch)',
   '(1) I haven\'t seen the movie yet. (2) He has been to Japan twice. (3) We have just had lunch.'),
  ('괄호 안의 단어를 바르게 배열하시오.', '(1) ( something / bought / she / nice / her mom / for )<br>(2) ( you / anything / did / cold / drink / to / want )?', '(1) She bought something nice for her mom. (2) Did you want anything cold to drink?')]))
# ── 본문 원문 대조 ──
PASS = re.sub(r'\s+', ' ', open('/home/claude/work/js2p/pass.txt').read().replace('’', "'"))
bad = 0
for t in T:
    for ko, hint, ans in t[5]:
        if ans.rstrip('.!?') not in PASS: print('본문에 없음:', t[0], ans); bad += 1
if bad: sys.exit('원문 대조 실패')
wc = lambda s: len(re.findall(r"[A-Za-z']+", s))
assert wc('People called the giant wooden statues fallas.') == 7
def L(n=1): return '<div class="ln"></div>' * n
def page():
    out = []
    for no, ti, src, core, A, B, C in T:
        s = '<section class="topic"><h2><span class="no">%s</span>%s <small>%s</small></h2><div class="core"><b>핵심</b><ul>%s</ul></div>' % (no, ti, src, ''.join('<li>%s</li>' % c for c in core))
        s += '<h3>A. %s</h3><ol class="q">' % ('학습지 예문 영작 <small>학교 Grammar 학습지·Listening에 나온 문장이에요. 우리말을 보고 영어로 쓰세요.</small>' if no != '6' else '시험 직전 영작 <small>학습지와 같은 꼴의 새 문장이에요.</small>')
        for ko, hint, ans in A: s += '<li><span class="ko">%s</span> <span class="hint">(%s)</span>%s</li>' % (ko, E_(hint), L(1 if len(ans) < 60 else 2))
        s += '</ol>'
        if B:
            s += '<h3>B. 본문 속 문법 문장 영작 <small>교과서 본문·대화에서 이 문법이 쓰인 문장이에요. 시험에 그대로 나와요!</small></h3><ol class="q">'
            for ko, hint, ans in B: s += '<li><span class="ko">%s</span> <span class="hint">(%s)</span>%s</li>' % (ko, E_(hint), L(1 if len(ans) < 60 else 2))
            s += '</ol>'
        s += '<h3>%s</h3><ol class="q">' % ('C. 서술형 실전' if B else 'B. 서술형 실전')
        for ins, prob, ans in C:
            n = 4 if prob.count('<br>') >= 4 else 3 if ans.startswith('(1)') or len(ans) > 90 else (2 if len(ans) > 55 else 1)
            s += '<li><span class="ins">%s</span><div class="prob">%s</div>%s</li>' % (ins, prob, L(n))
        out.append(s + '</ol></section>')
    return ''.join(out)
def key():
    out = ['<section class="key"><h1>정답 (선생님·채점용)</h1><p class="kn">※ 축약형(I\'ve / haven\'t / didn\'t)과 풀어 쓴 형태 모두 정답. better ↔ more(선호), 마침표 유무는 채점하지 않아요.</p>']
    for no, ti, src, core, A, B, C in T:
        rows = '<b>A</b> ' + ' '.join('%d) %s' % (i + 1, E_(a[2])) for i, a in enumerate(A))
        if B: rows += '<br><b>B</b> ' + ' '.join('%d) %s' % (i + 1, E_(b[2])) for i, b in enumerate(B))
        rows += '<br><b>%s</b> ' % ('C' if B else 'B') + ' '.join('%d) %s' % (i + 1, E_(c[2])) for i, c in enumerate(C))
        out.append('<h2 class="kh">%s. %s</h2><div class="kc">%s</div>' % (no, ti, rows))
    return ''.join(out) + '</section>'
CSS = open('/home/claude/srcrepo/print/m1gw/ws.py').read().split("CSS = '''")[1].split("'''")[0]
TITLE = '중산중2 동아(윤정미) 7·8과 문법 영작 완벽 대비'
HTML = ('<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>%s</title>' % TITLE +
        '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700&family=Noto+Serif:wght@400;700&family=Noto+Sans:wght@400&display=swap" rel="stylesheet">' + CSS + '</head><body>'
        '<div class="hd"><h1>' + TITLE + '<small>2학기 2회 정기시험 · 학교 Grammar 학습지 7과(가주어 It · call A B) · 8과(현재완료 · -thing + 형용사) + 6·7과 대화 표현 — 학습지 예문 · 본문 문장 · 서술형</small></h1><div class="nm">학년 &nbsp;&nbsp; 반 &nbsp;&nbsp; 번 &nbsp; 이름: ____________</div></div>'
        + page() + key() + '</body></html>')
if __name__ == '__main__':
    OUT = '/home/claude/out/m2jgw/'; os.makedirs(OUT, exist_ok=True)
    from playwright.sync_api import sync_playwright
    open(OUT + 'ws.html', 'w').write(HTML)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(); pg.goto('file://' + OUT + 'ws.html'); pg.wait_for_timeout(1500)
        pg.pdf(path=OUT + '중산중2_7-8과_문법영작_완벽대비.pdf', format='A4', print_background=True, prefer_css_page_size=True, display_header_footer=True,
               header_template='<div></div>', footer_template='<div style="width:100%;text-align:center;font-size:8pt;font-family:sans-serif">중산중2 7·8과 문법 영작 완벽 대비 · <span class="pageNumber"></span>/<span class="totalPages"></span></div>',
               margin={'top': '12mm', 'bottom': '14mm', 'left': '13mm', 'right': '13mm'})
        b.close()
    print('문항', sum(len(t[4]) + len(t[5]) + len(t[6]) for t in T), [len(t[4]) + len(t[5]) + len(t[6]) for t in T])

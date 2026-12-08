# 중산중2 학교 학습지(7과 가주어 It·call A B · 8과 현재완료·-thing + 형용사 · 대화 표현 · Exercise) 적중 — 25문항 × 4점, 정답 문장 = 학습지 문장 그대로
from common import Q, place, CNT, GK, GV, C
from prt import P2, inp
S = []
N0 = dict(head='', parts=[])
def A(stem, opts, pos, core, notes, point, body='', cols=1, pr=None):
    if pr: inp(P2, *pr)
    o, n, a = place(opts, notes, pos); S.append(Q(stem, o, a, core, n, point, body=body, cols=cols, pts=4, g=N0))
def K(stem, body, cnt, core, point, pr=None):
    if pr: inp(P2, *pr)
    S.append(Q(stem, CNT(1), cnt - 1, core, ['✔ %d개' % cnt if i == cnt - 1 else '' for i in range(5)], point, body=body, cols=5, pts=4, g=N0))
# 가주어 It
A('우리말과 같도록 바르게 영작한 것은?', ['It is dangerous to ride a bike without a helmet.', 'That is dangerous to ride a bike without a helmet.', 'It is dangerous ride a bike without a helmet.', 'It dangerous is to ride a bike without a helmet.', 'It is dangerous to riding a bike without a helmet.'], 0,
  '가주어 It + is + 형용사 + to + 동사원형', ['✔', '가주어는 It', 'to 빠짐', '어순 ✘', 'to + 동사원형'], '학습지 A 그대로', body=GV('헬멧 없이 자전거를 타는 것은 위험하다.'), pr=['It is dangerous to ride a bike without a helmet.'])
A('다음 중 어법상 <u>틀린</u> 것은?', ['It is boring wait for a long time.', 'It is nice to help others.', 'It is necessary to exercise regularly.', 'It is fun to learn something new.', 'It is exciting to go on a school trip.'], 3,
  'It is boring to wait ~ (to 빠짐)', ['✔ 틀림 → to wait', '맞음', '맞음', '맞음', '맞음'], '진주어는 to + 동사원형', pr=['It is boring to wait for a long time.', 'It is nice to help others.', 'It is necessary to exercise regularly.', 'It is fun to learn something new.', 'It is exciting to go on a school trip.'])
A('주어진 문장을 가주어 It을 사용하여 바르게 바꾼 것은?', ['It is not easy to keep a diary every day.', 'It is not easy keep a diary every day.', 'It not easy is to keep a diary every day.', 'That is not easy to keep a diary every day.', 'It is not easy to keeping a diary every day.'], 2,
  'To ~ is not easy. → It is not easy to ~.', ['✔', 'to 빠짐', '어순', 'It', 'to + 동사원형'], '학습지 C 그대로', body=GV('To keep a diary every day is not easy.'), pr=['It is not easy to keep a diary every day.'])
A('밑줄 친 It의 쓰임이 나머지 넷과 <u>다른</u> 것은?', ['<u>It</u> is my new phone.', '<u>It</u> is difficult to make new friends.', '<u>It</u> is possible to study English by oneself.', '<u>It</u> is fun to learn something new.', '<u>It</u> is really hard to stay away from my phone during the whole vacation without checking social media.'], 4,
  '대명사 It(그것) vs 가주어 It', ['✔ 대명사', '가주어', '가주어', '가주어', '가주어'], 'It 뒤에 to부정사(진주어)가 있는지', pr=['It is difficult to make new friends.', 'It is possible to study English by oneself', 'It is fun to learn something new.', 'It is really hard to stay away from my phone during the whole vacation without checking social media.'])
# call A B
A('다음 중 어법상 옳은 것은?', ['He was very intelligent, so we all called him Einstein.', 'Her friends call she Sunny.', 'She called to him a liar in anger.', 'How do you call this flower in English?', 'People call as the city the Big Apple.'], 1,
  'call + 목적어(목적격) + 명사', ['✔', 'she → her', 'to him → him', 'How → What', 'as ✘'], 'call A B (as·to ✘, 목적격)', pr=['He was very intelligent, so we all called him Einstein.'])
A("밑줄 친 call의 뜻이 나머지 넷과 <u>다른</u> 것은?", ['I <u>called</u> him last night.', 'I <u>call</u> my dog Coco.', 'Her friends <u>call</u> her Sunny.', 'Do they <u>call</u> you Sam at school?', 'We <u>call</u> the festival the Harvest Festival.'], 0,
  '목적어 하나 = 전화하다 / 목적어 + 명사 = ~라고 부르다', ['✔ 전화하다', '부르다', '부르다', '부르다', '부르다'], 'call 뒤 명사가 둘인지', pr=['I call my dog Coco.', 'Her friends call her Sunny.', 'Do they call you Sam at school?', 'We call the festival the Harvest Festival.'])
A('우리말과 같도록 바르게 영작한 것은?', ['What do you call this bird in English?', 'How do you call this bird in English?', 'What do you call to this bird in English?', 'What you call this bird in English?', 'What do you call this bird as in English?'], 3,
  '"뭐라고 부르니?" = What do you call ~? (보어가 명사 → What)', ['✔', 'How ✘', 'to ✘', 'do 빠짐', 'as ✘'], 'How ✘ — 학습지 단골', body=GV('이 새를 영어로 뭐라고 부르니?'), pr=['What do you call this bird in English?'])
# 현재완료
A('&lt;보기&gt;의 밑줄 친 현재완료와 용법이 같은 것은?', ['<u>Have</u> you ever <u>seen</u> a musical?', 'I <u>have studied</u> English since 2012.', 'He <u>has lost</u> his bag.', 'She <u>has just finished</u> her homework.', 'Jisu <u>has been</u> sick for three days.'], 2,
  '경험: ever · never · before · twice', ['✔ 경험', '계속(since)', '결과', '완료(just)', '계속(for)'], '함께 쓰인 말로 용법 판단', body=GV('&lt;보기&gt; I <u>have been</u> to Jeju-do twice.'),
  pr=['Have you ever seen a musical?', 'I have studied English since 2012.', 'He has lost his bag.', 'She has just finished her homework.', 'Jisu has been sick for three days.', 'I have been to Jeju-do twice.'])
A('다음 중 어법상 <u>틀린</u> 것은?', ['I have seen the movie yesterday.', 'I have already finished my homework.', 'They have visited Canada before.', "I've never eaten Spanish food before.", "We haven't eaten dinner yet."], 4,
  'yesterday(과거 시점) + 현재완료 ✘ → I saw', ['✔ 틀림', '맞음', '맞음', '맞음', '맞음'], '과거 시점 부사(yesterday·ago·last ~)는 과거시제', pr=['I saw the movie yesterday.', 'I have already finished my homework.', 'They have visited Canada before.', "I've never eaten Spanish food before.", "We haven't eaten dinner yet."])
A('빈칸 (A), (B)에 들어갈 말이 바르게 짝지어진 것은?', ['since — for', 'for — since', 'since — since', 'for — for', 'from — for'], 1,
  'since + 시점(2000) / for + 기간(three days)', ['✔', '반대', '(B) 기간', '(A) 시점', 'from ✘'], '시점 since · 기간 for', body=GV('• My grandparents have lived in Jeju-do <b>(A)</b> ______ 2000.', '• Jisu has been sick <b>(B)</b> ______ three days.'), pr=['My grandparents have lived in Jeju-do since 2000.', 'Jisu has been sick for three days.'])
A('대화의 빈칸에 들어갈 말로 알맞은 것은?', ['Yes, she has.', 'Yes, she did.', 'Yes, she is.', "No, she isn't.", 'Yes, she was.'], 3,
  'Has ~? → Yes, she has. / No, she hasn\'t.', ['✔', 'did ✘', 'is ✘', '✘', 'was ✘'], '현재완료 의문문 대답은 have/has로', body=GV('A: Has Yujin already left the party?', 'B: ________ She left an hour ago.'), pr=['Has Yujin already left the party?'])
A('두 문장을 현재완료 한 문장으로 바르게 바꾼 것은?', ['Tom has gone to London.', 'Tom has been to London.', 'Tom went has to London.', 'Tom has went to London.', 'Tom is gone to London.'], 0,
  '가 버려서 지금 없음 = has gone to(결과)', ['✔', '가 본 적 있음(경험) — 지금 없다는 뜻 ✘', '어순', 'go-went-gone', '✘'], 'have gone to(결과) vs have been to(경험)', body=GV('Tom went to London. He is not here now.'), pr=['Tom has gone to London.'])
A('주어진 문장을 의문문으로 바르게 바꾼 것은?', ['Has he finished his homework?', 'Did he finished his homework?', 'Does he has finished his homework?', 'Have he finished his homework?', 'He has finished his homework?'], 1,
  '현재완료 의문문 = Has + 주어 + p.p. ~?', ['✔', 'did + p.p. ✘', '✘', '주어 he → Has', '어순 그대로 ✘'], '학습지 C: (1) 부정문 (2) 의문문', body=GV('He has finished his homework.'), pr=['Has he finished his homework?'])
K('다음 중 어법상 옳은 문장의 개수는?', GK("(a) I have forgotten the new student's name.", '(b) Have you ever been to Paris before?', '(c) Did you ever seen a musical?', '(d) She has lived here since five years.', '(e) I have been to Jeju-do twice.', "(f) We haven't eaten dinner yet."), 4,
  '(a)(b)(e)(f) → 4개', '(c) Have you ever seen (d) for five years', pr=["I have forgotten the new student's name.", 'Have you ever been to Paris before?', 'I have been to Jeju-do twice.', "We haven't eaten dinner yet."])
# -thing + 형용사
A('다음 중 어법상 옳은 것은?', ['There is nothing special in this store.', 'I want to eat sweet something.', 'Do you have interesting anything to read?', "I didn't buy special something at the store.", 'Did he say important anything at the meeting?'], 2,
  '-thing + 형용사 (+ to부정사)', ['✔', 'something sweet', 'anything interesting to read', 'anything special', 'anything important'], '-thing 뒤에 형용사', pr=['There is nothing special in this store.'])
A('우리말과 같도록 바르게 영작한 것은?', ['I need something cold to drink.', 'I need cold something to drink.', 'I need something to drink cold.', 'I need to drink cold something.', 'I need something cold drink.'], 4,
  'something + cold + to drink', ['✔', '형용사 위치', '어순', '어순', 'to 빠짐'], '-thing + 형용사 + to부정사', body=GV('나는 마실 차가운 것이 필요하다.'), pr=['I need something cold to drink.'])
A('괄호 안의 말을 배열하여 문장을 완성할 때, 괄호 안의 말 중 세 번째로 오는 것은? (Did는 세지 않음)', ['anything', 'say', 'important', 'he', 'at'], 1,
  'Did / he(1) / say(2) / anything(3) / important(4) / at the meeting?', ['✔ 3번째', '2번째', '4번째', '1번째', '괄호 밖'], '의문문 Did + 주어 + 동사원형 + anything + 형용사', body=GV('그는 회의에서 중요한 것을 말했니?', '( anything / he / important / say ) → Did ______ at the meeting?'), cols=5, pr=['Did he say anything important at the meeting?'])
K('다음 중 어법상 옳은 문장의 개수는?', GK('(a) They brought something delicious for us.', '(b) Is there fun anything on TV tonight?', "(c) She's talking about something mysterious.", '(d) I found helpful nothing on that website.', '(e) Did you see anything strange in the dark?', '(f) He wanted warm something to drink.'), 3,
  '(a)(c)(e) → 3개', '(b) anything fun (d) nothing helpful (f) something warm', pr=['They brought something delicious for us.', "She's talking about something mysterious.", 'Did you see anything strange in the dark?'])
# 대화 표현
A('대화의 빈칸에 들어갈 말로 알맞은 것은?', ['Which do you like better', 'Which do you like more better', 'Which do you like best', 'Do you like better', 'Which you like better'], 0,
  '둘 중 선호 = Which do you like better(more)?', ['✔', 'more better ✘ (비교급 두 번)', '둘 비교엔 best ✘', '의문사 빠짐', 'do 빠짐'], '학습지 C 그대로', body=GV('A: There are pizza and spaghetti. ________?', 'B: I like pizza better.'), pr=['Which do you like better, the T-shirt or the cap?'])
A('다음 중 어법상 옳은 것은?', ['I like tteokbokki much better.', 'I like tteokbokki very better.', 'I like tteokbokki many better.', 'I like tteokbokki more much.', 'I like tteokbokki most better.'], 2,
  '비교급 강조 much (very ✘)', ['✔', 'very ✘', 'many ✘', '어순', '✘'], 'much / even / far / a lot + 비교급', pr=['I like tteokbokki much better. I like spicy food.'])
A('다음 중 두 사람의 대화가 <u>어색한</u> 것은?', ['A: Which do you like more, winter or summer?<br>B: Yes, I do. I like winter.', 'A: What kinds of movies do you like?<br>B: I like action movies.', "A: Can you recommend a good sci-fi novel for me?<br>B: How about The Time Machine?", 'A: Why do you like them more?<br>B: Well, yellow is my favorite color.', "A: I didn't see it.<br>B: You didn't? It's really fun. I strongly recommend it."], 0,
  '선택 의문문(A or B)에 Yes ✘ → I like winter more.', ['✔ 어색', '종류 → 종류', '추천', '이유', '추천'], '학습지 C: 대답 고쳐 쓰기 유형', pr=['What kinds of movies do you like?', 'Why do you like them more?', "It's really fun. I strongly recommend it."])
A('우리말과 같도록 바르게 영작한 것은?', ["I'm really interested in science. Can you recommend a science magazine for me?", "I'm really interesting in science. Can you recommend a science magazine for me?", "I'm really interested in science. Can you recommend me for a science magazine?", "I really interested in science. Can you recommend a science magazine for me?", "I'm really interested science. Can you recommend a science magazine for me?"], 4,
  'be interested in + 추천 요청 Can you recommend A for me?', ['✔', 'interested(감정을 느끼는 사람)', 'recommend A for B', 'be동사 빠짐', 'in 빠짐'], '학습지 C 그대로', body=GV('나는 과학에 정말 관심이 있어. 과학 잡지 하나 추천해 줄래?'), pr=["I'm really interested in science. Can you recommend a science magazine for me?"])
# Exercise
A('다음 중 어법상 <u>틀린</u> 것은?', ['A huge dinosaur was appeared.', 'A T. rex slowly appeared.', 'He was so terrified that he left the path by accident.', 'Has she already left home?', 'I have read the book twice.'], 1,
  'appear는 수동태 ✘ → A huge dinosaur appeared.', ['✔ 틀림', '맞음', '맞음', '맞음', '맞음'], 'appear·happen·arrive는 수동태 불가', pr=['A T. rex slowly appeared.', 'He was so terrified that he left the path by accident.', 'Has she already left home?', 'I have read the book twice.'])
A('괄호 안에서 알맞은 것을 순서대로 고른 것은?', ['left — been — have lived', 'leaves — been — lived', 'left — be — lived', 'leaves — be — have lived', 'left — been — lived'], 3,
  'Has + p.p.(left) / have been to / since 2010 → 현재완료(계속)', ['✔', '(1) 과거분사 (3) since → 현재완료', '(2) been', '셋 다 ✘', '(3) since → have lived'], '학습지 Exercise 그대로',
  body=GK('(1) Has Mina already (leaves / left) the room?', '(2) I have (be / been) to Busan three times.', '(3) They (lived / have lived) here since 2010.'))
K('다음 중 어법상 옳은 문장의 개수는?', GK('(a) We call the festival the Harvest Festival.', '(b) It is nice to help others.', '(c) He wanted something warm to drink.', '(d) I have read the book twice.', '(e) Has she already left home?', '(f) My friends call I Mimi.'), 5,
  '(a)~(e) 옳음 → 5개', '(f) call + 목적격 → call me', pr=['We call the festival the Harvest Festival.', 'It is nice to help others.', 'He wanted something warm to drink.', 'I have read the book twice.', 'Has she already left home?'])

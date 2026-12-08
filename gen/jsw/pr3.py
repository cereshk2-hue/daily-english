# 심학중1 학교 프린트(4과 동명사·과거시제 · 5과 비교급·최상급 · 6과 to부정사 부사적·등위/종속접속사 · 6과 문법확인 문제 · 12/4 추가 프린트) 적중 — 25문항 × 4점
from common import Q, place, CNT, GK, GV, C, chk
from prt import P3, inp
S = []
N0 = dict(head='', parts=[])
def A(stem, opts, pos, core, notes, point, body='', cols=1, pr=None):
    if pr: inp(P3, *pr)
    o, n, a = place(opts, notes, pos); S.append(Q(stem, o, a, core, n, point, body=body, cols=cols, pts=4, g=N0))
def K(stem, body, cnt, core, point, pr=None):
    if pr: inp(P3, *pr)
    S.append(Q(stem, CNT(1), cnt - 1, core, ['✔ %d개' % cnt if i == cnt - 1 else '' for i in range(5)], point, body=body, cols=5, pts=4, g=N0))
# 4과 동명사
A('다음 중 어법상 <u>틀린</u> 것은?', ['Swimming are good for your health.', 'Watching action movies is fun.', 'My hobby is playing tennis.', 'He enjoys reading books.', 'Jack is good at painting walls.'], 0,
  '동명사 주어 = 단수 → is', ['✔ 틀림 → is', '맞음', '맞음', '맞음', '맞음'], '동명사 주어는 단수 취급', pr=['Swimming is good for your health.', 'Watching action movies is fun.', 'My hobby is playing tennis.', 'He enjoys reading books.', 'Jack is good at painting walls.'])
A('빈칸에 들어갈 말로 알맞은 것은?', ['to visit', 'visiting', 'visit', 'visited', 'to visiting'], 3, 'plan + to부정사 (프린트 비교 문장)', ['✔', 'plan은 동명사 ✘', '✘', '✘', '✘'], 'enjoy·practice·mind·stop + -ing / plan·want + to', body=GV('I planned ______ Canada.'), cols=5, pr=['I planned to visit Canada.'])
A('&lt;보기&gt;의 밑줄 친 동명사와 쓰임이 같은 것은?', ['My hobby is <u>playing</u> tennis.', '<u>Swimming</u> is good for your health.', 'We stopped <u>working</u> at 5 p.m.', "I don't mind <u>waiting</u> for a few minutes.", '<u>Doing</u> these activities keeps me active and healthy.'], 1,
  '보어(be동사 뒤) 동명사', ['✔ 보어', '주어', '목적어', '목적어', '주어'], '주어 · 목적어 · 보어 자리', body=GV('&lt;보기&gt; My favorite activity is <u>swimming</u>.'),
  pr=['My hobby is playing tennis.', 'Swimming is good for your health.', 'We stopped working at 5 p.m.', "I don't mind waiting for a few minutes.", 'Doing these activities keeps me active and healthy.', 'My favorite activity is swimming.'])
K('다음 중 어법상 옳은 문장의 개수는?', GK('(a) Peter likes singing and dancing.', '(b) Do you mind closing the door?', '(c) He enjoys to read comic books.', '(d) They are interested in dancing salsa.', '(e) He is good at draw pictures.', '(f) I practiced playing the guitar.'), 4,
  '(a)(b)(d)(f) → 4개', '(c) enjoys reading (e) good at drawing', pr=['Peter likes singing and dancing.', 'Do you mind closing the door?', 'They are interested in dancing salsa.', 'I practiced playing the guitar.'])
# 4과 과거시제
A('다음 중 어법상 <u>틀린</u> 것은?', ["The class begined at nine o'clock yesterday.", 'She broke her leg last week.', 'The famous writer wrote this book in 2020.', 'Many leaves fell from the tree last night.', 'The bird flew high in the sky.'], 4,
  'begin - began (불규칙)', ['✔ 틀림 → began', '맞음', '맞음', '맞음', '맞음'], '불규칙 과거: broke · wrote · fell · flew · began', pr=["The class began at nine o'clock yesterday.", 'She broke her leg last week.', 'The famous writer wrote this book in 2020.', 'Many leaves fell from the tree last night.', 'The bird flew high in the sky.'])
A('다음 중 어법상 옳은 것은?', ['Did he wash the dishes?', 'Did you knew the answer?', "He didn't paid for the ice cream.", 'Tom did not went to school yesterday.', 'Were you went there?'], 2,
  'Did + 주어 + 동사원형', ['✔', 'know', 'pay', 'go', '✘'], '부정·의문의 did 뒤는 동사원형', pr=['Did he wash the dishes?'])
A('주어진 문장을 의문문으로 바르게 바꾼 것은?', ['Did they win the soccer game last Friday?', 'Did they won the soccer game last Friday?', 'Do they win the soccer game last Friday?', 'Were they win the soccer game last Friday?', 'They did win the soccer game last Friday?'], 0,
  'won → Did + 주어 + win', ['✔', '동사원형', '과거 → Did', 'be동사 ✘', '✘'], '프린트 C 그대로', body=GV('They won the soccer game last Friday.'), pr=['Did they win the soccer game last Friday?'])
A('빈칸 (A), (B)에 들어갈 말이 바르게 짝지어진 것은?', ['was — were', 'were — was', 'was — was', 'is — were', 'am — are'], 4, '과거: I/he → was, we/you/they → were', ['✔', '반대', '(B) we → were', '(A) 과거', '현재 ✘'], 'last night · then = 과거', body=GV('• I <b>(A)</b> ______ hungry last night.', '• We <b>(B)</b> ______ young then.'), pr=['I was hungry last night.', 'We were young then.'])
# 5과 비교급·최상급
A('다음 중 어법상 <u>틀린</u> 것은?', ['Today is hoter than yesterday.', 'This gym is larger than our playground.', 'A watermelon is heavier than an orange.', 'The science exam was more difficult than the math exam.', 'I am busier than my brother.'], 3,
  'hot → hotter (단모음 + 단자음 → 자음 하나 더)', ['✔ 틀림 → hotter', '맞음', '맞음', '맞음', '맞음'], '비교급 철자 규칙', pr=['Today is hotter than yesterday.', 'This gym is larger than our playground.', 'A watermelon is heavier than an orange.', 'The science exam was more difficult than the math exam.', 'I am busier than my brother.'])
A('형용사와 비교급의 연결이 바르지 <u>않은</u> 것은?', ['curious — curiouser', 'high — higher', 'dry — drier', 'hot — hotter', 'good — better'], 1, 'curious → more curious', ['✔ 틀림', '맞음', '맞음', '맞음', '맞음'], '긴 형용사는 more', cols=1)
A('다음 중 어법상 옳은 것은?', ['Winter is the driest season in Korea.', 'She is the most smart girl in our school.', 'This is the bigest pizza in the shop.', 'He is tallest boy in my class.', 'This is the beautifulest flower in this store.'], 2,
  'dry → the driest', ['✔', 'the smartest', 'the biggest', 'the 빠짐', 'the most beautiful'], '최상급 = the + -est / the most', pr=['Winter is the driest season in Korea.'])
A('표의 내용과 일치하지 <u>않는</u> 것은?', ['Cathy is taller than Ben.', 'Ben is the tallest of the three.', 'Ann is shorter than Cathy.', 'Ben is older than Ann.', 'Ann is the youngest of the three.'], 0,
  'Cathy 152cm < Ben 160cm', ['✔ 불일치', '일치', '일치', '일치', '일치'], '표 보고 비교·최상급', body=GV('Ann: 12살 · 145cm &nbsp;|&nbsp; Ben: 14살 · 160cm &nbsp;|&nbsp; Cathy: 13살 · 152cm'))
# 6과 to부정사 부사적
A("밑줄 친 to부정사의 의미가 '~하기 위해'가 <u>아닌</u> 것은?", ['She grew up <u>to be</u> a teacher.', 'I studied hard <u>to pass</u> the exam.', 'He wears a glove <u>to catch</u> the ball.', 'We went to the restaurant <u>to eat</u> dinner.', 'He opened the window <u>to get</u> some fresh air.'], 3,
  '자라서 ~이 되다(결과)', ['✔ 결과', '목적', '목적', '목적', '목적'], '목적 · 결과 · 감정의 원인 · 판단의 근거', pr=['She grew up to be a teacher.', 'I studied hard to pass the exam.', 'He wears a glove to catch the ball.', 'We went to the restaurant to eat dinner.', 'He opened the window to get some fresh air.'])
A('다음 문장의 해석으로 알맞은 것은?', ['그렇게 말하다니 그는 화가 난 것이 틀림없다.', '그는 그렇게 말하기 위해 화를 냈다.', '그는 화가 나서 그렇게 말했다.', '그는 화를 내지 않으려고 그렇게 말했다.', '그는 그렇게 말하고 싶어서 화가 났다.'], 1,
  'must be + 형용사 + to부정사 = ~하다니 …임이 틀림없다(판단의 근거)', ['✔', '목적 ✘', '원인·결과 뒤바뀜', '✘', '✘'], 'must be ~ to = 판단의 근거', body=GV('He must be angry to say so.'), pr=['He must be angry to say so.'])
A('밑줄 친 부분을 in order to를 써서 바르게 바꾼 것은?', ['I studied hard in order to pass the exam.', 'I studied hard in order pass the exam.', 'I studied hard in order for passing the exam.', 'I studied hard for to pass the exam.', 'I studied hard in order to passing the exam.'], 4,
  '목적 to = in order to + 동사원형', ['✔', 'to 빠짐', '✘', '✘', '동사원형'], '프린트 C 그대로', body=GV('I studied hard <u>to pass</u> the exam.'), pr=['I studied hard in order to pass the exam.'])
A('두 문장을 to부정사를 써서 한 문장으로 바르게 바꾼 것은?', ['Mina went to the library to borrow some books.', 'Mina went to the library borrow some books.', 'Mina went to the library for borrow some books.', 'Mina went to the library to borrowing some books.', 'Mina went to the library to borrowed some books.'], 2,
  '목적 = to + 동사원형', ['✔', 'to 빠짐', 'for ✘', '동사원형', '동사원형'], '프린트 C 그대로', body=GV('Mina went to the library. She wanted to borrow some books.'), pr=['Mina went to the library to borrow some books.'])
A("밑줄 친 to부정사 중 '~하기 위해(목적)'의 뜻이 <u>아닌</u> 것은?", ['She wants <u>to become</u> a nurse.', 'I went out <u>to walk</u> my dog.', 'I bought a camera <u>to take</u> pictures.', "He doesn't eat out <u>to save</u> money.", 'We went to the mall <u>to buy</u> a gift for Mom.'], 0,
  'want의 목적어 = 명사적(~하는 것을)', ['✔ 명사적', '목적', '목적', '목적', '목적'], '6과 문법확인 문제 유형', pr=['I bought a camera to take pictures.', "He doesn't eat out to save money.", 'We went to the mall to buy a gift for Mom.'])
# 6과 접속사
A('빈칸 (A), (B)에 들어갈 말이 바르게 짝지어진 것은?', ['so — but', 'but — so', 'and — or', 'or — and', 'so — or'], 3, '피곤함 → 그래서(so) 일찍 잠 / 매웠지만(but) 좋았음', ['✔', '반대', '✘', '✘', '(B) 대조'], '등위접속사 and · but · or · so', body=GV('• I was very tired, <b>(A)</b> ______ I went to bed early.', '• The dish was spicy, <b>(B)</b> ______ I liked it.'))
A('다음 중 어법상 <u>틀린</u> 것은?', ['She cleaned her room and washes the dishes yesterday.', 'Peter likes singing and dancing.', 'He is poor, but he is happy.', 'Do you want tea or coffee?', 'I love playing soccer, riding a bicycle, and swimming.'], 1,
  'and 앞뒤 시제·모양 같게 → washed', ['✔ 틀림 → washed', '맞음', '맞음', '맞음', '맞음'], '등위접속사 병렬', pr=['She cleaned her room and washed the dishes yesterday.', 'Peter likes singing and dancing.', 'He is poor, but he is happy.', 'Do you want tea or coffee?', 'I love playing soccer, riding a bicycle, and swimming.'])
A('&lt;조건&gt;에 맞게 바르게 영작한 것은? <span class="s">(that을 써서 7단어, 과거시제)</span>', ['He thought that the movie was interesting.', 'He thinks that the movie is interesting.', 'He thought what the movie was interesting.', 'He thought that the movie interesting.', 'He thought the movie that was interesting.'], 4,
  'think의 과거 thought + that + 주어 + 동사(과거)', ['✔', '시제 ✘', 'what ✘', '동사 빠짐', '어순 ✘'], '프린트 C 그대로', body=GV('그는 그 영화가 재미있다고 생각했다.'), pr=['He thought that the movie was interesting.'])
A('that이 들어갈 위치로 알맞은 곳은?', list(C), 0, 'hope + that + 주어(you) + 동사', ['✔ hope 바로 뒤', '', '', '', ''], '목적어절 that = 동사 바로 뒤', body=GV('I hope ( ① ) you ( ② ) will ( ③ ) get ( ④ ) well ( ⑤ ) soon.'), cols=5, pr=['I hope that you will get well soon.'])
A('밑줄 친 접속사 중 등위접속사인 것은?', ['It was spicy <u>but</u> delicious.', 'I think <u>that</u> he is kind.', 'I was sad <u>when</u> I lost my dog.', 'I stayed home <u>because</u> it rained.', 'She knows <u>that</u> I am tired.'], 1,
  'but = 등위접속사 / that · when · because = 종속접속사', ['✔ 등위', '종속', '종속', '종속', '종속'], '프린트 C: 등위 vs 종속')
K('&lt;보기&gt; 중 어법상 맞는 문장의 개수는? <span class="s">(6과 문법확인 문제)</span>', GK('ⓐ Swimming in the sea are fun.', 'ⓑ He finished cleaning his room.', 'ⓒ She went to the store buy some milk.', 'ⓓ I believe that we can win the game.', 'ⓔ He went to the hospital to see the doctor.', 'ⓕ I thought what the test was easy.'), 3,
  'ⓑⓓⓔ → 3개', 'ⓐ is ⓒ to buy ⓕ that', pr=['He went to the hospital to see the doctor.'])
# 12/4 추가 프린트 (5·6과 단어·문장)
chk("What's the matter?", "I'm worried about tomorrow's game.", "You should collect new ideas.", "Let's go together.")
A('대화의 빈칸에 들어갈 말로 알맞은 것은? <span class="s">(학교 추가 프린트 5과)</span>', ["I'm worried about tomorrow's game.", 'Yes, please.', "I'm interested in nature.", 'You should collect new ideas.', "Let's go together."], 4,
  "What's the matter? → 걱정 말하기", ['✔', '권유 대답', '관심', '조언', '제안'], '5과 걱정 묻기 · 6과 관심·조언 구별', body=GV("A: You look upset. What's the matter?", 'B: ________', "A: Don't worry. You'll do better this time."))
A('단어와 뜻의 연결이 바르지 <u>않은</u> 것은? <span class="s">(학교 추가 프린트 6과 단어)</span>', ['upcycling — 쓰레기를 버리기', 'eco-friendly — 환경 친화적인', 'protect — 보호하다', 'desert — 사막', 'speech — 연설'], 2, 'upcycling = 버려지는 물건을 더 가치 있게 재활용하기', ['✔ 틀림', '맞음', '맞음', '맞음', '맞음'], '6과 단어 퀴즈 범위', cols=1)

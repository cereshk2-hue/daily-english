# 12/4 중산중1 기말 예상문제 1·2회(m1jb-yz·yz2) 오답 보충 — 유사문제 25문항, 앱 화면에서 바로 풂(screen) → /* M1JBYZS-TESTS */ m1jb-yzs
# 학생 답안(시트)을 여기서 못 읽어서, 두 시험에서 틀리기 쉬운 유형(개수 세기·모두 고르기·요약·추론·배열·삽입·서술형)을 골라 같은 포인트로 새 문장
# 짝: 1←yz1 2←yz8 3←yz5 4←yz7 5←yz3 6←5과 범인 추리 7←yz2-29 8←yz11 9←yz12 10←yz13 11←yz18 12←yz19 13←yz20 14←yz22 15←yz14·yz2-3
#     16←yz23 17←yz24 18←yz2-8 19←yz27·yz2-6 20←yz10·yz2-11 21←yz2-14 22←yz2-19·20 23←yz2-24 24←yz29 25←yz30
# 선택형 21 × 4 + 서술형 4 × 4 = 100. kind exam + retry 1 (틀린 번호만 → 한 번 더 → 해설, 점수는 첫 제출)
import json, re, subprocess, random
from collections import Counter
path = '/home/claude/proj/data/m1-donga-yoon-L6.js'
PK = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('%s');process.stdout.write(JSON.stringify(window.PKG.days))" % path]))
SRC = {r[1] for d in PK for r in (d.get('passage') or []) if isinstance(r, list) and len(r) > 1}
def T(*lines):   # 교과서 원문 줄은 앱 데이터와 글자 하나까지 같아야 함
    for l in lines: assert l in SRC, l
    return lines
W = lambda *ps: '<div class="wbox">' + ''.join('<p>%s</p>' % p for p in ps) + '</div>'
CNT = ['1개', '2개', '3개', '4개', '5개']
LET = ['ⓐ', 'ⓑ', 'ⓒ', 'ⓓ', 'ⓔ']
ORD = ['(A)-(C)-(B)', '(B)-(A)-(C)', '(B)-(C)-(A)', '(C)-(A)-(B)', '(C)-(B)-(A)']
# 선택형: (유형, 발문, 본문, 선지, 정답, 핵심, [선지별 5줄], 포인트, 점찍기)
#  정답 None = 선지 첫 번째가 정답(위치는 아래에서 고르게 섞음, 선지별 줄도 같이 이동) / int = 그 자리 고정 / list = 모두 고르기(고정)
Q = []
def mc(*a): Q.append(('mc',) + a)
def wr(*a): Q.append(('w',) + a)
mc('5과 어법 개수', '다음 ⓐ~ⓔ 중 어법상 <u>틀린</u> 문장의 개수는?',
   W('ⓐ There was four eyewitnesses.', 'ⓑ He was a little taller than me.', 'ⓒ Something fell off his head.', 'ⓓ He was more fast than me.', 'ⓔ He just wanted the smallest one.'),
   CNT, 1, '틀린 것 ⓐ·ⓓ → 2개',
   ['ⓐ ✘ four eyewitnesses(복수) → There were', 'ⓑ ✔ a little + 비교급 + than', 'ⓒ ✔ fall-fell (불규칙 과거)', 'ⓓ ✘ fast의 비교급은 faster (more fast ✘)', 'ⓔ ✔ the + 최상급 smallest'],
   'There was + 단수 / There were + 복수 · 짧은 형용사는 -er', True)
mc('비교급·최상급 개수', '다음 ⓐ~ⓔ 중 어법상 옳은 문장의 개수는?',
   W('ⓐ This box is heavier than that one.', 'ⓑ She is the most tallest girl in our class.', 'ⓒ My bag is more expensive than yours.', 'ⓓ Today is hoter than yesterday.', 'ⓔ This is the best movie of the year.'),
   CNT, 2, '옳은 것 ⓐ·ⓒ·ⓔ → 3개',
   ['ⓐ ✔ heavy → heavier (y → ier)', 'ⓑ ✘ most와 -est를 같이 쓰지 않음 → the tallest', 'ⓒ ✔ 긴 형용사 → more expensive', 'ⓓ ✘ hot → hotter (자음 하나 더)', 'ⓔ ✔ good-better-best'],
   '비교급·최상급은 둘 중 한 방법만: -er/-est 또는 more/most', True)
mc('연결어 (A)(B)(C)', '다음 글의 빈칸 (A)~(C)에 들어갈 말로 가장 적절한 것은?',
   W("I ran after the thief, (A) _____ I couldn't catch him. He was faster than me. (B) _____, he was a famous runner! The police found him the next day, (C) _____ everyone was happy."),
   ['but – In fact – so', 'so – However – but', 'and – In fact – because', 'but – So – because', 'because – For example – so'], None,
   '(A) 쫓아갔지만 못 잡음 → but (B) 사실은 유명한 달리기 선수 → In fact (C) 다음 날 잡혀서 그래서 모두 기뻐함 → so',
   ['✔ but – In fact – so', '✘ (A) so — 쫓아가서 그래서 못 잡았다 ✘', '✘ (C) because — 잡은 것이 결과가 아님', '✘ (B) So — 앞 문장의 결과가 아님', '✘ (A) because · (B) For example ✘'],
   '반대 = but · 사실은 = In fact · 결과 = so (본문: In fact, the old man was not old.)', False)
mc('5과 알 수 있는 것 (2개)', '다음 글을 읽고 알 수 있는 것을 <b>두 개</b> 고르면?',
   W(*T('Last Friday, a young man came in.', "I spoke to him in Spanish, but he didn't understand me.", 'He spoke only English.',
        'We had a lot of different cakes, but he just wanted the smallest one.', 'We sold only one cake that day, so I remember him clearly.', 'Oh, he had blue eyes.')),
   ['그 남자는 금요일에 빵집에 왔다.', '그 남자는 스페인어를 잘했다.', '그날 빵집은 케이크를 여러 개 팔았다.', '그 남자는 가장 작은 케이크를 원했다.', '그 남자는 갈색 눈이었다.'], [0, 3],
   '알 수 있는 것: ① 지난 금요일에 옴 ④ 가장 작은 케이크를 원함',
   ['✔ Last Friday, a young man came in.', '✘ 스페인어를 못 알아듣고 영어만 함', '✘ 그날 케이크를 하나만 팔았음', '✔ he just wanted the smallest one', '✘ 파란 눈(blue eyes)'],
   '모두 고르기는 본문 문장과 하나씩 맞춰 보기', False)
mc('5과 요약 오류', '다음은 5과 본문을 요약한 글이다. 밑줄 친 ⓐ~ⓔ 중 본문의 내용과 <u>다른</u> 것은?',
   W('Ann saw an old man in front of a wheelchair. ⓐ <u>Carlos saw the man\'s wig fall off</u>, and ⓑ <u>he caught the man</u>. ⓒ <u>Diego found a cake box next to the wheelchair</u>. '
     'Camila said that ⓓ <u>the young man spoke only English</u> and ⓔ <u>he had blue eyes</u>.'),
   LET, 1, 'Carlos는 쫓아갔지만 잡지 못했어요(I couldn\'t catch him).',
   ['ⓐ ✔ something fell off his head. It was his wig.', 'ⓑ ✘ I ran after him, but I couldn\'t catch him.', 'ⓒ ✔ a cake box next to the wheelchair', 'ⓓ ✔ He spoke only English.', 'ⓔ ✔ he had blue eyes'],
   '요약 오류 = 본문과 반대로 바꾼 곳 찾기', False)
mc('추리 (표 + 증언)', '다음 증언과 표를 모두 고려할 때, 창문을 깬 사람은?',
   W('<b>Mina</b>: I\'m 165 cm tall, and the boy was a little taller than me.', '<b>Junho</b>: He had short hair. I said hello in English, but he didn\'t understand me.', '<b>Shop owner</b>: Oh, he had brown eyes.',
     '<table style="border-collapse:collapse;font-size:14px;width:100%"><tr><th style="text-align:left">Name</th><th>Height</th><th>Hair</th><th>Languages</th><th>Eyes</th></tr>'
     '<tr><td>Alex</td><td>168 cm</td><td>short</td><td>Korean, English</td><td>brown</td></tr><tr><td>Minsu</td><td>167 cm</td><td>short</td><td>Korean</td><td>brown</td></tr>'
     '<tr><td>Jake</td><td>158 cm</td><td>short</td><td>Korean</td><td>brown</td></tr><tr><td>Tom</td><td>167 cm</td><td>long</td><td>Korean</td><td>brown</td></tr>'
     '<tr><td>Leo</td><td>169 cm</td><td>short</td><td>Korean</td><td>blue</td></tr></table>'),
   ['Alex', 'Minsu', 'Jake', 'Tom', 'Leo'], 1, '165cm보다 조금 큼 + 짧은 머리 + 영어 못 알아들음 + 갈색 눈 → Minsu',
   ['✘ Alex — 영어를 해서 hello를 알아들었을 것', '✔ Minsu — 167cm·짧은 머리·한국어만·갈색 눈', '✘ Jake — 158cm, Mina(165cm)보다 작음', '✘ Tom — 긴 머리', '✘ Leo — 파란 눈'],
   '조건을 하나씩 지우기: 키 → 머리 → 언어 → 눈 (본문 Larry Johnson 찾기와 같은 방법)', False)
wr('서술형 · 어법 고쳐 쓰기', '다음 문장에서 어법상 <u>틀린</u> 낱말을 찾아 바르게 고쳐 쓰시오. (고친 낱말만 쓰기)',
   W('(1) There was four eyewitnesses at the museum.', '(2) He just wanted the most small cake.'),
   [('(1)', ['were'], False, 2), ('(2)', ['smallest', 'the smallest'], False, 2)], '(1) were (2) smallest',
   '(1) four eyewitnesses(복수) → were (2) small의 최상급 → smallest', ['There were + 복수명사', 'small-smaller-smallest (most small ✘)'], '짧은 형용사의 최상급은 the + -est')
mc('6과 답할 수 있는 질문 개수', '다음 글을 읽고 답할 수 있는 질문의 개수는?',
   W(*T("I often use food delivery services, but today I didn't.", 'Instead, I walked to my favorite restaurant with a reusable container and picked up the food.',
        'I heard that plastic never goes away completely.', "I didn't use any single-use plastic today.", 'I felt good!'),
     '(1) What does Emma often use?', '(2) Where did Emma walk to?', '(3) What food did Emma pick up?', '(4) What did Emma hear about plastic?', '(5) How much did the food cost?'),
   CNT, 2, '답할 수 있는 것 (1)·(2)·(4) → 3개',
   ['(1) ✔ food delivery services', '(2) ✔ her favorite restaurant', '(3) ✘ 어떤 음식인지는 안 나옴', '(4) ✔ plastic never goes away completely', '(5) ✘ 음식 값은 안 나옴'],
   '답할 수 없는 질문 = 본문에 그 정보가 없음', True)
mc('6과 요약 빈칸', '다음 요약문의 빈칸 (A)~(D)에 들어갈 말이 <u>아닌</u> 것은?',
   W("Domingo's dog (A) _____ his bag. He (B) _____ to buy a new one, but he thought again. He learned that (C) _____ is important for zero-waste living. He isn't very good at (D) _____, but he guesses the bag is all right."),
   ['bought', 'tore', 'wanted', 'reusing', 'sewing'], None, '(A) tore (B) wanted (C) reusing (D) sewing → bought는 들어갈 곳이 없어요.',
   ['✔ bought — 새 가방을 사지 않았음', '✘ (A) tore 찢었다', '✘ (B) wanted to buy', '✘ (C) reusing is important', '✘ (D) good at sewing'],
   'tear-tore · want to부정사 · 동명사 주어 · be good at -ing', False)
mc('6과 거절 표현', '다음 중 부탁을 <u>거절하는</u> 말이 아닌 것은?', '',
   ["Oh, I see. I'll ask Mom.", "I'm sorry, but I can't. I have to go to school now.", "I'm afraid I can't. I'm really busy.", "I'm really sorry, but I have other plans.", "Sorry, I can't help you right now."], None,
   "'I see.'는 '알겠어'라는 뜻 — 거절하는 말이 아니에요.",
   ['✔ I see. = 알겠어 (거절 ✘)', "✘ 거절 — I'm sorry, but I can't + 이유", "✘ 거절 — I'm afraid I can't", "✘ 거절 — I'm really sorry, but + 이유", "✘ 거절 — Sorry, I can't"],
   "거절 = 미안함 + 이유 (6과 대화 4: I'm really sorry, Dad, but ~ → Oh, I see.)", False)
mc('부탁 표현 바꿔 쓰기 (모두)', '밑줄 친 말과 바꿔 쓸 수 <u>없는</u> 것을 <b>모두</b> 고르면?', W('A: <u>Can you please carry</u> this box? It\'s too heavy.', 'B: Sure. No problem.'),
   ['Could you carry this box?', 'Can I carry this box?', 'Will you carry this box?', 'Do you want me to carry this box?', 'Would you carry this box, please?'], [1, 3],
   '부탁(~해 줄래?) = Can/Could/Will/Would you ~? → ② ④는 뜻이 달라요.',
   ['✔ 바꿔 쓸 수 있음 — Could you ~?', '✘ Can I ~? = 내가 ~해도 될까? (허락)', '✔ 바꿔 쓸 수 있음 — Will you ~?', '✘ 내가 들어 줄까? (제안)', '✔ 바꿔 쓸 수 있음 — Would you ~, please?'],
   '부탁하는 사람이 you(상대)인지, I(나)인지 보기', False)
mc('6과 어법', '다음 글의 밑줄 친 ⓐ~ⓔ 중 어법상 <u>틀린</u> 것은?',
   W("I often use food delivery services, but today I ⓐ <u>didn't</u>. Instead, I walked to my favorite restaurant ⓑ <u>with</u> a reusable container. I heard that plastic never ⓒ <u>go</u> away completely. "
     "Yesterday, Minsu ⓓ <u>took</u> some bottles to a recycling machine. He can use the points ⓔ <u>like</u> money."),
   LET, 2, 'ⓒ 주어 plastic(단수, 3인칭) → goes',
   ["ⓐ ✔ didn't (use food delivery services) 생략", 'ⓑ ✔ with + 도구(~을 가지고)', 'ⓒ ✘ plastic never goes away', 'ⓓ ✔ Yesterday → take의 과거 took', 'ⓔ ✔ like = ~처럼 (전치사)'],
   'that절 안에서도 주어가 3인칭 단수면 동사에 -s', False)
mc('6과 글의 순서', '주어진 문장 다음에 이어질 글의 순서로 가장 적절한 것은?',
   W(T('My birthday was last Saturday, and my family and I ate out.')[0], '(A) ' + T('The next day, I made a nice lunch out of them.')[0],
     '(B) ' + T('There were lots of leftovers, but we brought them home.')[0], '(C) ' + T('FYI, you can find great cooking ideas for leftovers on the Internet.')[0]),
   ORD, 1, '외식(주어진 문장) → (B) 남은 음식을 집에 가져옴 → (A) 다음 날 그것들(them)로 점심 → (C) 남은 음식 요리 팁',
   ['✘ (A)의 them이 가리킬 말이 앞에 없음', '✔ (B)-(A)-(C)', '✘ (C) 팁이 중간에 오면 흐름이 끊김', '✘ (C)로 시작 ✘', '✘ (C)로 시작 ✘'],
   'them = leftovers → (B)가 (A)보다 먼저', False)
mc('6과 문법 영작 (모두)', '다음 우리말을 영어로 바르게 옮기지 <u>못한</u> 것끼리 짝지은 것은?',
   W('(a) 나는 그 가방이 완벽해 보인다고 생각하지 않는다. → I don\'t think that the bag looks perfect.', '(b) 나는 새 가방을 사고 싶었다. → I wanted buying a new bag.',
     '(c) 나는 플라스틱이 절대 완전히 사라지지 않는다고 들었다. → I heard that plastic never goes away completely.', '(d) 그녀는 가방을 고치기로 결심했다. → She decided fix her bag.',
     '(e) 나는 재사용이 중요하다는 것을 배웠다. → I learned that reusing are important.'),
   ['(b), (d), (e)', '(a), (b)', '(b), (c), (d)', '(c), (e)', '(a), (d), (e)'], None, '틀린 것 (b) wanted to buy (d) decided to fix (e) reusing is',
   ['✔ (b)(d)(e)', '✘ (a)는 맞음 — think that + 주어 + 동사', '✘ (c)는 맞음', '✘ (c)는 맞음, (b)(d)도 틀림', '✘ (a)는 맞음'],
   'want/decide + to부정사 · 동명사 주어는 단수(is)', False)
wr('서술형 · 대화 표현', '대화의 빈칸에 알맞은 말을 쓰시오.',
   W("(A) A: What are you interested in?<br>B: I'm _____ _____ taking pictures. (2단어)", "(B) A: Can you please help me with my homework?<br>B: _____ _____, but I have to go to the dentist now. (거절, 2단어)"),
   [('(A)', ['interested in'], False, 2), ('(B)', ["I'm sorry", 'I am sorry'], False, 2)], "(A) interested in (B) I'm sorry",
   "(A) 관심 = be interested in + -ing (B) 거절 = I'm sorry, but + 이유", ['interested in taking (전치사 in 뒤 -ing)', "I'm sorry, but I can't / I have to ~"], '관심 말하기 · 거절하기')
mc('7과 어색한 대화 (모두)', '다음 중 대화가 <u>어색한</u> 것을 <b>모두</b> 고르면?', '',
   ['A: What do you want to be in the future? B: I want to be a vet.', 'A: Are you interested in music? B: Yes. I want to be a singer.', 'A: What are you interested in? B: I\'m interested in cooking.',
    'A: Do you want to be a pilot? B: No, I do. I love airplanes.', 'A: Why do you want to be a designer? B: I want to be a teacher.'], [3, 4],
   '어색한 것 ④ No 뒤에 I do ✘ ⑤ 이유를 물었는데 다른 장래 희망',
   ['✔ 자연스러움', '✔ 자연스러움', '✔ 자연스러움', '✘ Yes, I do. 또는 No, I don\'t.', '✘ Why → 이유(Because ~)로 답해야 함'],
   'Yes/No와 뒤 말이 맞는지 · Why에는 이유', False)
mc('7과 요약 (A)(B)', '다음 글의 내용을 한 문장으로 요약할 때 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?',
   W(*T("I'm a location manager, and my job is to find perfect places for shooting.", "I'm Peter, the director of photography for this movie.", "I'm in charge of all the cameras."),
     '→ Anna finds perfect (A) _____ for shooting, and Peter takes care of all the (B) _____.'),
   ['places – cameras', 'actors – scenes', 'places – sounds', 'stories – cameras', 'animals – lights'], None, '(A) 촬영 장소 = places (B) Peter는 카메라 담당 = cameras',
   ['✔ places – cameras', '✘ 배우·장면 ✘', '✘ 소리는 Chris(폴리 아티스트)', '✘ 이야기는 Emma(편집자)', '✘ 동물은 Jennifer'],
   'in charge of = take care of (~을 맡다)', False)
mc('7과 내용 일치 (2개)', '다음 글의 내용과 일치하는 것을 <b>두 개</b> 고르면?',
   W(*T('I trained and took care of Max for a long time.', 'Max is a great actor, but he sometimes gets too excited when a lot of people are around.', 'So, I use hand signals to calm him.',
        'I create sound effects in my studio when recording on location is not easy.', 'I made that sound with rice and a plastic container.')),
   ['Jennifer는 이 영화를 찍으면서 Max를 처음 만났다.', 'Max는 사람이 많으면 너무 흥분할 때가 있다.', 'Jennifer는 목소리로 Max를 진정시킨다.', 'Chris는 현장 녹음이 어려울 때 작업실에서 효과음을 만든다.', '파도 소리는 바다에서 직접 녹음했다.'], [1, 3],
   '일치 ② too excited when a lot of people are around ④ when recording on location is not easy',
   ['✘ 오랫동안(for a long time) 훈련하고 돌봄', '✔ 사람이 많으면 너무 흥분', '✘ 손 신호(hand signals)', '✔ 작업실에서 효과음', '✘ 쌀과 플라스틱 통으로 만듦'],
   'for a long time · hand signals · rice and a plastic container', False)
mc('to부정사 쓰임', '밑줄 친 to부정사의 쓰임이 &lt;보기&gt;와 같은 것은?', W('&lt;보기&gt; <u>To capture</u> their happy moments, I\'m going to use drones.'),
   ['She went to the library <u>to borrow</u> some books.', 'My job is <u>to find</u> perfect places.', 'I like <u>to travel</u>.', 'I want <u>to be</u> a film editor.', 'We decided <u>to make</u> a movie.'], None,
   '<보기> = 목적(~하기 위해, 부사적 용법) → ① 책을 빌리기 위해',
   ['✔ 목적 — 빌리기 위해', '✘ 보어(~하는 것, 명사적)', '✘ like의 목적어(명사적)', '✘ want의 목적어(명사적)', '✘ decide의 목적어(명사적)'],
   '"~하기 위해"로 해석되면 목적 = in order to로 바꿀 수 있음', False)
mc('배열 (5번째)', '우리말과 같도록 단어를 배열할 때 <b>다섯 번째</b>로 오는 단어는?', W('나는 집에 왔을 때 아주 피곤했다.', '[ was / I / very / when / tired / came / I / home ]'),
   ['when', 'tired', 'came', 'I', 'home'], None, 'I(1) was(2) very(3) tired(4) when(5) I(6) came(7) home(8)',
   ['✔ when (5번째)', '✘ tired는 4번째', '✘ came은 7번째', '✘ I는 1·6번째', '✘ home은 8번째'],
   '주절(I was very tired) + when + 주어 + 동사', False)
mc('7과 문장 삽입', '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?',
   W('<b>' + T('I made that sound with rice and a plastic container.')[0] + '</b>',
     "I'm Chris, and I'm a Foley artist. ( ① ) I create sound effects in my studio when recording on location is not easy. ( ② ) Listen carefully. ( ③ ) Do you hear the sound of waves? ( ④ ) Doesn't it sound real? ( ⑤ )"),
   ['①', '②', '③', '④', '⑤'], 3, 'that sound = 파도 소리 → 파도 소리 들리니?(④ 앞) 다음, 진짜 같지 않니?(④ 뒤) 앞',
   ['✘ 아직 소리 이야기 전', '✘ that sound가 가리킬 소리가 없음', '✘ Listen carefully 다음엔 들어 보라는 말', '✔ the sound of waves → that sound', '✘ Doesn\'t it sound real?의 it = 그 소리 → 앞에 만든 이야기가 와야 함'],
   'that·it이 가리키는 말 바로 뒤가 자리', False)
mc('같은 의미가 아닌 것', '다음 중 두 문장의 의미가 <u>같지 않은</u> 것은?', '',
   ['After he finished his homework, he watched TV. = He watched TV before he finished his homework.', 'I brush my teeth after I eat breakfast. = I eat breakfast before I brush my teeth.',
    'When I got home, my mom was cooking. = My mom was cooking when I got home.', 'Before I go to bed, I read a book. = I read a book before I go to bed.', 'I went to the store to buy milk. = I went to the store in order to buy milk.'], None,
   '숙제를 끝낸 후 TV ≠ 숙제를 끝내기 전에 TV',
   ['✔ after ↔ before로 순서가 뒤바뀜', '✘ 같음 — 아침 먹고 → 양치', '✘ 같음 — when절 위치만 바뀜', '✘ 같음 — before절 위치만 바뀜', '✘ 같음 — to부정사(목적) = in order to'],
   '시간 순서를 그림으로 그려 보기: 먼저 한 일 → 나중에 한 일', False)
mc('자연스러운 대화 (짝)', '다음 (a)~(e) 중 자연스러운 대화끼리 짝지은 것은?',
   W('(a) A: Can you please turn off the light? B: Sure. No problem.', "(b) A: I'm sorry, but we don't use paper cups here. B: Oh, I didn't know that.",
     "(c) A: What are you interested in? B: Yes, I'm interested.", "(d) A: Can you help me with my homework? B: I'm sorry, but I can.", "(e) A: Do you want to be a movie director? B: Yes. I'm interested in making movies."),
   ['(a), (b), (e)', '(a), (c)', '(b), (d)', '(c), (d), (e)', '(a), (b), (c), (e)'], None, '자연스러운 것 (a)(b)(e)',
   ['✔ (a)(b)(e)', '✘ (c) What 질문에 Yes ✘', '✘ (d) I\'m sorry, but 뒤엔 거절(I can\'t)', '✘ (c)(d) 어색', '✘ (c) 어색'],
   'What/Why 질문에 Yes/No ✘ · I\'m sorry, but + 거절', False)
wr('서술형 · to부정사(목적)', '주어진 단어를 이용하여 우리말에 맞게 문장을 완성하시오. (to부정사를 쓸 것)',
   W('(a) 나는 버스를 타기 위해 일찍 일어났다. [catch, bus] → I got up early _____.', '(b) 그는 사진을 찍기 위해 드론을 사용했다. [take, pictures] → He used a drone _____.'),
   [('(a)', ['to catch the bus', 'to catch a bus', 'in order to catch the bus'], False, 2), ('(b)', ['to take pictures', 'in order to take pictures'], False, 2)],
   '(a) to catch the bus (b) to take pictures', '~하기 위해 = to + 동사원형', ['catch → to catch (catching ✘)', 'take → to take'], 'To capture their happy moments(본문)와 같은 목적의 to부정사')
wr('서술형 · want to be', '대화를 읽고, 문장을 완성하시오. (3단어)', W("Jina: I want to be a sound engineer. I'm interested in sounds.", '→ Jina _____ a sound engineer because she is interested in sounds.'),
   [('', ['wants to be'], False, 4)], 'wants to be', '주어 Jina(3인칭 단수) → wants to be', ['want → wants (3인칭 단수 현재)', 'want + to부정사(to be)'], '주어가 바뀌면 동사 모양도 확인')
assert len(Q) == 25, len(Q)
C = '①②③④⑤'
rng = random.Random(1204)
nfree = sum(1 for q in Q if q[0] == 'mc' and q[5] is None)
fixedA = [q[5] for q in Q if q[0] == 'mc' and isinstance(q[5], int)]
need = Counter({k: 0 for k in range(5)})
for a in fixedA: need[a] += 1
pool = []
while len(pool) < nfree:
    k = min(range(5), key=lambda x: (need[x], rng.random())); pool.append(k); need[k] += 1
rng.shuffle(pool)
items = []
for n, q in enumerate(Q, 1):
    if q[0] == 'w':
        _, src, stem, body, blanks, model, core, notes, point = q
        bl = [{'label': lab, 'pts': pt, 'ans': [a for x in ans for a in ([x, x + '.'] if x[-1] not in '.?!' else [x, x.rstrip('.?!')])], 'chk': [], **({'review': True} if rv else {})} for lab, ans, rv, pt in blanks]
        items.append({'kind': 'write', 'n': '서술형 %d' % n, 'src': src, 'stem': stem, 'body': body, 'pts': sum(b['pts'] for b in bl), 'ctx': '', 'blanks': bl, 'model': model,
                      'ex': '핵심 ▶ %s\n%s\n포인트 ▶ %s' % (core, '\n'.join('· ' + x for x in notes), point)})
        continue
    _, src, stem, body, opts, ans, core, notes, point, dot = q
    assert len(opts) == 5 and len(set(opts)) == 5 and len(notes) == 5, n
    o, nt = list(opts), list(notes)
    if ans is None:
        a = pool.pop(); r = o.pop(0); o.insert(a, r); x = nt.pop(0); nt.insert(a, x)
    else: a = ans
    en = bool(re.search(r'[A-Za-z]{3}', ''.join(o))) and not re.search(r'[가-힣]', ''.join(o))
    lab = ['· '] * 5 if dot else [c + ' ' for c in C]
    items.append({'n': n, 'src': src, 'stem': stem + (' (%d개 고르기)' % len(a) if isinstance(a, list) else ''), 'body': body, 'opts': o, 'en': en, 'ans': a,
                  'ex': '핵심 ▶ %s\n%s\n포인트 ▶ %s' % (core, '\n'.join(l + x for l, x in zip(lab, nt)), point), 'ctx': '', 'pts': 4, 'words': [], 'kos': []})
assert sum(i['pts'] for i in items) == 100
Tt = {'id': 'm1jb-yzs', 'kind': 'exam', 'retry': 1, 'screen': True, 'title': '족보 예상문제 유사문제 (기말 1·2회 오답 보충) 25문항', 'short': '예상문제 유사', 'school': '중산중 1학년', 'minutes': 40,
      'note': '예상문제 1·2회에서 많이 틀리는 유형을 새 문장으로 만든 보충 세트예요. 문제를 화면에서 읽고 바로 풀어요. 서술형 7·15·24·25번은 직접 써요.', 'items': items}
src = open(path, encoding='utf-8').read()
src = re.sub(r'/\* M1JBYZS-TESTS.*?/\* /M1JBYZS-TESTS \*/\n?', '', src, flags=re.S)
src = src.rstrip('\n') + '\n/* M1JBYZS-TESTS: gen/m1jb/similar_yz.py 로 만듦 (손으로 고치지 말 것) */\nwindow.PKG.tests = (window.PKG.tests || []).filter(function (t) { return t.id !== "m1jb-yzs"; }).concat([%s]);\n/* /M1JBYZS-TESTS */\n' % json.dumps(Tt, ensure_ascii=False)
open(path, 'w', encoding='utf-8').write(src)
print(' '.join(('W' if 'blanks' in it else '[' + ''.join(C[x] for x in it['ans']) + ']' if isinstance(it['ans'], list) else C[it['ans']]) for it in items))
print(Counter(str(i['ans']) for i in items if 'ans' in i))

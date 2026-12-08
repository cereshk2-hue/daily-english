# 12/8 2회 (past25.py 복사, 문항 새로 씀) ← 11/28 중산중1 작년(2025학년도 2학기 2차) 기출 형식 그대로 → 올해 범위 5·6·7과 모의고사 25문항 (선택형 23 90점 + 논술형 2 10점) → /* M1JBG25-TESTS */ m1jb-g25
# 원본 스캔 work_src/jsg/past.pdf. 작년은 4과(제주 대화·동명사·여행글 Ronda/Chefchaouen/Purple Island)가 섞여 있어 → 1·2·6·8·9·10번은 5~7과로 바꾸고,
# 나머지도 같은 번호·같은 유형·같은 배점으로 새로 씀(학교 시험지 무단 복제 금지 문구가 있어 그대로 옮기지 않음). 종이 시험지 + 앱 OMR(논술형은 입력칸), kind exam + retry 1
import json, re
from collections import Counter
path = '/home/claude/proj/data/m1-donga-yoon-L6.js'
W = lambda *ps: '<div class="wbox">' + ''.join('<p>%s</p>' % p for p in ps) + '</div>'
def CTX(h, *ps): return '<div class="ctx-h">%s</div>' % h + ''.join('<p>%s</p>' % p for p in ps)
import sys; sys.path.insert(0, '/home/claude/srcrepo/gen/jsw')
from common import chk
D12 = CTX('[1-2] 다음 대화를 읽고 물음에 답하시오.', 'Boy: May I go to the video room, Mom?', "Mom: Of course, but don't run.", 'Boy: Why not?', 'Mom: Look at that sign. You ________(A)________ inside the museum.',
          'Boy: May I take food into the museum?', 'Mom: No, you may not. You must not bring any food inside.', 'Boy: How about water?', 'Mom: Only bottled water is OK.')
chk("May I go to the video room, Mom?", "Of course, but don't run.", "Look at that sign. You must not run inside the museum.", "May I take food into the museum?", "No, you may not. You must not bring any food inside.", "How about water?", "Only bottled water is OK.")
D45 = CTX('[4-5] 다음 대화를 읽고 물음에 답하시오.', "Lucy: Jiho, why don't we try this? We can fly an airplane!", 'Jiho: Sure. It looks like fun!', 'Lucy: Do you want to be a pilot in the future?',
          "Jiho: Yes, I'm interested in flying airplanes. How about you, Lucy?", "Lucy: I'm interested in making airplanes, not flying. I want to be an airplane engineer.", 'Jiho: That sounds cool!',
          'Lucy: Thank you. I want to make an airplane someday!', "Jiho: Let's fly this airplane, and then we can try making an airplane, too.", 'Lucy: Good idea.')
chk("Jiho, why don't we try this? We can fly an airplane!", "I'm interested in making airplanes, not flying. I want to be an airplane engineer.", "Let's fly this airplane, and then we can try making an airplane, too.")
CAM = ["Camila Santos, the owner of Camila's Bakery", "Last Friday, a young man came in.", "I spoke to him in Spanish, but he didn't understand me.", "He spoke only English.", "We had a lot of different cakes, but he just wanted the smallest one.", "We sold only one cake that day, so I remember him clearly.", "Oh, he had blue eyes."]
chk(*CAM, "I went to the crime scene, and there were pieces of cake all over the painting.", "There was also a wheelchair near the painting, and I found a cake box next to the wheelchair.", "The box was from Camila's Bakery.", "I ran after him, but I couldn't catch him.", "In fact, the old man was not old.")
D1415 = CTX('[14-15] 다음을 읽고 물음에 답하시오.', '<b>Carlos Diaz, a janitor</b>', "An old man with gray hair ⓐ<u>was running</u> away, and something fell off his head. It was his wig. I ran after him, but I couldn't catch him. He was ⓑ<u>faster</u> than me. In fact, the old man was not old. He was a young man with long brown hair.",
            '<b>Diego Perez, a guard</b>', "I went to the crime scene, and there ⓒ<u>was</u> pieces of cake all over the painting. There was also a wheelchair near the painting, and I found a cake box next to the wheelchair. The box was from Camila's Bakery.",
            "<b>Camila Santos, the owner of Camila's Bakery</b>", "Last Friday, a young man came in. I spoke to him in Spanish, but he didn't ⓓ<u>understand</u> me. He spoke only English. We had a lot of different cakes, but he just wanted the smallest one. We sold ⓔ<u>only one cake</u> that day, so I remember him clearly. Oh, he had blue eyes.")
JEN = ["I'm Jennifer.", "I trained and took care of Max for a long time.", "Max is a great actor, but he sometimes gets too excited when a lot of people are around.", "So, I use hand signals to calm him.", "Who am I?", "I'm an animal wrangler."]
EMM = ["My name is Emma, and I'm a film editor.", "My work begins after the shooting is over.", "To create a better story, I can change the order of scenes or delete some of them.", "Storytelling skills are important for my job, so I read a lot."]
CHR = ["I'm Chris, and I'm a Foley artist.", "I create sound effects in my studio when recording on location is not easy.", "Listen carefully.", "Do you hear the sound of waves?", "I made that sound with rice and a plastic container.", "Doesn't it sound real?"]
chk(*JEN, *EMM, *CHR)
D1617 = CTX('[16-17] 다음을 읽고 물음에 답하시오.', "I'm Jennifer. I trained and took care of Max for a long time. Max is a great actor, but he sometimes gets too excited when a lot of people are around. So, I use hand signals ⓐ<u>to calm</u> him. Who am I? I'm an animal wrangler.",
            "My name is Emma, and I'm a film editor. My work begins after the shooting is over. ⓑ<u>To create</u> a better story, I can change the order of scenes or delete some of them. Storytelling skills are important for my job, so I read a lot.",
            "I'm Chris, and I'm a Foley artist. I create sound effects in my studio when recording on location is not easy. I want ⓒ<u>to make</u> every sound real. My plan is ⓓ<u>to open</u> my own studio. I went to the beach ⓔ<u>to listen</u> to the waves.")
D1921 = CTX('[19-21, 논술형1] 다음 글을 읽고 물음에 답하시오.', 'Every day, we produce lots of waste, and the Earth is getting sicker and sicker. Do you want to save the Earth? Then, join the zero-waste challenge, and share your stories.',
            '<b>Challenge 01 Reduce Food Waste</b>', 'Olivia: My birthday was last Saturday, and my family and I ate out. There were lots of leftovers, but we brought them home. The next day, I ________(A)________. FYI, you can find great cooking ideas for leftovers on the Internet.',
            '<b>Challenge 02 Reuse</b>', "Domingo: My dog tore my bag. I wanted to buy a new one, but I thought again. I learned that reusing is important for zero-waste living. So, I decided to fix it and reuse it. I'm not very good at sewing, and I don't think that the bag looks perfect. I guess it's all right.",
            '<b>Challenge 03 Say No to Single-Use Plastic</b>', "Emma: I often use food delivery services, but today I didn't. Instead, I walked to my favorite restaurant with a reusable container and picked up the food. I heard that plastic ______(B)______ completely. I didn't use any single-use plastic today. I felt good!",
            '<b>Challenge 04 Recycle</b>', "Minsu: Yesterday, I took some plastic and glass bottles to a recycling machine near my house. I put them into the machine one by one, and I got some points in return. What can I do with those points? Well, I can use them like money. Don't you think that's cool?")
JIM = "Hi, I'm Jim Brown, the director of <i>Happy Days</i>. It's a movie about the friendship between Tom and his dog Max. A lot of people ⓐ<u>are working</u> hard to create this movie. Do you want to meet some of them?"
ANN = "I'm Anna, and I found this beautiful beach. I'm a location manager, and my job ⓑ<u>are</u> to find perfect places for shooting. Of course, it is not easy, but I love my job. I like to travel and ⓒ<u>enjoy</u> challenges."
PET = "I'm Peter, the director of photography for this movie. I'm in charge of all the cameras. Today, Tom and Max ⓓ<u>are going to</u> play together with a ball on the beach. To capture their ⓔ<u>happy</u> moments, I'm going to use drones."
chk("A lot of people are working hard to create this movie.", "I'm a location manager, and my job is to find perfect places for shooting.", "I like to travel and enjoy challenges.", "Today, Tom and Max are going to play together with a ball on the beach.", "To capture their happy moments, I'm going to use drones.")
D2223 = CTX('[22-23, 논술형2] 다음 글을 읽고 물음에 답하시오.', JIM, ANN, PET)
L5 = ['ⓐ', 'ⓑ', 'ⓒ', 'ⓓ', 'ⓔ']
I = [
 (1, 3, '5과 대화', '빈칸 (A)에 들어갈 말로 알맞은 것은?', D12, '',
  ['must not run', 'must run', "don't have to run", 'may run', 'must not walk'], None,
  "Of course, but don't run. → 표지판: 박물관 안에서 뛰면 안 된다(must not run)\n③ don't have to = ~할 필요 없다(금지 아님)"),
 (2, 3, '5과 대화', '위의 대화 내용과 일치하도록 빈칸 (B)에 들어갈 적절한 말만을 &lt;보기&gt;에서 있는 대로 고른 것은?', D12,
  W('Q: What can the boy do in the museum?', 'A: He can ________(B)________.', '&lt;보기&gt;', 'a. go to the video room', 'b. run inside the museum', 'c. bring bottled water', 'd. eat his sandwiches inside'),
  ['a, c', 'a, b', 'a, b, c', 'c, d', 'b, d'], None,
  "a ✓ Of course(영상실 OK) c ✓ Only bottled water is OK\nb 뛰면 안 됨 d 음식은 금지"),
 (3, 3, '5·6·7과 대화', '짝지어진 대화 중 자연스럽지 <u>않은</u> 것은?', '', '',
  ['A: May I touch this golden bear?<br>B: Yes, you may. You must not touch anything.', "A: Can you please turn off the water?<br>B: Sure. No problem.", "A: Are you interested in fashion?<br>B: Yes, I love to make clothes.",
   "A: For here or to go?<br>B: For here, please.", "A: You must not talk on the phone here.<br>B: I'm terribly sorry."], None,
  "허락(Yes, you may) 뒤에 금지(must not)가 오면 모순 → No, you may not."),
 (4, 3, '7과 대화', 'Lucy가 장래에 하고 싶은 일로 알맞은 것은?', D45, '',
  ['비행기 만드는 기술자', '비행기 조종사', '비행기 승무원', '공항 안내원', '여행 작가'], None,
  "I'm interested in making airplanes, not flying. I want to be an airplane engineer."),
 (5, 3, '7과 대화', '위의 대화의 내용과 일치하는 것은?', D45, '',
  ['They will fly the airplane first.', 'Lucy wants to be a pilot.', 'Jiho is interested in making airplanes.', "Jiho doesn't want to fly an airplane.", 'Lucy made an airplane last year.'], None,
  "Let's fly this airplane, and then we can try making an airplane, too. → 먼저 조종\n② engineer ③ 지호는 조종(flying) ④ It looks like fun! ⑤ someday(언젠가)"),
 (6, 4, '6과 문법', '주어진 우리말과 의미가 통하도록 빈칸 ⓐ, ⓑ에 들어갈 말을 순서대로 바르게 짝지은 것은?', '',
  W('◦ I decided ⓐ________ my bag.', '&nbsp;&nbsp;- 나는 내 가방을 고치기로 결심했다.', '◦ I heard ⓑ________ plastic never goes away.', '&nbsp;&nbsp;- 나는 플라스틱이 절대 사라지지 않는다고 들었다.'),
  ['to fix – that', 'fix – that', 'to fix – what', 'fixing – which', 'fixes – that'], None,
  "ⓐ decide의 목적어 → to fix(명사적 용법) ⓑ heard의 목적어절 → 접속사 that"),
 (7, 3, '6과 대화', '대화의 흐름으로 보아 빈칸 (A)에 들어갈 말로 알맞지 <u>않은</u> 것은?', '',
  W('W: Look. Somebody forgot to turn off the water.', 'B: Again? People are so forgetful.', 'W: I know. ________(A)________', 'B: Sure. No problem.'),
  ['Why did you turn off the water?', 'Can you run over there and turn off the water?', 'Can you please turn off the water?', 'Could you turn off the water?', 'Will you turn off the water for me?'], None,
  "Sure. No problem.(부탁 수락)이 뒤에 오므로 부탁하는 말 → ① '왜 물을 잠갔니?'는 부탁이 아님"),
 (8, 4, '7과 본문', '다음 글의 제목으로 가장 적절한 것은?', '',
  W(' '.join(JEN), ' '.join(EMM), ' '.join(CHR)),
  ['Jobs Behind the Scenes of a Movie', 'How to Become a Movie Star', 'The Best Way to Train a Dog', 'Why Rice Is Good for You', 'How to Read More Books'], None,
  "동물 조련사·영화 편집자·음향 효과 전문가가 자기 일을 소개 → 영화 뒤에서 일하는 직업들"),
 (9, 4, '6과 본문', '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?', '',
  W('Instead, I walked to my favorite restaurant with a reusable container and picked up the food.', '―――――――――――――――', "Emma: I often use food delivery services, but today I didn't. (A) I heard that plastic never goes away completely. (B) I didn't use any single-use plastic today. (C) I felt good! (D) Next time, I'll bring my friends, too. (E)"),
  ['(A)', '(B)', '(C)', '(D)', '(E)'], ('fix', 0),
  "'오늘은 배달을 안 했다' → Instead(대신) 용기를 들고 걸어가서 포장 → (A)"),
 (10, 4, '6과 본문', '다음 글의 내용과 일치하지 <u>않는</u> 것은?', '',
  W("Olivia: My birthday was last Saturday, and my family and I ate out. There were lots of leftovers, but we brought them home. The next day, I made a nice lunch out of them.",
    "Domingo: My dog tore my bag. I wanted to buy a new one, but I thought again. I learned that reusing is important for zero-waste living. So, I decided to fix it and reuse it."),
  ["Domingo bought a new bag after his dog tore his old one.", "Olivia's family ate out on her birthday.", 'Olivia made lunch with the leftovers.', 'Domingo learned that reusing is important.', 'Domingo decided to fix his bag.'], None,
  "새로 사려다 다시 생각해서 고쳐 씀(fix it and reuse it)"),
 (11, 4, '5과 문법', '다음 중 어법상 옳지 <u>않은</u> 것은?', '', '',
  ['There are a big wig on the floor.', 'There were lots of leftovers.', 'There is a recycling machine near my house.', 'Are there any paintings by Monet here?', "There isn't any food in the box."], None,
  "a big wig(단수) → There is"),
 (12, 4, '5과 문법', '다음 표의 내용과 일치하지 <u>않는</u> 것은?', '',
  W('<table class="tb"><tr><th></th><th>Coco</th><th>Max</th><th>Bori</th><th>Toto</th></tr><tr><th>Age</th><td>3</td><td>7</td><td>5</td><td>1</td></tr><tr><th>Weight</th><td>6 kg</td><td>20 kg</td><td>12 kg</td><td>3 kg</td></tr></table>'),
  ['Bori is older than Max.', 'Max is the heaviest of the four.', 'Toto is the youngest of the four.', 'Coco is heavier than Toto.', 'Max is older than Coco.'], None,
  "Bori 5살 < Max 7살 → Bori가 더 어림"),
 (13, 3, '5과 문법', '다음 산에 대한 설명으로 <u>틀린</u> 것은?', '',
  W('<table class="tb"><tr><th></th><th>Mt. A</th><th>Mt. B</th><th>Mt. C</th><th>Mt. D</th></tr><tr><th>Height</th><td>1,950 m</td><td>1,708 m</td><td>1,915 m</td><td>1,567 m</td></tr></table>'),
  ['Mt. C is higher than Mt. A.', 'Mt. A is the highest of the four.', 'Mt. D is the lowest of the four.', 'Mt. B is higher than Mt. D.', 'Mt. C is higher than Mt. B.'], None,
  "C 1,915 m < A 1,950 m → C가 더 낮음"),
 (14, 5, '5과 본문', '밑줄 친 ⓐ~ⓔ 중 어법상 옳지 <u>않은</u> 것은?', D1415, '', L5, ('fix', 2),
  "ⓒ pieces of cake(복수) → were\nⓐ 과거진행 ⓑ 비교급 + than ⓓ didn't + 동사원형 ⓔ only one + 단수 명사"),
 (15, 4, '5과 본문', '윗글의 내용과 일치하지 <u>않는</u> 것은?', D1415, '',
  ['Carlos caught the man who was running away.', 'Something fell off the old man\'s head.', 'There was a wheelchair near the painting.', 'The young man spoke only English.', 'The bakery sold only one cake that day.'], None,
  "I ran after him, but I couldn't catch him. → 잡지 못함"),
 (16, 5, '7과 본문', '밑줄 친 ⓐ~ⓔ 중 to부정사의 용법이 같은 것끼리 짝지은 것은?', D1617, '',
  ['ⓐ, ⓑ, ⓔ', 'ⓐ, ⓒ', 'ⓑ, ⓒ, ⓓ', 'ⓒ, ⓔ', 'ⓓ, ⓔ'], None,
  "ⓐ 진정시키기 위해 ⓑ 만들기 위해 ⓔ 듣기 위해 → 목적(부사적)\nⓒ want의 목적어 ⓓ be동사 뒤 보어 → 명사적"),
 (17, 4, '7과 본문', '윗글의 내용과 일치하는 것은?', D1617, '',
  ['Emma can change the order of scenes.', 'Max always stays calm.', "Emma's work begins before the shooting.", 'Chris records all sounds on the beach.', 'Jennifer met Max yesterday.'], None,
  "I can change the order of scenes or delete some of them. ✓\n② 가끔 너무 흥분 ③ after the shooting ④ 현장이 어려우면 스튜디오에서 ⑤ for a long time"),
 (18, 5, '5·6·7과 문법', '다음 중 어법상 옳은 것은?', '', '',
  ['I went to the beach to take pictures.', 'My plan is visit Spain.', 'After he will finish dinner, he will watch TV.', 'There is three dogs in the park.', 'This bag is more cheap than that one.'], None,
  "목적 to부정사 ✓\n② to visit ③ After he finishes(시간 부사절 현재) ④ There are ⑤ cheaper"),
 (19, 4, '6과 본문', '윗글을 쓴 목적으로 알맞은 것은?', D1921, '',
  ['to ask readers to join the zero-waste challenge', 'to sell reusable containers', 'to explain how to sew a bag', 'to introduce a new delivery service', 'to report on a birthday party'], None,
  "Do you want to save the Earth? Then, join the zero-waste challenge, and share your stories. → 참여 권유"),
 (20, 4, '6과 본문', '윗글의 사람과 실천한 일이 바르게 연결되지 <u>않은</u> 것은?', D1921, '',
  ['Minsu – 다회용 용기로 음식을 포장해 왔다', 'Olivia – 남은 음식으로 점심을 만들었다', 'Domingo – 찢어진 가방을 고쳐 다시 썼다', 'Emma – 배달 대신 식당에 걸어갔다', 'Minsu – 병을 재활용 기계에 넣고 포인트를 받았다'], None,
  "다회용 용기는 Emma — Minsu는 재활용 기계"),
 (21, 5, '6과 본문', '윗글의 내용과 일치하는 것은?', D1921, '',
  ['Minsu can use the points like money.', 'Olivia ate dinner at home on her birthday.', 'Domingo is very good at sewing.', 'Emma used a food delivery service today.', 'Minsu took only paper to the machine.'], None,
  "Well, I can use them like money. ✓\n② ate out(외식) ③ not very good at sewing ④ today I didn't ⑤ plastic and glass bottles"),
 (22, 4, '7과 본문', '윗글의 내용과 일치하는 것은?', D2223, '',
  ['Anna thinks her job is not easy.', 'Jim Brown is an actor in the movie.', 'Anna is in charge of all the cameras.', 'Peter found the beautiful beach.', "Peter won't use any drones."], None,
  "Of course, it is not easy, but I love my job. ✓\n② 감독 ③ 카메라는 Peter ④ 해변을 찾은 건 Anna ⑤ use drones"),
 (23, 5, '7과 본문', '밑줄 친 ⓐ~ⓔ 중 어법상 옳지 <u>않은</u> 것은?', D2223, '', L5, ('fix', 1),
  "ⓑ 주어 my job(단수) → is\nⓐ 현재진행 ⓒ like to travel and (to) enjoy 병렬 ⓓ be going to + 동사원형 ⓔ 명사를 꾸미는 형용사"),
]
W1 = {'kind': 'write', 'n': '서술형 1', 'src': '6과 본문 · 논술형1', 'pts': 5, 'ctx': D1921,
      'stem': '윗글의 빈칸 (A), (B)에 들어갈 알맞은 말을 &lt;조건&gt;에 맞게 완성하시오. [총 5점]',
      'body': W('[1-1] The next day, I ________(A)________. (6단어) [3점]', '&nbsp;&nbsp;- 다음 날, 나는 그것들로 멋진 점심을 만들었다.', '[1-2] I heard that plastic ______(B)______ completely. (3단어) [2점]', '&nbsp;&nbsp;- 나는 플라스틱이 절대 완전히 사라지지 않는다고 들었다.',
                '&lt;조건&gt; • 아래 단어만 사용할 것: make, a, nice, lunch, out, of, them, never, go, away • 필요하면 어형을 바꿀 것'),
      'blanks': [{'label': '(A)', 'pts': 3, 'ans': ['made a nice lunch out of them'], 'chk': []}, {'label': '(B)', 'pts': 2, 'ans': ['never goes away'], 'chk': []}],
      'model': '(A) made a nice lunch out of them (B) never goes away', 'ex': "(A) 지난 일 → make의 과거 made + a nice lunch + out of them(그것들로)\n(B) 일반적인 사실 → 현재, 주어 plastic(단수) → goes"}
W2 = {'kind': 'write', 'n': '서술형 2', 'src': '7과 본문 · 논술형2', 'pts': 5, 'ctx': D2223,
      'stem': '윗글을 읽고 질문에 대한 답을 완성하시오. (본문의 표현을 그대로 사용할 것) [5점]',
      'body': W('[2-1] Q: What is Anna\'s job?', '&nbsp;&nbsp;A: Her job is (A) ____________________. (6단어) [3점]', '[2-2] Q: Why is Peter going to use drones?', '&nbsp;&nbsp;A: He is going to use them (B) ____________________. (5단어) [2점]'),
      'blanks': [{'label': '(A)', 'pts': 3, 'ans': ['to find perfect places for shooting'], 'chk': []}, {'label': '(B)', 'pts': 2, 'ans': ['to capture their happy moments'], 'chk': []}],
      'model': '(A) to find perfect places for shooting (B) to capture their happy moments',
      'ex': "(A) my job is to find perfect places for shooting(명사적 to부정사 보어)\n(B) To capture their happy moments(목적 to부정사) — 이유를 묻는 Why에 to부정사로 답할 수 있음"}
assert len(I) == 23 and sum(x[1] for x in I) == 90
fixed = Counter(x[7][1] for x in I if isinstance(x[7], tuple))
need = Counter({0: 5, 1: 5, 2: 5, 3: 4, 4: 4})
for k, v in fixed.items(): need[k] -= v
pool = sum([[k] * need[k] for k in range(5)], [])
order = [1, 4, 0, 3, 1, 0, 2, 3, 2, 4, 2, 3, 1, 3, 3, 2, 4, 0, 2, 3, 2, 3, 1]
items = []
for n, pts, src_, stem, ctx, body, opts, ans, ex in [(x[0], x[1], x[2], x[3], x[4], x[5], x[6], x[7], x[8]) for x in I]:
    if isinstance(ans, tuple): o, a = list(opts), ans[1]
    else:
        a = next(k for k in order[n - 1:] + order + list(range(5)) if k in pool); pool.remove(a)
        o = list(opts); right = o.pop(0); o.insert(a, right)
    assert len(o) == 5 and len(set(o)) == 5, n
    items.append({'n': n, 'src': src_, 'stem': stem + ' [%d점]' % pts, 'body': body, 'opts': o, 'en': True, 'ans': a,
                  'ex': '정답 ▶ %s\n이유 ▶ %s' % ('①②③④⑤'[a], ex), 'ctx': ctx, 'pts': pts, 'words': [], 'kos': []})
W1['words'] = W2['words'] = []; W1['kos'] = W2['kos'] = []
items = items[:21] + [W1] + items[21:23] + [W2]  # 작년 시험지처럼 [19-21, 논술형1] 바로 뒤, [22-23, 논술형2] 바로 뒤 (지문 한 번만 인쇄)
assert sum(i['pts'] for i in items) == 100
T = {'id': 'm1jb-g25b', 'kind': 'exam', 'retry': 1, 'title': '작년 기출 형식 모의고사 2회 (5·6·7과) 25문항', 'short': '작년 기출형 5~7과 2회', 'school': '중산중 1학년', 'minutes': 45,
     'note': '작년 2학기 2차 지필평가와 같은 번호·유형·배점(선택형 23 + 논술형 2)으로 만든 두 번째 예상 시험지예요. 1회와 다른 대화·지문 부분·밑줄로 새로 썼어요. 문제는 종이로 풀고 여기엔 답만 입력해요.', 'items': items}
src = open(path, encoding='utf-8').read()
src = re.sub(r'/\* M1JBG25B-TESTS.*?/\* /M1JBG25B-TESTS \*/\n?', '', src, flags=re.S)
src = src.rstrip('\n') + '\n/* M1JBG25B-TESTS: gen/m1jb/past25b.py 로 만듦 (손으로 고치지 말 것) */\nwindow.PKG.tests = (window.PKG.tests || []).filter(function (t) { return t.id !== "m1jb-g25b"; }).concat([%s]);\n/* /M1JBG25B-TESTS */\n' % json.dumps(T, ensure_ascii=False)
open(path, 'w', encoding='utf-8').write(src)
print(''.join('①②③④⑤'[i['ans']] for i in items if i.get('kind') != 'write'), Counter(i['ans'] for i in items if i.get('kind') != 'write'))

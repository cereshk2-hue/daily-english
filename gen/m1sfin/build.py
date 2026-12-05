# 12/5 심학중1 적중예상 1·2회 — 심학중 작년 시험지 없음 → 중산중1 작년(2025 2학기 2차) 기출 형식(gen/m1jb/past25.py)과 같은 번호·유형·배점
# 선택형 23(90점) + 논술형 2(10점). 범위: 천재(소영순) 4·5·6과 대화·본문·문법(과거시제·동명사·비교급·최상급·to부정사 부사적·접속사 that)
# 학교 시험지 문장은 쓰지 않음(형식만). 교과서 원문은 앱 원문 그대로, 16번 Jake 글(2회)과 표 문항은 새로 씀. → /* M1SFIN-TESTS */ m1sfin-1·2
import json, re, sys
from collections import Counter
path = '/home/claude/proj/data/m1-chunjae-so-L6.js'
W = lambda *ps: '<div class="wbox">' + ''.join('<p>%s</p>' % p for p in ps) + '</div>'
def CTX(h, *ps): return '<div class="ctx-h">%s</div>' % h + ''.join('<p>%s</p>' % p for p in ps)
L5 = ['ⓐ', 'ⓑ', 'ⓒ', 'ⓓ', 'ⓔ']
PTS = [3, 3, 3, 3, 3, 4, 3, 4, 4, 4, 4, 4, 3, 5, 4, 5, 4, 5, 4, 4, 5, 4, 5]
TB = lambda head, rows: '<table class="tb"><tr>' + ''.join('<th>%s</th>' % h for h in head) + '</tr>' + ''.join('<tr>' + ''.join(('<th>%s</th>' if i == 0 else '<td>%s</td>') % c for i, c in enumerate(r)) + '</tr>' for r in rows) + '</table>'
# ═══════════════ 1회 ═══════════════
A12 = CTX('[1-2] 다음 대화를 읽고 물음에 답하시오.', "Eric: What's the matter, Bomin?", "Bomin: I'm too nervous about tomorrow's basketball game, Eric.", 'Eric: I feel just like you, but we practiced a lot.',
          'Bomin: I missed the ball many times during the last game. So ________(A)________.', "Eric: Don't worry. We all learn from our mistakes. You'll do better this time.", 'Bomin: Thanks, Eric. I feel better now.')
A45 = CTX('[4-5] 다음 대화를 읽고 물음에 답하시오.', 'Jinsu: Did you see this movie, Amy?', "Amy: I didn't see it. What's it about, Jinsu?", "Jinsu: It's about wild animals in deserts.", "Amy: I'm interested in making movies about nature.",
          'Jinsu: Then you should learn from movie directors. The director, Linda Han, is giving a speech in the main hall.', "Amy: Great. Let's go together.", 'Jinsu: Okay.')
A1415 = CTX('[14-15] 다음 글을 읽고 물음에 답하시오.', 'El and Jo were ⓐ<u>the smallest</u> students in the class. They were always together. They even watered the plants together in the class because they could not reach the pots alone. However, in the spring, something was DIFFERENT. Jo grew TALLER! Jo was ⓑ<u>taller</u> than El, so Jo could water the plants alone. El felt ⓒ<u>more small</u> every day.',
            'On the last day of school, Mr. Diaz said, "Class, you can take a flower home and care for it over the summer." All the students ⓓ<u>ran</u> to the window. El\'s classmates reached for the pots over tiny El. They took all the pots with colorful flowers. El took the last pot. It had ⓔ<u>the smallest</u> plant with no flowers.',
            '"I feel just like you, little plant," said El. Mr. Diaz looked at El and said, "That\'s an aster plant. In time, it\'ll grow and have beautiful flowers." "You can have my zinnia plant," Jo said to El, "I\'ll be at my grandma\'s all summer."')
A1617 = CTX('[16-17] 다음 글을 읽고 물음에 답하시오.', 'Some people love ⓐ<u>to work</u> in nature. They work in the sea, mountains, or even in the Arctic. Let\'s meet them and listen to their stories.',
            '<b>Nari</b> I am Nari. I am a haenyeo in Geoje. I dive in the water and collect seafood. In the morning, I check the tide and the weather. I wear a diving suit and swimming glasses ⓑ<u>to work</u> in the water. I love diving and spending time in the beautiful sea.',
            '<b>Jihan</b> My name is Jihan. I am a vet at the wild animal care center in Jirisan. I take care of sick wild animals in the center and send them back to their homes. Also, I often climb the mountain ⓒ<u>to look after</u> wild animals like bears. I\'m proud of my job. I think that protecting wild animals is important. We should keep an eye on them and their homes ⓓ<u>to live</u> together.',
            '<b>Eun</b> My name is Eun, and I am an Arctic scientist. I study the soil, seawater, and ice in the Arctic. I hope that my work can help the Earth. I want ⓔ<u>to protect</u> the Arctic for the next generations.')
A1921 = CTX('[19-21, 논술형1] 다음 글을 읽고 물음에 답하시오.', 'During the summer vacation, William traveled around Korea with his family. This is his food diary.',
            '<b>July 25</b> We went to Damyang and visited Jungnogwon, a famous bamboo garden. We ________(A)________ in the garden. After we looked around, we ate two local dishes, daetongbap and tteokgalbi. Daetongbap is rice in a bamboo bowl. I loved its unique bamboo smell. Tteokgalbi, a Korean beef dish, was soft and sweet. The dishes really went well together.',
            '<b>July 30</b> We visited Tongyeong and went up the mountain by cable car. ______(B)______ the blue ocean and the green islands was fantastic! Near the sea, we found a local restaurant and ate chungmugimbap. It wasn\'t like other types of gimbap. There was only rice inside the seaweed. Kimchi and spicy squid were on the side. It was spicy but really delicious. I heard about the history of this food. Chungmu is an old name for Tongyeong. Long ago, fishermen in this town started to eat chungmugimbap because it did not go bad quickly.')
A2223 = CTX('[22-23, 논술형2] 다음 글을 읽고 물음에 답하시오.', 'My name is Eun, and I ⓐ<u>am</u> an Arctic scientist. I work at the Arctic Dasan Station in Norway. I study the soil, seawater, and ice in the Arctic. I often ⓑ<u>travels</u> on the special ship, Araon. This ship is ⓒ<u>stronger</u> than other ships. It can ⓓ<u>break</u> thick ice across the ocean. Thanks to Araon, I can collect seawater samples. The Arctic Ocean has the answers to the climate crisis. I hope ⓔ<u>that</u> my work can help the Earth.')
# (번호, 출처, 발문, ctx, 본문, 선택지(첫째 정답 / ('fix',i)면 그대로), 정답, 핵심, 선택지별 설명(선택지 순서), 포인트)
S1 = [
 (1, '5과 대화 4', '빈칸 (A)에 들어갈 말로 가장 알맞은 것은?', A12, '',
  ["I'm worried about tomorrow's game", "I'm excited about tomorrow's game", "I'm proud of my team", "I'm not worried at all", "I'm interested in basketball"], None,
  "지난 경기에서 공을 많이 놓침 → So(그래서) 내일 경기가 '걱정된다' → Don't worry.로 위로", ['걱정 표현 ✔', '신난다 ✘ (nervous와 반대)', '자랑스럽다 ✘', '전혀 걱정 안 함 ✘ (뒤에 Don\'t worry)', '관심 ✘'], '뒤의 대답(Don\'t worry)이 빈칸의 감정을 알려 줌'),
 (2, '5과 대화 4', '위의 대화 내용과 일치하도록 빈칸에 들어갈 적절한 말만을 &lt;보기&gt;에서 있는 대로 고른 것은?', A12,
  W('Q: What do we know about Bomin?', 'A: ________', '&lt;보기&gt;', "a. He is nervous about tomorrow's game.", 'b. He missed the ball many times during the last game.', "c. He didn't practice for the game.", 'd. He feels better after talking with Eric.'),
  ['a, b, d', 'a, b', 'a, c, d', 'b, c', 'a, b, c, d'], None,
  "a ✓ too nervous b ✓ missed the ball many times d ✓ I feel better now / c ✘ we practiced a lot", ['✔', 'd 빠짐', 'c는 틀림', 'c는 틀림, a·d 빠짐', 'c는 틀림'], '“연습을 많이 했다”는 Eric의 말 → c ✘'),
 (3, '4·5·6과 대화', '짝지어진 대화 중 자연스럽지 <u>않은</u> 것은?', '', '',
  ["A: I'm worried about my dog. He isn't eating well.<br>B: That's great. I'm happy for you.", 'A: Would you like some ice cream?<br>B: Yes, please. I\'ll have strawberry.', "A: You look upset. What's the matter?<br>B: I lost my bike. I'm so worried.",
   "A: I'm interested in upcycling.<br>B: Then you should visit this website.", "A: Are you ready to order?<br>B: Yes, I'd like a chicken sandwich."], None,
  "걱정을 말했는데 '잘됐다, 기쁘다'는 어색 → I'm sorry to hear that.", ["걱정 ↔ 축하 ✘", '음식 권하기 → 수락 ✔', '걱정 묻기 → 이유 ✔', '관심 → 충고 ✔', '주문 ✔'], '걱정 말하기에는 위로(I\'m sorry to hear that. / Don\'t worry.)'),
 (4, '6과 대화 4', 'Jinsu가 Amy에게 충고한 것으로 알맞은 것은?', A45, '',
  ['영화 감독들에게서 배우기', '사막의 야생 동물 보러 가기', '자연에 관한 책 읽기', '대강당 청소하기', '그 영화를 다시 보기'], None,
  "Then you should learn from movie directors. → 영화 감독들에게서 배워라", ['✔', '영화 내용일 뿐 ✘', '언급 없음 ✘', 'main hall은 강연 장소 ✘', 'Amy는 영화를 안 봤음 ✘'], 'should 뒤가 충고 내용'),
 (5, '6과 대화 4', '위의 대화의 내용과 일치하는 것은?', A45, '',
  ["Amy didn't see the movie.", 'The movie is about wild animals in forests.', 'Jinsu is interested in making movies about nature.', 'Linda Han is giving a speech in the library.', "Amy doesn't want to go to the speech."], None,
  "I didn't see it. ✓", ['✔', 'in deserts(사막) ✘', '관심 있는 사람은 Amy ✘', 'in the main hall ✘', "Let's go together. ✘"], '사람 바꾸기(Amy ↔ Jinsu)·장소 바꾸기 함정'),
 (6, '4과·6과 문법', '주어진 우리말과 의미가 통하도록 빈칸 ⓐ, ⓑ에 들어갈 말을 순서대로 바르게 짝지은 것은?', '',
  W('◦ My brother enjoys ⓐ________ cookies.', '&nbsp;&nbsp;- 내 남동생은 쿠키 굽는 것을 즐긴다.', '◦ I hope ⓑ________ you will like my gift.', '&nbsp;&nbsp;- 나는 네가 내 선물을 좋아하기를 바란다.'),
  ['baking – that', 'to bake – that', 'baking – what', 'bake – that', 'baked – which'], None,
  "ⓐ enjoy + 동명사(-ing) ⓑ hope의 목적어절을 이끄는 접속사 that", ['✔', 'enjoy는 to부정사 ✘', 'what ✘', '동사원형 ✘', 'baked·which ✘'], 'enjoy·finish·mind + -ing'),
 (7, '5과 대화 3', '대화의 흐름으로 보아 빈칸 (A)에 들어갈 말로 알맞지 <u>않은</u> 것은?', '',
  W("A: I'm worried about my little brother. He plays video games too much.", 'B: ________(A)________', "A: You're right. I'll play soccer with him on weekends."),
  ["I'm glad to hear that.", "Why don't you play with him outside?", 'How about playing with him outside?', 'You should play with him outside.', 'What about playing outside with him?'], None,
  "걱정에 대한 '충고'가 와야 함(뒤에 You're right.) → '그거 잘됐다'는 ✘", ['✘ 기쁨 표현', '충고 ✔', '충고 ✔', '충고 ✔', '충고 ✔'], "Why don't you ~? / How about -ing? / You should ~"),
 (8, '4과 Enjoy the Clip', '다음 글의 제목으로 가장 적절한 것은?', '',
  W("Welcome to Jisu's channel! Today is a traditional Korean holiday, Dano. So I'm making surichwitteok with my dad now. It's rice cake with a wheel pattern. It's finally ready! It looks delicious. Would you like some?"),
  ['Making a Traditional Rice Cake on Dano', 'How to Draw a Wheel Pattern', 'My Trip to a Famous Bakery', 'Popular Foods in Vietnam', 'Why My Dad Likes Cooking'], None,
  "단오에 아빠와 수리취떡(바퀴 무늬 떡)을 만드는 영상", ['✔', '떡 무늬일 뿐 ✘', '빵집 ✘', '베트남 ✘ (4과 다른 대화)', '아빠의 취미 ✘'], '글 전체를 덮는 제목'),
 (9, '4과 본문 ❸', '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?', '',
  W('It surprised me in two ways.', '―――――――――――――――', 'Jeju-do is a beautiful island in Korea. (A) We went there on a very hot day, and we became tired. (B) However, we got our energy back thanks to dombegogi. (C) First, it was pork on a cutting board, not on a plate. (D) Second, the meat was so soft! (E)'),
  ['(A)', '(B)', '(C)', '(D)', '(E)'], ('fix', 2),
  "'두 가지 면에서 놀랐다' → First, ~ Second, ~ 앞 (C)", ['✘', '✘', '✔ First 바로 앞', '✘ First와 Second 사이', '✘'], 'two ways → First / Second'),
 (10, '5과 본문 ❸', '다음 글의 내용과 일치하지 <u>않는</u> 것은?', '',
  W('El planted the flowers in her garden. It was growing season. All summer long, she cared for them. On the last day of summer, Jo came to El\'s house. El and Jo ran to the garden and suddenly stopped. Something was DIFFERENT! There were flowers on the aster ... and El grew TALLER, TOO!'),
  ["Jo came to El's house on the first day of summer.", 'El planted the flowers in her garden.', 'El cared for the flowers all summer long.', 'There were flowers on the aster.', 'El grew taller during the summer.'], None,
  "On the last day of summer → 여름의 '마지막 날'", ['✘ first ↔ last', '✔', '✔', '✔', '✔ El grew TALLER, TOO!'], 'first ↔ last 바꾸기'),
 (11, '4과 문법 · 과거시제', '다음 중 어법상 옳지 <u>않은</u> 것은?', '', '',
  ['We visit Tongyeong last summer.', 'Jason went to a baking class on Saturday.', 'I ate rice noodle soup yesterday.', "She didn't eat breakfast this morning.", 'Did you enjoy the trip?'], None,
  "last summer(과거) → visited", ['✘ visit → visited', '✔ go - went', '✔ eat - ate', "✔ didn't + 동사원형", '✔ Did + 주어 + 동사원형'], '과거 표현(last ~, yesterday, ago) → 동사 과거형'),
 (12, '4과 본문', '다음 표의 내용과 일치하지 <u>않는</u> 것은?', '',
  W(TB(['Food', 'Place', 'What is it?', 'Taste'], [['daetongbap', 'Damyang', 'rice in a bamboo bowl', 'unique bamboo smell'], ['tteokgalbi', 'Damyang', 'a Korean beef dish', 'soft and sweet'],
                                                     ['chungmugimbap', 'Tongyeong', 'rice inside seaweed', 'spicy but delicious'], ['dombegogi', 'Jeju-do', 'pork on a cutting board', 'very soft']])),
  ['Dombegogi is a beef dish from Jeju-do.', 'Daetongbap and tteokgalbi are from Damyang.', 'Chungmugimbap is from Tongyeong.', 'Tteokgalbi is soft and sweet.', 'Daetongbap has a unique bamboo smell.'], None,
  "dombegogi = pork(돼지고기) → beef(소고기) ✘", ['✘ pork', '✔', '✔', '✔', '✔'], 'beef(소) ↔ pork(돼지)'),
 (13, '5과 문법 · 비교급·최상급', '다음 표에 대한 설명으로 <u>틀린</u> 것은?', '',
  W(TB(['', 'Aster', 'Zinnia', 'Rose', 'Tulip'], [['Height', '30 cm', '45 cm', '60 cm', '25 cm'], ['Flowers', '12', '8', '5', '3'], ['Price', '$5', '$7', '$10', '$4']])),
  ['The zinnia is taller than the rose.', 'The rose is the tallest of the four.', 'The aster has more flowers than the zinnia.', 'The tulip is the cheapest of the four.', 'The rose is more expensive than the zinnia.'], None,
  "zinnia 45 cm < rose 60 cm → 장미가 더 큼", ['✘', '✔ 60 cm', '✔ 12 > 8', '✔ $4', '✔ $10 > $7'], '숫자 비교 → 비교급(-er / more) · 최상급(the -est / the most)'),
 (14, '5과 본문 ❶❷', '밑줄 친 ⓐ~ⓔ 중 어법상 옳지 <u>않은</u> 것은?', A1415, '', L5, ('fix', 2),
  "ⓒ small의 비교급 → smaller (more small ✘)", ['✔ the + 최상급', '✔ than 앞 비교급', '✘ smaller', '✔ run - ran', '✔ the smallest'], '1음절 형용사 → -er / -est'),
 (15, '5과 본문 ❶❷', '윗글의 내용과 일치하지 <u>않는</u> 것은?', A1415, '',
  ['El took the pot with the most colorful flowers.', "El and Jo watered the plants together because they couldn't reach the pots alone.", 'In the spring, Jo became taller than El.', 'Mr. Diaz said the aster would have beautiful flowers in time.', 'Jo said El could have her zinnia plant.'], None,
  "El took the last pot. It had the smallest plant with no flowers. → 꽃이 없는 화분", ['✘ 꽃 없는 가장 작은 식물', '✔', '✔', '✔ In time, it\'ll ~ have beautiful flowers', '✔ You can have my zinnia plant'], '반친구들이 꽃 화분을 다 가져감'),
 (16, '6과 본문(일부 변형) · to부정사', '밑줄 친 ⓐ~ⓔ 중 to부정사의 쓰임이 같은 것끼리 바르게 짝지은 것은?', A1617, '', ['ⓐ, ⓔ', 'ⓐ, ⓑ', 'ⓐ, ⓒ', 'ⓓ, ⓔ', 'ⓑ, ⓔ'], None,
  "ⓐ love의 목적어 ⓔ want의 목적어 → '~하는 것'(명사적) / ⓑⓒⓓ '~하기 위해'(목적)", ['✔ 둘 다 명사적', 'ⓐ 명사적 + ⓑ 목적', 'ⓐ 명사적 + ⓒ 목적', 'ⓓ 목적 + ⓔ 명사적', 'ⓑ 목적 + ⓔ 명사적'], 'love·want + to부정사 = 목적어 / 문장 끝 to부정사 = ~하기 위해'),
 (17, '6과 본문', '윗글의 내용과 일치하는 것은?', A1617, '',
  ['Jihan sends sick wild animals back to their homes.', 'Nari works in the mountains in Geoje.', 'Nari never checks the weather before work.', 'Jihan takes care of pets in a city hospital.', 'Jihan is not proud of his job.'], None,
  "I take care of sick wild animals ~ and send them back to their homes. ✓", ['✔', '✘ in the water(바다)', '✘ check the tide and the weather', '✘ 지리산 야생동물 센터', "✘ I'm proud of my job."], '장소·대상 바꾸기 함정'),
 (18, '4·5·6과 문법', '다음 중 어법상 옳은 것은?', '', '',
  ["I'm interested in making movies about nature.", 'She is the most tall girl in her class.', 'Seeing the green islands were fantastic.', 'He went to the park to playing soccer.', 'I think what protecting animals is important.'], None,
  "전치사 in + 동명사 ✓", ['✔', '✘ the tallest', '✘ 동명사 주어는 단수 → was', '✘ to play', '✘ that'], '동명사 주어 = 단수 / to + 동사원형'),
 (19, '4과 본문 ❶❷', '윗글의 주제로 가장 알맞은 것은?', A1921, '',
  ['local foods William ate on his trip', 'how to grow bamboo in a garden', 'the history of cable cars', 'why fishermen like spicy food', 'the best way to cook rice'], None,
  "음식 일기(food diary) — 담양·통영에서 먹은 지역 음식", ['✔', '✘ 대나무 정원은 장소', '✘', '✘ 오래 상하지 않아서', '✘'], '반복되는 말: ate, local dishes'),
 (20, '4과 본문 ❶❷', '윗글의 장소와 음식이 바르게 연결된 것은?', A1921, '',
  ['Damyang – tteokgalbi', 'Tongyeong – daetongbap', 'Damyang – chungmugimbap', 'Tongyeong – tteokgalbi', 'Jungnogwon – chungmugimbap'], None,
  "담양: 대통밥·떡갈비 / 통영: 충무김밥", ['✔', '✘', '✘', '✘', '✘ 죽녹원은 대나무 정원'], ''),
 (21, '4과 본문 ❶❷', '윗글의 내용과 일치하는 것은?', A1921, '',
  ['Fishermen started to eat chungmugimbap because it did not go bad quickly.', 'William went up the mountain on foot in Tongyeong.', 'Daetongbap is beef in a bamboo bowl.', 'There was meat inside chungmugimbap.', "William didn't like the bamboo smell."], None,
  "because it did not go bad quickly ✓", ['✔', '✘ by cable car', '✘ rice in a bamboo bowl', '✘ only rice inside', '✘ I loved its unique bamboo smell.'], ''),
 (22, '6과 본문 ❹', '윗글의 내용과 일치하는 것은?', A2223, '',
  ['Araon can break thick ice.', 'Eun works at a station in Canada.', 'Eun studies animals in the Arctic.', 'Araon is weaker than other ships.', "Eun can't collect seawater samples."], None,
  "It can break thick ice across the ocean. ✓", ['✔', '✘ Norway', '✘ soil, seawater, and ice', '✘ stronger', '✘ Thanks to Araon, I can collect'], ''),
 (23, '6과 본문 ❹', '밑줄 친 ⓐ~ⓔ 중 어법상 옳지 <u>않은</u> 것은?', A2223, '', L5, ('fix', 1),
  "ⓑ 주어 I → travel (travels ✘)", ['✔ I am', '✘ travel', '✔ than 앞 비교급', '✔ can + 동사원형', '✔ hope의 목적어절 that'], '3인칭 단수일 때만 -s'),
]
W1_1 = {'kind': 'write', 'n': '서술형 1', 'src': '4과 본문 · 논술형1', 'pts': 5, 'ctx': A1921,
        'stem': '윗글의 빈칸 (A), (B)에 들어갈 알맞은 말을 &lt;조건&gt;에 맞게 쓰시오. [총 5점]',
        'body': W('[1-1] We ________(A)________ in the garden. (2단어) [3점]', '&nbsp;&nbsp;- 우리는 정원을 걷는 것을 즐겼다.', '[1-2] ______(B)______ the blue ocean and the green islands was fantastic! (1단어) [2점]', '&nbsp;&nbsp;- 푸른 바다와 초록 섬들을 보는 것은 환상적이었다!',
                  '&lt;조건&gt; • (A)는 enjoy, walk를, (B)는 see를 사용할 것 • 필요하면 어형을 바꿀 것'),
        'blanks': [{'label': '(A)', 'pts': 3, 'ans': ['enjoyed walking'], 'chk': []}, {'label': '(B)', 'pts': 2, 'ans': ['Seeing'], 'chk': []}],
        'model': '(A) enjoyed walking (B) Seeing', 'ex': "핵심 ▶ (A) 지난 일 → enjoyed + 동명사 walking (B) 문장의 주어 '~하는 것' → 동명사 Seeing (뒤 동사 was = 단수)\n포인트 ▶ enjoy + -ing / 동명사 주어 + 단수 동사"}
W1_2 = {'kind': 'write', 'n': '서술형 2', 'src': '6과 본문 · 논술형2', 'pts': 5, 'ctx': A2223,
        'stem': '윗글을 바탕으로 Eun의 직업 소개 카드를 완성할 때 빈칸 (A)~(C)에 들어갈 말을 &lt;보기&gt;의 단어만을 모두 한 번씩 사용하여 쓰시오. [5점]',
        'body': W(TB(['Arctic scientist', ''], [['Workplace', 'I (A) ____________ in Norway.'], ['Araon', 'It can (B) ____________ across the ocean.'], ['My work', 'Thanks to Araon, I can (C) ____________.']]),
                  '&lt;보기&gt; work / at / the / Arctic / Dasan / Station / break / thick / ice / collect / seawater / samples',
                  '(A) 6단어 [2점] (B) 3단어 [1점] (C) 3단어 [2점]'),
        'blanks': [{'label': '(A)', 'pts': 2, 'ans': ['work at the Arctic Dasan Station'], 'chk': []}, {'label': '(B)', 'pts': 1, 'ans': ['break thick ice'], 'chk': []}, {'label': '(C)', 'pts': 2, 'ans': ['collect seawater samples'], 'chk': []}],
        'model': '(A) work at the Arctic Dasan Station (B) break thick ice (C) collect seawater samples', 'ex': "핵심 ▶ (A) 일하는 곳 work at ~ (B) 두꺼운 얼음을 깨다 (C) 바닷물 샘플을 모으다\n포인트 ▶ can + 동사원형"}
# ═══════════════ 2회 ═══════════════
B12 = CTX('[1-2] 다음 대화를 읽고 물음에 답하시오.', 'Mina: How was your weekend, Jason?', 'Jason: It was good. I went to a baking class on Saturday.', 'Mina: Oh, what did you make?', 'Jason: I made apple pies and chocolate cookies.', 'Mina: Sounds delicious!',
          'Jason: I brought some of them with me. ________(A)________, Mina?', "Mina: Sure. Wow, they're so good.")
B45 = CTX('[4-5] 다음 글을 읽고 물음에 답하시오.', "Hi, I'm Maria from Guatemala. In my country, many children have worry dolls. Look at my worry doll. I tell her about my worries and keep her under my pillow. Like this. Now I'm worried about the weather on my camp day next week. So I'll tell her about it. During the night, she will take away my worries!")
B1415 = CTX('[14-15] 다음 글을 읽고 물음에 답하시오.', '<b>August 2</b> Jeju-do is a beautiful island in Korea. We ⓐ<u>went</u> there on a very hot day, and we ⓑ<u>became</u> tired. However, we got our energy back thanks to dombegogi. It ⓒ<u>surprised</u> me in two ways. First, it was pork on a cutting board, not on a plate. Second, the meat ⓓ<u>were</u> so soft! I had it with a special fish sauce, and the sauce was great, too. Later, I ⓔ<u>learned</u> about the meaning of dombe. It means a cutting board in Jeju\'s language.')
B1617 = CTX('[16-17] 다음 글을 읽고 물음에 답하시오.', "Hi, my name is Jake, and I'm a forest ranger. I'm interested in forests, so I became a forest ranger. I believe ⓐ<u>that</u> forests are home to many animals. Look at ⓑ<u>that</u> tall tree over there. A family of owls lives in it. Some people think ⓒ<u>that</u> owls are scary, but they are very shy. Many people also don't know ⓓ<u>that</u> owls sleep during the day. Do you want to protect trees and animals in the forest? Then you should not touch them. And don't throw away trash in the forest. I hope ⓔ<u>that</u> you will enjoy the forest safely.")
B1921 = CTX('[19-21, 논술형1] 다음 글을 읽고 물음에 답하시오.', 'On the last day of school, Mr. Diaz said, "Class, you can take a flower home and care for it over the summer." All the students ran to the window. El\'s classmates reached for the pots over tiny El. They took all the pots with colorful flowers. El took the last pot. It had ________(A)________ with no flowers.',
            '"I feel just like you, little plant," said El. Mr. Diaz looked at El and said, "That\'s an aster plant. In time, it\'ll grow and have beautiful flowers." "But it\'s just a little green plant," said El. She was not so sure. "You can have my zinnia plant," Jo said to El, "I\'ll be at my grandma\'s all summer." "I\'ll plant my aster and your zinnia side by side," El said. "They\'ll be good friends — just like us!" said Jo. El smiled.',
            'El planted the flowers in her garden. It was growing season. All summer long, she cared for them. On the last day of summer, Jo came to El\'s house. El and Jo ran to the garden and suddenly stopped. Something was DIFFERENT! There were flowers on the aster ... and El grew ______(B)______, TOO!')
B2223 = CTX('[22-23, 논술형2] 다음 글을 읽고 물음에 답하시오.', 'Some people love ⓐ<u>to work</u> in nature. They work in the sea, mountains, or even in the Arctic. Let\'s meet them and listen to their stories.',
            'I am Nari. I am a haenyeo in Geoje. I dive in the water and ⓑ<u>collect</u> seafood. In the morning, I check the tide and the weather. I wear a diving suit and swimming glasses ⓒ<u>to work</u> in the water. I love ⓓ<u>diving</u> and spending time in the beautiful sea. I don\'t collect too much seafood. This is good for the ocean. These days, I see a lot of trash in the water, so I pick up the trash. I believe ⓔ<u>what</u> we should care about the ocean.')
S2 = [
 (1, '4과 대화 4', '빈칸 (A)에 들어갈 말로 가장 알맞은 것은?', B12, '',
  ['Would you like some', 'What did you make', 'Do you want to bake', 'What would you like to order', 'How was your weekend'], None,
  "가져온 쿠키를 권함 → Sure. + 맛있다 → 음식 권하기 Would you like some ~?", ['✔ 음식 권하기', '✘ 이미 말함', '✘ 맛있다는 대답과 안 맞음', '✘ 식당 주문', '✘ 처음 인사'], 'Would you like ~? → Yes, please. / Sure.'),
 (2, '4과 대화 4', '위의 대화 내용과 일치하도록 빈칸에 들어갈 적절한 말만을 &lt;보기&gt;에서 있는 대로 고른 것은?', B12,
  W('Q: What did Jason do last weekend?', 'A: ________', '&lt;보기&gt;', 'a. He went to a baking class.', 'b. He made apple pies.', 'c. He bought chocolate cookies.', "d. He watched a movie with Mina."),
  ['a, b', 'a, b, c', 'a, c', 'b, d', 'a, b, d'], None,
  "a ✓ baking class on Saturday b ✓ made apple pies / c 산 게 아니라 만듦 d 언급 없음", ['✔', 'c ✘', 'c ✘', 'd ✘', 'd ✘'], 'made(만들었다) ↔ bought(샀다)'),
 (3, '4·5·6과 대화', '짝지어진 대화 중 자연스럽지 <u>않은</u> 것은?', '', '',
  ["A: How was your trip to Vietnam?<br>B: I'm going there next week.", "A: What's the matter?<br>B: I'm worried about my math test.", 'A: Would you like a drink?<br>B: Sure. Orange juice, please.',
   'A: I want to become an app designer. What should I do?<br>B: You should learn programming.', "A: I'm interested in forests.<br>B: Then you should become a forest ranger."], None,
  "How was ~? = 지난 일(여행 어땠어?) → 다음 주에 간다는 ✘", ['✘ 과거 ↔ 미래', '✔', '✔', '✔', '✔'], 'How was ~? → It was ~.'),
 (4, '5과 Enjoy the Clip', 'Maria가 걱정 인형으로 하는 일로 알맞은 것은?', B45, '',
  ['걱정을 이야기하고 베개 밑에 둔다.', '걱정을 종이에 적어 인형에게 준다.', '캠프에 인형을 가져간다.', '인형을 친구에게 선물한다.', '매일 아침 인형과 함께 날씨를 확인한다.'], None,
  "I tell her about my worries and keep her under my pillow.", ['✔', '✘ 말로 함', '✘', '✘', '✘'], ''),
 (5, '5과 Enjoy the Clip', '윗글의 내용과 일치하는 것은?', B45, '',
  ['Maria is worried about the weather on her camp day.', 'Maria is from Mexico.', 'Only a few children in Guatemala have worry dolls.', "Maria's camp day is tomorrow.", 'Maria keeps her worry doll in her bag.'], None,
  "I'm worried about the weather on my camp day ✓", ['✔', '✘ Guatemala', '✘ many children', '✘ next week', '✘ under my pillow'], ''),
 (6, '5과·6과 문법', '주어진 우리말과 의미가 통하도록 빈칸 ⓐ, ⓑ에 들어갈 말을 순서대로 바르게 짝지은 것은?', '',
  W('◦ This ship is ⓐ________ than other ships.', '&nbsp;&nbsp;- 이 배는 다른 배들보다 더 강하다.', '◦ I went to the library ⓑ________ some books.', '&nbsp;&nbsp;- 나는 책을 몇 권 빌리기 위해 도서관에 갔다.'),
  ['stronger – to borrow', 'more strong – to borrow', 'stronger – borrowing', 'strongest – to borrow', 'more stronger – borrow'], None,
  "ⓐ strong의 비교급 stronger ⓑ '~하기 위해' → to borrow", ['✔', 'more strong ✘', '목적은 to부정사 ✘', '최상급 ✘', '이중 비교급 ✘'], '목적 = to + 동사원형'),
 (7, '4과 대화 2', '대화의 흐름으로 보아 빈칸 (A)에 들어갈 말로 알맞지 <u>않은</u> 것은?', '',
  W('A: Hello. Are you ready to order?', 'B: Yes, ________(A)________', 'A: Would you like a drink?', 'B: Sure. Orange juice, please.'),
  ["I'm full. I don't want anything.", "I'll have a kebab.", 'a kebab, please.', "I'd like a kebab.", 'can I have a kebab?'], None,
  "Yes(주문할게요) 다음엔 주문 내용 → '배불러서 아무것도 안 먹겠다'는 ✘", ['✘', '✔', '✔', '✔', '✔'], "주문: I'll have ~ / ~, please. / I'd like ~"),
 (8, '6과 본문 ❹', '다음 글의 제목으로 가장 적절한 것은?', '',
  W('My name is Eun, and I am an Arctic scientist. I work at the Arctic Dasan Station in Norway. I study the soil, seawater, and ice in the Arctic. I often travel on the special ship, Araon. This ship is stronger than other ships. It can break thick ice across the ocean. Thanks to Araon, I can collect seawater samples. The Arctic Ocean has the answers to the climate crisis. I hope that my work can help the Earth.'),
  ['Working for the Earth in the Arctic', 'How to Build a Strong Ship', 'Wild Animals in Norway', 'A Vacation Trip to the Arctic', 'The Best Seafood in the Arctic'], None,
  "북극 과학자 Eun의 일 + 지구를 돕고 싶다", ['✔', '✘ 배 만드는 법 ✘', '✘ 동물 ✘', '✘ 휴가 ✘', '✘'], ''),
 (9, '4과 본문 ❷', '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?', '',
  W('There was only rice inside the seaweed.', '―――――――――――――――', "Near the sea, we found a local restaurant and ate chungmugimbap. (A) It wasn't like other types of gimbap. (B) Kimchi and spicy squid were on the side. (C) It was spicy but really delicious. (D) I heard about the history of this food. (E)"),
  ['(A)', '(B)', '(C)', '(D)', '(E)'], ('fix', 1),
  "다른 김밥과 달랐다 → 김 안에 밥만 → 김치·오징어는 옆에", ['✘', '✔', '✘', '✘', '✘'], '‘달랐다’ 다음에 어떻게 다른지'),
 (10, '6과 본문 ❸', '다음 글의 내용과 일치하지 <u>않는</u> 것은?', '',
  W("My name is Jihan. I am a vet at the wild animal care center in Jirisan. I take care of sick wild animals in the center and send them back to their homes. Also, I often climb the mountain to look after wild animals like bears. I'm proud of my job. I think that protecting wild animals is important. We should keep an eye on them and their homes to live together."),
  ['Jihan works at an animal hospital in a big city.', 'Jihan works at the wild animal care center.', 'Jihan takes care of sick wild animals.', 'Jihan often climbs the mountain.', 'Jihan thinks protecting wild animals is important.'], None,
  "지리산 야생동물 치료 센터 ✓ → 대도시 동물병원 ✘", ['✘', '✔', '✔', '✔', '✔'], ''),
 (11, '4과 문법 · 동명사', '다음 중 어법상 옳지 <u>않은</u> 것은?', '', '',
  ['I enjoy to watch movies.', 'Seeing the islands was fantastic.', 'She finished cleaning her room.', 'My hobby is taking pictures.', 'He is good at swimming.'], None,
  "enjoy + 동명사 → watching", ['✘ watching', '✔ 동명사 주어 + was', '✔ finish + -ing', '✔ 보어 동명사', '✔ 전치사 + 동명사'], ''),
 (12, '6과 주제', '다음 표의 내용과 일치하지 <u>않는</u> 것은?', '',
  W(TB(['Name', 'Job', 'Workplace', 'Hobby'], [['Sora', 'marine biologist', 'Busan', 'swimming'], ['Kevin', 'forest ranger', 'Canada', 'taking pictures'], ['Lina', 'zookeeper', 'Seoul', 'drawing'], ['Tom', 'Arctic scientist', 'Norway', 'reading']])),
  ['Kevin works in Busan.', 'Sora is a marine biologist.', "Lina's hobby is drawing.", 'Tom works in Norway.', 'Kevin likes taking pictures.'], None,
  "Kevin은 Canada에서 일함", ['✘', '✔', '✔', '✔', '✔'], ''),
 (13, '5과 문법 · 비교급·최상급', '다음 표에 대한 설명으로 <u>틀린</u> 것은?', '',
  W(TB(['', 'El', 'Jo', 'Mia', 'Sam'], [['Height', '140 cm', '152 cm', '148 cm', '160 cm'], ['Age', '13', '12', '14', '13'], ['Plants', '5', '8', '3', '6']])),
  ['Mia is taller than Jo.', 'Sam is the tallest of the four.', 'Mia is the oldest of the four.', 'Jo has more plants than Sam.', 'El is shorter than Mia.'], None,
  "Mia 148 cm < Jo 152 cm", ['✘', '✔ 160', '✔ 14세', '✔ 8 > 6', '✔ 140 < 148'], ''),
 (14, '4과 본문 ❸', '밑줄 친 ⓐ~ⓔ 중 어법상 옳지 <u>않은</u> 것은?', B1415, '', L5, ('fix', 3),
  "ⓓ the meat(셀 수 없는 명사, 단수) → was", ['✔ go - went', '✔ become - became', '✔ 과거', '✘ was', '✔ 과거'], 'meat·water·bread = 단수 취급'),
 (15, '4과 본문 ❸', '윗글의 내용과 일치하지 <u>않는</u> 것은?', B1415, '',
  ['Dombegogi was served on a plate.', "William's family went to Jeju-do on a very hot day.", 'William got his energy back thanks to dombegogi.', 'William ate dombegogi with a special fish sauce.', "In Jeju's language, dombe is a word for a cutting board."], None,
  "on a cutting board, not on a plate → 접시 ✘", ['✘', '✔', '✔', '✔', '✔'], 'not A → A가 아님'),
 (16, '6과 문법 · 접속사 that', '밑줄 친 ⓐ~ⓔ 중 쓰임이 나머지 넷과 다른 것은?', B1617, '', L5, ('fix', 1),
  "ⓑ that tall tree = '저' 키 큰 나무(뒤 명사를 꾸밈) / ⓐⓒⓓⓔ believe·think·know·hope 뒤 '~라는 것'(접속사)", ['접속사', '✔ 지시형용사(저 ~)', '접속사', '접속사', '접속사'], 'that 뒤에 문장(주어+동사) → 접속사'),
 (17, '6과 Enjoy the Clip', '윗글의 내용과 일치하는 것은?', B1617, '',
  ['Jake says owls sleep during the day.', 'Jake became a forest ranger because he likes the sea.', 'A family of eagles lives in the tall tree.', 'Jake thinks owls are scary.', 'Jake says it is okay to touch the animals.'], None,
  "owls sleep during the day ✓", ['✔', '✘ forests', '✘ owls', '✘ 겁이 많다(shy)고 함', '✘ should not touch'], 'Some people think ~ = 다른 사람들 생각'),
 (18, '4·5·6과 문법', '다음 중 어법상 옳은 것은?', '', '',
  ['Jeju-do is the most beautiful island in Korea.', 'This ship is more stronger than other ships.', 'I enjoy to dive in the sea.', 'She went to the store buy some milk.', 'We visit Damyang last summer.'], None,
  "긴 형용사 최상급 the most beautiful ✓", ['✔', '✘ stronger', '✘ diving', '✘ to buy', '✘ visited'], ''),
 (19, '5과 본문 ❷❸', '윗글의 주제로 가장 알맞은 것은?', B1921, '',
  ['Everyone grows and blooms in their own time.', 'Flowers need a lot of water every day.', 'Tall students are better at sports.', 'Summer vacation is too short.', 'We should not take flowers home.'], None,
  "꽃 없던 애스터도, 작던 El도 여름이 지나 자라남(In time, it'll grow)", ['✔', '✘', '✘', '✘', '✘'], ''),
 (20, '5과 본문 ❷❸', '윗글의 인물과 관련 내용이 바르게 연결된 것은?', B1921, '',
  ['El – the aster plant', 'Jo – the last pot', 'Mr. Diaz – the zinnia plant', "El's classmates – the smallest plant", 'Jo – the aster plant'], None,
  "El이 마지막 화분(애스터)을 가져감", ['✔', '✘ El', '✘ zinnia는 Jo의 것', '✘ 꽃 화분', '✘'], ''),
 (21, '5과 본문 ❷❸', '윗글의 내용과 일치하는 것은?', B1921, '',
  ["Jo planned to stay at her grandma's all summer.", 'The aster had beautiful flowers on the last day of school.', 'Mr. Diaz gave El a zinnia plant.', 'Jo took her zinnia plant to her grandma\'s.', "El didn't care for the flowers in the summer."], None,
  "I'll be at my grandma's all summer. ✓", ['✔', '✘ 여름 마지막 날', '✘ Jo가 줌', '✘ El에게 줌', '✘ All summer long, she cared for them.'], ''),
 (22, '6과 본문 ❶❷', '윗글의 내용과 일치하는 것은?', B2223, '',
  ['Nari picks up the trash she sees in the water.', 'Nari is a scientist in the Arctic.', 'Nari checks the tide only at night.', 'Nari collects a lot of seafood every day.', "Nari doesn't wear swimming glasses in the water."], None,
  "I see a lot of trash in the water, so I pick up the trash. ✓", ['✔', '✘ haenyeo', '✘ in the morning', "✘ I don't collect too much", '✘ wear swimming glasses'], ''),
 (23, '6과 본문 ❶❷', '밑줄 친 ⓐ~ⓔ 중 어법상 옳지 <u>않은</u> 것은?', B2223, '', L5, ('fix', 4),
  "ⓔ believe의 목적어절 → that (what ✘)", ['✔ love + to부정사', '✔ dive와 나란히', '✔ ~하기 위해', '✔ love + 동명사', '✘ that'], '생각 동사(think·believe·hope) + that + 문장'),
]
W2_1 = {'kind': 'write', 'n': '서술형 1', 'src': '5과 본문 · 논술형1', 'pts': 5, 'ctx': B1921,
        'stem': '윗글의 빈칸 (A), (B)에 들어갈 알맞은 말을 &lt;조건&gt;에 맞게 쓰시오. [총 5점]',
        'body': W('[1-1] It had ________(A)________ with no flowers. (3단어) [3점]', '&nbsp;&nbsp;- 그것에는 꽃이 없는 가장 작은 식물이 있었다.', '[1-2] El grew ______(B)______, TOO! (1단어) [2점]', '&nbsp;&nbsp;- El도 더 키가 컸다!',
                  '&lt;조건&gt; • (A)는 small, plant를, (B)는 tall을 사용할 것 • 필요하면 어형을 바꾸고 단어를 더할 것'),
        'blanks': [{'label': '(A)', 'pts': 3, 'ans': ['the smallest plant'], 'chk': []}, {'label': '(B)', 'pts': 2, 'ans': ['taller'], 'chk': []}],
        'model': '(A) the smallest plant (B) taller', 'ex': "핵심 ▶ (A) 가장 작은 → the + smallest + plant (B) 더 커졌다 → taller\n포인트 ▶ 최상급 앞 the"}
W2_2 = {'kind': 'write', 'n': '서술형 2', 'src': '6과 본문 · 논술형2', 'pts': 5, 'ctx': B2223,
        'stem': '윗글을 바탕으로 Nari의 하루 카드를 완성할 때 빈칸 (A)~(C)에 들어갈 말을 &lt;보기&gt;의 단어만을 모두 한 번씩 사용하여 쓰시오. [5점]',
        'body': W(TB(['haenyeo in Geoje', ''], [['In the morning', 'I (A) ____________.'], ['These days', 'I (B) ____________ in the water.'], ['My belief', 'We should (C) ____________.']]),
                  '&lt;보기&gt; check / the / tide / and / the / weather / pick / up / the / trash / care / about / the / ocean',
                  '(A) 6단어 [2점] (B) 4단어 [1점] (C) 4단어 [2점]'),
        'blanks': [{'label': '(A)', 'pts': 2, 'ans': ['check the tide and the weather'], 'chk': []}, {'label': '(B)', 'pts': 1, 'ans': ['pick up the trash'], 'chk': []}, {'label': '(C)', 'pts': 2, 'ans': ['care about the ocean'], 'chk': []}],
        'model': '(A) check the tide and the weather (B) pick up the trash (C) care about the ocean', 'ex': "핵심 ▶ (A) 물때와 날씨를 확인하다 (B) 쓰레기를 줍다 (C) 바다를 아끼다\n포인트 ▶ should + 동사원형"}
def mk(S, W1, W2, order):
    assert len(S) == 23
    fixed = Counter(x[6][1] for x in S if isinstance(x[6], tuple))
    need = Counter({0: 5, 1: 5, 2: 5, 3: 4, 4: 4})
    for k, v in fixed.items(): need[k] -= v
    pool = sum([[k] * need[k] for k in range(5)], [])
    items = []
    for (n, src_, stem, ctx, body, opts, ans, core, notes, point), pts in zip(S, PTS):
        assert len(opts) == 5 and len(set(opts)) == 5 and len(notes) == 5, n
        if isinstance(ans, tuple): o, nt, a = list(opts), list(notes), ans[1]
        else:
            a = next(k for k in order[n - 1:] + order + list(range(5)) if k in pool); pool.remove(a)
            o, nt = list(opts), list(notes); r, rn = o.pop(0), nt.pop(0); o.insert(a, r); nt.insert(a, rn)
        ex = '핵심 ▶ %s\n선지별 ▶\n%s' % (core, '\n'.join('· %s %s' % ('①②③④⑤'[i], t) for i, t in enumerate(nt)))
        if point: ex += '\n포인트 ▶ ' + point
        items.append({'n': n, 'src': src_, 'stem': stem + ' [%d점]' % pts, 'body': body, 'opts': o, 'en': True, 'ans': a, 'ex': ex, 'ctx': ctx, 'pts': pts, 'words': [], 'kos': []})
    for w in (W1, W2): w['words'] = []; w['kos'] = []
    items = items[:21] + [W1] + items[21:23] + [W2]
    assert sum(i['pts'] for i in items) == 100
    return items
I1 = mk(S1, W1_1, W1_2, [3, 1, 0, 4, 2, 1, 3, 0, 2, 4, 1, 0, 3, 2, 4, 0, 1, 3, 4, 2, 0, 1, 2])
I2 = mk(S2, W2_1, W2_2, [1, 4, 2, 0, 3, 2, 0, 4, 1, 3, 0, 2, 4, 1, 3, 2, 0, 1, 4, 3, 1, 0, 2])
NOTE = '심학중은 작년 시험지가 없어서, 중산중 1학년 작년 2학기 2차 지필평가와 같은 번호·유형·배점(선택형 23 + 논술형 2)으로 심학중 범위(천재 4·5·6과)에 맞춰 새로 만든 적중예상 시험지예요. 문제는 종이로 풀고 여기엔 답만 입력해요.'
T = [{'id': 'm1sfin-%d' % k, 'kind': 'exam', 'retry': 1, 'title': '기말 적중예상 %d회 (4·5·6과) 25문항' % k, 'short': '적중예상 %d회' % k, 'school': '심학중 1학년', 'minutes': 45, 'note': NOTE, 'items': it} for k, it in ((1, I1), (2, I2))]
for t in T:
    mc = [i for i in t['items'] if i.get('kind') != 'write']
    print(t['id'], ''.join('①②③④⑤'[i['ans']] for i in mc), sorted(Counter(i['ans'] for i in mc).items()))
if 'emit' in sys.argv:
    src = open(path, encoding='utf-8').read()
    src = re.sub(r'/\* M1SFIN-TESTS.*?/\* /M1SFIN-TESTS \*/\n?', '', src, flags=re.S)
    blk = '/* M1SFIN-TESTS: gen/m1sfin/build.py 로 만듦 (손으로 고치지 말 것) */\n(function(){var P=window.PKG,N=%s;P.tests=(P.tests||[]).filter(function(t){return ["m1sfin-1","m1sfin-2"].indexOf(t.id)<0;}).concat(N);})();\n/* /M1SFIN-TESTS */\n' % json.dumps(T, ensure_ascii=False)
    if '/* JB-NAMES' in src: i = src.index('/* JB-NAMES'); src = src[:i] + blk + src[i:]
    else: src = src.rstrip('\n') + '\n' + blk
    open(path, 'w', encoding='utf-8').write(src)

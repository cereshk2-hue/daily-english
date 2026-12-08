# 중산중2 Wrap-up 1회 — 6·7·8과 + 외부지문, 20문항 × 5점
from common import *
S = []
N0 = dict(head='', parts=[])
# [1] 6과 대화 2 순서
chk("What kinds of soft drinks do you usually have?", "OK. I'll give it a try, then.", "I usually drink apple soda, but today, I want to try something else. Can you recommend some new soft drinks?", "Try a cherry soda. The cherry soda here is good.")
G = dict(head='[1] 주어진 말에 이어질 대화의 순서로 가장 알맞은 것은?', parts=[('', '<p class="dl"><b>G</b> What kinds of soft drinks do you usually have?</p>' + SEQ(["(A) OK. I'll give it a try, then.", '(B) I usually drink apple soda, but today, I want to try something else. Can you recommend some new soft drinks?', '(C) Try a cherry soda. The cherry soda here is good.']))])
o, n, a = place(['(B)-(C)-(A)', '(C)-(B)-(A)', '(B)-(A)-(C)', '(A)-(B)-(C)', '(C)-(A)-(B)'],
                ['✔ 보통 사과 탄산, 오늘은 다른 것 추천해 줘(B) → 체리 탄산 마셔 봐(C) → 그럼 마셔 볼게(A)', '(C) 추천이 부탁(B)보다 먼저 ✘', '(A) it(체리 소다)이 나오기 전 ✘', '(A)로 시작 ✘', '(C)로 시작 ✘'], 0)
S.append(Q('', o, a, '평소 취향 → 추천 부탁 → 추천 → 수락', n, "give it a try의 it = 추천받은 것", cols=5, g=G))
# [2] 6과 대화 5 소미 — 다음에 할 일
G = dict(head='[2] 다음 대화를 읽고, Somi가 에세이에서 다룰 인물로 알맞은 것을 고르시오.', parts=[('', DLG(D2, 'k6b', '소미', 'Listen Up'))])
o, n, a = place(['Audrey Hepburn', 'Dr. Schweitzer', 'Liam', 'a famous pianist', 'a science writer'],
                ['✔ Then, I can write about her.(her = Audrey Hepburn)', '처음 생각 — 다른 사람 추천을 부탁함', '대화 상대', '글에 없음', '글에 없음'], 3)
S.append(Q('', o, a, '마지막 말 Then, I can write about her.', n, '대명사 her = Audrey Hepburn', g=G))
# [3] 6과 Listen Up
G = dict(head='[3] 다음 영화 소개의 내용과 일치하지 <u>않는</u> 것은?', parts=[('', DLG(D2, 'k6b', 'Listen Up'))])
o, n, a = place(['The pianist moves to a big city for a new start.', 'The movie is about a pianist who loses his love for music.', 'The pianist teaches music to children.', 'The pianist finds his love for music again.', 'The speaker strongly recommends the movie.'],
                ['✔ 불일치 — a small town', '일치', '일치', '일치', '일치'], 1)
S.append(Q('', o, a, 'He moves to a small town for a new start.', n, 'big city ↔ small town', g=G))
# [4] 7과 Review 1 빈칸
G = dict(head='[4] 다음 대화의 빈칸에 들어갈 말로 가장 알맞은 것은?', parts=[('', DLS(('B', "Let's go to the movies this weekend."), ('G', "I'm sorry, but I can't. I have an exam on Monday."), ('B', "So, you're going to be in the library all weekend?"), ('!G', 'No. I\'ll be home. I like studying at home <span class="blank"></span> at the library.')))])
chk("No. I'll be home. I like studying at home more than at the library.")
o, n, a = place(['more than', 'better', 'than', 'as', 'most'], ['✔ like A more than B = B보다 A를 더 좋아하다', 'better than이어야 ✘', 'more 빠짐 ✘', 'as ~ as ✘', '최상급 ✘'], 2)
S.append(Q('', o, a, 'like A more than B', n, '선호 표현: like ~ more(better) than', cols=5, g=G))
# [5~8] 7과 본문
dd = P("Many Mexicans believe that once a year dead people come back home to meet their family and friends.") + ' They ' + U('ⓐ', 'call') + ' this day the Day of the Dead. To welcome dead people, Mexicans hold a festival on November 1 and 2. They believe ' + U('ⓑ', 'it') + ' is important to <span class="blank"></span> dead people. So, people set up altars in their homes and have big parties in cemeteries. In some areas, people dress up like skeletons and hold big parades.'
fr = 'At the end of February, people in Alaska hold the Fur Rondy festival, one of the biggest winter festivals in the world. During this festival, visitors can enjoy ' + U('ⓒ', 'various') + ' winter sports and Alaskan traditional games. They can also enjoy many special events such as the Running of the Reindeer. People who ' + U('ⓓ', 'participates') + ' in this race wear fun costumes and try ' + U('ⓔ', 'to run') + ' faster than reindeer.'
chk("They call this day the Day of the Dead.", "They believe it is important to remember dead people.", "So, people set up altars in their homes and have big parties in cemeteries.", "During this festival, visitors can enjoy various winter sports and Alaskan traditional games.", "People who participate in this race wear fun costumes and try to run faster than reindeer.", "At the end of February, people in Alaska hold the Fur Rondy festival, one of the biggest winter festivals in the world.")
G = dict(head='[5~8] 다음 글을 읽고 물음에 답하시오.', parts=[('(가) Day of the Dead Festival in Mexico', dd), ('(나) Fur Rondy Festival in Alaska, USA', fr)])
S.append(Q('윗글의 밑줄 친 ⓐ~ⓔ 중 어법상 <u>틀린</u> 것은?', ['ⓐ', 'ⓑ', 'ⓒ', 'ⓓ', 'ⓔ'], 3, '선행사 People(복수) → who participate', ['call A B ✔', '가주어 it ✔', '형용사 various + 명사 ✔', '✔ 틀림 → participate', 'try to + 동사원형 ✔'], '관계대명사절 동사는 선행사에 수 일치', cols=5, g=G))
o, n, a = place(['remember', 'forget', 'fear', 'avoid', 'wake up'], ['✔ 죽은 이를 맞이하고 제단·파티 → 기억하는 것이 중요', '반대', '글과 반대', '반대', '글에 없음'], 4)
S.append(Q('(가)의 빈칸에 들어갈 말로 가장 알맞은 것은?', o, a, 'To welcome dead people … So, people set up altars', n, 'So 뒤(제단·파티)가 결과 → 앞은 "기억이 중요"', cols=5, g=G))
o, n, a = place(['It is important to welcome dead people.', 'That is important to welcome dead people.', 'It is important welcome dead people.', 'It is important to welcoming dead people.', 'It important is to welcome dead people.'],
                ['✔ 가주어 It + is + 형용사 + 진주어 to부정사', '가주어는 It', 'to 빠짐', 'to + 동사원형', '어순 ✘'], 1)
S.append(Q('다음 문장과 의미가 같도록 바꿔 쓴 것으로 알맞은 것은?', o, a, 'To 부정사 주어 → It ~ to부정사', n, '7과 문법: 가주어 it', body=GV('To welcome dead people is important.'), g=G))
o, n, a = place(['Day of the Dead — 해골 분장을 하고 퍼레이드를 하는 곳도 있다', 'Day of the Dead — 3월에 열린다', 'Fur Rondy — 여름 축제다', 'Fur Rondy — 순록보다 빨리 달려야 상을 받는다', 'Day of the Dead — 죽은 사람을 두려워해서 쫓아낸다'],
                ['✔ In some areas, people dress up like skeletons and hold big parades.', '11월 1·2일', '2월 말 겨울 축제', '글에 없음 — 그냥 즐김', '반대 — 맞이함(welcome)'], 0)
S.append(Q('윗글의 축제에 대한 설명으로 알맞은 것은?', o, a, '해골 분장 퍼레이드 = Day of the Dead', n, '축제 이름과 내용 짝 맞추기', g=G))
# [9~14] 8과 본문
D4 = ["After some time, Travis whispered, \"Look over there. There is a T. rex.\"", "One hundred meters away, a T. rex slowly appeared.", '"I can\'t breathe," said Eckels. "Get me out of here!"', '"Don\'t panic, Eckels," said Travis. "Turn around, and walk quietly back to the machine."', "Eckels turned around and started to run.", "He was so terrified that he left the path by accident.", '"Eckels!" shouted Travis. "Don\'t leave the path!"', "The T. rex heard Travis and turned its head toward him and the other travelers.", "There was a moment of silence.", "Then, it suddenly started to run toward them with a loud roar.", '"Run, everybody! Run!" shouted Travis.']
chk("After some time, Travis whispered,", "One hundred meters away, a T. rex slowly appeared.", "I can't breathe,", "Get me out of here!", "Don't panic, Eckels,", "Turn around, and walk quietly back to the machine.", "Eckels turned around and started to run.", "He was so terrified that he left the path by accident.", "Don't leave the path!", "The T. rex heard Travis and turned its head toward him and the other travelers.", "There was a moment of silence.", "Then, it suddenly started to run toward them with a loud roar.", "Run, everybody! Run!")
G = dict(head='[9] 다음 글을 읽고, 일어난 일을 순서대로 바르게 배열한 것을 고르시오.', parts=[('❹', ' '.join(D4))])
o, n, a = place(['(B)-(A)-(C)', '(A)-(B)-(C)', '(B)-(C)-(A)', '(C)-(A)-(B)', '(A)-(C)-(B)'],
                ['✔ 길을 벗어남(B) → 트래비스가 외침(A) → 공룡이 소리를 듣고 달려옴(C)', '(A) 외침은 길을 벗어난 뒤', '(C) 공룡은 외침을 듣고 달려옴', '(C)로 시작 ✘', '(A)로 시작 ✘'], 1)
S.append(Q('', o, a, '벗어남 → Don\'t leave the path! → heard Travis … started to run toward them', n, '원인(외침) → 결과(공룡이 듣고 달려옴)', cols=5,
           body=GK('(A) 트래비스가 "길을 벗어나지 마!"라고 소리쳤다.', '(B) 에클스가 겁에 질려 실수로 길을 벗어났다.', '(C) 티라노사우루스가 큰 소리로 울부짖으며 일행 쪽으로 달려왔다.'), g=G))
D13 = ["Eckels walked into the office of Time Travel.", "There was a TV on the wall, and Mr. Keith, the new president, was on the news.", '"How can we help you?" said Mr. Parker, the founder of Time Travel.', '"I\'ve always wanted to see a dinosaur. Is it possible?" asked Eckels.', '"You\'re lucky. There\'s a time machine that leaves in 10 minutes," said Mr. Parker.', '"This is Travis, your travel guide," he continued.', '"To stay safe, you must follow his instructions."', "Inside the time machine, there were two other travelers.", '"We\'ve just arrived in the jungle of 60 million years ago," Travis explained.', '"Do you see the path over there? You must not leave it at any time. Do not touch anything."', "Slowly, everyone got out of the time machine.", "The jungle was covered in fog.", "It was very quiet."]
chk("We've just arrived in the jungle of 60 million years ago,", "Travis explained.", "Eckels walked into the office of Time Travel.", "There was a TV on the wall, and Mr. Keith, the new president, was on the news.", "How can we help you?", "said Mr. Parker, the founder of Time Travel.", "I've always wanted to see a dinosaur. Is it possible?", "You're lucky. There's a time machine that leaves in 10 minutes,", "This is Travis, your travel guide,", "To stay safe, you must follow his instructions.", "Inside the time machine, there were two other travelers.", "Do you see the path over there?", "You must not leave it at any time.", "Do not touch anything.", "Slowly, everyone got out of the time machine.", "The jungle was covered in fog.", "It was very quiet.")
G = dict(head='[10~14] Time Travel 본문을 바탕으로 물음에 답하시오. (아래는 ❶~❸ 일부)', parts=[('❶~❸', ' '.join(D13))])
o, n, a = place(['과거에서 나비 한 마리가 죽어 현재가 바뀌었기 때문에', '선거에서 키스 씨가 졌기 때문에', '타임머신이 다른 나라에 도착했기 때문에', '파커 씨가 간판을 바꿨기 때문에', '에클스가 공룡을 죽였기 때문에'],
                ['✔ 작은 변화(나비) → 상상도 못 할 일(간판·대통령)', '글에 없음', '글에 없음', '글에 없음', '반대 — 죽인 건 나비'], 2)
S.append(Q('여행에서 돌아온 뒤 뉴스 속 대통령이 바뀐 이유로 가장 알맞은 것은?', o, a, 'A little change here can cause something unthinkable in the future. → 죽은 나비', n, '❷의 경고 ↔ ❻의 결과', g=G))
o, n, a = place(["I've already finished my homework.", "I've never seen such a huge thing.", "I've always wanted to see a dinosaur.", 'Have you ever been to Spain?', 'She has lived here for three years.'],
                ['✔ 완료(already) — 막 끝냄', '경험', '계속', '경험', '계속'], 4)
S.append(Q('&lt;보기&gt;의 밑줄 친 현재완료와 용법이 같은 것은?', o, a, "just / already / yet = 완료", n, '현재완료 4용법: 완료·경험·계속·결과', body=GV("&lt;보기&gt; We<u>'ve just arrived</u> in the jungle of 60 million years ago."), g=G))
o, n, a = place(['I need something cold to drink.', "I don't want you to do foolish anything.", 'Is there wrong anything with it?', 'Give me hot something to eat.', 'He saw strange nothing in the jungle.'],
                ['✔ -thing + 형용사 + to부정사', 'anything foolish', 'anything wrong', 'something hot', 'nothing strange'], 0)
S.append(Q('다음 중 어법상 옳은 것은?', o, a, '-thing으로 끝나는 말은 형용사가 뒤에서 꾸밈', n, 'something cold to drink 어순', g=G))
o, n, a = place(['Travis told the travelers to stay on the path.', 'Eckels had to wait a week for the time machine.', 'Mr. Parker was Eckels\' travel guide.', 'Eckels was the only traveler in the machine.', 'The jungle was bright and noisy.'],
                ['✔ You must not leave it at any time.', '10분 뒤 출발', '가이드 = Travis, 파커 = 설립자', '다른 여행자 두 명', '안개 + 매우 조용'], 4)
S.append(Q('본문 ❶~❸의 내용과 일치하는 것은?', o, a, 'Do you see the path over there? You must not leave it at any time.', n, '인물 역할(founder / guide) 구별', g=G))
o, n, a = place(['A small action in the past can change the future a lot.', 'Dinosaurs were not dangerous at all.', 'Travel guides always make mistakes.', 'It is easy to change the past on purpose.', 'You should not trust time machines.'],
                ['✔ 나비 한 마리 → 간판·대통령', '반대', '글에 없음', '글에 없음 — 실수로 바뀜', '글에 없음'], 2)
S.append(Q('Time Travel 이야기의 주제로 가장 알맞은 것은?', o, a, 'A little change here can cause something unthinkable in the future.', n, '경고(❷)가 결말(❻)에서 그대로 일어남', g=G))
# [15~16] 외부지문
gy = ['Goyang International Flower Festival is held every spring at Ilsan Lake Park.', 'Many people visit the festival to see beautiful flowers from many countries.', 'Visitors can also enjoy flower shows, concerts, and fun activities.', 'The festival is colorful and popular with people of all ages.', 'It is wonderful to see flowers from around the world.']
chk(*gy)
G = dict(head='[15~16] 다음 글을 읽고 물음에 답하시오.', parts=[('Goyang International Flower Festival', ' '.join(gy[:4]) + ' <u>It</u> is wonderful to see flowers from around the world.')])
o, n, a = place(['The festival is held every fall.', 'The festival takes place at Ilsan Lake Park.', 'Visitors can see flowers from many countries.', 'Visitors can enjoy concerts at the festival.', 'People of all ages like the festival.'],
                ['✔ 불일치 — every spring', '일치', '일치', '일치', '일치'], 4)
S.append(Q('윗글의 내용과 일치하지 <u>않는</u> 것은?', o, a, 'is held every spring', n, '계절 바꿔치기', g=G))
o, n, a = place(['It is fun to play VR games.', 'It is my favorite color.', "It's raining outside.", 'It was very quiet in the jungle.', "It's on the second floor."],
                ['✔ 가주어 It … to부정사', '대명사', '비인칭(날씨)', '비인칭(상황)', '대명사(장소 질문)'], 0)
S.append(Q('윗글의 밑줄 친 It과 쓰임이 같은 것은?', o, a, '가주어 It = 뒤의 to see …', n, 'It 뒤에 to부정사(진주어)가 있는지', g=G))
# [17~20]
S.append(Q('다음 중 어법상 <u>틀린</u> 문장의 개수는?', CNT(1), 1, '(a)(d) 틀림 → 2개', ['', '✔ 2개', '', '', ''], '(a) last week(과거 시점) + 현재완료 ✘ (d) When + 현재완료 ✘', cols=5,
           body=GK("(a) I've seen Spider-Man last week.", '(b) Have you ever been to Valencia?', '(c) She has lived in Sweden since 2020.', '(d) When have you arrived here?', "(e) I've just finished my essay.", "(f) He has gone to Mexico, so he isn't here."), g=N0))
G = dict(head='[18] 다음 대화의 빈칸에 들어갈 말로 가장 알맞은 것은?', parts=[('', DLS(('G', 'Look! There are lots of pretty flowers here.'), ('B', 'Which do you like more, the red flowers or the yellow flowers?'), ('!G', '<span class="blank"></span>'), ('B', 'Why do you like them more?'), ('G', 'Well, yellow is my favorite color.')))])
o, n, a = place(['I like the yellow flowers more.', 'I like the red flowers more.', "I don't like flowers.", 'Both are my favorite.', 'I like red better than yellow.'],
                ['✔ 이유가 yellow is my favorite color', '이유와 모순', 'them more와 모순', 'more(더)와 맞지 않음', '이유와 모순'], 3)
S.append(Q('', o, a, '마지막 이유(노란색이 가장 좋아하는 색)가 단서', n, 'Which do you like more, A or B? → I like A more.', g=G))
o, n, a = place(['A: What kinds of books do you usually read?|B: Yes, I usually read books.', 'A: Can you recommend a good book?|B: How about The Time Machine?', 'A: What kinds of movies do you like?|B: I like action movies.', "A: Can you recommend a science magazine?|B: Sure. You'll love this one.", "A: I didn't see Spider-Man.|B: You didn't? I strongly recommend it."],
                ['✔ 의문사(What kinds) 질문에 Yes ✘', '추천', '자연스러움', '추천', '추천'], 2)
S.append(Q('다음 중 두 사람의 대화가 <u>어색한</u> 것은?', o, a, 'What kinds of ~? → 종류로 답함', n, '의문사 의문문에 Yes/No ✘', table='qa', g=N0))
S.append(Q('다음 중 영영풀이가 바른 것의 개수는?', CNT(1), 3, '(a)(b)(d)(e) → 4개', ['', '', '', '✔ 4개', ''], '(c) whisper = 아주 작게 말하다 (f) altar = 제단(기도·제물을 바치는 곳)', cols=5,
           body=GK('(a) founder: a person who starts a company', '(b) instruction: information about how to do something', '(c) whisper: to speak very loudly', '(d) terrified: very frightened', '(e) statue: a figure made of stone, wood, or metal', '(f) altar: a place to watch fireworks'), g=N0))

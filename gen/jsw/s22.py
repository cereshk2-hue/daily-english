# 중산중2 Wrap-up 2회 — 6·7·8과 + 외부지문, 20문항 × 5점
import re
from common import *
S = []
N0 = dict(head='', parts=[])
# [1] 6과 대화 5 순서
chk("What kinds of magazines do you have?", "Sure. You'll love this one, Teen's Science.", "We have all kinds of magazines.", "I'm really interested in science. Can you recommend a science magazine for me?")
G = dict(head='[1] 주어진 말에 이어질 대화의 순서로 가장 알맞은 것은?', parts=[('', '<p class="dl"><b>B</b> What kinds of magazines do you have?</p>' + SEQ(["(A) Sure. You'll love this one, Teen's Science.", '(B) We have all kinds of magazines.', "(C) I'm really interested in science. Can you recommend a science magazine for me?"]))])
o, n, a = place(['(B)-(A)-(C)', '(A)-(B)-(C)', '(B)-(C)-(A)', '(C)-(A)-(B)', '(A)-(C)-(B)'],
                ['✔ 모든 종류가 있어요(B) → 과학 잡지 추천해 줄래요?(C) → 이거 좋아할 거예요(A)', '(A) 추천이 부탁(C)보다 먼저 ✘', '(A)가 (C)보다 먼저 ✘', '(C)로 시작하면 질문에 답이 없음 ✘', '(A)로 시작 ✘'], 2)
S.append(Q('', o, a, '대답(B) → 추천 부탁(C) → 추천(A)', n, 'this one = 추천하는 잡지', cols=5, g=G))
# [2] 6과 대화 3 빈칸
G = dict(head='[2] 다음 대화의 빈칸에 들어갈 말로 가장 알맞은 것은?', parts=[('', DLS(('B', 'What kinds of movies do you like?'), ('G', 'I like action movies. Spider-Man is my favorite.'), ('B', "Oh, I didn't see it."), ('!G', 'You didn\'t? It\'s really fun. <span class="blank"></span>')))])
o, n, a = place(['I strongly recommend it.', "I didn't like it at all.", "Don't watch it.", 'I saw it yesterday.', "It's very boring."], ['✔ 재미있다 → 강력 추천', '모순(favorite)', '모순', '흐름 ✘', '모순(really fun)'], 0)
S.append(Q('', o, a, 'It\'s really fun. → I strongly recommend it.', n, '추천 표현: I (strongly) recommend ~', g=G))
# [3] 7과 Listen Up
G = dict(head='[3] 다음 안내 방송의 내용과 일치하는 것은?', parts=[('', DLG(D2, 'k7b', 'Listen Up', 'Review'))])
o, n, a = place(["Visitors can get Mr. Kumar's recipe book for free.", 'The festival invites only Korean chefs.', 'Mr. Kumar is a famous Italian chef.', 'The cooking class is canceled this year.', 'The festival is held only once.'],
                ['✔ You can also get his recipe book for free.', '세계 곳곳의 요리사(from around the world)', '인도(Indian) 요리사', "don't miss his cooking class", 'Every year'], 4)
S.append(Q('', o, a, 'for free = 무료로', n, '나라·빈도·무료', g=G))
# [4] 7과 대화 2
G = dict(head='[4] 다음 대화에서 G가 떡볶이를 더 좋아하는 이유로 알맞은 것은?', parts=[('', DLG(D2, 'k7a', '떡볶이', '기념품'))])
o, n, a = place(['매운 음식을 좋아해서', '김밥이 다 팔려서', '배가 별로 고프지 않아서', '떡볶이가 더 싸서', '소년이 떡볶이를 골라서'],
                ['✔ I like spicy food.', '글에 없음', "반대 — I'm so hungry!", '글에 없음', '반대 — 소녀가 먼저 고름'], 1)
S.append(Q('', o, a, 'I like tteokbokki much better. I like spicy food.', n, '선호 + 이유', g=G))
# [5~8] 7과 본문
fr = ['At the end of February, people in Alaska hold the Fur Rondy festival, one of the biggest winter festivals in the world.', 'During this festival, visitors can enjoy various winter sports and Alaskan traditional games.', 'They can also enjoy many special events such as the Running of the Reindeer.', 'People who participate in this race wear fun costumes and try to run faster than reindeer.', "Not really, but it doesn't matter.", 'Everyone is just having fun!']
sw = 'Winter in Sweden is long and dark, so the people there especially welcome summer. To celebrate the longest day of the year, they have a special festival. They call it the Midsummer festival. The festival starts on the Friday evening between June 19 and 25 and ends on the Sunday. During the festival, people decorate a tall pole with flowers and green leaves and enjoy traditional dances around it. Because the sun <u>hardly</u> sets at this time of year in Sweden, people can enjoy the festival all night long.'
chk(*fr, 'Is it possible to do so?', re.sub('<[^>]+>', '', sw))
G = dict(head='[5~8] 다음 글을 읽고 물음에 답하시오.', parts=[('(가) Midsummer Festival in Sweden', sw), ('(나) Fur Rondy Festival in Alaska, USA', '( ① ) ' + fr[0] + ' ( ② ) ' + fr[1] + ' ( ③ ) ' + fr[2] + ' ( ④ ) ' + fr[3] + ' ( ⑤ ) ' + fr[4] + ' ' + fr[5])])
S.append(Q('(나)의 글의 흐름으로 보아, 다음 문장이 들어갈 위치로 가장 알맞은 곳은?', list(C), 4, '순록보다 빨리 달리려 함 → 그게 가능할까?(do so) → 꼭 그렇진 않아(Not really)', ['', '', '', '', '✔ do so = run faster than reindeer, 대답 Not really'], 'do so가 가리키는 행동 + 대답(Not really) 바로 앞', body=GV('Is it possible to do so?'), cols=5, g=G))
o, n, a = place(['long and dark — longest', 'short and bright — longest', 'long and dark — shortest', 'warm and sunny — shortest', 'short and bright — shortest'],
                ['✔ Winter in Sweden is long and dark / the longest day of the year', '(A) 반대', '(B) 반대', '둘 다 반대', '둘 다 반대'], 3)
S.append(Q('(가)의 내용을 요약할 때, 빈칸 (A), (B)에 들어갈 말로 가장 알맞은 것은?', o, a, '긴 겨울 → 여름을 특히 반김 → 가장 긴 날 축제', n, 'so 앞 = 원인', body=GV('In Sweden, where winter is <b>(A)</b> ________, people hold a festival to celebrate the <b>(B)</b> ________ day of the year.'), g=G))
o, n, a = place(['해가 거의 지지 않는다', '해가 힘들게 진다', '해가 일찍 진다', '해가 전혀 뜨지 않는다', '해가 아주 늦게 뜬다'], ['✔ hardly = 거의 ~않다', 'hard(힘들게)와 혼동', '반대', '반대', '글에 없음'], 0)
S.append(Q('(가)의 밑줄 친 hardly가 들어간 부분의 의미로 알맞은 것은?', o, a, 'the sun hardly sets → 밤새 축제를 즐김', n, 'hard(열심히·어려운) ≠ hardly(거의 ~않다)', g=G))
o, n, a = place(['Mexicans believe the dead come back home once a month.', 'The Day of the Dead festival is held on November 1 and 2.', 'Mexicans hold the festival to welcome dead people.', 'People set up altars in their homes.', 'Some people dress up like skeletons.'],
                ['✔ 불일치 — once a year', '일치', '일치', '일치', '일치'], 1)
S.append(Q('7과 본문 Day of the Dead Festival의 내용과 일치하지 <u>않는</u> 것은?', o, a, 'once a year dead people come back home', n, '빈도 바꿔치기(year ↔ month)', g=N0))
# [9~14] 8과 본문
p5 = ['"You put all of us in danger," said Travis to Eckels in an angry voice.', '"You left the path."', '"I\'m sorry, but I didn\'t kill anything," said Eckels.', 'Travis stared at Eckels for a long time without saying anything.', '"Let\'s go home," said Travis finally.']
chk("You put all of us in danger,", "said Travis to Eckels in an angry voice.", "You left the path.", "I'm sorry, but I didn't kill anything,", "Travis stared at Eckels for a long time without saying anything.", "Let's go home,", "There's only a little mud on my shoes.")
G = dict(head='[9~10] 다음 글을 읽고 물음에 답하시오.', parts=[('❺', 'Travis and the other travelers returned safely to the machine and found Eckels inside. ' + p5[0].replace('You put all of us in danger', '<u>You put all of us in danger</u>') + ' ( ① ) ' + p5[1] + ' ( ② ) ' + p5[2] + ' ( ③ ) ' + p5[3] + ' ( ④ ) ' + p5[4] + ' ( ⑤ )')])
S.append(Q('글의 흐름으로 보아, 다음 문장이 들어갈 위치로 가장 알맞은 곳은?', list(C), 2, '"아무것도 안 죽였어요" + "신발에 진흙이 조금 묻었을 뿐" → 트래비스가 말없이 쳐다봄', ['', '', '✔ Eckels의 변명 바로 뒤(같은 사람의 말)', '', ''], 'There\'s only ~ = 아무것도 안 죽였다는 말의 근거', body=GV("\"There's only a little mud on my shoes.\""), cols=5, g=G))
o, n, a = place(['에클스가 길을 벗어났기 때문에', '에클스가 공룡을 만졌기 때문에', '타임머신이 고장 났기 때문에', '에클스가 늦게 돌아왔기 때문에', '에클스가 나비를 잡았기 때문에'],
                ['✔ 바로 뒤 "You left the path."', '글에 없음', '글에 없음', '글에 없음 — 먼저 타고 있었음', '일부러 잡은 게 아님 — 몰랐음'], 1)
S.append(Q('밑줄 친 말을 트래비스가 한 이유로 가장 알맞은 것은?', o, a, '"You left the path." — 규칙 위반', n, '밑줄 바로 뒤 문장', g=G))
D13 = ['"How can we help you?" said Mr. Parker, the founder of Time Travel.', '"I\'ve always wanted to see a dinosaur. Is it possible?" asked Eckels.', '"Sure," said Mr. Parker. "We can take you back to the jungle of 60 million years ago."', "Inside the time machine, there were two other travelers.", "Slowly, everyone got out of the time machine.", "The jungle was covered in fog.", "It was very quiet.", '"I\'m so excited," said Eckels.', '"Be careful. Some of the dinosaurs are hungry," said Travis.', '"Just stay calm. I don\'t want you to do anything foolish."', '"Don\'t worry. I\'m not a fool," said Eckels.']
chk("How can we help you?", "said Mr. Parker, the founder of Time Travel.", "I've always wanted to see a dinosaur. Is it possible?", "We can take you back to the jungle of 60 million years ago.", "Inside the time machine, there were two other travelers.", "The jungle was covered in fog.", "It was very quiet.", "I'm so excited,", "Be careful. Some of the dinosaurs are hungry,", "Just stay calm.", "I don't want you to do anything foolish.", "Don't worry. I'm not a fool,")
G = dict(head='[11~14] Time Travel 본문을 바탕으로 물음에 답하시오. (아래는 ❶~❸ 일부)', parts=[('❶~❸', ' '.join(D13))])
chk("I've never seen such a huge thing.", "I don't want you to do anything foolish.", "He was so terrified that he left the path by accident.")
o, n, a = place(['such a huge thing — to do — so', 'a such huge thing — to do — so', 'such a huge thing — doing — such', 'a such huge thing — doing — so', 'such a huge thing — to do — such'],
                ['✔', 'such + a + 형용사 + 명사', 'want + 목적어 + to부정사 / so + 형용사 + that', '둘 다 틀림', 'terrified(형용사) 앞 → so'], 0)
S.append(Q('네모 안에서 어법에 맞는 표현을 순서대로 바르게 고른 것은?', o, a, 'such a + 형용사 + 명사 / want A to ~ / so + 형용사 + that', n, 'such(명사 덩어리) vs so(형용사)',
           body=GK("• I've never seen " + BOX('such a huge thing', 'a such huge thing') + '.', "• I don't want you " + BOX('to do', 'doing') + ' anything foolish.', '• He was ' + BOX('so', 'such') + ' terrified that he left the path by accident.'), g=G))
S.append(Q('본문 ❶~❸의 내용과 일치하는 것의 개수는?', CNT(1), 3, '(a)(b)(d)(f) → 4개', ['', '', '', '✔ 4개', ''], '(c) 다른 여행자 두 명 (e) 배고픈 공룡도 있다(Some of the dinosaurs are hungry)', cols=5,
           body=GK('(a) 파커 씨는 타임 트래블의 설립자다.', '(b) 에클스는 6천만 년 전 정글로 갔다.', '(c) 타임머신 안의 여행자는 에클스 혼자였다.', '(d) 정글은 안개로 덮여 있었다.', '(e) 트래비스는 공룡들이 모두 배가 부르다고 했다.', '(f) 에클스는 자신이 바보가 아니라고 말했다.'), g=G))
o, n, a = place(['I <u>have always wanted</u> to see a dinosaur.', "I<u>'ve never seen</u> such a huge thing.", '<u>Have</u> you ever <u>traveled</u> in time?', 'She <u>has seen</u> a T. rex twice.', 'They <u>have been</u> to Mexico before.'],
                ['✔ 계속(always — 늘 ~해 왔다)', '경험', '경험', '경험', '경험'], 4)
S.append(Q('밑줄 친 현재완료의 용법이 나머지 넷과 <u>다른</u> 것은?', o, a, 'never · ever · twice · before = 경험 / always · for · since = 계속', n, '함께 쓰인 부사로 용법 판단', g=G))
o, n, a = place(['과거의 작은 행동이 큰 결과를 낳을 수 있다.', '공룡은 생각보다 겁이 많다.', '여행 가이드는 늘 옳다.', '시간 여행은 누구나 쉽게 할 수 있다.', '실수는 금방 잊히기 마련이다.'],
                ['✔ 나비 한 마리 → 바뀐 현재', '글에 없음', '글의 요지 아님', '글에 없음', '반대'], 3)
S.append(Q('Time Travel 이야기가 주는 교훈으로 가장 알맞은 것은?', o, a, 'A little change here can cause something unthinkable in the future.', n, '❷ 경고 = 주제', g=G))
# [15~16] 외부지문
gy = ['Goyang International Flower Festival is held every spring at Ilsan Lake Park.', 'Many people visit the festival to see beautiful flowers from many countries.', 'Visitors can also enjoy flower shows, concerts, and fun activities.', 'The festival is colorful and popular with people of all ages.', 'It is wonderful to see flowers from around the world.']
chk(*gy)
G = dict(head='[15~16] 다음 글을 읽고 물음에 답하시오.', parts=[('', ' '.join(gy).replace('popular with people of all ages', '<u>popular with people of all ages</u>'))])
o, n, a = place(['Enjoy Flowers from Around the World in Goyang', 'How to Grow Flowers at Home', 'The History of Ilsan Lake Park', 'Why Concerts Are Popular', 'Flowers That Bloom in Winter'],
                ['✔ 고양에서 세계의 꽃을 즐기는 축제', '글에 없음', '글에 없음', '일부(공연)', '반대 — 봄'], 2)
S.append(Q('윗글의 제목으로 가장 알맞은 것은?', o, a, '세계 여러 나라의 꽃 + 다양한 행사 → 고양 꽃 축제 소개', n, '첫 문장과 마지막 문장', g=G))
o, n, a = place(['나이에 상관없이 많은 사람이 좋아한다', '어른들만 좋아한다', '아이들만 갈 수 있다', '오래된 축제라서 인기가 없다', '나이 든 사람들에게 인기가 없다'],
                ['✔ of all ages = 모든 연령의', '반대', '반대', '반대', '반대'], 1)
S.append(Q('윗글의 밑줄 친 부분의 의미로 알맞은 것은?', o, a, 'popular with people of all ages', n, 'all ages = 모든 나이', g=G))
# [17~20]
S.append(Q('다음 중 어법상 옳은 문장의 개수는?', CNT(1), 3, '(a)(c)(e)(f) 옳음 → 4개', ['', '', '', '✔ 4개', ''], '(b) to 빠짐 → to remember (d) 가주어는 It', cols=5,
           body=GK('(a) It is fun to watch fireworks with friends.', '(b) It is important remember dead people.', "(c) It's exciting to wear fun costumes.", '(d) That is hard to run faster than reindeer.', '(e) It is wonderful to see flowers from around the world.', '(f) It is not easy for me to wake up early.'), g=N0))
o, n, a = place(['Eckels has come back to the present.', 'Eckels has came back to the present.', 'Eckels came back has to the present.', 'Eckels has been come back to the present.', 'Eckels is coming back to the present.'],
                ['✔ 돌아와서 지금 여기 있음 → 현재완료(결과) has come', 'come의 과거분사는 come', '어순 ✘', '수동 ✘', '진행 — 이미 돌아옴과 다름'], 4)
S.append(Q('두 문장을 한 문장으로 바르게 바꾼 것은?', o, a, '과거에 일어나 지금 결과가 남음 = 현재완료', n, 'come-came-come', body=GV('Eckels came back to the present. He is here now.'), g=N0))
o, n, a = place(['I want something cold to drink.', 'I want cold something to drink.', 'I want something to drink cold.', 'I want to drink cold something.', 'I want something drink cold.'], ['✔ -thing + 형용사 + to부정사', '형용사가 앞 ✘', '어순 ✘', '어순 ✘', 'to 빠짐'], 2)
S.append(Q('우리말과 같도록 바르게 영작한 것은?', o, a, 'something + cold + to drink', n, '-thing 뒤에 형용사, 그 뒤에 to부정사', body=GV('나는 마실 차가운 것을 원한다.'), g=N0))
o, n, a = place(['A: Which do you like better, the T-shirt or the cap?|B: Yes, I like it.', 'A: Which do you like more, face painting or VR games?|B: I like face painting more.', 'A: Which of the two do you like better?|B: I like tteokbokki much better.', 'A: Why do you like the yellow flowers more?|B: Well, yellow is my favorite color.', 'A: Which do you like more, riding bikes or going for a boat ride?|B: Going for a boat ride.'],
                ['✔ 선택 의문문(A or B)에 Yes ✘', '자연스러움', '자연스러움', '자연스러움', '자연스러움'], 0)
S.append(Q('다음 중 두 사람의 대화가 <u>어색한</u> 것은?', o, a, 'Which ~, A or B? → 둘 중 하나로 답함', n, '선택 의문문에는 Yes/No ✘', table='qa', g=N0))

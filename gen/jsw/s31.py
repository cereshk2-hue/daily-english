# 심학중1 족보 바탕 기말 예상 1회 — 천재(소영순) 4·5·6과, 20문항 × 5점
from common import *
S = []
N0 = dict(head='', parts=[])
# [1] 4과 대화 2 순서
chk("Hello. Are you ready to order?", "Sure. Orange juice, please.", "Would you like a drink?", "Yes, I'll have a kebab.")
G = dict(head='[1] 주어진 말에 이어질 대화의 순서로 가장 알맞은 것은?', parts=[('', '<p class="dl"><b>M</b> Hello. Are you ready to order?</p>' + SEQ(['(A) Sure. Orange juice, please.', '(B) Would you like a drink?', "(C) Yes, I'll have a kebab."]))])
o, n, a = place(['(C)-(B)-(A)', '(B)-(C)-(A)', '(A)-(B)-(C)', '(C)-(A)-(B)', '(B)-(A)-(C)'],
                ['✔ 주문할래요? → 케밥이요(C) → 음료는요?(B) → 오렌지 주스요(A)', '(B) 음료 권유가 주문 대답(C)보다 먼저 ✘', '(A)로 시작 ✘', '(A) 대답이 질문(B)보다 먼저 ✘', '(B)로 시작 ✘'], 0)
S.append(Q('', o, a, '질문(Are you ready to order?) → 대답(C) → 권유(Would you like ~?) → 수락(A)', n, 'Would you like ~? ↔ Sure. / Yes, please.', cols=5, g=G))
o, n, a = place(["A: Would you like some ice cream?|B: No, thanks. Strawberry ice cream, please.", "A: What's the matter?|B: I'm worried about my dog.", "A: I'm interested in upcycling.|B: Then visit our website.",
                 "A: I want to become an app designer. What should I do?|B: You should learn programming.", "A: I broke a flower pot. I'm sorry.|B: Oh, don't worry. It's okay."],
                ['✔ 거절(No, thanks) 뒤에 주문 → 모순', '걱정 묻기 → 걱정 말하기', '관심 → 조언', '조언 구하기 → 조언(should)', '사과 → 위로'], 4)
S.append(Q('다음 중 두 사람의 대화가 <u>어색한</u> 것은?', o, a, 'Would you like ~? → Yes, please. / No, thanks. 중 하나', n, '4과 권유 · 5과 걱정·위로 · 6과 관심·조언 표현', table='qa', g=N0))
G = dict(head='[3] 다음 대화의 내용과 일치하는 것은?', parts=[('', DLG(D3, 'k5b', '농구', '클립'))])
o, n, a = place(['보민은 내일 농구 경기 때문에 긴장하고 있다.', '에릭은 연습을 거의 하지 않았다고 말한다.', '보민은 지난 경기에서 공을 한 번 놓쳤다.', '에릭은 실수에서 배울 수 없다고 말한다.', '보민은 대화가 끝날 때까지 기분이 나아지지 않았다.'],
                ['✔ I\'m too nervous about tomorrow\'s basketball game', '반대 — we practiced a lot', '여러 번(many times)', '반대 — We all learn from our mistakes.', '반대 — I feel better now.'], 2)
S.append(Q('', o, a, 'nervous about tomorrow\'s basketball game', n, '횟수(many times)·연습·마지막 기분', g=G))
G = dict(head='[4] 다음 대화를 읽고 답할 수 <u>없는</u> 질문은?', parts=[('', DLG(D3, 'k6b', '자연 다큐', '클립'))])
o, n, a = place(['What time does the speech start?', 'What is the movie about?', 'What is Amy interested in?', 'Where is Linda Han giving a speech?', 'What should Amy do?'],
                ['✔ 답할 수 없음 — 시간은 없음', '사막의 야생동물', '자연에 관한 영화 만들기', '대강당(main hall)', '영화감독에게 배우기(learn from movie directors)'], 3)
S.append(Q('', o, a, '내용·관심·장소·조언은 나오고, 시각은 없음', n, '질문마다 근거 찾기', g=G))
# [5~8] 4과 본문
g1 = ['We went to Damyang and visited Jungnogwon, a famous bamboo garden.', 'After we looked around, we ate two local dishes, daetongbap and tteokgalbi.', 'Daetongbap is rice in a bamboo bowl.', 'I loved its unique bamboo smell.', 'Tteokgalbi, a Korean beef dish, was soft and sweet.']
g2 = ['Near the sea, we found a local restaurant and ate chungmugimbap.', "It wasn't like other types of gimbap.", 'Kimchi and spicy squid were on the side.', 'It was spicy but really delicious.', 'Chungmu is an old name for Tongyeong.', 'Long ago, fishermen in this town started to eat chungmugimbap because it did not go bad quickly.']
g3 = ['Jeju-do is a beautiful island in Korea.', 'We went there on a very hot day, and we became tired.', 'However, we got our energy back thanks to dombegogi.', 'First, it was pork on a cutting board, not on a plate.', 'Second, the meat was so soft!', 'I had it with a special fish sauce, and the sauce was great, too.', "It means a cutting board in Jeju's language."]
chk(*g1, *g2, *g3, 'We enjoyed walking in the garden.', 'We visited Tongyeong and went up the mountain by cable car.', 'Seeing the blue ocean and the green islands was fantastic!', 'There was only rice inside the seaweed.', 'It surprised me in two ways.', 'Later, I learned about the meaning of dombe.', 'During the summer vacation, William traveled around Korea with his family.')
G = dict(head='[5~8] 다음 글을 읽고 물음에 답하시오.', parts=[('', 'During the summer vacation, William traveled around Korea with his family. This is his food diary.'),
    ('July 25', g1[0] + ' We enjoyed ' + U('ⓐ', 'walk') + ' in the garden. ' + ' '.join(g1[1:])),
    ('July 30', 'We visited Tongyeong and ' + U('ⓑ', 'went up') + ' the mountain by cable car. ' + U('ⓒ', 'Seeing') + ' the blue ocean and the green islands was fantastic! ' + g2[0] + ' ' + g2[1] + ' There ' + U('ⓓ', 'was') + ' only rice inside the seaweed. ' + g2[2] + ' ' + g2[3] + ' ' + g2[4] + ' Long ago, fishermen in this town ' + U('ⓔ', 'started to eat') + ' chungmugimbap because it did not go bad quickly.'),
    ('August 2', g3[0] + ' ( ① ) ' + g3[1] + ' ( ② ) ' + g3[2] + ' ( ③ ) ' + g3[3] + ' ( ④ ) ' + g3[4] + ' ( ⑤ ) ' + g3[5] + ' Later, I learned about the meaning of dombe. ' + g3[6])])
S.append(Q('윗글의 밑줄 친 ⓐ~ⓔ 중 어법상 <u>틀린</u> 것은?', ['ⓐ', 'ⓑ', 'ⓒ', 'ⓓ', 'ⓔ'], 0, 'enjoy + 동명사 → walking', ['✔ 틀림 → walking', '과거 went ✔', '동명사 주어 ✔', 'There was + 단수(rice) ✔', 'start to + 동사원형 ✔'], 'enjoy·finish·mind + -ing', cols=5, g=G))
o, n, a = place(['dombegogi — 접시에 담겨 나오는 돼지고기', 'daetongbap — 대나무 그릇에 담긴 밥', 'tteokgalbi — 부드럽고 달콤한 소고기 요리', 'chungmugimbap — 김 안에 밥만 들어 있다', 'chungmugimbap — 쉽게 상하지 않아 어부들이 먹기 시작했다'],
                ['✔ 틀림 — 도마 위(on a cutting board, not on a plate)', '맞음', '맞음', '맞음', '맞음'], 1)
S.append(Q('윗글의 음식과 설명의 연결이 바르지 <u>않은</u> 것은?', o, a, 'it was pork on a cutting board, not on a plate', n, '음식 넷 + 특징 = 단골', g=G))
S.append(Q('August 2 일기의 흐름으로 보아, 다음 문장이 들어갈 위치로 가장 알맞은 곳은?', list(C), 2, '돔베고기 덕분에 힘이 남 → 두 가지로 놀람 → First, … Second, …', ['', '', '✔ First/Second 바로 앞', '', ''], 'in two ways → First / Second', body=GV('It surprised me in two ways.'), cols=5, g=G))
S.append(Q('윗글의 내용과 일치하는 것의 개수는?', CNT(1), 3, '(a)(b)(d)(f) → 4개', ['', '', '', '✔ 4개', ''], '(c) 케이블카(cable car) (e) 아주 더운 날', cols=5,
           body=GK('(a) 윌리엄은 여름 방학에 가족과 함께 여행했다.', '(b) 죽녹원은 유명한 대나무 정원이다.', '(c) 통영에서는 배를 타고 산에 올랐다.', '(d) 충무는 통영의 옛 이름이다.', '(e) 제주도에 간 날은 날씨가 추웠다.', '(f) 돔베는 제주 말로 도마라는 뜻이다.'), g=G))
# [9~12] 5과 본문
e1 = ['El and Jo were the smallest students in the class.', 'They were always together.', 'However, in the spring, something was DIFFERENT.', 'El felt smaller every day.']
chk(*e1, 'Jo grew TALLER!', 'Jo was taller than El, so Jo could water the plants alone.', '"I feel just like you, little plant," said El.', 'It had the smallest plant with no flowers.', 'El took the last pot.', 'There were flowers on the aster ... and El grew TALLER, TOO!', 'El smiled.')
G = dict(head='[9~11] 다음 글을 읽고 물음에 답하시오.', parts=[('', ' '.join(e1[:3]) + ' Jo was <span class="blank"></span> El, so Jo could water the plants alone. ' + e1[3]),
    ('', '… El took the last pot. It had the smallest plant with no flowers. <u>"I feel just like you, little plant,"</u> said El. …'), ('', '… There were flowers on the aster ... and El grew TALLER, TOO!')])
o, n, a = place(['taller than', 'shorter than', 'as small as', 'the tallest', 'smaller than'], ['✔ Jo grew TALLER → 엘보다 커서 혼자 물을 줌', '반대', '같으면 혼자 못 줌', '최상급 + 엘 ✘', '반대'], 4)
S.append(Q('빈칸에 들어갈 말로 가장 알맞은 것은?', o, a, '키가 커서(taller) 혼자(alone) 물을 줄 수 있음', n, '비교급 + than', cols=5, g=G))
o, n, a = place(['그 식물처럼 자신도 작고 보잘것없다고 느낀다.', '그 식물이 다른 꽃보다 아름답다고 생각한다.', '그 식물을 친구에게 주고 싶다.', '그 식물을 키우기 싫다.', '자신이 반에서 가장 키가 크다고 느낀다.'],
                ['✔ 가장 작고 꽃 없는 식물 ↔ 반에서 가장 작은 엘', '반대', '글에 없음', '글에 없음 — 정성껏 키움', '반대'], 0)
S.append(Q('밑줄 친 말에 담긴 엘의 마음으로 가장 알맞은 것은?', o, a, 'the smallest plant with no flowers = El felt smaller every day', n, '식물과 엘의 공통점(작음)', g=G))
o, n, a = place(['discouraged → happy', 'happy → sad', 'angry → calm', 'excited → bored', 'proud → jealous'], ['✔ 점점 작게 느낌(❶) → 꽃이 피고 키도 큼(❸)', '반대', '', '', ''], 1)
S.append(Q('윗글에 드러난 엘의 심경 변화로 가장 알맞은 것은?', o, a, 'El felt smaller every day → El grew TALLER, TOO!', ['✔ 낙담 → 기쁨', '반대 흐름', '화남 ✘', '지루함 ✘', '질투 ✘'], '처음과 끝 장면 비교', cols=3, g=G))
S.append(Q('다음 중 어법상 옳은 문장의 개수는?', CNT(1), 3, '(a)(c)(d)(f) 옳음 → 4개', ['', '', '', '✔ 4개', ''], '(b) grew taller (e) the smallest', cols=5,
           body=GK('(a) El and Jo were the smallest students in the class.', '(b) Jo grew more tall in the spring.', '(c) It had the smallest plant with no flowers.', '(d) Jo was taller than El.', '(e) El was the most small student.', '(f) The aster was more beautiful than before.'), g=N0))
# [13~16] 6과 본문
na = ['I dive in the water and collect seafood.', "I don't collect too much seafood.", 'This is good for the ocean.', 'I believe that we should care about the ocean.']
eu = ['I often travel on the special ship, Araon.', 'This ship is stronger than other ships.', 'It can break thick ice across the ocean.', 'Thanks to Araon, I can collect seawater samples.', 'The Arctic Ocean has the answers to the climate crisis.', 'I hope that my work can help the Earth.']
chk(*na, *eu, 'I am a haenyeo in Geoje.', 'I am a vet at the wild animal care center in Jirisan.', 'My name is Eun, and I am an Arctic scientist.')
o, n, a = place(['Nari — 해산물을 되도록 많이 채취한다', 'Nari — 바다에 들어가 해산물을 채취한다', 'Jihan — 지리산 야생동물 센터의 수의사다', 'Eun — 북극을 연구하는 과학자다', 'Eun — 쇄빙선 아라온호를 타고 다닌다'],
                ['✔ 틀림 — I don\'t collect too much seafood.', '맞음', '맞음', '맞음', '맞음'], 4)
S.append(Q('다음 글을 읽고, 인물과 하는 일의 연결이 바르지 <u>않은</u> 것을 고르시오.', o, a, "I don't collect too much seafood. This is good for the ocean.", n, '세 직업(해녀·수의사·북극 과학자)',
           body=GV('<b>Nari</b> I am a haenyeo in Geoje. I dive in the water and collect seafood. I don\'t collect too much seafood. This is good for the ocean.', '<b>Jihan</b> I am a vet at the wild animal care center in Jirisan. I take care of sick wild animals in the center and send them back to their homes.', '<b>Eun</b> My name is Eun, and I am an Arctic scientist. I often travel on the special ship, Araon.'), g=N0))
S.append(Q('&lt;보기&gt;의 밑줄 친 that과 쓰임이 같은 것의 개수는?', CNT(1), 1, '접속사 that: (a)(b) → 2개', ['', '✔ 2개', '', '', ''], '(c)(d)(e)(f) 지시형용사·지시대명사(저, 저것, 그것)', cols=5,
           body=GV('&lt;보기&gt; I believe <u>that</u> we should care about the ocean.') + GK('(a) I think <u>that</u> protecting wild animals is important.', '(b) I hope <u>that</u> my work can help the Earth.', '(c) <u>That</u> ship is stronger than other ships.', '(d) Look at <u>that</u> bear.', '(e) <u>That</u>\'s a good idea.', '(f) <u>That</u> is my diving suit.'), g=N0))
G = dict(head='[15] 글의 흐름으로 보아, 다음 문장이 들어갈 위치로 가장 알맞은 곳은?', parts=[('Eun', 'My name is Eun, and I am an Arctic scientist. ( ① ) ' + eu[0] + ' ( ② ) ' + eu[1] + ' ( ③ ) ' + eu[3] + ' ( ④ ) ' + eu[4] + ' ( ⑤ ) ' + eu[5])])
S.append(Q('', list(C), 2, '다른 배보다 튼튼함 → 두꺼운 얼음을 깰 수 있음 → 그 덕분에 바닷물 샘플을 모음', ['', '', '✔ stronger 바로 뒤, Thanks to Araon 앞', '', ''], 'It = This ship(Araon)', body=GV('It can break thick ice across the ocean.'), cols=5, g=G))
o, n, a = place(['so — When', 'but — When', 'but — Because', 'or — After', 'but — Before'], ['✔ 관심(원인) → so 결과 / 쓰레기를 볼 때(When) 줍는다', '(A) 대조 ✘', '(A) 대조 ✘', '둘 다 ✘', '둘 다 ✘'], 4)
S.append(Q('빈칸 (A), (B)에 들어갈 말이 바르게 짝지어진 것은?', o, a, '등위접속사 so(그래서) · 종속접속사 when(~할 때)', n, '6과: 등위(and·but·or·so) · 종속(when·because·after·that)',
           body=GV("• I'm interested in forests, <b>(A)</b> ______ I became a forest ranger.", '• <b>(B)</b> ______ I see trash in the water, I pick it up.'), g=N0))
# [17~20]
o, n, a = place(['Walking in the garden is fun.', 'I enjoyed walking in the garden.', 'He is walking in the garden.', 'My hobby is diving.', 'I finished cleaning my room.'],
                ['✔ 동명사 주어', '목적어', '진행형(동명사 아님)', '보어', '목적어'], 0)
S.append(Q('밑줄 친 동명사와 쓰임이 같은 것은? <span class="s">(&lt;보기&gt; <u>Seeing</u> the blue ocean was fantastic!)</span>', o, a, '문장 맨 앞 -ing + 동사 = 동명사 주어', n, '주어·목적어·보어 자리 구별, be + -ing는 진행형', g=N0))
o, n, a = place(['We goed to Damyang.', 'We visited Tongyeong.', 'I ate rice noodle soup.', "Jo came to El's house.", 'El took the last pot.'], ['✔ go → went(불규칙)', '맞음', '맞음', '맞음', '맞음'], 1)
S.append(Q('다음 중 어법상 <u>틀린</u> 것은?', o, a, 'go - went - gone', n, '불규칙 과거형: went · ate · came · took', g=N0))
o, n, a = place(['tide: a kind of fish', 'haenyeo: a woman who dives into the sea to collect seafood', 'vet: a doctor for animals', 'fisherman: a person who catches fish', 'seaweed: a plant that grows in the sea'],
                ['✔ 틀림 — 조수(밀물·썰물)', '맞음', '맞음', '맞음', '맞음'], 3)
S.append(Q('다음 중 영영풀이가 바르지 <u>않은</u> 것은?', o, a, 'tide = 조수(바닷물의 높낮이)', n, '6과 본문 어휘', g=N0))
G = dict(head='[20] 다음 대화의 빈칸에 들어갈 말로 가장 알맞은 것은?', parts=[('', DLS(('M', 'Welcome. Do you want to try our app, Eco Friends?'), ('!M', 'Thanks.'), ('G', 'I want to become an app designer. What should I do?'), ('!M', '<span class="blank"></span>')))])
o, n, a = place(['You should collect new ideas and learn programming.', "You shouldn't learn programming.", "I'm interested in apps, too.", "I don't want to be a designer.", 'That sounds bad.'], ['✔ 조언 구하기(What should I do?) → 조언(You should ~)', '조언이 반대', '조언이 아님', '흐름 ✘', '흐름 ✘'], 2)
S.append(Q('', o, a, 'What should I do? → You should ~', n, '6과 조언 표현', g=G))

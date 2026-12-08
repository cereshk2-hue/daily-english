# 12/8 중산중2 기말 적중예상 3회 — 1학기 2차 기출 모양(번호별 유형·배점 = 1·2회와 같음), 1·2회와 다른 대화·지문 부분·선지
from spec import EX, WR, PTS, C, D, Q, S, U, DLG, P, X
K = []
# [1~2] 7과 대화 1 페이스 페인팅 vs VR
k7a1 = '\n'.join(Q('k7a', 1, 4, True))
assert 'Which do you like more?' in k7a1 and 'I like face painting more.' in k7a1
K.append(dict(src='7과 대화 1', grp='[1~2] 다음을 읽고 물음에 답하시오.', body=DLG(S(k7a1, ('Which do you like more?', 'Which do you like __(A)__?'), ('I like face painting more.', 'I like face painting __(A)__.')).split('\n')),
 stem='대화의 내용과 일치하는 것은?', en=False, ans=3,
 opts=['소녀는 VR 게임을 페이스 페인팅보다 더 좋아한다.', '소년은 페이스 페인팅을 하고 싶어 한다.', '소년은 얼굴을 씻는 것을 좋아한다.', '두 사람은 결국 함께 VR 게임을 하러 간다.', '소녀는 VR 게임을 절대 하지 않겠다고 말한다.'],
 ex=X("Playing VR games is OK, too. Let's go play VR games together.", ["✘ 소녀는 페이스 페인팅을 더 좋아함", "✘ 소년은 VR 게임을 원함", "✘ I don't want to wash my face again.", "✔ 함께 VR 게임", "✘ VR도 괜찮다(OK, too)"], "누가 무엇을 원하는지 · 결국 무엇을 하는지")))
K.append(dict(src='7과 대화 1', stem='윗글의 빈칸 (A)에 공통으로 들어갈 말로 가장 적절한 것은?', body='', en=True, ans=0, opts=['more', 'most', 'many', 'much', 'very'], short=True,
 ex=X("Which do you like more? / I like face painting more. = 둘 중 어느 것을 더 좋아하니?", ["✔ 비교 more", "✘ 최상급 — 둘 비교엔 ✘", "✘", "✘ much는 more를 꾸밀 때(much more)", "✘"], "Which do you like more(better), A or B?")))
K.append(dict(src='6·7과 대화 표현', stem='짝지어진 대화 중 가장 자연스럽지 <u>않은</u> 것은?', body='', en=True, ans=4,
 opts=['A: What kinds of soft drinks do you usually have?<br>B: I usually drink apple soda.', 'A: Which do you like better, the red flowers or the yellow ones?<br>B: I like the yellow flowers better.', "A: I'm looking for a gift for my grandmother.<br>B: How about this bag?", "A: Can you recommend a good sci-fi novel?<br>B: How about The Time Machine?", "A: Which of the two do you like better?<br>B: Yes, I like them very much."],
 ex=X("Which ~? (둘 중 어느 것) → 하나를 골라 답해야 함, Yes/No ✘", ["✔ 종류 → 종류", "✔ 선택 → 하나 고름", "✔ 선물 추천", "✔ 추천 요청 → How about ~?", "✘ 선택 의문문에 Yes"], "의문사 의문문·선택 의문문에는 Yes/No로 답하지 않음")))
K.append(dict(src='7·8과 문법', stem='어법상 옳은 것은?', body='', en=True, ans=1,
 opts=['They call it as the Midsummer festival.', "It's fun to watch the parade with friends.", 'I have met him two days ago.', 'Is it possible run faster than reindeer?', 'He has already eat dinner.'],
 ex=X("가주어 It + is + 형용사 + to부정사", ["✘ call A B (as ✘)", "✔", "✘ two days ago + 현재완료 ✘ → I met", "✘ to run", "✘ has already eaten"], "가주어 · call A B · 현재완료와 과거 시점")))
K.append(dict(src='8과 문법 · 현재완료', stem='밑줄 친 부분의 쓰임이 문맥상 옳은 것은?', body='', en=True, ans=2,
 opts=["I <u>have never been</u> to Mexico, so I know the city well.", 'She <u>has gone</u> to Sweden, so she is here now.', 'We <u>have just arrived</u> at the station, so we are tired.', "I <u>have lost</u> my umbrella, so I can use it now.", 'He <u>has already read</u> the book, so he wants to read it first.'],
 ex=X("막 도착함 → 그래서 피곤함 (완료와 그 결과가 자연스러움)", ["✘ 가 본 적 없는데 잘 앎 — 모순", "✘ 가 버려서 여기 없음 — 모순", "✔", "✘ 잃어버려서 쓸 수 없음 — 모순", "✘ 이미 읽었는데 먼저 읽고 싶다 — 모순"], "현재완료 뜻(경험·결과·완료)과 뒤 결과가 맞는지")))
# [6~8] 8과 본문 ❻
p6 = Q('d4', 25, 40)
assert p6[0] == 'The machine stopped.' and p6[-1].startswith('In the mud')
b6 = S(' '.join(p6), ('Eckels was confused.', 'Eckels was __(A)__.'), ('"Is everything okay here?" asked Travis.', '"Is everything okay here?" asked ' + U('ⓐ', 'Travis') + '.'),
       ('Everything looked the same, except', 'Everything looked the same, except'), ('Then, he saw the TV.', 'Then, ' + U('ⓑ', 'he') + ' saw the TV.'), ('but it was not Mr. Keith.', 'but ' + U('ⓒ', 'it') + ' was not Mr. Keith.'),
       ('He sat down and looked closely at the mud on his shoes.', 'He sat down and looked closely at the mud on ' + U('ⓓ', 'his') + ' shoes.'), ('"It\'s all because of this little thing?"', '"It\'s all because of ' + U('ⓔ', 'this little thing') + '?"'))
K.append(dict(src='8과 본문 ❻', grp='[6~8] 다음을 읽고 물음에 답하시오.', body=P(b6), stem='윗글의 빈칸 (A)에 들어갈 말로 가장 적절한 것은?', en=True, ans=4,
 opts=['relieved', 'proud', 'bored', 'excited', 'confused'],
 ex=X("간판 철자가 이상함 → 혼란스러움, 뒤에 He got more confused.", ["✘ 안도 ✘", "✘", "✘", "✘", "✔ more confused의 more가 단서"], "뒤 문장 He got more confused.")))
K.append(dict(src='8과 본문 ❻', stem='윗글의 밑줄 친 ⓐ~ⓔ가 지칭하는 것으로 옳지 <u>않은</u> 것은?', body='', en=True, ans=2,
 opts=['ⓐ: Travis', 'ⓑ: Eckels', 'ⓒ: the TV', "ⓓ: Eckels's", 'ⓔ: the small dead butterfly'],
 ex=X("ⓒ it = 뉴스에 나온 새 대통령(the new president) — TV ✘", ["ⓐ Travis ✔", "ⓑ he = Eckels ✔", "ⓒ ✘ it = the new president", "ⓓ his = Eckels의 ✔", "ⓔ 작은 것 = 죽은 나비 ✔"], "it은 바로 앞 명사(the new president)")))
K.append(dict(src='8과 본문 ❻', stem='윗글에서 답을 찾을 수 <u>없는</u> 질문은?', body='', en=True, ans=0,
 opts=['Who was the new president?', 'What did Mr. Parker say to the travelers?', 'What was different on the wall?', 'Where did Eckels find the butterfly?', 'How did Eckels feel at the end?'],
 ex=X("새 대통령이 누구인지(이름)는 나오지 않음 — 키스 씨가 아니라는 것만", ["✔ 답할 수 없음", "Fine. Welcome home!", "벽의 간판(철자)", "오른쪽 신발 진흙 속", "shocked"], "질문마다 근거 문장 찾기")))
# [9~10] 7과 본문 ❷❸
b910 = S(' '.join(Q('d1', 11, 16) + Q('d2', 2, 7)), ('so the people there especially welcome summer.', '__(A)__ the people there especially welcome summer.'),
         ('Because the sun hardly sets', '__(B)__ the sun hardly sets'), ('To welcome dead people, Mexicans', '__(C)__ welcome dead people, Mexicans'))
K.append(dict(src='7과 본문 ❷❸', grp='[9~10] 다음을 읽고 물음에 답하시오.', body=P(b910), stem='윗글의 내용과 일치하지 <u>않는</u> 것은?', en=True, ans=3,
 opts=['Winter in Sweden is long and dark.', 'The Midsummer festival ends on a Sunday.', 'People dance around a tall pole during the Midsummer festival.', 'Mexicans hold the Day of the Dead festival for a whole week.', 'Some Mexicans set up altars in their homes.'],
 ex=X("Mexicans hold a festival on November 1 and 2. → 이틀", ["일치", "일치 — ends on the Sunday", "일치", "✔ 불일치 — 11월 1·2일", "일치"], "날짜·기간 바꿔치기")))
K.append(dict(src='7과 본문 ❷❸', stem='윗글의 빈칸 (A)~(C)에 들어갈 표현으로 옳은 것은?', body='', en=True, ans=0,
 opts=['so ····· Because ····· To', 'because ····· Because ····· To', 'so ····· Although ····· For', 'but ····· Because ····· To', 'so ····· So ····· For'],
 ex=X("(A) 원인 → 결과 so (B) 해가 거의 지지 않기 때문에 → Because (C) 맞이하기 위해 → To", ["✔", "(A) because ✘ — 뒤가 결과", "(B)(C) ✘", "(A) but ✘", "(B)(C) ✘"], "so(결과) · because(이유) · to(목적)")))
K.append(dict(src='7·8과 어휘', stem='동사와 그 명사형의 연결이 옳지 <u>않은</u> 것은?', body='', en=True, ans=3,
 opts=['participate - participation', 'appear - appearance', 'travel - traveler', 'symbolize - symbolment', 'act - action'],
 ex=X("symbolize의 명사형 = symbol", ["✔", "✔", "✔ (사람 명사)", "✘ symbolment라는 말은 없음 → symbol", "✔"], "-tion · -ance · -er 명사형")))
# [12~14] 7과 본문 ❶❹
b1214 = S(' '.join(Q('d1', 2, 8) + Q('d2', 10, 16)), ('You can find hundreds of them all over the city.', 'You can find ' + U('ⓐ', 'hundreds of') + ' __(A)__ all over the city.'),
          ('Burning them symbolizes', U('ⓑ', 'Burning them symbolizes')), ('hold the Fur Rondy festival', U('ⓒ', 'hold') + ' the Fur Rondy festival'),
          ('try to run faster than reindeer', U('ⓓ', 'try to run faster') + ' than reindeer'), ("Not really, but it doesn't matter.", "Not really, but " + U('ⓔ', "it doesn't matter") + "."))
K.append(dict(src='7과 본문 ❶❹', grp='[12~14] 다음을 읽고 물음에 답하시오.', body=P(b1214), stem='윗글의 빈칸 (A)에 들어갈 말로 옳은 것은?', en=True, ans=1, opts=['it', 'them', 'its', 'they', 'that'], short=True,
 ex=X("find의 목적어 + 앞의 fallas(복수) → them", ["✘ 단수", "✔ hundreds of them", "✘", "✘ 주격", "✘"], "가리키는 말의 수(복수)와 자리(목적어)")))
K.append(dict(src='7과 본문 ❶❹', stem='윗글의 밑줄 친 ⓐ~ⓔ의 우리말 해석으로 옳은 것은?', body='', en=False, ans=4,
 opts=['ⓐ: 수십 개의', 'ⓑ: 그것들을 태우는 것은 거절한다', 'ⓒ: 붙잡다', 'ⓓ: 더 빨리 달리지 않으려고 하다', 'ⓔ: 그것은 상관없다'],
 ex=X("it doesn't matter = 그것은 중요하지 않다(상관없다)", ["ⓐ 수백 개의(hundreds of)", "ⓑ 상징한다(symbolize)", "ⓒ (축제를) 열다", "ⓓ 더 빨리 달리려고 하다", "ⓔ ✔"], "matter(중요하다) · symbolize · hold a festival")))
K.append(dict(src='7과 본문 ❶❹', stem='윗글의 내용과 일치하는 것은?', body='', en=False, ans=2,
 opts=['Fallas 축제는 일주일 넘게 열린다.', 'Fallas는 축제 첫날에 불태워진다.', 'Fur Rondy 축제는 세계에서 가장 큰 겨울 축제 중 하나다.', '순록 달리기 참가자들은 운동복만 입어야 한다.', '참가자들은 실제로 순록보다 빨리 달린다.'],
 ex=X("one of the biggest winter festivals in the world", ["✘ 3월 15~19일(5일)", "✘ 마지막 날", "✔", "✘ 재미있는 의상(fun costumes)", "✘ Not really"], "날짜·순서·의상")))
K.append(dict(src='7·8과 문법', stem='어법상 옳은 것은?', body='', en=True, ans=4,
 opts=['She has lived in Mexico since ten years.', 'I want to buy new something.', 'When have you met Travis?', 'People who participates in the race wear costumes.', 'It is important for us to remember them.'],
 ex=X("가주어 It + for 의미상 주어 + to부정사", ["✘ since + 기간 ✘ → for ten years", "✘ something new", "✘ When + 현재완료 ✘", "✘ People(복수) → participate", "✔"], "since/for · -thing + 형용사 · 관계대명사 수 일치")))
gy = Q('exgy', 2, 6)
K.append(dict(src='외부지문 · 고양국제꽃박람회', body=P(S(' '.join(gy), ('popular with people of all ages', '__________'))), stem='다음 빈칸에 들어갈 표현으로 가장 적절한 것은?', en=True, ans=0,
 opts=['popular with people of all ages', 'only for children', 'held every winter', 'closed to visitors', 'boring for most people'],
 ex=X("colorful and ________ → 앞뒤가 긍정(아름다운 꽃·공연·체험) → 모든 연령에 인기", ["✔", "✘ 글에 없음", "✘ 봄(spring)", "✘ 반대", "✘ 반대"], "and 앞(colorful)과 같은 긍정 흐름")))
# [17~18] 7과 Review 2 선물
rv = Q('k7b', 23, 27, True)
assert any('looking for a gift' in x for x in rv)
K.append(dict(src='7과 대화 Review', grp='[17~18] 다음을 읽고 물음에 답하시오.', body=DLG(['B: I\'m looking for a gift for my grandmother.', '(A) B: Really? Then, I\'ll take it.', '(B) W: How about this bag?', "(C) W: Not at all. It's big ⓐ_____ very light. It's perfect ⓑ_____ older women.", "(D) B: It's too big. I think it'll be heavy, too."]),
 stem='윗글의 (A)~(D)는 소년과 여자의 대화이다. 소년의 첫 번째 말에 이어질 대화 순서로 가장 자연스러운 것은?', en=False, ans=2,
 opts=['(B) - (C) - (D) - (A)', '(D) - (B) - (C) - (A)', '(B) - (D) - (C) - (A)', '(B) - (A) - (D) - (C)', '(C) - (B) - (D) - (A)'],
 ex=X("선물 찾음 → 이 가방 어때요?(B) → 너무 크고 무거울 것 같아요(D) → 전혀요, 크지만 가벼워요(C) → 그럼 살게요(A)", ["✘ (C) Not at all은 (D) 걱정의 대답", "✘ (D) It's too big — 가방(B)이 먼저", "✔", "✘ (A) 사겠다가 너무 이름", "✘ (C)로 시작 ✘"], "Not at all = (무겁지) 전혀 않아요 → (D) 다음")))
K.append(dict(src='7과 대화 Review', stem='윗글의 빈칸 ⓐ, ⓑ에 들어갈 말로 옳은 것은?', body='', en=True, ans=3,
 opts=['and ····· to', 'so ····· for', 'but ····· to', 'but ····· for', 'and ····· for'],
 ex=X("ⓐ 크다 ↔ 가볍다 대조 → but ⓑ perfect for = ~에게 딱 맞는", ["✘", "✘", "ⓑ to ✘", "✔", "ⓐ and ✘ — 대조"], "대조 but · be perfect for")))
K.append(dict(src='6·7·8과 문법', stem='어법상 옳지 <u>않은</u> 것은?', body='', en=True, ans=0,
 opts=["I don't want you leaving the path.", 'Burning them symbolizes saying goodbye to old things.', 'They call this day the Day of the Dead.', 'He was so terrified that he left the path by accident.', 'It is wonderful to see flowers from around the world.'],
 ex=X("want + 목적어 + to부정사 → I don't want you to leave the path.", ["✘ leaving → to leave", "✔ 동명사 주어 + 단수 동사", "✔ call A B", "✔ so ~ that", "✔ 가주어"], "want A to ~")))
K.append(dict(src='6과 대화 1', body='<div class="box">소녀는 평소 공상 과학 소설을 즐겨 읽는다. 소년도 공상 과학 소설을 읽어 보고 싶어서 소녀에게 좋은 책을 골라 달라고 부탁하려 한다.</div>' + DLG(['B: What kinds of books do you usually read?', 'G: I usually read sci-fi novels.', 'B: Then, ______________________________', "G: How about The Time Machine? I think it's the best."]),
 stem='상황을 참고할 때, 빈칸에 들어갈 말로 가장 적절한 것은?', en=True, ans=1,
 opts=['where did you buy the novel?', 'can you recommend a good sci-fi novel for me?', 'why do you like sci-fi novels?', 'how many books do you have?', 'what kinds of movies do you like?'],
 ex=X("추천을 부탁하는 상황 → How about ~?으로 답함", ["✘ 장소", "✔ 추천 요청", "✘ 이유", "✘ 개수", "✘ 영화"], "대답 How about ~?(추천)이 단서")))
EX[3] = K
WR[3] = [
 dict(n='논술형1', pts=3, stem='우리말 해석에 맞는 표현을 &lt;조건&gt;에 맞게 영어로 서술하시오. [3점]', body='<div class="box">I ______________ a dinosaur.<br>나는 공룡을 한 번도 본 적이 없다.</div><div class="cond">&lt;조건&gt; ◦ 3개 단어로 쓸 것 ◦ 반드시 동사 see와 never를 활용할 것</div>',
      blanks=[('', ['have never seen'], False, 3)], model='have never seen', ex=X("현재완료(경험) have never + p.p. (see-saw-seen)", ["I have never seen a dinosaur."], "never는 have와 p.p. 사이")),
 dict(n='논술형2', pts=4, stem='주어진 표현들을 &lt;조건&gt;에 맞게 배열하여 한 문장으로 서술하시오. [4점]', body='<div class="box">dead people / is / it / to / important / remember</div><div class="cond">&lt;조건&gt; ◦ \'죽은 사람들을 기억하는 것은 중요하다.\'라는 의미를 전달할 것</div>',
      blanks=[('', ['It is important to remember dead people'], False, 4)], model='It is important to remember dead people.', ex=X("가주어 It + is + 형용사 + to부정사(진주어)", ["It is important to remember dead people."], "가주어 It")),
 dict(n='논술형3', pts=5, stem='다음 물음에 답하시오. [총 5점]<br>[3-1] 우리말 해석에 맞게 빈칸에 알맞은 말을 3단어로 쓰시오. [2점]<br>[3-2] 우리말 해석에 맞는 표현을 &lt;조건&gt;에 맞게 영어로 서술하시오. [3점]',
      body='<div class="box">[3-1] We ______________ in the jungle.<br>우리는 정글에 막 도착했다.</div><div class="box">[3-2] ____________________________.<br>나는 특별한 무언가를 찾고 있다.</div><div class="cond">&lt;조건&gt; ◦ look for, something, special을 활용할 것 ◦ 현재진행형으로 6단어로 쓸 것(줄임말 없이)</div>',
      blanks=[('3-1', ['have just arrived', "'ve just arrived"], False, 2), ('3-2', ['I am looking for something special', "I'm looking for something special"], False, 3)], model="3-1 have just arrived / 3-2 I am looking for something special.",
      ex=X("3-1 현재완료(완료) have just + p.p. 3-2 something + 형용사", ["We have just arrived in the jungle.", "I am looking for something special."], "just 위치 · -thing + 형용사")),
 dict(n='논술형4', pts=4, stem='주어진 문장을 &lt;조건&gt;에 맞게 같은 의미의 한 문장으로 서술하시오. [4점]', body='<div class="box">To decorate a tall pole with flowers is fun.</div><div class="cond">&lt;조건&gt; ◦ 가주어 It을 활용할 것 ◦ 주어진 문장과 같은 의미를 전달할 것</div>',
      blanks=[('', ['It is fun to decorate a tall pole with flowers'], False, 4)], model='It is fun to decorate a tall pole with flowers.', ex=X("to부정사 주어 → It is fun to ~", ["It is fun to decorate a tall pole with flowers."], "가주어 It · 진주어 to부정사")),
 dict(n='논술형5', pts=4, stem='Valencia 사람들이 축제 마지막 날 fallas를 태우는 것이 상징하는 것을 우리말로 서술하시오. [4점]', body=P(' '.join(Q('d1', 2, 8))),
      blanks=[('', ['낡은 것들과 작별하고 새로운 출발을 맞이하는 것'], True, 4)],
      model='(예) 낡은(지난) 것들에게 작별 인사를 하고 새로운 시작을 맞이하는 것', ex=X("Burning them symbolizes saying goodbye to old things and hello to a new start.", ["채점 기준: ① 낡은 것과 작별 ② 새 출발을 맞이함 — 둘 다 써야 만점"], "symbolize = 상징하다")),
]
from collections import Counter
assert len(EX[3]) == 20 and sum(PTS) == 80 and sum(w['pts'] for w in WR[3]) == 20
for it in EX[3]: assert len(it['opts']) == 5 and len(it['ex'][1]) == 5 and len(set(it['opts'])) == 5, it['stem']
print(3, '회', ''.join(C[i['ans']] for i in EX[3]), dict(Counter(C[i['ans']] for i in EX[3])))

# 12/4 중산중1 2학기 기말 예상문제 2회(족보닷컴 학교별 족보 '중산중 대비' 29문항, 동아 윤정미 7·8과) — 답 입력 OMR + 친절한 해설
# 정답: 족보 [정답](7~10쪽) + 29문항 모두 직접 풀어 대조 → 일치. 6번(③④)의 ⑤ lucky to be selected는 '감정의 원인'으로도 볼 수 있어 논란 소지 — 족보 정답 그대로, 해설에 적음
# 배점: 선택형 24 × 3 = 72 / 서술형 3번 6(3+3) · 7번 4 · 13번 6 · 15번 4 · 29번 8(4+4) = 28 → 100
import itertools
MCP = 3
KEY = {1: 4, 2: 5, 4: 4, 5: 5, 6: [3, 4], 8: [2, 5], 9: 4, 10: [2, 3], 11: 4, 12: 3, 14: 2, 16: 1, 17: 2, 18: 3, 19: 5, 20: [2, 4],
       21: 4, 22: 3, 23: 5, 24: 5, 25: 4, 26: 5, 27: 3, 28: 3}
TYP = {1: '7과 대화 추론', 2: '7과 대화 어휘', 3: '서술형 · 장래 희망·관심 표현', 4: '7과 대화 해석', 5: '7과 본문 어휘', 6: 'to부정사 쓰임(모두)', 7: '서술형 · 전치사',
       8: '7과 본문 일치(모두)', 9: '7과 무관한 문장', 10: '7과 해석(모두)', 11: '배열(5번째)', 12: '7과 함축 의미', 13: '서술형 · 질문에 답하기', 14: '7과 문장 삽입',
       15: '서술형 · 내용 일치(이름)', 16: '8과 대화 주제', 17: '8과 말의 의도', 18: '8과 답할 수 있는 질문', 19: '같은 의미', 20: '같은 의미 아닌 것(2개)',
       21: '8과 영영풀이', 22: '8과 대화 주장', 23: '영영풀이', 24: '자연스러운 대화(모두)', 25: '영영풀이', 26: '8과 대화 어휘', 27: '8과 글의 순서', 28: '비인칭 it 개수',
       29: '서술형 · 어법 고쳐 쓰기'}
DOT = (24, 28)
NAMES = ['지현', '태호', '서연']
NV = []
for p in itertools.permutations(NAMES):
    for sep in (', ', ',', ' ', ' / ', '/', '·'): NV.append(sep.join(p))
W = {
 3: {'blanks': [{'label': '(A)', 'pts': 3, 'ans': ['Do you want to be', 'Do you want to be?'], 'chk': []}, {'label': '(B)', 'pts': 3, 'ans': ['interested in flying'], 'chk': []}],
     'model': '(A) Do you want to be (B) interested in flying'},
 7: {'blanks': [{'label': '', 'pts': 4, 'ans': ['behind'], 'chk': []}], 'model': 'behind'},
 13: {'blanks': [{'label': '', 'pts': 6, 'ans': ['She is an animal wrangler, and she uses hand signals to calm Max.', 'She is an animal wrangler, and she uses hand signals to calm Max',
                                            "She's an animal wrangler, and she uses hand signals to calm Max.", 'She is an animal wrangler and she uses hand signals to calm Max.',
                                            'She is an animal wrangler, and she uses hand signals to calm him.'], 'chk': [], 'review': True}],
      'model': 'She is an animal wrangler, and she uses hand signals to calm Max.'},
 15: {'blanks': [{'label': '이름', 'pts': 4, 'ans': NV, 'chk': [], 'review': True}], 'model': '지현, 태호, 서연'},
 29: {'blanks': [{'label': '(1)', 'pts': 4, 'ans': ['It was getting dark, and it started to rain.', 'It was getting dark, and it started to rain'], 'chk': [], 'review': True},
                 {'label': '(2)', 'pts': 4, 'ans': ['She ate the smallest one and took selfies with a smile.', 'She ate the smallest one and took selfies with a smile'], 'chk': [], 'review': True}],
      'model': '(1) It was getting dark, and it started to rain. (2) She ate the smallest one and took selfies with a smile.'},
}
EX = {
 1: ("Hojin의 동아리 이야기는 대화에 없어요.", ["✘ 컴퓨터 프로그램으로 작곡 → 추론 가능", "✘ You're very good. → 재능 있다고 생각", "✘ What's this music? → 듣고 있음", "✔ 작곡 동아리 → 근거 없음", "✘ 프로그램으로 작곡 → 다룰 줄 앎"], "추론 = 대화에 근거가 있는 것만"),
 2: ("작곡가가 되고 싶냐는 말에 Yes 해 놓고 '관심 없다(not interested)'는 어색 → really interested", ["✘ awesome 멋진", "✘ writing 쓰는 중", "✘ good 잘하는", "✘ songwriter 작곡가", "✔ not interested ✘"], "Yes 뒤에는 긍정 내용"),
 3: ("(A) 되고 싶니? = Do you want to be (5단어) / (B) 조종하는 것에 관심 = interested in flying (3단어)", ["(A) Do you want to be", "(B) interested in + 동명사 flying"], "want to be ~ · interested in -ing"),
 4: ("I want to be an airplane engineer. = 엔지니어가 되고 싶다 (일하는 중 ✘)", ["✘ 한번 해 볼까?", "✘ 재미있어 보인다", "✘ 만드는 것에 관심", "✔ '일하는 중이야' ✘ → 되고 싶어", "✘ 언젠가 만들고 싶어"], "want to be = ~가 되고 싶다"),
 5: ("⑤ 빈칸 capture(포착하다)는 주어진 글에 없어요.", ["✘ location (manager)", "✘ friendship", "✘ find", "✘ director", "✔ capture → 글에 없음"], "빈칸 단어를 먼저 정하고 글에서 찾기"),
 6: ("<보기> = 목적(~하기 위해) + 판단의 근거(~하다니). ③ difficult to finish(형용사 수식), ④ to see(결과)가 달라요.", ["✘ 목적 + 판단 근거 (같음)", "✘ 목적 + 판단 근거 (같음)", "✔ 둘째 문장이 형용사 수식", "✔ 둘째 문장이 결과", "✘ 족보 정답상 같음 (lucky to be ~는 감정의 원인으로도 볼 수 있어 헷갈리면 선생님께)"], "목적 / 판단의 근거 / 결과 / 형용사 수식 구별"),
 7: ("the people behind the movie = 영화 뒤에서(제작에 참여한) 사람들 → behind", ["전치사 한 단어: behind"], "behind ~ 뒤에서"),
 8: ("② 오래 훈련하고 돌봄 → 이 영화 전부터 함께 일함 ⑤ 드론으로 행복한 순간을 담으려 함", ["✘ 크게 말한다 → 수신호", "✔ 오랫동안 훈련·돌봄", "✘ 사람이 많으면 흥분함", "✘ Today → 오늘 촬영", "✔ 행복한 순간을 담기 위해"], "일치 모두 고르기 → 하나씩 근거 확인"),
 9: ("비행기 타기·장래 희망 대화에 '싼 비행기표 사는 법'은 관계없어요.", ["✘", "✘", "✘", "✔ 무관", "✘"], "대화 주제와 다른 문장 찾기"),
 10: ("② capture = 포착하다(만들다 ✘) ③ be going to = ~할 예정이다(사용하러 가는 중 ✘)", ["✘ 책임지고 있다 맞음", "✔ 만들기 위해 ✘ → 담기 위해", "✔ 사용하러 가고 있다 ✘ → 사용할 것이다", "✘ 너무 흥분할 때가 있다 맞음", "✘ 주변에 사람이 많을 때 맞음"], "be going to + 동사원형 = 미래"),
 11: ("Max(1) gets(2) too(3) excited(4) when(5) a lot of people are around.", ["✘ a", "✘ are", "✘ too = 3번째", "✔ when = 5번째", "✘ excited = 4번째"], "get + 형용사 · when + 주어 + 동사"),
 12: ("이야기 구성 능력이 중요해서 책을 많이 읽음 → ③", ["✘ 음향 효과는 Chris", "✘ 뉴스 기사 ✘", "✔ 이야기하는 능력을 키우려고", "✘ 장소 찾기는 Anna", "✘ 만화책 ✘"], "Storytelling skills ~, so I read a lot."),
 13: ("직업 = animal wrangler, 하는 일 = hand signals로 진정", ["She is an animal wrangler, and she uses hand signals to calm Max."], "질문 두 가지에 모두 답하기"),
 14: ("So(그래서) → 앞에 원인(사람이 많으면 흥분함)이 있어야 해요.", ["✘", "✔ 흥분한다는 문장 바로 뒤", "✘", "✘", "✘"], "So 앞 = 원인, 뒤 = 해결"),
 15: ("맞게 말한 사람: 지현(진정·훈련) · 태호(해변이 완벽한 장소) · 서연(드론 촬영)", ["민수 ✘ 파도 소리는 Chris", "수진 ✘ 편집은 Emma", "현우 ✘ 사진 이용은 없음"], "사람마다 하는 일 구별"),
 16: ("휴대폰이 고장 나 새 모델을 보며 고르는 대화", ["✔ 새 휴대폰 고르기", "✘ 크기 ✘ (무게 이야기)", "✘ 사진 보기 ✘", "✘ 색깔 ✘", "✘ 게임 ✘"], "대화 전체 내용 = 주제"),
 17: ("What do you think about ~? = ~에 대해 어떻게 생각해?(의견 묻기)", ["✘ 짜다는 건 그 다음 말", "✔ 의견 묻기", "✘", "✘ 먹고 싶은지 ✘", "✘"], "의견 묻기 표현"),
 18: ("G는 꽤 맛있다고 했어요.", ["✘ 평소에 먹는지 ✘", "✘ 좋아하는 파스타 ✘", "✔ pretty good", "✘ 종류 ✘", "✘ 누가 만들었는지 ✘"], "답할 수 있는 질문 = 대화에 답이 있는 것"),
 19: ("Sumi가 보냄 = Jiho가 받음 · suddenly = unexpectedly", ["✘ 맑아서 ✘", "✘ 보낸 사람이 뒤바뀜", "✘ 비가 그친 뒤 ✘", "✘ 받지 않음 ✘", "✔ 같은 뜻"], "주어가 바뀌어도 뜻이 같은지"),
 20: ("같은 뜻이 아닌 것 ②·④", ["✘ 일요일에 닫음 → 같음", "✔ 가게 때문에 닫힘 ✘", "✘ 일요일이라 닫힘 → 같음", "✔ 일요일에 연다 → 반대", "✘ 일요일엔 열지 않음 → 같음"], "because ↔ so 바꿔 쓰기"),
 21: ("④ steal(묻지 않고 가져가다)은 글에 없어요.", ["✘ everyday", "✘ town", "✘ share", "✔ steal → 없음", "✘ bored"], "풀이 → 단어 → 글에서 찾기"),
 22: ("G: 꽤 맛있어, 나는 괜찮아 → 파스타가 그녀에게는 맛있다", ["✘ 소금 더 ✘", "✘ 먹지 말자 ✘", "✔ 맛있다", "✘ 요리를 못한다 ✘", "✘ 다른 요리 ✘"], "G가 한 말만 보기"),
 23: ("forever = 영원히 (짧은 시간 동안 ✘)", ["✘ share 맞음", "✘ bored 맞음", "✘ shocking 맞음", "✘ answer 맞음", "✔ forever ✘"], "영영풀이 반대말 함정"),
 24: ("자연스러운 대화 (b)(c)(d)", ["(a) ✘ 의견을 물었는데 I don't agree(동의 안 해)", "(b) ✔ 보자는 말에 I don't think so", "(c) ✔ Me, too + 이유", "(d) ✔ I agree + 비교", "→ (b)(c)(d) = ⑤"], "agree는 상대가 의견을 말한 뒤에"),
 25: ("answer = 대답 (자물쇠를 여는 열쇠 = key)", ["✘ share 맞음", "✘ bored 맞음", "✘ shocking 맞음", "✔ answer ✘", "✘ permission 맞음"], "영영풀이 다른 단어 함정"),
 26: ("가볍다는 말에 동의하면서 '내 것보다 무겁다'는 어색 → lighter", ["✘ working 작동하는", "✘ think", "✘ light 가벼운", "✘ agree", "✔ heavier ✘ → lighter"], "I agree 뒤에는 같은 내용"),
 27: ("곰들이 나간 사이 도착 → (B) 문을 두드리고 들어감 → (C) 식탁의 죽 세 그릇, 큰 그릇 → (A) 중간·작은 그릇", ["✘", "✘", "✔ (B)-(C)-(A)", "✘", "✘"], "then·Lastly = 순서 단서"),
 28: ("옳은 것 ⓐⓒⓔ = 3개", ["ⓐ ✔ 날씨", "ⓑ ✘ It are → It is", "ⓒ ✔ 시간", "ⓓ ✘ It am → It is", "ⓔ ✔ 거리"], "비인칭 it + is (단수)"),
 29: ("(1) It getting dark → It was getting dark (2) ate smallest one → ate the smallest one", ["(1) It was getting dark, and it started to rain.", "(2) She ate the smallest one and took selfies with a smile."], "진행형 be + -ing · 최상급 앞 the"),
}

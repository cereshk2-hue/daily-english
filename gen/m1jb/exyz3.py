# 12/5 중산중1 2학기 기말 예상문제 3회(족보닷컴 학교별 족보 '중산중 대비' Q_3회, 30문항, 동아 윤정미 5·6·7과) — 답 입력 OMR + 친절한 해설
# 정답: 족보 [정답](8~11쪽) + 30문항 직접 풀어 대조 → 일치. 원본 work_src/m1jb/yz3.pdf
# ⚠ 논란 소지(족보 정답 그대로, 해설에 적음): 11번 ⓔ 'Yuna's offer'를 '도와 달라는 부탁'으로 읽으면 바로 수락(Sure)이라 2개가 됨 / 19번 ⓔ 'good at'을 넣으면 at이 두 번(good at at sewing)
# 배점: 선택형 23 × 3 = 69 / 서술형 4번 3 · 20번 6(3+3) · 24번 5 · 25번 4 · 27번 4 · 29번 5 · 30번 4 = 31 → 100
MCP = 3
KEY = {1: 5, 2: 2, 3: 4, 5: 2, 6: [4, 5], 7: 5, 8: 3, 9: 1, 10: 3, 11: 2, 12: 4, 13: 3, 14: 4, 15: 3, 16: 5, 17: 4, 18: 2, 19: 2,
       21: 2, 22: 2, 23: 4, 26: 3, 28: 5}
TYP = {1: 'There is/are·비교 어법(짝)', 2: '5과 영영풀이', 3: 'There is/are 어법', 4: '서술형 · 영영풀이 단어 찾기', 5: '5과 대화 의도', 6: '5과 대화 불일치(모두)',
       7: '5과 대화 요약', 8: '같은 의미', 9: 'There is/are 네모 어법', 10: '비교급·최상급 설명(몇 명)', 11: '6과 대화 일치 개수', 12: '6과 본문 조언',
       13: '요청 표현 바꿔 쓰기', 14: '6과 본문 요지', 15: '6과 무관한 문장', 16: '6과 본문 추론', 17: '6과 대화 추론', 18: '6과 대화 어법 고치기',
       19: '6과 문맥 어휘 개수', 20: '서술형 · 접속사·글의 순서', 21: '7과 이어질 내용', 22: '7과 빈칸', 23: '7과 무관한 문장', 24: '서술형 · 질문에 답하기',
       25: '서술형 · 조건 영작', 26: '7과 대화 내용', 27: '서술형 · after로 바꿔 쓰기', 28: '7과 함축 의미', 29: '서술형 · 주제문 영작', 30: '서술형 · 시간 부사절 will'}
DOT = ()
W = {
 4: {'blanks': [{'label': '', 'pts': 3, 'ans': ['remember'], 'chk': []}], 'model': 'remember'},
 20: {'blanks': [{'label': '(1)', 'pts': 3, 'ans': ['ⓑ but', 'ⓑ, but', 'ⓑ: but', 'ⓑ-but', 'b but', 'b, but', '(b) but', 'ⓑ but (그러나)'], 'chk': [], 'review': True},
                 {'label': '(2)', 'pts': 3, 'ans': ['(B)-(C)-(A)-(D)', '(B)(C)(A)(D)', 'B-C-A-D', 'BCAD', 'B C A D', '(B) - (C) - (A) - (D)', 'B, C, A, D', '(B), (C), (A), (D)'], 'chk': [], 'review': True}],
      'model': '(1) ⓑ but (2) (B)-(C)-(A)-(D)'},
 24: {'blanks': [{'label': '', 'pts': 5, 'ans': ['She is an animal wrangler, and she uses hand signals to calm Max.', 'She is an animal wrangler, and she uses hand signals to calm Max',
                                            "She's an animal wrangler, and she uses hand signals to calm Max.", 'She is an animal wrangler and she uses hand signals to calm Max.',
                                            'She is an animal wrangler, and she uses hand signals to calm him.', 'She is an animal wrangler. She uses hand signals to calm Max.'], 'chk': [], 'review': True}],
      'model': 'She is an animal wrangler, and she uses hand signals to calm Max.'},
 25: {'blanks': [{'label': '', 'pts': 4, 'ans': ['So, I use hand signals to calm him.', 'So I use hand signals to calm him.', 'So, I use hand signals to calm him', 'So I use hand signals to calm him'], 'chk': [], 'review': True}],
      'model': 'So, I use hand signals to calm him.'},
 27: {'blanks': [{'label': '', 'pts': 4, 'ans': ['To stay healthy, I go to school after I exercise.', 'To stay healthy, I go to school after I exercise'], 'chk': [], 'review': True}],
      'model': 'To stay healthy, I go to school after I exercise.'},
 29: {'blanks': [{'label': '', 'pts': 5, 'ans': ['Each person plays an important role in making this film.', 'Each person plays an important role in making this film'], 'chk': [], 'review': True}],
      'model': 'Each person plays an important role in making this film.'},
 30: {'blanks': [{'label': '', 'pts': 4, 'ans': ['ⓒ, ⓓ, ⓕ', 'ⓒⓓⓕ', 'ⓒ ⓓ ⓕ', 'ⓒ,ⓓ,ⓕ', 'c, d, f', 'cdf', 'c d f', 'c,d,f'], 'chk': [], 'review': True}], 'model': 'ⓒ, ⓓ, ⓕ'},
}
EX = {
 1: ("(c) some cookies(복수) → are (d) big → bigger (e) than이 있으니 비교급 hotter", ["✘ (a)(b) 둘 다 옳음", "✘ (d)도 틀림", "✘ (a)(b) 옳음", "✘ (b) 옳음", "✔ (c)(d)(e)"], "There + be + 뒤 명사 수 · than 앞은 비교급"),
 2: ("an action that the law does not allow = 법이 허락하지 않는 행동 → crime(범죄)", ["✘ criminal 범죄자(사람)", "✔ crime 범죄", "✘ janitor 관리인", "✘ statement 진술", "✘ eyewitness 목격자"], "행동(crime) ↔ 사람(criminal)"),
 3: ("two dogs(복수) → There are", ["✔ juice(셀 수 없음) is", "✔ many children were", "✔ Are there any questions", "✘ There is two dogs → are", "✔ no one was"], "be동사는 뒤 명사에 맞춤"),
 4: ("to keep something in your mind and think of it later = 기억하다 → remember (글: I remember him clearly)", ["remember"], "영영풀이 → 글 속 동사 찾기"),
 5: ("May I ~? = ~해도 될까요? → 허락 구하기", ["✘ 금지(must not)", "✔ 허락 구하기", "✘ 능력(Can you ~?)", "✘ 제안(Let's ~)", "✘ 의무(must)"], "May I ~? 허락 / must not 금지"),
 6: ("④ Of course → 허락함 ⑤ Why not?이라고 물음 → 규칙을 몰랐음", ["✘ 일치", "✘ 일치", "✘ 일치", "✔ 불일치 (허락함)", "✔ 불일치 (몰랐음)"], "2개 고르기 · Of course = 허락"),
 7: ("비디오실은 가도 되지만 박물관 안에서 뛰면 안 됨", ["✘ 근거 없음", "✘ 안 들었다는 말 없음", "✘ 처음 방문 근거 없음", "✘ 표지판 박물관 ✘", "✔"], "허락 + 금지를 모두 담은 요약"),
 8: ("There are two cats under the sofa. = Two cats are under the sofa.", ["✘ 위아래 바뀜", "✘ 한 마리, 위", "✔ 같은 뜻", "✘ 소파 두 개", "✘ 고양이 없음"], "There are + 명사 = 명사 + are"),
 9: ("(A) a new student(단수) is (B) 의문문 Are there (C) 부정 are not", ["✔", "✘ (B) 물음표 → Are there", "✘ (C) not are ✘", "✘ (A) are ✘", "✘ (A)(C) ✘"], "부정 = be동사 + not"),
 10: ("수연·민형·현아만 맞게 설명 → 3명 (하민: fattest, 인규: the most exciting)", ["✘", "✘", "✔ 3명", "✘", "✘"], "fat → fattest · 최상급 앞 the"),
 11: ("ⓐ만 일치 → 1개 (ⓔ의 offer = 플로깅 동아리 권유 → I'll think about it)", ["✘", "✔ 1개", "✘", "✘", "✘"], "⚠ ⓔ를 '봉투 도와 달라는 부탁'으로 읽으면 바로 Sure라서 2개가 될 수 있음 — 족보 정답 ②(1개)"),
 12: ("FYI, you can find great cooking ideas for leftovers on the Internet. → 온라인에서 아이디어 찾기", ["✘ 외식 권유 ✘", "✘", "✘", "✔", "✘"], "FYI(참고로) 뒤가 조언"),
 13: ("Can you please ~? = 부탁 → Would you ~ for me?", ["✘ 내가 고쳐야 할까?", "✘ 잘하니?", "✔ 부탁", "✘ 타 볼래?", "✘ 내가 고쳐 줄까?"], "부탁: Can you please ~? / Would you ~? / Could you ~?"),
 14: ("재활용 → 포인트를 돈처럼 → 멋지다 → 재활용은 보람 있고 멋진 활동", ["✘ only ✘", "✘", "✘ 포인트가 더 중요 ✘", "✔", "✘"], "only·more important 같은 극단 표현 함정"),
 15: ("가방을 고쳐 쓰는 이야기에 '요즘 인터넷에서 가방이 팔린다'는 무관", ["✘", "✘", "✔ 무관", "✘", "✘"], "글쓴이의 경험 흐름에서 벗어난 일반 정보"),
 16: ("배달을 '앞으로 전혀' 안 쓰겠다는 결심은 없음 (often use ~, but today I didn't)", ["✘", "✘", "✘", "✘ I felt good!", "✔ 근거 없음"], "today ≠ 앞으로 계속"),
 17: ("카페 안에서는 일회용 플라스틱 컵을 쓰지 않음 → 플라스틱 쓰레기를 줄이려 함", ["✘ 소녀는 플라스틱 컵을 원함", "✘ 줄 수 없음", "✘ For here", "✔", "✘ For here"], "가게 규칙에서 추론"),
 18: ("I'm cook → 진행형 I'm cooking", ["✘ can you please + 동사원형", "✔ cooking", "✘ when can you fix", "✘ will + 동사원형", "✘ after dinner 맞음"], "be동사 + -ing = ~하는 중"),
 19: ("ⓓ helpful(도움이 되는)만 자연스럽고, 족보는 ⓔ good도 맞다고 봐서 2개", ["✘", "✔ 2개 (족보)", "✘", "✘", "✘"], "⚠ ⓔ 'good at'을 넣으면 'not very good at at sewing'으로 at이 겹쳐요 — 엄밀히는 1개(①)도 가능. 족보 정답 ② 그대로 / ⓐ sicker ⓑ share ⓒ brought"),
 20: ("(1) ⓑ 사고 싶었다 ↔ 다시 생각함 → but (나머지 and) (2) 배달 자주 씀(B) → 대신 걸어감(C) → 플라스틱은 안 사라짐(A) → 그래서 안 씀(D)", ["(1) ⓑ but", "(2) (B)-(C)-(A)-(D)"], "반대 내용 연결 = but"),
 21: ("Do you want to meet some of them? → 영화 만드는 사람들 소개가 이어짐", ["✘", "✔", "✘", "✘", "✘"], "마지막 질문이 다음 내용을 예고"),
 22: ("쉽지 않지만 일을 사랑함 → 도전을 즐김 (enjoy challenges)", ["✘", "✔", "✘", "✘", "✘"], "it is not easy → challenges"),
 23: ("각 직업인이 '자기' 일을 소개하는 글 → ④ 감독이 배우에게 지시는 무관", ["✘", "✘", "✘", "✔ 무관", "✘"], "1인칭 자기소개 흐름"),
 24: ("직업 = animal wrangler / 하는 일 = hand signals to calm Max", ["She is an animal wrangler, and she uses hand signals to calm Max."], "질문 두 개 → and로 한 문장"),
 25: ("사람이 많으면 흥분함 → 그래서(So) 수신호로 진정시킴", ["So, I use hand signals to calm him."], "접속사 So + to부정사(목적)"),
 26: ("I'll make clothes for you someday. → 언젠가 소녀를 위해 옷을 만들 계획", ["✘ 지금 디자이너 ✘", "✘ 많이 산다 ✘", "✔", "✘ 쇼핑 ✘", "✘ 가르쳐 준다 ✘"], "someday = 미래 계획"),
 27: ("운동 → 학교 순서를 after로: I go to school after I exercise (9단어 유지)", ["To stay healthy, I go to school after I exercise."], "A before B = B after A"),
 28: ("hand signals = 손으로 하는 조용한 신호", ["✘ 손뼉 ✘", "✘ 외침 ✘", "✘ 지켜보기 ✘", "✘ 목소리 ✘", "✔"], "signal = 신호"),
 29: ("여러 사람이 각자 역할 → Each person(단수) plays an important role in making(동명사) this film", ["Each person plays an important role in making this film."], "each + 단수 → plays · 전치사 + -ing"),
 30: ("주절의 미래 = will: ⓒ will move ⓓ will check ⓕ will talk / 시간 부사절 ⓑ rings ⓔ finishes는 현재, ⓐ to make ⓖ to keep", ["ⓒ, ⓓ, ⓕ"], "시간 부사절은 미래도 현재 · 주절은 will"),
}

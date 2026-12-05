# 12/5 심학중1 2학기 기말 예상문제 2회(족보닷컴 학교별 족보 '심학중 대비' Q_2회, 29문항, 천재 소영순 4·5·6과) — 답 입력 OMR + 친절한 해설
# 정답: 족보 [정답](8~11쪽) + 29문항 직접 풀어 대조 → 일치. 6번 밑줄(What did you do yesterday?)은 2쪽 그림으로 확인. 원본 work_src/m1sjb/syz2.pdf
# ⚠ 3번 ④(충무김밥이 만들기 간단할 것)는 약한 추론 — 나머지가 확실히 틀려서 정답. 족보 해설에도 '수정하면 좋겠음' 메모가 남아 있음
# 배점: 선택형 25 × 3 = 75 / 서술형 13번 5 · 19번 6(3+3) · 23번 8 · 28번 6(3+3) = 25 → 100
MCP = 3
KEY = {1: 5, 2: 4, 3: 4, 4: 2, 5: 1, 6: 1, 7: 4, 8: 4, 9: 4, 10: 5, 11: 3, 12: 3, 14: 1, 15: 5, 16: 4, 17: 2, 18: 5, 20: 4, 21: 3, 22: 3, 24: 4, 25: 5, 26: [1, 3], 27: 4, 29: 5}
TYP = {1: '4과 본문 어법 틀린 개수', 2: '4과 본문 문장 삽입', 3: '4과 본문 추론', 4: '4과 문맥 어휘(모두)', 5: '4과 대화 어법', 6: '4과 대화 의도', 7: '4과 답할 수 있는 질문',
       8: '4과 응용 글 · 틀린 설명(모두)', 9: '4과 일기 · 어색한 대화 개수', 10: '5과 본문 어법', 11: '5과 지칭', 12: '5과 본문 불일치', 13: '서술형 · 비교급 영작',
       14: '비교급 어법', 15: '5과 클립 문장 삽입', 16: '비교급 어법(옳은 것)', 17: '5과 글의 순서', 18: '5과 대화 바꿔 쓰기', 19: '서술형 · 5과 어법 고치기(2개)',
       20: '6과 본문 이해', 21: '6과 부적절한 질문', 22: 'to 쓰임', 23: '서술형 · 배열 영작', 24: '6과 대화 어법(옳은 것)', 25: '6과 본문 불일치',
       26: '6과 지칭(모두)', 27: '6과 어휘 바꿔 쓰기', 28: '서술형 · 6과 대화 어법 고치기(2개)', 29: 'to부정사 목적'}
DOT = ()
def V(*xs):
    out = []
    for x in xs:
        for y in (x, x.rstrip('.')):
            if y not in out: out.append(y)
    return out
W = {
 13: {'blanks': [{'label': '', 'pts': 5, 'ans': ['is faster than'], 'chk': []}], 'model': 'is faster than'},
 19: {'anyOrder': True, 'blanks': [{'label': '(1)', 'pts': 3, 'ans': ['ⓒ have', 'ⓒ → have', 'ⓒ, have', 'ⓒ: have', 'c have', 'c → have', 'c, have', '(c) have', 'ⓒ has → have', 'ⓒ has have'], 'chk': [], 'review': True},
                 {'label': '(2)', 'pts': 3, 'ans': ['ⓔ said to', 'ⓔ → said to', 'ⓔ, said to', 'ⓔ: said to', 'e said to', 'e → said to', 'e, said to', '(e) said to', 'ⓔ said to El', 'ⓔ → said to El', 'ⓔ said → said to', 'ⓔ said El → said to El'], 'chk': [], 'review': True}],
      'model': '(1) ⓒ have (2) ⓔ said to'},
 23: {'blanks': [{'label': '', 'pts': 8, 'ans': V('we should keep an eye on them and their homes', 'We should keep an eye on them and their homes', 'We should keep an eye on them and their homes.'), 'chk': [], 'review': True}],
      'model': 'We should keep an eye on them and their homes'},
 28: {'anyOrder': True, 'blanks': [{'label': '1.', 'pts': 3, 'ans': ['ⓑ interesting', 'ⓑ → interesting', 'ⓑ, interesting', 'ⓑ: interesting', 'b interesting', 'b → interesting', 'b, interesting', '(b) interesting'], 'chk': [], 'review': True},
                 {'label': '2.', 'pts': 3, 'ans': ['ⓔ learn', 'ⓔ → learn', 'ⓔ, learn', 'ⓔ: learn', 'e learn', 'e → learn', 'e, learn', '(e) learn'], 'chk': [], 'review': True}],
      'model': '1. ⓑ interesting 2. ⓔ learn'},
}
EX = {
 1: ("틀린 문장 6개: ⓑ their → its(대통밥 하나) ⓓ eat → ate ⓔ started eat → started to eat/eating ⓕ become → became ⓖ thanks for → thanks to ⓗ It mean → It means", ["✘ 2개", "✘ 3개", "✘ 4개", "✘ 5개", "✔ 6개 (ⓐ ⓒ만 옳음)"], "지난 일 = 과거형 · thanks to · 3인칭 단수 -s"),
 2: ("'이 음식의 역사를 들었다' 다음에 역사(충무 = 통영 옛 이름, 어부들) → ⓓ", ["✘", "✘", "✘", "✔ 역사 이야기 바로 앞", "✘"], "주어진 문장의 history → 뒤에 역사 내용"),
 3: ("김 안에 밥만, 반찬은 옆에 → 일반 김밥보다 만들기 간단할 것 (나머지는 근거 없음)", ["✘ 다른 방법 있을 수 있음", "✘ 통영에서만 ✘", "✘ 식당 하나만 언급", "✔ (족보 정답 · 약한 추론)", "✘ 오징어 조업 언급 없음"], "추론 문제는 '근거 없는 것'부터 지우기"),
 4: ("ⓑ outside → inside(김 안에 밥) ⓓ future → history(과거 이야기)", ["✘", "✔ ⓑ, ⓓ", "✘", "✘", "✘"], "뒤 문장이 정답을 알려 줌(역사 → history)"),
 5: ("sound + 형용사 → Sounds delicious (deliciously ✘)", ["✔ 어법 ✘", "✘ 옳음", "✘ 옳음", "✘ 옳음 (enjoy + -ing)", "✘ 옳음"], "감각동사(sound·look·taste) + 형용사"),
 6: ("What did you do yesterday? = 어제(과거) 한 일 묻기", ["✔", "✘ 미래 ✘", "✘ 사실 확인 ✘", "✘ 반응은 That sounds delicious", "✘ 소감 ✘"], "밑줄은 첫 줄 질문"),
 7: ("Kimchi and spicy squid were on the side. → 반찬 답할 수 있음", ["✘ 누구와 ✘", "✘ 날씨 ✘", "✘ 섬 이름 ✘", "✔", "✘ 처음 만든 사람 ✘"], "글에 '답'이 있는 질문"),
 8: ("Sehee(달고 매운 소스), Sangmin(match = 잘 어울리는 것), Estella(eating = liked의 목적어 동명사)가 틀림", ["✘", "✘ Estella도 틀림", "✘ Mark·Jessica 옳음", "✔", "✘ Mark 옳음"], "match(어울리는 것) · like + -ing(동명사)"),
 9: ("어색한 대화 3개: ⓒ 대나무를 먹었다는 말 없음 ⓔ 떡갈비는 부드럽고 달아 좋았음 ⓕ 죽녹원(대나무 정원)에 이미 감", ["✘", "✘", "✘", "✔ 3개", "✘"], "일기 내용과 대화 하나씩 대조"),
 10: ("ⓔ El이 꽃을 심음(능동) → planted (was planted ✘)", ["✘ can + 동사원형", "✘ 전치사 over", "✘ 최상급", "✘ 보어 형용사", "✔"], "주어가 직접 하면 능동"),
 11: ("little plant = El이 가져간 꽃 없는 가장 작은 식물 = 애스터", ["✘", "✘", "✔", "✘ 백일홍은 뒤에 나옴", "✘"], "you 뒤의 little plant가 힌트"),
 12: ("El의 식물은 꽃이 없었음(no flowers)", ["✘ 일치", "✘ 일치", "✔ 불일치", "✘ 일치", "✘ 일치 (side by side)"], "no flowers ↔ blooming"),
 13: ("Super Ride가 Mega Train보다 빠르다 → is faster than (3단어)", ["is faster than"], "비교급 + than"),
 14: ("tall → taller (more taller ✘)", ["✔ 틀림", "✘ 옳음", "✘ 옳음", "✘ 옳음", "✘ 옳음"], "-er과 more를 같이 쓰지 않음"),
 15: ("'그래서 그것(캠프 날씨 걱정)을 인형에게 말할 거야' → 걱정 문장 뒤 ⓔ", ["✘", "✘", "✘", "✘", "✔"], "So + it = 바로 앞 걱정"),
 16: ("more expensive than ✓", ["✘ heavier", "✘ better than", "✘ worse than", "✔", "✘ more interesting"], "비교급은 than과 짝"),
 17: ("늘 함께, 물도 같이 줌 (B) → 봄에 Jo가 커짐 (A) → 학생들이 창가로 (C)", ["✘", "✔ (B)-(A)-(C)", "✘", "✘", "✘"], "However, in the spring, something was DIFFERENT → Jo grew TALLER"),
 18: ("What's the matter? = 무슨 일이야? = What's up?", ["✘ 부탁", "✘ 도와드릴까요", "✘ 너는 어때", "✘ 어떻게 생겼니", "✔"], "걱정 묻기 표현"),
 19: ("ⓒ grow and has → grow and have(and로 동사원형 나란히) ⓔ said El → said to El", ["(1) ⓒ have", "(2) ⓔ said to"], "will + 동사원형 and 동사원형 · say to 사람"),
 20: ("ⓓ 토양·바닷물·얼음을 연구 → 다양한 표본 분석", ["✘ Some people(일부)", "✘ 너무 많이 안 채취", "✘ 함께 살기 위해", "✔", "✘ 해답이 있는 곳"], "Some = 일부 · answers = 해결책"),
 21: ("본문은 치료 후 집(야생)으로 '돌려보냄' → 돌아가는 걸 막는 이유를 묻는 건 부적절", ["✘ 적절", "✘ 적절", "✔ 부적절", "✘ 적절", "✘ 적절"], "본문과 반대 전제의 질문"),
 22: ("③ to look after = ~하기 위해(to부정사) / 나머지는 전치사", ["✘ listen to", "✘ back to", "✔ to부정사", "✘ thanks to", "✘ answers to"], "to + 동사원형 = to부정사"),
 23: ("should + keep an eye on(~을 계속 지켜보다) + them and their homes (10단어)", ["We should keep an eye on them and their homes"], "keep an eye on ~"),
 24: ("want to be + 동사원형, like + 동명사 ✓", ["✘ beautiful", "✘ about upcycling", "✘ interested", "✔", "✘ them"], "look + 형용사 · 전치사 + -ing · 사람은 interested"),
 25: ("다산 기지는 노르웨이(Norway)에 있음", ["✘ 일치", "✘ 일치", "✘ 일치", "✘ 일치", "✔ 불일치"], "장소 바꿔치기"),
 26: ("ⓐ some people ⓒ 해산물을 너무 많이 안 캐는 것 (ⓑ = some people, ⓓ = sick wild animals, ⓔ = wild animals)", ["✔", "✘", "✔", "✘", "✘"], "2개 고르기 · them은 앞의 복수 명사"),
 27: ("answers to the climate crisis = 기후 위기의 해결책 → solutions", ["✘ 표본", "✘ 문제", "✘ 질문", "✔", "✘ 수집"], "answer to ~ = ~의 해답"),
 28: ("ⓑ 앱이 흥미로운 → interesting ⓔ should collect ~ and learn(동사원형)", ["1. ⓑ interesting", "2. ⓔ learn"], "사물 -ing / 사람 -ed · and로 동사원형 나란히"),
 29: ("~하기 위해 = to stay", ["✘", "✘", "✘", "✘", "✔"], "목적 = to + 동사원형"),
}

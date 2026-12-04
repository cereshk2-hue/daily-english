# 12/4 중산고1 최종 적중예상 1·2회 — 지난 시험지(2026 2학기 1차 정기, 공통영어2) 모양 그대로: 선택형 23 + 논술형 3, 배점도 같음(선택 90 + 논술 10)
# 범위: 2025 고1 9월 학평 18~24·26·29~42번 + YBM 3과 본문. 지문은 앱 데이터 원문 줄 그대로(Q() 로 가져옴), 바꾼 곳만 표시 — 바꾼 원문 조각은 assert
import json, subprocess, re
PK = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('/home/claude/proj/data/h1-mock-2509.js');process.stdout.write(JSON.stringify(window.PKG.days))"]))
D = {d['id']: d['passage'] for d in PK}
def Q(did, a, b):   # 원문 a~b 줄(❶ 표시 줄 빼고) 이어 붙임
    return ' '.join(D[did][k][1] for k in range(a, b + 1) if D[did][k][0] != '#' and not re.match(r'^[❶-❿]$', D[did][k][1]))
def S(text, *subs):   # (원문 조각, 바꿀 HTML) — 원문 조각은 정확히 한 번 있어야 함
    for old, new in subs:
        assert text.count(old) == 1, (old, text.count(old)); text = text.replace(old, new)
    return text
U = lambda lab, w: '<u>%s %s</u>' % (lab, w)
BX = lambda a, b: '<span class="bx">%s / %s</span>' % (a, b)
def P(*ps): return ''.join('<p>%s</p>' % p for p in ps)
C = '①②③④⑤'; L = 'ⓐⓑⓒⓓⓔⓕⓖ'
def X(core, notes, point): return (core, notes, point)
PTS = [3.3, 3.3, 3.5, 3.7, 3.9, 3.9, 4.5, 4.1, 4.3, 3.3, 3.3, 3.5, 3.7, 4.5, 4.3, 4.7, 4.1, 4.1, 3.9, 4.3, 3.5, 3.7, 4.6]
ORD4 = ['(B) - (D) - (C)', '(C) - (B) - (D)', '(C) - (D) - (B)', '(D) - (B) - (C)', '(D) - (C) - (B)']
EX = {}   # 회차 → [문항]
# 문항: dict(t=유형, src, stem, body, opts, ans(0~4), ex=(핵심, [5줄], 포인트), en, grp(같은 지문 묶음 머리))
# ───────────────────────── 1회 ─────────────────────────
A = []
A.append(dict(src='9월 26번', stem='Roger Payne에 관한 다음 글의 내용과 일치하지 <u>않는</u> 것은?', body=P(Q('d4', 1, 8)), en=False, ans=2,
 opts=['하버드 대학교에서 생물학을 공부했고, 1961년에 코넬 대학교에서 박사 학위를 받았다.', '혹등고래가 내는 길고 복잡한 소리가 의사소통에 쓰인다는 것을 보여 주었다.',
       '1970년에 낸 음반은 큰 기대 속에 발매되어 \'Save the Whales\' 운동을 이끌었다.', '이듬해 Ocean Alliance를 세우고, 고래를 해치지 않는 새로운 연구 방법을 사용했다.',
       '그의 연구는 해양 포유동물 보호법 제정에 기여했고, 결국 1986년 상업 포경 금지로 이어졌다.'],
 ex=X("'a surprise hit' = 예상 밖의 성공 → '큰 기대 속에 발매'는 반대예요.", ["✔ studied biology at Harvard … Ph.D. from Cornell University in 1961", "✔ he showed that whales use them to communicate", "✘ became a surprise hit(뜻밖의 히트) ↔ 큰 기대 속에", "✔ The following year, he founded Ocean Alliance … new, safe methods", "✔ helped make laws … finally led to the global ban … in 1986"], "surprise hit / The following year / finally led to — 시간 순서와 뉘앙스 단어를 끝까지 확인")))
A.append(dict(src='9월 20번', stem='다음 글의 요지로 가장 적절한 것은?', body=P(Q('d1', 24, 30)), en=False, ans=3,
 opts=['학생들이 지각하지 않도록 수업 시작 전에 출석 규칙을 엄격히 적용해야 한다.', '수업의 첫 몇 분은 앞 수업 내용을 복습하는 데 집중적으로 써야 한다.',
       '교사는 수업 직전에 처리할 업무를 미리 끝내 학생들을 기다리게 해서는 안 된다.', '수업 도입 루틴을 마련해 두면 첫 몇 분이 수업 전체를 좋은 흐름으로 이끈다.',
       '학생들이 감정을 정리할 수 있도록 수업 전 쉬는 시간을 충분히 주어야 한다.'],
 ex=X("마지막 문장 In summary, you should establish an opening routine … with an effective start.", ["✘ 지각은 '수업 시작이 낭비되니 일찍 올 이유가 없다'는 결과일 뿐", "✘ 복습 이야기는 없음(전환·준비에 쓰임)", "✘ 교사 업무가 많으면 시간이 사라진다는 '문제' — 해결책이 아님", "✔ opening routine → The first minutes set the tone", "✘ 쉬는 시간 ✘ — 첫 몇 분을 전환에 쓰라는 것"], "요지 = In summary / should 문장")))
_b = Q('d8' if False else 'q36', 1, 10)
A.append(dict(src='9월 36번', stem='글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?', en=False, ans=2,
 body='<div class="given">%s</div>' % D['q36'][6][1] + P(' '.join([D['q36'][1][1], D['q36'][2][1], '( ① )', D['q36'][3][1], D['q36'][4][1], '( ② )', D['q36'][5][1], '( ③ )', D['q36'][7][1], '( ④ )', D['q36'][8][1], '( ⑤ )', D['q36'][9][1], D['q36'][10][1]])),
 opts=['①', '②', '③', '④', '⑤'],
 ex=X("빗물을 모아 물을 저장함 → But 긴 동면 동안은 다른 것(방광)에 의존 → Unlike most animals, the tortoise's bladder …", ["✘ 아직 물 이야기가 나오기 전", "✘ Then, it gets to work. 다음엔 '어떤 일을 하는지'(물 모으기)가 먼저", "✔ 물 모으기 → But 동면 중엔 방광 → 방광 설명", "✘ 방광 설명이 이미 나온 뒤 — something else가 어색", "✘ 1년 동안 물 없이 → 방광의 중요성 흐름이 끊김"], "But + something else = 앞과 다른 방법이 처음 등장하는 자리")))
A.append(dict(src='9월 30번', stem='다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', en=False, ans=3,
 body=P(S(Q('d5', 1, 7), ('were limited', 'were ' + U('①', 'limited')), ('is complicated', 'is ' + U('②', 'complicated')), ('more open to', 'more ' + U('③', 'open') + ' to'),
         ('decreased physical', U('④', 'increased') + ' physical'), ('create a disconnection', 'create a ' + U('⑤', 'disconnection')))),
 opts=['①', '②', '③', '④', '⑤'],
 ex=X("더 많이 가진 사람들은 '일반 사람들'과의 물리적 접촉이 줄어듦(decreased) → 현실과 단절. increased는 반대예요.", ["✔ 자원이 '제한된' 시대에 태어난 종", "✔ 풍족해지면 나누고 협력하는 성향이 '복잡해짐'", "✔ 적게 가질수록 나누는 데 '열려' 있음", "✘ increased → decreased (울타리가 커지고 사람을 멀리함)", "✔ 그 결과 현실과의 '단절'"], "the bigger our fences … keep people away → 접촉 감소")))
A.append(dict(src='9월 24번', stem='다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', en=False, ans=4,
 body=P(S(Q('d3', 7, 14), ('the decline in', 'the ' + U('①', 'decline') + ' in'), ('a strong correlation', 'a strong ' + U('②', 'correlation')), ('research reject this', 'research ' + U('③', 'reject') + ' this'),
         ('correlated with prior', 'correlated with ' + U('④', 'prior')), ('a more substantial role', 'a ' + U('⑤', 'less') + ' substantial role'))),
 opts=['①', '②', '③', '④', '⑤'],
 ex=X("반대론자 의사들 = 동물 실험은 생각만큼 중요하지 않았다 → 임상 발견이 '더' 큰 역할(more substantial). less는 반대예요.", ["✔ 사망률 '감소'", "✔ 동물 실험과 의학 발전의 강한 '상관관계'", "✔ 반대론자는 그 추론을 '거부'", "✔ 법 때문에 모든 발전은 '사전' 동물 실험과 상관", "✘ less → more (not as responsible as defenders suggest와 이어짐)"], "not as ~ as defenders suggest ↔ clinical discoveries played a more substantial role")))
A.append(dict(src='9월 32번', stem='(A), (B), (C)의 각 네모 안에서 문맥에 맞는 낱말로 가장 적절한 것은?', en=True, ans=1,
 body=P(S(Q('q32', 1, 8), ('becomes overwhelming', 'becomes (A) ' + BX('overwhelming', 'negligible')), ('builds up in', '(B) ' + BX('builds up', 'breaks down') + ' in'),
         ('become accustomed to', 'become (C) ' + BX('accustomed', 'opposed') + ' to'))),
 opts=['overwhelming ····· breaks down ····· accustomed', 'overwhelming ····· builds up ····· accustomed', 'overwhelming ····· builds up ····· opposed', 'negligible ····· builds up ····· accustomed', 'negligible ····· breaks down ····· opposed'],
 ex=X("(A) 결국 잠을 잘 수밖에 없을 만큼 '압도적' (B) 깨어 있을수록 아데노신이 '쌓임'(잘 때 분해) (C) 필요한 것보다 적은 잠에 '익숙해질' 수 없음", ["✘ (B) breaks down은 잠잘 때", "✔ overwhelming – builds up – accustomed", "✘ (C) opposed(반대하는) — 문맥 ✘", "✘ (A) negligible(무시해도 될) ↔ are forced to get some sleep", "✘ (A)(B)(C) 모두 반대"], "While you sleep, your body breaks down … ↔ 깨어 있을 땐 builds up")))
_t = S(Q('d4', 10, 18), ('react to danger', U('ⓐ', 'react') + ' to danger'), ('programmed for', U('ⓑ', 'programmed') + ' for'), ('seek protection', U('ⓒ', 'seeking') + ' protection'),
       ('difficult to keep in captivity', 'difficult ' + U('ⓓ', 'to keep them') + ' in captivity'), ('If put into', 'If ' + U('ⓔ', 'put') + ' into'), ('gazelles, which', 'gazelles, ' + U('ⓕ', 'which')),
       ('has ever been domesticated', U('ⓖ', 'have ever domesticated')))
A.append(dict(src='9월 29번', stem='다음 글의 밑줄 친 ⓐ~ⓖ 중, 어법상 <u>틀린</u> 것만을 있는 대로 고른 것은?', en=False, ans=0, body=P(_t),
 opts=['ⓒ, ⓓ, ⓖ', 'ⓐ, ⓒ', 'ⓑ, ⓔ', 'ⓒ, ⓕ, ⓖ', 'ⓐ, ⓓ, ⓔ, ⓖ'],
 ex=X("틀린 것 ⓒ seeking → seek(are slower, less nervous, seek, stand 병렬) · ⓓ to keep them → to keep(주어 = 목적어, 중복 ✘) · ⓖ have ever domesticated → has ever been domesticated(단수 + 수동)", ["ⓐ ✔ react to ~에 반응하다 / ⓑ ✔ (are) programmed 수동", "ⓒ ✘ seek — 동사 4개 병렬", "ⓓ ✘ 난이형용사: The species are difficult to keep (them ✘)", "ⓔ ✔ If (they are) put — 분사구문 / ⓕ ✔ gazelles, which 계속적 용법", "ⓖ ✘ no gazelle species(단수)가 '길들여지다' → has ever been domesticated"], "be difficult to + 동사 뒤 목적어 자리는 비어 있어야 해요")))
A.append(dict(src='9월 22번', stem='(A), (B), (C)의 각 네모 안에서 어법에 맞는 표현으로 가장 적절한 것은?', en=True, ans=3,
 body=P(S(Q('d2', 13, 24), ('to watering and', 'to (A) ' + BX('watered', 'watering') + ' and'), ('fit, making it', 'fit, (B) ' + BX('making', 'made') + ' it'), ('plants grow and', 'plants (C) ' + BX('grow', 'to grow') + ' and'))),
 opts=['watered ····· making ····· to grow', 'watered ····· made ····· grow', 'watering ····· made ····· grow', 'watering ····· making ····· grow', 'watering ····· making ····· to grow'],
 ex=X("(A) from digging and planting to watering and harvesting(동명사 병렬) (B) 앞 문장 전체가 주어 → 능동 분사구문 making (C) watch + 목적어 + 동사원형 grow", ["✘ (A) watered ✘ (C) to grow ✘", "✘ (A)(B) ✘", "✘ (B) made ✘ — 주어가 없음", "✔ watering – making – grow", "✘ (C) 지각동사 watch 뒤 to부정사 ✘"], "from A to B 병렬 · 분사구문 · 지각동사 + 원형")))
A.append(dict(src='9월 21번', stem='밑줄 친 <u>You\'re the present caretaker of the atoms in your body</u>가 다음 글에서 의미하는 바로 가장 적절한 것은?', en=True, ans=0,
 body=P(S(Q('d2', 1, 11), ("You're the present caretaker of the atoms in your body.", "<u>You're the present caretaker of the atoms in your body</u>."))),
 opts=['The atoms in your body belong to you only for a while before moving on.', 'You have a duty to preserve the original structure of the atoms you inhale.', 'Your body permanently stores the atoms that have existed since the universe began.',
       'Humans are the only living things capable of recycling atoms.', 'Every breath you take produces new atoms that others will later own.'],
 ex=X("원자는 '소유'가 아니라 '빌린' 것(you borrow them) → 지금 잠시 맡아 둔 관리자일 뿐, 뒤에 올 사람들이 이어받음", ["✔ 잠시 내 몸에 있다가 다른 곳으로 감", "✘ 구조를 보존할 의무 — 없는 내용", "✘ permanently(영원히) ↔ later leave your body", "✘ 사람만 재활용 ✘ — nonliving and living 모두", "✘ 새 원자를 '만든다' ✘ / own ✘"], "caretaker(관리인) ↔ owner(주인) — You don't \"own\" … you borrow them")))
A.append(dict(src='YBM 3과 ❶❷', stem='Katherine Johnson에 관한 다음 글의 내용과 일치하지 <u>않는</u> 것은?', en=True, ans=3, body=P(Q('y1', 2, 17)),
 opts=['She showed an exceptional talent for mathematics from an early age.', 'Her family moved far away so that she could attend high school.', 'She had completed every math course her college offered by her junior year.',
       'Her mentor assured her that a job as a research mathematician would be easy to find.', 'After college, she began teaching, which was the only career open to her at that time.'],
 ex=X("\"Where will I find a job?\" → \"That will be your problem.\" — 스승은 일자리를 장담하지 않았어요.", ["✔ a math prodigy from early childhood", "✔ her father moved the family 200 kilometers away so that she could enter high school", "✔ By her junior year, she had taken all the math courses", "✘ will be your problem ↔ easy to find", "✔ teaching was the only option available to her"], "인물 일치 문제는 '누가 무엇을 장담·허락·거절했는지'를 끝까지")))
A.append(dict(src='9월 37번', stem='다음 글의 내용과 일치하지 <u>않는</u> 것은?', body=P(Q('q37', 1, 12)), en=False, ans=1,
 opts=['평평한 길에서 페달을 멈추면 앞으로 미는 힘이 없어 점점 느려진다.', '브레이크는 바퀴의 축을 문질러서 자전거의 속도를 갑자기 줄인다.', '마찰력은 움직이는 방향과 반대로 작용하여 움직이는 물체를 느리게 한다.',
       '브레이크를 걸지 않아도 바퀴와 축 사이의 마찰이 속도를 줄인다.', '공기 저항은 자전거가 앞으로 갈 때 뒤쪽으로 미는 힘으로 느낄 수 있다.'],
 ex=X("브레이크는 바퀴 '테(wheel-rims)'를 잡고 문질러요. 축(axles)을 문지르는 건 브레이크 없이도 생기는 다른 마찰이에요.", ["✔ no force is now acting … You gradually slow down", "✘ grip and rub on the wheel-rims ↔ 축(axles)", "✔ acting in the direction opposite to movement", "✔ Even without the brakes on … friction in the wheels rubbing on the axles", "✔ air resistance … pushing you backwards"], "rims(테) vs axles(축) — 비슷한 부품 바꿔치기 함정")))
A.append(dict(src='9월 23번', stem='다음 글의 제목으로 가장 적절한 것은?', body=P(Q('d3', 1, 5)), en=True, ans=0,
 opts=['How Instruments Extend Human Perception Beyond Our Senses', 'Telescopes: The Oldest Tools for Exploring Distant Space', 'Why Our Senses Are More Reliable Than Machines',
       'The Danger of Depending Too Much on Scientific Instruments', 'Turning Sounds into Images: A New Way of Hearing'],
 ex=X("도구가 감각으로 못 느끼는 현상을 증폭·변환해 우리가 인식하게 해 줌 = 감각의 한계를 넘는 인식 확장", ["✔ 도구가 인간 인식을 감각 너머로 넓힘", "✘ 망원경은 예시 하나", "✘ 감각이 더 믿을 만 — 언급 없음", "✘ 도구 의존의 위험 — 언급 없음", "✘ 소리 → 들을 수 있는 신호(이미지 ✘), 예시 일부"], "e.g. 뒤 예시는 제목이 될 수 없어요")))
A.append(dict(src='9월 39번', stem='다음 글의 제목으로 가장 적절한 것은?', body=P(Q('q39', 1, 8)), en=True, ans=1,
 opts=['Why Motives Matter More Than Actual Outcomes', 'Both Intentions and Results Count in Being Morally Good', "Kant's View: Meaning Well Is All That Matters",
       'Accidental Good Deeds Deserve Moral Praise', 'Judging People Solely by the Consequences of Their Actions'],
 ex=X("의도·동기가 중요(앞부분) + But actual consequences are important(뒷부분) → 둘 다 있어야 도덕적으로 좋은 사람", ["✘ 결과가 '덜' 중요 ✘ — 결과도 중요하다고 함", "✔ 의도와 결과 모두", "✘ contrary to Kant — 좋은 뜻만으론 부족", "✘ 의도치 않게 해를 막은 사람은 not morally good", "✘ 결과'만'으로 판단 ✘ — 의도도 중요"], "But 이후도 놓치지 않기 — 앞뒤를 모두 담은 선지")))
A.append(dict(src='9월 31번', stem='다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?', en=True, ans=2,
 body=P(S(Q('d5', 9, 16), ('return to our personal default level of well-being', '<span class="blank"></span>'))),
 opts=['become permanently happier after each success', 'react more strongly to new information than to old', 'return to our personal default level of well-being', 'remember bad events longer than good ones',
       'lose the ability to feel joy as we grow older'],
 ex=X("좋은 일에도 나쁜 일에도 적응해 '기준선'으로 돌아감 → like water seeking its own level, pulled toward our baseline", ["✘ 영원히 더 행복 ✘ — 다시 내려옴", "✘ 새 정보에 더 강하게 — 언급 없음", "✔ 기본 행복 수준으로 돌아감", "✘ 나쁜 일을 더 오래 — 언급 없음", "✘ 기쁨을 잃음 ✘ — 오르내림이 있음"], "빈칸 뒤 baseline·back up·back down이 같은 말")))
A.append(dict(src='9월 33번', stem='다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?', en=True, ans=4,
 body=P(S(Q('q33', 1, 7), ('the significance of uncertainty is relative', '<span class="blank"></span>'))),
 opts=['scientific numbers are rarely as accurate as they seem', 'larger numbers always carry greater uncertainty', 'uncertainty can be eliminated with better tools', 'experts rarely agree on how to measure distance',
       'the significance of uncertainty is relative'],
 ex=X("같은 숫자도 일출 시각에는 충분히 정확, 위성을 보낼 때는 부족 → 불확실성의 중요성은 '목적에 따라' 다름", ["✘ 숫자가 정확하지 않다 — 쓰임에 따라 다름", "✘ 큰 수일수록 — 언급 없음", "✘ 도구로 없앰 — 언급 없음", "✘ 전문가 의견 차이 — 언급 없음", "✔ depends on what I'm intending to do with it"], "Whether … depends on = relative")))
A.append(dict(src='9월 34번', stem='다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?', en=True, ans=3,
 body=P(S(Q('q34', 1, 8), ('the faster we have to use fossil energy', '<span class="blank"></span>'))),
 opts=['the less we will depend on fossil fuels', 'the cheaper solar panels will become', 'the sooner global emissions will fall', 'the faster we have to use fossil energy', 'the more scarce minerals we can save'],
 ex=X("재생 에너지 시설(콘크리트·철·태양광 패널)을 짓는 데 화석 에너지가 필요 → 빨리 바꿀수록 화석 에너지를 더 빨리 써야 함", ["✘ 반대 — 오히려 더 의존", "✘ 패널 값 — 비싼 광물 필요", "✘ 배출 감소 ✘ — 감축 노력을 약화시킴", "✔ 건설에 화석 에너지를 더 빨리 씀", "✘ 광물 절약 ✘ — 캐내야 함"], "This transformation cannot happen without fossil fuels → Thus")))
A.append(dict(src='9월 40번', stem='다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', en=True, ans=0,
 body=P(Q('q40', 1, 9)) + '<div class="sum">Our (A) _______ relationship with objects shapes what we expect to see, whereas a camera records the world with (B) _______, often showing details we fail to notice.</div>',
 opts=['functional ····· indifference', 'emotional ····· precision', 'functional ····· bias', 'visual ····· interpretation', 'emotional ····· indifference'],
 ex=X("(A) The functional relationship we have with objects (B) serve them up to us with a mechanical indifference", ["✔ functional – indifference", "✘ (A) 감정적 관계 ✘", "✘ (B) bias(편견) ↔ impartially", "✘ (B) interpretation ↔ don't interpret", "✘ (A) emotional ✘"], "요약 단어는 본문의 핵심어를 그대로·바꿔서")))
A.append(dict(src='9월 38번', stem='다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', en=True, ans=4,
 body=P(Q('q38', 1, 8)) + '<div class="sum">Unlike linear editing, nonlinear editing allows editors to (A) _______ any shot instantly and to fix mistakes with (B) _______ effort.</div>',
 opts=['copy ····· minimal', 'record ····· repeated', 'access ····· considerable', 'delete ····· considerable', 'access ····· minimal'],
 ex=X("(A) random access to any video shot (B) a few keystrokes = 아주 적은 노력", ["✘ (A) copy ✘", "✘ (A)(B) ✘", "✘ (B) considerable(상당한) ↔ easily, a few keystrokes", "✘ (A) delete만 ✘ (B) ✘", "✔ access – minimal"], "linear(전부 다시 타자) ↔ nonlinear(몇 번 키보드)")))
_lg = S(Q('q41', 1, 14), ('are the worst four words', 'are (A) <u>the worst four words</u>'), ("don't encourage", "don't " + U('ⓐ', 'encourage')), ('draw out a negative', U('ⓑ', 'draw out') + ' a negative'),
        ('so overused', 'so ' + U('ⓒ', 'overused')), ('on the defense.', 'on the ' + U('ⓓ', 'defense') + '.'), ('keep themselves accessible', 'keep themselves ' + U('ⓔ', 'distant')))
A.append(dict(src='9월 41~42번', grp='[19~20] 다음 글을 읽고 물음에 답하시오.', stem='윗글의 밑줄 친 ⓐ~ⓔ 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', body=P(_lg), en=False, ans=4,
 opts=['ⓐ', 'ⓑ', 'ⓒ', 'ⓓ', 'ⓔ'],
 ex=X("혼자 둘러보고 싶은 손님에게 명함을 주고, 질문이 있을 때를 대비해 '가까이(accessible)' 있어야 함 → distant(멀리)는 반대", ["✔ 말을 하게 '장려하지' 않음", "✔ 부정적인 반응을 '끌어냄'", "✔ 너무 '남용된' 말", "✔ 손님을 '방어' 태세로", "✘ distant → accessible (in case customers have questions)"], "in case ~ 대비해서 = 가까이 있어야")))
A.append(dict(src='9월 41~42번', stem='윗글의 (A)가 문맥상 의미하는 바로 가장 적절한 것은?', body='', en=True, ans=1, ctx='q41',
 opts=['a greeting that customers expect from well-trained staff', 'a question that tends to shut down the conversation with customers', 'a phrase that pushes customers to buy more than they need',
       'an expression that is too formal for casual shoppers', "words that show the salesperson's genuine concern"],
 ex=X("May I help you? → 손님이 말을 안 하고 'No, thank you'로 판매가 멈춤(stops cold a sales transaction)", ["✘ 훈련 안 된 직원이 남용하는 말", "✔ 대화를 끊어 버리는 질문", "✘ 더 사게 압박 — 언급 없음", "✘ 너무 격식 — 언급 없음", "✘ didn't care(관심 없다)고 느낌"], "worst = 대화·판매를 멈추게 함")))
_y2 = D['y2']
A.append(dict(src='YBM 3과 ❸', grp='[21~22] 다음 글을 읽고 물음에 답하시오.', stem='주어진 글 (A)에 이어질 내용을 순서에 맞게 배열한 것으로 가장 적절한 것은?', en=False, ans=2,
 body='<div class="ord"><p class="c">(A)</p><p>%s</p><p class="c">(B)</p><p>%s</p><p class="c">(C)</p><p>%s</p><p class="c">(D)</p><p>%s</p></div>' % (Q('y2', 1, 3), Q('y2', 13, 14), Q('y2', 4, 7), Q('y2', 8, 12)),
 opts=ORD4,
 ex=X("(A) 1953 NASA 입사·차별 → (C) 2주 뒤 정예 부서, 회의 참석 거절 → (D) 'Is there a law ~?' → 차별 관행을 끝냄 → (B) 1960 논문(여성 최초 저자)", ["✘ (B)의 1960이 먼저 ✘", "✘ (C) 뒤 (B) ✘ — 회의 이야기가 이어져야", "✔ (C)-(D)-(B)", "✘ (D)의 질문은 (C)의 거절 다음", "✘ (D) 먼저 ✘"], "시간 표현(Two weeks into the job, In 1960)과 대화 흐름(거절 → 질문)")))
A.append(dict(src='YBM 3과 ❸', stem='Katherine Johnson에 관한 윗글의 내용과 일치하는 것은?', body='', en=False, ans=2, ctx='y2',
 opts=['1953년 이전부터 NASA 현장 센터에서 계산원으로 일했다.', '흑인 계산원들은 사무실에서 백인 기술자들과 같은 공간을 썼다.', '입사 2주 만에 정예 우주 연구 부서로 옮겨 그곳의 유일한 흑인 여성 직원이 되었다.',
       '남자 동료들은 회의 참석을 허락해 달라는 그녀의 요청을 처음부터 반겼다.', '1960년에 혼자서 우주선을 궤도에 올리는 방법에 관한 논문을 썼다.'],
 ex=X("Two weeks into the job, Katherine was reassigned … she was the only black female member", ["✘ It was not until 1953 that ~ (1953년에야)", "✘ segregation in the office(분리)", "✔ 2주 만에 정예 부서, 유일한 흑인 여성", "✘ the girls didn't usually go → had no choice but to let her in", "✘ with another engineer(다른 엔지니어와 함께)"], "It was not until A that B = A가 되어서야 B")))
_y3 = S(Q('y3', 1, 14), ('were trusted more', U('ⓐ', 'were trusted') + ' more'), ('first introduced into', 'first ' + U('ⓑ', 'introducing') + ' into'), ('Glenn, who was', 'Glenn, ' + U('ⓒ', 'which') + ' was'),
        ('a half checking the', 'a half ' + U('ⓓ', 'checking') + ' the'), ('astronaut to orbit', 'astronaut ' + U('ⓔ', 'to orbiting')), ('is still being worked on', U('ⓕ', 'is still being worked on')))
A.append(dict(src='YBM 3과 ❹❺', grp='[23, 논술형 1] 다음 글을 읽고 물음에 답하시오.', stem='윗글의 밑줄 친 ⓐ~ⓕ 중, 어법상 옳은 것만을 있는 대로 고른 것은?', body=P(_y3), en=False, ans=4,
 opts=['ⓐ, ⓑ', 'ⓑ, ⓒ, ⓔ', 'ⓓ, ⓔ, ⓕ', 'ⓐ, ⓒ, ⓓ, ⓕ', 'ⓐ, ⓓ, ⓕ'],
 ex=X("옳은 것 ⓐ were trusted(계산이 '신뢰받음' 수동) · ⓓ spend + 시간 + -ing · ⓕ 현재진행 수동(is being worked on)", ["ⓐ ✔ calculations were trusted", "ⓑ ✘ introducing → introduced (컴퓨터가 '도입된')", "ⓒ ✘ which → who (사람 Glenn)", "ⓓ ✔ spent a day and a half checking / ⓔ ✘ to orbiting → to orbit (the first ~ to + 동사원형)", "ⓕ ✔ the plan … is still being worked on"], "spend 시간 -ing · the first ~ to부정사 · 사람 선행사 who")))
EX[1] = A
W1 = [
 dict(n='논술형 1', src='YBM 3과 ❹❺', ctx='y3', pts=3.0, stem='윗글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 가장 적절한 말을 <u>본문에서 찾아</u> 각각 한 단어로 쓰시오. [총 3.0점]',
      body='<div class="sum">Thanks to her (A) _______ calculations by hand, which were trusted more than digital computers, Katherine contributed to America\'s space flights, and after retiring, she worked to expand (B) _______ to STEM education for Black girls.</div>',
      blanks=[('(A)', ['remarkable'], False, 1.5), ('(B)', ['access'], False, 1.5)], model='(A) remarkable (B) access',
      ex=X("(A) Katherine's remarkable calculations by hand (B) championing access to STEM education", ["(A) remarkable — 형용사 자리, 본문 첫 문장", "(B) access — 'access to + 명사' 덩어리"], "요약문 빈칸 앞뒤의 품사(형용사·명사)를 먼저 정하고 찾기")),
 dict(n='논술형 2', src='9월 35번', pts=4.0, grp='【논술형 2】 다음 글을 읽고 물음에 답하시오. [총 4.0점]', stem='1-1) 윗글의 밑줄 친 ⓐ~ⓓ 중, 어법상 낱말의 쓰임이 적절하지 <u>않은</u> 것을 두 개 골라 맞게 고치시오. (단, &lt;예시&gt;와 같은 형식으로 쓸 것: ⓔ is → are) [2.0점]<br>1-2) 윗글의 내용을 한 문장으로 요약하고자 한다. 빈칸에 들어갈 말을 &lt;조건&gt;에 맞게 쓰시오. [2.0점]',
      body=P(S(Q('q35', 1, 6), ('have dreamed of', U('ⓐ', 'have dreamed') + ' of'), ('machines that could', 'machines ' + U('ⓑ', 'who') + ' could'), ('since ancient Greece', U('ⓒ', 'for') + ' ancient Greece'), ('replacing the previously', U('ⓓ', 'replacing') + ' the previously'))) +
           '<div class="sum">The age-old dream of thinking machines, found in myths and literature, ____________________.</div><div class="cond">&lt;조건&gt; ◦ turn, into, field, study를 반드시 넣을 것 ◦ 필요하면 어형을 바꾸고 단어를 추가하되, 10단어 이하로 쓸 것</div>',
      blanks=[('1-1 첫째', ['ⓑ who → that', 'ⓑ who → which', 'b who → that', 'b who → which'], True, 1.0), ('1-1 둘째', ['ⓒ for → since', 'c for → since'], True, 1.0),
              ('1-2', ['eventually turned into a field of study', 'has turned into a field of study and practice'], True, 2.0)],
      model='1-1 ⓑ who → that(which) / ⓒ for → since   1-2 (예) eventually turned into a real field of study',
      ex=X("ⓑ 선행사 machines(사물) → that/which · ⓒ 'have been + since + 시점'(고대 그리스 이래로)", ["ⓐ ✔ for centuries + 현재완료 / ⓓ ✔ 분사구문 replacing(능동)", "1-2 Since then, AI has become the study and practice → turn into a field of study"], "현재완료 + since 시점 / for 기간")),
 dict(n='논술형 3', src='9월 18번', pts=3.0, grp='【논술형 3】 다음 글의 빈칸에 들어갈 말을 &lt;조건&gt;에 맞게 쓰시오. [3.0점]', stem='',
      body=P(S(Q('d1', 1, 11), ('by providing additional time to focus on their academic goals', 'by ____________________________'))) +
           '<div class="cond">&lt;조건&gt; ◦ 다음 주어진 단어들을 모두 한 번씩만 사용할 것: <u>provide, additional time, to, focus on, their academic goals</u> ◦ 단어를 추가하지 말 것 ◦ 필요한 경우 어법에 맞게 어형을 바꿀 것</div>',
      blanks=[('', ['providing additional time to focus on their academic goals'], False, 3.0)], model='providing additional time to focus on their academic goals',
      ex=X("전치사 by 뒤 → 동명사 providing · 시간을 '~할' 시간 → time to focus on (형용사적 to부정사)", ["by + -ing(provide → providing)", "additional time + to focus on + their academic goals"], "전치사 뒤 동사는 -ing")),
]
# ───────────────────────── 2회 ─────────────────────────
B = []
B.append(dict(src='YBM 3과 ❹❺', stem='Katherine Johnson에 관한 다음 글의 내용과 일치하지 <u>않는</u> 것은?', body=P(Q('y3', 1, 14)), en=False, ans=1,
 opts=['그녀가 손으로 한 계산은 전자 컴퓨터보다 더 신뢰받았다.', '1962년 초 NASA가 쓴 전자 컴퓨터는 그해에 처음 우주 계획에 도입된 것이었다.', 'John Glenn은 기계가 낸 수치를 그녀가 손으로 다시 확인해 주기를 요청했다.',
       '그녀는 Apollo 11호뿐 아니라 화성 유인 탐사 계획의 계산에도 참여했다.', '은퇴한 뒤에는 흑인 소녀들의 STEM 교육 기회를 넓히는 데 남은 생을 바쳤다.'],
 ex=X("first introduced into the space program a year earlier → 1961년에 도입(그해 ✘)", ["✔ were trusted more than digital computers", "✘ a year earlier(1년 전) ↔ 그해에", "✔ asked Katherine Johnson to double-check the machine's figures by hand", "✔ Apollo 11 … and even the plan to put people on Mars", "✔ dedicated the rest of her life to championing access to STEM education"], "a year earlier, the following year 같은 시점 표현이 함정")))
B.append(dict(src='9월 22번', stem='다음 글의 요지로 가장 적절한 것은?', body=P(Q('d2', 13, 24)), en=False, ans=4,
 opts=['정원 일은 운동 효과가 크지 않아 다른 운동과 함께 해야 한다.', '식물을 기르는 일은 노년층에게 알맞은 가벼운 취미이다.', '정원 일의 반복 작업은 집중을 흐트러뜨려 오히려 스트레스를 줄인다.',
       '자연의 효과를 누리려면 넓은 정원을 가꾸는 것이 필수적이다.', '정원 가꾸기는 신체 활동이면서 정신 건강에도 큰 도움이 된다.'],
 ex=X("앞: a fantastic form of physical activity / 뒤: Besides physical health, … profound mental health benefits", ["✘ 많은 칼로리 소모 — 운동 효과 큼", "✘ people of all ages — 노년층'만' ✘", "✘ 집중을 흐트러뜨림 ✘ → focus on the present moment", "✘ even in a small garden", "✔ 신체 + 정신 건강 모두"], "Besides A, B — A와 B를 모두 담은 선지")))
B.append(dict(src='9월 37번', stem='글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?', en=False, ans=3,
 body='<div class="given">%s</div>' % D['q37'][6][1] + P(' '.join([D['q37'][1][1], '( ① )', D['q37'][2][1], '( ② )', D['q37'][3][1], D['q37'][4][1], '( ③ )', D['q37'][5][1], '( ④ )', D['q37'][7][1], D['q37'][8][1], '( ⑤ )', D['q37'][9][1]])),
 opts=['①', '②', '③', '④', '⑤'],
 ex=X("How could you slow down more suddenly? → By putting the brakes on. → Because the brakes change your movement …", ["✘ 페달을 멈추기 전", "✘ What happens? 질문 전", "✘ '점점 느려진다' 다음엔 '더 갑자기?' 질문이 먼저", "✔ 질문(How could you ~?) 바로 뒤 대답", "✘ friction 설명 뒤 — the brakes가 이미 나온 뒤라 어색"], "질문 → 짧은 대답(By -ing) → 대답을 받는 설명(the brakes)")))
B.append(dict(src='9월 23번', stem='다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', en=False, ans=0,
 body=P(S(Q('d3', 1, 5), ('tools that translate', 'tools that ' + U('①', 'distort')), ('simply amplifying', 'simply ' + U('②', 'amplifying')), ('too far away', 'too ' + U('③', 'far') + ' away'),
         ('expanding the reach', U('④', 'expanding') + ' the reach'), ('no sensory capacity', 'no sensory ' + U('⑤', 'capacity')))),
 opts=['①', '②', '③', '④', '⑤'],
 ex=X("도구는 감각으로 못 느끼는 현상을 '번역해서(translate)' 인식하게 해 줌 → distort(왜곡하다)는 반대", ["✘ distort → translate", "✔ 신호를 '증폭'", "✔ 눈으로 보기엔 너무 '먼'", "✔ 감각의 범위를 '넓힘'", "✔ 감각 '능력'이 아예 없는 성질"], "도구의 역할 = 바꿔서(turn, change) 보여 줌")))
B.append(dict(src='9월 34번', stem='다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', en=False, ans=2,
 body=P(S(Q('q34', 1, 8), ('an alternative transport', 'an ' + U('①', 'alternative') + ' transport'), ('cannot happen without', 'cannot happen ' + U('②', 'without')), ('requires scarce and expensive', 'requires ' + U('③', 'abundant') + ' and expensive'),
         ('an undermining factor', 'an ' + U('④', 'undermining') + ' factor'), ('is seldom counted', 'is ' + U('⑤', 'seldom') + ' counted'))),
 opts=['①', '②', '③', '④', '⑤'],
 ex=X("태양광 패널에 필요한 광물은 '희귀하고(scarce)' 비싸서 캐내야 함 → abundant(풍부한)는 반대", ["✔ '대체' 교통 기반 시설", "✔ 화석 연료 '없이는' 불가능", "✘ abundant → scarce (and expensive와 짝)", "✔ 감축 노력을 '약화시키는' 요인", "✔ 비용이 '거의' 계산되지 않음"], "A and B 짝 — scarce and expensive")))
B.append(dict(src='9월 30번', stem='(A), (B), (C)의 각 네모 안에서 문맥에 맞는 낱말로 가장 적절한 것은?', en=True, ans=4,
 body=P(S(Q('d5', 1, 7), ('resources were limited', 'resources were (A) ' + BX('limited', 'abundant')), ('more open to sharing', 'more (B) ' + BX('open', 'closed') + ' to sharing'), ('decreased physical', '(C) ' + BX('decreased', 'increased') + ' physical'))),
 opts=['limited ····· closed ····· increased', 'abundant ····· open ····· decreased', 'limited ····· open ····· increased', 'abundant ····· closed ····· decreased', 'limited ····· open ····· decreased'],
 ex=X("(A) 위험이 크던 시대 = 자원이 '부족' (B) 적게 가질수록 나눔에 '열림' (C) 담장이 커질수록 사람과의 접촉 '감소'", ["✘ (B)(C) ✘", "✘ (A) abundant ✘", "✘ (C) increased ✘", "✘ (A)(B) ✘", "✔ limited – open – decreased"], "When we have less → more open / the more we have → the less we want to share")))
B.append(dict(src='9월 31번', stem='다음 글의 밑줄 친 ⓐ~ⓖ 중, 어법상 <u>틀린</u> 것만을 있는 대로 고른 것은?', en=False, ans=3,
 body=P(S(Q('d5', 9, 16), ('is not determined', 'is not ' + U('ⓐ', 'determined')), ('we are not blown', 'we are not ' + U('ⓑ', 'blown')), ('— and return to', '— and ' + U('ⓒ', 'returning') + ' to'),
          ('water seeking its', 'water ' + U('ⓓ', 'seeking') + ' its'), ('and so does the despair', 'and ' + U('ⓔ', 'so is') + ' the despair'), ("get what they've", 'get ' + U('ⓕ', 'that') + " they've"), ('— adapt.', '— ' + U('ⓖ', 'adapt') + '.'))),
 opts=['ⓐ, ⓒ', 'ⓒ, ⓔ', 'ⓑ, ⓓ, ⓖ', 'ⓒ, ⓔ, ⓕ', 'ⓒ, ⓓ, ⓔ, ⓕ'],
 ex=X("틀린 것 ⓒ returning → return(we adjust … and return 병렬) · ⓔ so is → so does(앞 동사 fades 일반동사) · ⓕ that → what(선행사 없음, get의 목적어)", ["ⓐ ✔ is not determined 수동 / ⓑ ✔ are not blown 수동", "ⓒ ✘ 동사 병렬 → return", "ⓓ ✔ water seeking(능동 분사)", "ⓔ ✘ fades(일반동사) → so does / ⓕ ✘ what = the thing which", "ⓖ ✔ the kids(복수) adapt — 사이 삽입구에 속지 않기"], "so + 대동사 + 주어(앞 동사 종류 맞추기) · 선행사 없으면 what")))
B.append(dict(src='9월 24번', stem='(A), (B), (C)의 각 네모 안에서 어법에 맞는 표현으로 가장 적절한 것은?', en=True, ans=0,
 body=P(S(Q('d3', 7, 14), ('not only is modern medicine not', 'not only (A) ' + BX('is modern medicine', 'modern medicine is') + ' not'), ('is the result of legal', '(B) ' + BX('is', 'are') + ' the result of legal'),
          ('historical evidence that animal', 'historical evidence (C) ' + BX('that', 'which') + ' animal'))),
 opts=['is modern medicine ····· is ····· that', 'is modern medicine ····· are ····· which', 'modern medicine is ····· is ····· that', 'modern medicine is ····· are ····· which', 'is modern medicine ····· is ····· which'],
 ex=X("(A) Not only가 절 앞 → 도치(is modern medicine) (B) 주어 the correlation(단수) → is (C) evidence = 내용(완전한 절) → 동격 that", ["✔ is modern medicine – is – that", "✘ (B) are ✘ (C) which ✘", "✘ (A) 도치 안 함 ✘", "✘ (A)(B)(C) ✘", "✘ (C) which 뒤엔 불완전한 절"], "not only 도치 · 주어 찾기(between ~ 수식어 건너뛰기) · 동격 that")))
B.append(dict(src='9월 40번', stem='밑줄 친 <u>see "like a camera"</u>가 다음 글에서 의미하는 바로 가장 적절한 것은?', en=True, ans=2,
 body=P(S(Q('q40', 1, 9), ('to see "like a camera."', 'to <u>see "like a camera."</u>'))),
 opts=['to remember scenes more vividly than ordinary people', 'to focus only on the most useful parts of an object', 'to see shapes and colors as they are, free from functional expectations',
       'to judge objects by their purpose before their appearance', 'to perceive the world in greater depth than a flat photograph'],
 ex=X("카메라는 모양과 색만 보고(sees only shapes and colors) 해석 없이 공평하게 기록 ↔ 우리는 쓰임(기능)에 따라 기대하며 봄", ["✘ 더 생생히 기억 — 언급 없음", "✘ 쓸모 있는 부분만 = 우리 눈의 방식", "✔ 기능적 기대 없이 모양·색 그대로", "✘ 쓰임으로 판단 = 우리 눈의 방식", "✘ 사진은 평평해서 오히려 알아보기 어려움"], "함축 = 대조되는 두 쪽(우리 눈 ↔ 카메라) 중 어느 쪽인지")))
B.append(dict(src='9월 26번', stem='Roger Payne에 관한 다음 글의 내용과 일치하지 <u>않는</u> 것은?', body=P(Q('d4', 1, 8)), en=True, ans=2,
 opts=['He earned his doctoral degree from Cornell University in 1961.', 'He showed that humpback whales use their songs to communicate.', 'His album was a commercial failure, but it still started a global movement.',
       'He founded Ocean Alliance a year after releasing his album.', 'His work led to laws that protect marine mammals.'],
 ex=X("became a surprise hit(뜻밖의 큰 성공) → commercial failure(상업적 실패)는 반대", ["✔ earned his Ph.D. from Cornell University in 1961", "✔ he showed that whales use them to communicate", "✘ surprise hit ↔ commercial failure", "✔ 1970 album → The following year(1971) Ocean Alliance", "✔ His work helped make laws that protect marine mammals"], "The following year = 1년 뒤")))
B.append(dict(src='9월 36번', stem='다음 글의 내용과 일치하지 <u>않는</u> 것은?', body=P(Q('q36', 1, 10)), en=False, ans=4,
 opts=['사막거북은 겨울에 동면하고 여름의 상당 기간을 굴속에서 지낸다.', '사막거북은 대개 비가 충분히 온 뒤에야 땅 위로 나온다.', '식물을 먹고 구덩이를 파 빗물을 모아서 물을 저장한다.',
       '방광에 담아 둔 물을 다시 몸속으로 흡수할 수 있다.', '사람이 들어 올리면 방광의 물을 비워 몸을 가볍게 한 뒤 재빨리 달아난다.'],
 ex=X("들어 올리면 겁에 질려 방광을 비움 → 귀한 물을 잃음(losing their precious water reserves). '가볍게 해서 달아난다'는 없는 내용", ["✔ hibernates during the winter and stays in its tunnel for much of the summer", "✔ only surfaces after a good rain", "✔ eating plants and digging holes to collect rain", "✔ reabsorb water back into its body", "✘ 달아나기 위해서 ✘ → 물을 잃는 위험"], "본문에 없는 '이유·목적'을 덧붙인 선지 주의")))
B.append(dict(src='9월 32번', stem='다음 글의 제목으로 가장 적절한 것은?', body=P(Q('q32', 1, 8)), en=True, ans=0,
 opts=["Adenosine: The Body's Built-in Sleep Tracker", 'How to Train Your Body to Need Less Sleep', 'Why Staying Awake Longer Sharpens the Mind', 'The Chemical That Keeps Us Awake at Night', 'Sleep Debt: A Myth Created by Modern Lifestyles'],
 ex=X("아데노신이 깨어 있는 동안 쌓여 부족한 잠을 기록하고 잠을 부름 → 몸에 내장된 수면 추적기", ["✔ keep track of lost sleep and trigger sleep", "✘ you can't become accustomed to getting less sleep", "✘ 언급 없음", "✘ 반대 — 잠을 부르는 물질", "✘ 수면 빚은 실제로 갚아야 함"], "keep track of = tracker")))
B.append(dict(src='9월 21번', stem='다음 글의 제목으로 가장 적절한 것은?', body=P(Q('d2', 1, 11)), en=True, ans=0,
 opts=['We Borrow Our Atoms from an Ancient, Shared Pool', 'How the Human Body Creates New Atoms Every Day', 'Breathing: The Only Way Atoms Enter Our Bodies', 'Why Heavy Atoms Are Younger Than the Earth', 'The Atoms We Own Disappear When We Die'],
 ex=X("원자는 우주만큼 오래됐고, 모두가 같은 원자 풀을 나누어 '빌려' 씀", ["✔ borrow + same atom pool + as old as the universe", "✘ 새 원자를 만들지 않음", "✘ 호흡은 예시(for example)", "✘ heavier atoms are older than the Sun and Earth", "✘ own ✘ / 사라지지 않고 순환"], "for example 뒤는 예시 — 제목 ✘")))
B.append(dict(src='9월 39번', stem='다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?', en=True, ans=2,
 body=P(S(Q('q39', 1, 8), ('but also her intentions and motives are relevant', 'but also <span class="blank"></span> are relevant'))),
 opts=['the results of her actions alone', 'the opinions of others around her', 'her intentions and motives', 'the rules she was taught as a child', 'the luck she has in her life'],
 ex=X("바로 뒤: A morally good person must intend to do morally good actions → 의도와 동기", ["✘ 결과'만' ✘ — not only her actions but also ~", "✘ 남의 의견 — 언급 없음", "✔ intend, intends → 의도·동기", "✘ 언급 없음", "✘ 우연(행운)은 오히려 제외"], "빈칸 다음 문장이 빈칸을 풀어 씀(intend)")))
B.append(dict(src='9월 29번', stem='다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?', en=True, ans=1,
 body=P(S(Q('d4', 10, 18), ('difficult to keep in captivity', '<span class="blank"></span>'))),
 opts=['more likely to survive in herds', 'difficult to keep in captivity', 'easy to train for farm work', 'slower to notice nearby predators', 'the most valuable game for hunters'],
 ex=X("빈칸 뒤: 우리에 넣으면 겁에 질려 죽거나 울타리에 부딪힘 → 가두어 기르기 어려움", ["✘ 무리 = 덜 예민한 종의 특징", "✔ 가두면 panic → 사육이 어려움", "✘ 반대", "✘ 예민해서 위협을 즉시 알아챔", "✘ 많이 사냥된 건 가젤 예시일 뿐 — 빈칸 뒤 우리(enclosure) 이야기와 안 맞음"], "Naturally(당연히) → 바로 뒤 문장(If put into an enclosure ~)이 근거")))
B.append(dict(src='9월 20번', stem='다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?', en=True, ans=0,
 body=P(S(Q('d1', 24, 30), ('set the tone for the rest of the class', '<span class="blank"></span>'))),
 opts=['set the tone for the rest of the class', 'are best used for checking attendance', 'matter less than the final minutes', 'should be left free for students to rest', 'are when students learn the most new material'],
 ex=X("첫 10분을 잘 쓰면 'great start' → 수업 전체의 분위기를 정함", ["✔ 나머지 수업의 분위기를 정함", "✘ 출석 확인 — 언급 없음", "✘ 반대", "✘ 쉬는 시간 ✘ — 전환·준비", "✘ 새 내용을 가장 많이 배움 ✘ — 배울 준비"], "get your class off to a great start = set the tone")))
B.append(dict(src='9월 33번', stem='다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', en=True, ans=2,
 body=P(Q('q33', 1, 7)) + '<div class="sum">Whether a measured number counts as (A) _______ depends on the (B) _______ for which it will be used.</div>',
 opts=['reliable ····· source', 'uncertain ····· distance', 'precise ····· purpose', 'significant ····· unit', 'large ····· tool'],
 ex=X("(A) Whether or not the quoted number is \"precise\" (B) depends on what I'm intending to do with it = 목적", ["✘ 출처 — 언급 없음", "✘ (A) 반대 (B) ✘", "✔ precise – purpose", "✘ (B) 단위 ✘", "✘ (A)(B) ✘"], "what I'm intending to do with it = purpose")))
B.append(dict(src='9월 35번', stem='다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', en=True, ans=0,
 body=P(Q('q35', 1, 6)) + '<div class="sum">The long-held (A) _______ of creating intelligent machines, found in ancient myths and literature, later developed into a (B) _______ field of making machines that reason and learn like humans.</div>',
 opts=['dream ····· scientific', 'fear ····· scientific', 'dream ····· literary', 'myth ····· religious', 'fear ····· literary'],
 ex=X("(A) Humans for centuries have dreamed (B) Turing test, 'artificial intelligence' → the study and practice(학문 분야)", ["✔ dream – scientific", "✘ (A) 두려움 ✘", "✘ (B) 문학 분야 ✘ — 문학은 꿈의 출처", "✘ (B) 종교 ✘", "✘ (A)(B) ✘"], "dreamed → dream / study and practice → scientific field")))
_y2b = S(Q('y2', 1, 14), ('calculations manually to', 'calculations ' + U('ⓐ', 'manually') + ' to'), ('they endured a lot', 'they ' + U('ⓑ', 'endured') + ' a lot'), ("NASA's elite space", "NASA's " + U('ⓒ', 'elite') + ' space'),
         ('The embarrassed male', 'The ' + U('ⓓ', 'delighted') + ' male'), ('a discriminatory custom', 'a ' + U('ⓔ', 'discriminatory') + ' custom'), ('"Is there a law that says I can\'t go?"', '(A) <u>"Is there a law that says I can\'t go?"</u>'))
B.append(dict(src='YBM 3과 ❸', grp='[19~20] 다음 글을 읽고 물음에 답하시오.', stem='윗글의 밑줄 친 ⓐ~ⓔ 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', body=P(_y2b), en=False, ans=3,
 opts=['ⓐ', 'ⓑ', 'ⓒ', 'ⓓ', 'ⓔ'],
 ex=X("법을 묻는 질문에 할 말이 없어 '당황한(embarrassed)' 남자 직원들이 어쩔 수 없이 들여보냄 → delighted(기뻐하는)는 반대", ["✔ 손으로 직접", "✔ 차별을 '견딤'", "✔ '정예' 연구 부서", "✘ delighted → embarrassed (had no choice but to let her in)", "✔ '차별적인' 관행"], "had no choice but to = 마지못해")))
B.append(dict(src='YBM 3과 ❸', stem='윗글의 (A)가 문맥상 의미하는 바로 가장 적절한 것은?', body='', en=True, ans=4, ctx='y2',
 opts=['She was asking for legal advice about her new job.', 'She wanted to know whether she would be punished for attending.', 'She was apologizing for breaking a rule of the division.',
       'She was complaining that the meetings were held too often.', 'She was pointing out that her exclusion was based only on custom, not on any rule.'],
 ex=X("'여자들은 보통 안 간다(didn't usually go)' = 관습일 뿐 → 법이 있느냐는 질문으로 근거 없는 차별임을 지적 → discriminatory custom을 끝냄", ["✘ 법률 상담 ✘", "✘ 처벌 걱정 ✘", "✘ 사과 ✘", "✘ 회의 빈도 ✘", "✔ 관습일 뿐 규칙이 아니라는 지적"], "usually(관습) ↔ law(규칙)")))
B.append(dict(src='YBM 3과 ❶❷', grp='[21~22] 다음 글을 읽고 물음에 답하시오.', stem='주어진 글 (A)에 이어질 내용을 순서에 맞게 배열한 것으로 가장 적절한 것은?', en=False, ans=3,
 body='<div class="ord"><p class="c">(A)</p><p>%s</p><p class="c">(B)</p><p>%s</p><p class="c">(C)</p><p>%s</p><p class="c">(D)</p><p>%s</p></div>' % (Q('y1', 2, 5), Q('y1', 11, 15), Q('y1', 16, 17), Q('y1', 7, 10)),
 opts=ORD4,
 ex=X("(A) 어린 시절·고등학교를 기다림 → (D) But 흑인은 고등학교 진학 불가 → 이사·대학 → (B) 스승과의 대화(일자리 걱정) → (C) 1935 졸업, 교사(유일한 선택)", ["✘ (B)의 스승 이야기는 대학 입학 뒤", "✘ (C)의 졸업이 먼저 ✘", "✘ (C) 다음 (B) ✘", "✔ (D)-(B)-(C)", "✘ (C)가 (B)보다 앞 ✘"], "But(대조) · By her junior year → mentor → graduated(시간 순)")))
B.append(dict(src='YBM 3과 ❶❷', stem='Katherine Johnson에 관한 윗글의 내용과 일치하는 것은?', body='', en=False, ans=1, ctx='y1',
 opts=['네 자녀 중 맏이였다.', '고등학교에 가서 대수와 기하를 배우기를 몹시 기다렸다.', '그녀의 고향에서는 흑인 학생도 고등학교에 진학할 수 있었다.', '1932년, 15세에 백인 대학에 입학했다.', '스승은 그녀에게 연구 수학자 일자리를 직접 구해 주었다.'],
 ex=X("I couldn't wait to get to high school to take algebra and geometry.", ["✘ the youngest(막내)", "✔ 대수와 기하를 배우러 고등학교에 가기를 기다림", "✘ segregated … black students could not enter high school", "✘ a black college", "✘ That will be your problem."], "youngest ↔ 맏이, black college ↔ 백인 대학")))
_q41 = S(Q('q41', 1, 14), ('encourage the customer to talk', 'encourage the customer ' + U('ⓐ', 'to talk')), ('response that stops cold', 'response that ' + U('ⓑ', 'stop') + ' cold'),
         ('you would feel the salesperson', 'you ' + U('ⓒ', 'would feel') + ' the salesperson'), ('on hearing these words', 'on ' + U('ⓓ', 'hear') + ' these words'),
         ('This almost always puts', 'This almost always ' + U('ⓔ', 'puts')), ('keep themselves accessible', U('ⓕ', 'keep') + ' themselves accessible'))
B.append(dict(src='9월 41~42번', grp='[23, 논술형 1] 다음 글을 읽고 물음에 답하시오.', stem='윗글의 밑줄 친 ⓐ~ⓕ 중, 어법상 옳은 것만을 있는 대로 고른 것은?', body=P(_q41), en=False, ans=4,
 opts=['ⓐ, ⓒ', 'ⓑ, ⓓ', 'ⓐ, ⓒ, ⓔ', 'ⓑ, ⓒ, ⓓ, ⓕ', 'ⓐ, ⓒ, ⓔ, ⓕ'],
 ex=X("옳은 것 ⓐ encourage + 목적어 + to talk · ⓒ If ~ approached, you would feel(가정법 과거) · ⓔ This(단수) puts · ⓕ should keep(조동사 + 원형)", ["ⓐ ✔ encourage A to do", "ⓑ ✘ stop → stops (선행사 a negative response 단수)", "ⓒ ✔ 가정법 과거 would + 원형", "ⓓ ✘ hear → hearing (on -ing ~하자마자) / ⓔ ✔ This puts", "ⓕ ✔ should give … and keep(병렬)"], "on -ing = ~하자마자 · 관계사절 동사는 선행사에 수 일치")))
EX[2] = B
W2 = [
 dict(n='논술형 1', src='9월 41~42번', ctx='q41', pts=3.0, stem='윗글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 가장 적절한 말을 <u>본문에서 찾아</u> 각각 한 단어로 쓰시오. [총 3.0점]',
      body='<div class="sum">Asking "May I help you?" tends to put customers on the (A) _______, so salespeople should create a (B) _______ environment where customers feel there is no rush.</div>',
      blanks=[('(A)', ['defensive', 'defense'], False, 1.5), ('(B)', ['comfortable'], False, 1.5)], model='(A) defensive (B) comfortable',
      ex=X("(A) put them on the defensive / on the defense (B) promote a comfortable environment", ["(A) defensive (본문 둘째 줄 on the defensive · 여덟째 줄 on the defense 모두 정답)", "(B) comfortable — environment를 꾸미는 형용사"], "요약문의 덩어리(put ~ on the ___, a ___ environment)를 본문에서 그대로 찾기")),
 dict(n='논술형 2', src='9월 18번', pts=4.0, grp='【논술형 2】 다음 글을 읽고 물음에 답하시오. [총 4.0점]', stem='1-1) 윗글의 밑줄 친 ⓐ~ⓓ 중, 어법상 낱말의 쓰임이 적절하지 <u>않은</u> 것을 두 개 골라 맞게 고치시오. (단, &lt;예시&gt;와 같은 형식으로 쓸 것: ⓔ is → are) [2.0점]<br>1-2) 윗글의 내용을 한 문장으로 요약하고자 한다. 빈칸에 들어갈 말을 &lt;조건&gt;에 맞게 쓰시오. [2.0점]',
      body=P(S(Q('d1', 1, 11), ('to discuss an important', U('ⓐ', 'to discuss about') + ' an important'), ('5 p.m., which many', '5 p.m., ' + U('ⓑ', 'what') + ' many'), ('those preparing for', 'those ' + U('ⓒ', 'preparing') + ' for'), ('ask you to extend', 'ask you ' + U('ⓓ', 'to extend')))) +
           '<div class="sum">The student council president asks the principal to ____________________.</div><div class="cond">&lt;조건&gt; ◦ extend, so that, students, more time을 반드시 넣을 것 ◦ 주어진 단어의 형태를 바꾸지 말 것 ◦ 필요한 경우 단어를 추가하되, 13단어 이하로 쓸 것</div>',
      blanks=[('1-1 첫째', ['ⓐ to discuss about → to discuss', 'ⓐ discuss about → discuss', 'a to discuss about → to discuss'], True, 1.0), ('1-1 둘째', ['ⓑ what → which', 'b what → which'], True, 1.0),
              ('1-2', ["extend the library's hours so that students can have more time to study"], True, 2.0)],
      model="1-1 ⓐ to discuss about → to discuss / ⓑ what → which   1-2 (예) extend the library's hours so that students can have more time to study",
      ex=X("ⓐ discuss는 타동사(about ✘) · ⓑ 콤마 뒤 앞 절(the library closes at 5 p.m.) 전체를 받는 계속적 용법 which (what ✘)", ["ⓒ ✔ those (who are) preparing / ⓓ ✔ ask A to do", "1-2 extend … so that students can have more time (to study / to use its resources)"], "discuss·mention·reach = 전치사 없이 / 콤마 + which")),
 dict(n='논술형 3', src='9월 19번', pts=3.0, grp='【논술형 3】 다음 글의 빈칸에 들어갈 말을 &lt;조건&gt;에 맞게 쓰시오. [3.0점]', stem='',
      body=P(S(Q('d1', 13, 22), ('— that whatever happened I could be involved in one of the productions', '— ____________________________'))) +
           '<div class="cond">&lt;조건&gt; ◦ 다음 주어진 단어들을 모두 한 번씩만 사용할 것: <u>that, whatever, happen, I, could, involve, be, in, one of the productions</u> ◦ 단어를 추가하지 말 것 ◦ 필요한 경우 어법에 맞게 어형을 바꿀 것</div>',
      blanks=[('', ['that whatever happened I could be involved in one of the productions', 'that whatever happened, I could be involved in one of the productions'], False, 3.0)],
      model='that whatever happened I could be involved in one of the productions',
      ex=X("whatever happened(무슨 일이 일어나든) + I could be involved in(수동: 참여하게 되다) — 과거 시제에 맞춰 happen → happened, involve → involved", ["whatever + 동사(과거) = 무엇이 ~하든", "be involved in ~에 참여하다(could + be + p.p.)"], "복합관계대명사 whatever · be involved in")),
]
WR = {1: W1, 2: W2}
for k, items in EX.items():
    assert len(items) == 23, (k, len(items))
    for i, it in enumerate(items):
        assert len(it['opts']) == 5 and len(it['ex'][1]) == 5, (k, i + 1)
    from collections import Counter
    print(k, '회 정답', ''.join(C[it['ans']] for it in items), dict(Counter(C[it['ans']] for it in items)))

# 12/5 중산고1 최종 적중예상 3·4회 — 지난 시험지 모양(번호별 유형 같음), 선생님: 서술형 안 나옴 → 선택형 23만, 100점(1·2회 배점 +0.4, 7·16번 +0.8)
# 1·2회와 같은 지문·같은 유형 조합은 피함. 지문 원문 그대로(Q), 바꾼 곳만 S()로 assert
from spec import Q, S, U, BX, P, C, X, D
PTS = [round(p + 0.4 + (0.4 if i in (6, 15) else 0), 1) for i, p in enumerate([3.3, 3.3, 3.5, 3.7, 3.9, 3.9, 4.5, 4.1, 4.3, 3.3, 3.3, 3.5, 3.7, 4.5, 4.3, 4.7, 4.1, 4.1, 3.9, 4.3, 3.5, 3.7, 4.6])]
assert round(sum(PTS), 1) == 100.0, sum(PTS)
ORD4 = ['(B) - (D) - (C)', '(C) - (B) - (D)', '(C) - (D) - (B)', '(D) - (B) - (C)', '(D) - (C) - (B)']
def mk(src, stem, body, opts, ans, ex, en=False, pos=None, grp=None):
    core, notes, point = ex
    if pos is not None:
        o, nt = list(opts[1:]), list(notes[1:]); o.insert(pos, opts[0]); nt.insert(pos, notes[0]); opts, notes, ans = o, nt, pos
    d = dict(src=src, stem=stem, body=body, opts=opts, ans=ans, en=en, ex=(core, notes, point))
    if grp: d['grp'] = grp
    return d
def L(did, k): return D[did][k][1]
def insb(given, parts): return '<div class="given">%s</div>' % given + P(' '.join(('( %s )' % x) if x in C else x for x in parts))
def ordb(a, b, c, d): return '<div class="ord"><p class="c">(A)</p><p>%s</p><p class="c">(B)</p><p>%s</p><p class="c">(C)</p><p>%s</p><p class="c">(D)</p><p>%s</p></div>' % (a, b, c, d)
def sumb(body, s): return P(body) + '<p style="text-align:center">⬇</p><div class="given">%s</div>' % s
AB = lambda *ps: ['%s ····· %s' % p for p in ps]
NUMS = ['①', '②', '③', '④', '⑤']
EX = {}
# ═══════════════════ 3회 ═══════════════════
A = []
A.append(mk('YBM 3과 ❸', 'Katherine Johnson에 관한 다음 글의 내용과 일치하지 <u>않는</u> 것은?', P(Q('y2', 1, 14)), [
 '회의에 참석하겠다고 하자 남자 동료들은 법 조항을 근거로 거절했다.', '1953년이 되어서야 NASA 현장 센터에서 일자리를 얻었다.', '흑인 계산원들은 사무실 분리와 \'girl\'이라는 호칭 같은 차별을 겪었다.',
 '정예 우주 연구 부서에서 유일한 흑인 여성 직원이었다.', '1960년에 다른 엔지니어와 함께 우주선을 궤도에 올리는 방법에 관한 논문을 썼다.'], 0,
 X("동료들은 'the girls didn't usually go(여자들은 보통 안 간다)'고 했을 뿐 → 법을 물은 쪽은 Katherine", ["✘ 법을 근거로 거절 ✘ — 관습일 뿐, 법을 물은 건 Katherine", "✔ It was not until 1953 that ~", "✔ segregation in the office, referred to as \"girl\"", "✔ the only black female member", "✔ with another engineer"], "누가 한 말인지(동료 ↔ Katherine) 바꿔치기"), pos=0))
A.append(mk('9월 30번', '다음 글의 요지로 가장 적절한 것은?', P(Q('d5', 1, 7)), [
 '가진 것이 많아질수록 나누려는 마음이 줄고 다른 사람들의 현실과 멀어지기 쉽다.', '유목 부족처럼 여행자를 환대하는 문화를 적극적으로 배워야 한다.', '자원이 부족할 때 서로 협력하면 오히려 생존이 위협받는다.',
 '안전을 위해 울타리를 높이고 보안 시설을 강화하는 것이 바람직하다.', '풍요로운 사회일수록 사람들 사이의 관계가 더 긴밀해진다.'], 0,
 X("[바꿔 말하기] the more we have, the less we want to share + disconnection or blindness to reality → 많이 가질수록 덜 나누고 현실과 멀어짐", ["✔", "✘ 유목 부족은 예시", "✘ 정반대(적을 때 나눔)", "✘ 울타리 = 비판의 예", "✘ 정반대(단절)"], "Ironically 문장 + 마지막 문장"), pos=3))
A.append(mk('9월 40번', '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?', insb(L('q40', 6), [L('q40', 1), L('q40', 2), L('q40', 3), '①', L('q40', 4), '②', L('q40', 5), '③', L('q40', 7), '④', L('q40', 8), '⑤', L('q40', 9)]),
 NUMS, 2, X("The camera ~ sees only shapes and colors → 바로 뒤 It(= the camera) documents the world impartially", ["✘ 망치 예시 중간", "✘ 망치 예시 중간", "✔ see 'like a camera' → The camera → It documents", "✘ It이 카메라를 가리키려면 주어진 문장이 앞에", "✘"], "뒤 문장의 It이 가리킬 말")))
A.append(mk('9월 38번', '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?',
 P(S(Q('q38', 1, 8), ('allow random access', 'allow ' + U('①', 'random') + ' access'), ('range of special effects', 'range of ' + U('②', 'special') + ' effects'), ('makes it easy for', 'makes it ' + U('③', 'difficult') + ' for'),
     ('length automatically', 'length ' + U('④', 'automatically')), ('had to be retyped', 'had to be ' + U('⑤', 'retyped')))), NUMS, 2,
 X("Another highlight(또 다른 장점) = 원하는 장면을 '쉽게' 찾게 함 → difficult는 반대", ["✔ 아무 장면에나 바로(random) 접근", "✔ 특수 효과", "✘ difficult → easy (highlight = 장점)", "✔ 길이를 자동으로 조정", "✔ 타자기는 전부 다시 쳐야 함"], "highlight(장점)와 어울리는 말")))
A.append(mk('9월 35번', '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?',
 P(S(Q('q35', 1, 6), ('could become intelligent', 'could become ' + U('①', 'intelligent')), ('since ancient Greece', 'since ' + U('②', 'ancient') + ' Greece'), ('and thinking machines', 'and ' + U('③', 'thinking') + ' machines'),
     ('test to measure', 'test to ' + U('④', 'measure')), ('replacing the previously', U('⑤', 'restoring') + ' the previously'))), NUMS, 4,
 X("'artificial intelligence'라는 말을 만들어 예전 표현 'automata studies'를 '대신함(replacing)' → restoring(되살림)은 반대", ["✔ 지능을 가질 수 있는 기계", "✔ 고대 그리스", "✔ 생각하는 기계", "✔ 기계의 지능을 '측정'", "✘ restoring → replacing (previously used = 예전에 쓰던)"], "coined(새로 만듦) ↔ 예전 표현")))
A.append(mk('9월 36번', '(A), (B), (C)의 각 네모 안에서 문맥에 맞는 낱말로 가장 적절한 것은?',
 P(S(Q('q36', 1, 10), ('It avoids it', 'It (A) ' + BX('avoids', 'endures') + ' it'), ('its life immobile', 'its life (B) ' + BX('immobile', 'active')), ('losing their precious', '(C) ' + BX('losing', 'storing') + ' their precious'))),
 ['avoids ····· immobile ····· losing', 'endures ····· immobile ····· losing', 'avoids ····· active ····· losing', 'avoids ····· immobile ····· storing', 'endures ····· active ····· storing'], 0,
 X("(A) 더위를 '피함'(동면·굴) (B) 삶의 90%를 '움직이지 않음' (C) 겁에 질려 방광을 비움 → 물을 '잃음'", ["✔", "✘ (A) 견딤 ✘ — 피함", "✘ (B) 활동적 ✘", "✘ (C) 저장 ✘ — empty their bladders", "✘"], "simple solution = 피하기 / empty → losing"), en=True, pos=1))
_t33 = S(Q('q33', 1, 7), ('uncertainty is relative', 'uncertainty ' + U('ⓐ', 'is relatively')), ('Take, for example', U('ⓑ', 'Take') + ', for example'), ('as measured at', 'as ' + U('ⓒ', 'measured') + ' at'),
         ('using six significant', U('ⓓ', 'use') + ' six significant'), ('distance is larger', 'distance ' + U('ⓔ', 'is') + ' larger'), ('therefore depends on', 'therefore ' + U('ⓕ', 'depend') + ' on'), ('need to know', 'need ' + U('ⓖ', 'to know')))
A.append(mk('9월 33번', '다음 글의 밑줄 친 ⓐ~ⓖ 중, 어법상 <u>틀린</u> 것만을 있는 대로 고른 것은?', P(_t33), ['ⓐ, ⓓ, ⓕ', 'ⓑ, ⓓ', 'ⓐ, ⓒ, ⓔ', 'ⓓ, ⓕ, ⓖ', 'ⓐ, ⓑ, ⓕ, ⓖ'], 0,
 X("틀린 것 ⓐ is relatively → is relative(be동사 보어 = 형용사) · ⓓ use → using(동명사 주어 + means) · ⓕ depend → depends(주어 Whether절 = 단수)",
   ["ⓐ ✘ / ⓑ ✔ 명령문 Take", "ⓒ ✔ (거리가) 측정된 / ⓓ ✘", "ⓔ ✔ 주어 the uncertainty 단수", "ⓕ ✘ Whether or not ~ 절 주어 → depends", "ⓖ ✔ need + to부정사"], "동명사·명사절 주어 = 단수 / be + 형용사"), pos=3))
A.append(mk('9월 37번', '(A), (B), (C)의 각 네모 안에서 어법에 맞는 표현으로 가장 적절한 것은?',
 P(S(Q('q37', 1, 12), ('is now acting', 'is now (A) ' + BX('acting', 'acted')), ('movement, making you', 'movement, (B) ' + BX('making', 'made') + ' you'), ('which tends to', 'which (C) ' + BX('tends', 'tend') + ' to'))),
 ['acting ····· making ····· tends', 'acted ····· making ····· tends', 'acting ····· made ····· tends', 'acting ····· making ····· tend', 'acted ····· made ····· tend'], 0,
 X("(A) 힘이 '작용하고 있는'(진행, 자동사) (B) 분사구문(결과) making you slow down (C) 선행사 the force called friction(단수) → tends", ["✔", "✘ (A) act는 자동사 — 수동 ✘", "✘ (B) 동사 두 개 연결 ✘", "✘ (C) 단수 → tends", "✘"], "자동사는 수동 불가 / 분사구문 / 수 일치"), en=True, pos=0))
A.append(mk('9월 31번', '밑줄 친 <u>like water seeking its own level</u>이 다음 글에서 의미하는 바로 가장 적절한 것은?', P(S(Q('d5', 9, 16), ('like water seeking its own level', '<u>like water seeking its own level</u>'))), [
 'we naturally drift back to our usual state of well-being', 'our emotions keep changing with every new event', 'we are pulled toward more and more extreme feelings', 'people find their happiness in nature', 'we always need other people to stay balanced'], 0,
 X("[바꿔 말하기] return to our personal default level / pulled toward our baseline → 원래 행복 수준으로 돌아감", ["✔", "✘ not blown in a completely new direction", "✘ 정반대(기준선으로)", "✘ 함정: water = 자연으로 착각", "✘"], "비유 바로 뒤 we are pulled toward our baseline"), en=True, pos=1))
A.append(mk('9월 26번', 'Roger Payne에 관한 다음 글의 내용과 일치하지 <u>않는</u> 것은?', P(Q('d4', 1, 8)), [
 '1967년에 고래 노래를 담은 음반을 냈다.', '1935년에 맨해튼에서 태어났다.', '음반을 낸 이듬해에 Ocean Alliance를 세웠다.', '평생 100번이 넘는 연구 여행을 이끌었다.', '오디세이 항해에서는 해양 오염을 연구했다.'], 0,
 X("1967년 = 혹등고래 소리를 발견한 해 / 음반은 1970년", ["✘ 1967 발견, 음반은 1970", "✔ born in Manhattan in 1935", "✔ The following year (1971)", "✔ more than 100 research trips", "✔ which studied ocean pollution"], "연도와 사건 짝"), pos=3))
A.append(mk('9월 32번', '다음 글의 내용과 일치하지 <u>않는</u> 것은?', P(Q('q32', 1, 8)), [
 '아데노신은 잠을 자는 동안 혈액에 쌓인다.', '잠을 미루어도 결국 잠을 잘 수밖에 없게 된다.', '아데노신은 깨어 있는 시간이 길어질수록 쌓인다.', '며칠 잠이 부족하면 더 오래 자서 갚아야 할 수면 부채가 생긴다.', '몸이 필요로 하는 것보다 적은 잠에 익숙해질 수 없다.'], 0,
 X("builds up as time awake increases / While you sleep, your body breaks down the adenosine", ["✘ 잘 때는 분해(쌓이는 건 깨어 있을 때)", "✔ eventually ~ forced to get some sleep", "✔", "✔ sleep debt ~ sleeping longer", "✔ can't become accustomed"], "쌓임(깨어 있을 때) ↔ 분해(잘 때)"), pos=0))
A.append(mk('9월 34번', '다음 글의 제목으로 가장 적절한 것은?', P(Q('q34', 1, 8)), [
 'Building a Green Future Still Depends on Fossil Energy', 'Solar Panels: A Cheap and Simple Answer to Climate Change', 'Transport Infrastructure: The Key to Lower Emissions', 'Energy Supply Plans That Count Every Cost', 'Concrete and Steel: Materials of the Past'], 0,
 X("[바꿔 말하기] This transformation cannot happen without fossil fuels → 친환경 미래를 짓는 데도 화석 에너지가 필요", ["✔", "✘ 정반대(희소하고 비싼 광물)", "✘ 함정: transport infrastructure — 만들어야 할 것 중 하나", "✘ 정반대(seldom counted)", "✘ 함정: concrete·steel — 예시"], "Thus ~ / This is not only expensive ~"), en=True, pos=1))
A.append(mk('9월 20번', '다음 글의 제목으로 가장 적절한 것은?', P(Q('d1', 24, 30)), [
 'Make the First Minutes Count: Open Class with a Routine', 'Why Students Are Always Late', 'How to Finish Class on Time', 'Ten Minutes of Rest Before Learning', "The Pressure of Teachers' Busy Schedules"], 0,
 X("[바꿔 말하기] establish an opening routine / The first minutes set the tone → Make the First Minutes Count", ["✔", "✘ 함정: late — 결과일 뿐", "✘ 끝내는 시간 ✘", "✘ 쉬는 시간 ✘", "✘ 함정: pressing demands — 배경"], "In summary 문장"), en=True, pos=3))
A.append(mk('9월 21번', '다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?', P(S(Q('d2', 1, 11), ('your body; you borrow them.', 'your body; ' + '_' * 18 + '.'))), [
 'you borrow them', 'you create them', 'they disappear forever', 'they belong only to you', 'you can never lose them'], 0,
 X("own(소유) ↔ borrow(빌림) / 원자는 들어왔다가 나가고 사람 사이를 순환 → 잠시 빌리는 것", ["✔", "✘", "✘ 순환함", "✘ 정반대", "✘ leave your body"], "You don't own ~; 뒤는 반대 개념"), en=True, pos=2))
A.append(mk('9월 24번', '다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?', P(S(Q('d3', 7, 14), ('the result of legal necessity, not', 'the result of ' + '_' * 18 + ', not'))), [
 'legal necessity', 'scientific proof', 'public demand', 'medical progress', 'random chance'], 0,
 X("법이 모든 신약·기구·수술을 먼저 동물에게 시험하도록 정함 → 상관관계는 '법적 필요'의 결과", ["✔ Since the law prescribes ~", "✘ not evidence that ~", "✘", "✘", "✘"], "Since the law prescribes → Consequently"), en=True, pos=0))
A.append(mk('9월 23번', '다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?', P(S(Q('d3', 1, 5), ('Other instruments turn signals that we cannot perceive into ones that we can observe.', 'Other instruments ' + '_' * 18 + '.'))), [
 'turn signals that we cannot perceive into ones that we can observe', 'make our natural senses completely unnecessary', 'block signals that could harm our senses',
 'record only what our eyes can already see', 'weaken signals that are too strong for us'], 0,
 X("뒤 Some of these = 범위를 넓혀 보이게(자외선 → 이미지, 못 듣는 소리 → 들리게) → 못 느끼는 신호를 느끼게 바꿈", ["✔", "✘", "✘", "✘ 이미 보이는 것 ✘", "✘"], "Some of these ~ / Alternatively ~ 가 빈칸을 풀어 줌"), en=True, pos=1))
A.append(mk('9월 19번', '다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?',
 sumb(Q('d1', 13, 22), 'While waiting for the result of the audition, the narrator felt ___(A)___, but after hearing the news, she became ___(B)___.'),
 AB(('nervous', 'excited'), ('bored', 'relieved'), ('nervous', 'disappointed'), ('calm', 'worried'), ('excited', 'nervous')), 0,
 X("[바꿔 말하기] shaky all over, chewing my thumbnail → (A) nervous / a little rush of excitement → (B) excited", ["✔", "✘ (A)", "✘ (B) 실망 ✘", "✘", "✘ 순서 반대"], "심경 변화: 초조 → 설렘"), en=True, pos=3))
A.append(mk('9월 29번', '다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?',
 sumb(Q('d4', 10, 18), 'Because nervous species like gazelles tend to ___(A)___ when they are confined, they have never been ___(B)___.'),
 AB(('panic', 'domesticated'), ('adapt', 'hunted'), ('panic', 'studied'), ('relax', 'domesticated'), ('fight', 'feared')), 0,
 X("[바꿔 말하기] If put into an enclosure, they are likely to panic → (A) panic / no gazelle species has ever been domesticated → (B)", ["✔", "✘", "✘ (B)", "✘ (A)", "✘"], "enclosure = confined"), en=True, pos=4))
_y3 = S(Q('y3', 1, 14), ("Katherine's remarkable calculations", "Katherine's " + U('ⓐ', 'remarkable') + ' calculations'), ('many minor errors', 'many ' + U('ⓑ', 'minor') + ' errors'), ('who was concerned about', 'who was ' + U('ⓒ', 'concerned') + ' about'),
        ('the pioneering American astronauts', 'the ' + U('ⓓ', 'pioneering') + ' American astronauts'), ("I'm good to go", "(A) <u>I'm good to go</u>"), ('refused to be limited', U('ⓔ', 'agreed') + ' to be limited'))
A.append(mk('YBM 3과 ❹❺', '윗글의 밑줄 친 ⓐ~ⓔ 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', P(_y3), ['ⓐ', 'ⓑ', 'ⓒ', 'ⓓ', 'ⓔ'], 4,
 X("오바마: 성별·인종에 대한 사회의 기대에 갇히기를 '거부했다(refused)' → agreed(동의했다)는 반대", ["✔ 놀라운 손 계산", "✔ 작은 오류", "✔ 정확도를 '걱정한'", "✔ '선구적인' 우주비행사", "✘ agreed → refused (while expanding the boundaries)"], "while expanding the boundaries와 같은 방향"), grp='[19~20] 다음 글을 읽고 물음에 답하시오.'))
A.append(mk('YBM 3과 ❹❺', "윗글의 (A)가 문맥상 의미하는 바로 가장 적절한 것은?", '', [
 "I'm confident and ready to fly.", 'I will check the numbers myself.', 'I want to go home now.', 'I need a better computer first.', "I'm giving up the mission."], 0,
 X("Katherine이 숫자가 맞다고 하면 → 나는 '출발할 준비가 됐다' (그만큼 그녀의 계산을 믿음)", ["✔", "✘ 그녀에게 확인을 맡김", "✘", "✘ 컴퓨터를 못 믿음", "✘"], "good to go = 준비 완료"), en=True, pos=0))
A.append(mk('9월 41~42번', '주어진 글 (A)에 이어질 내용을 순서에 맞게 배열한 것으로 가장 적절한 것은?', ordb(Q('q41', 1, 3), Q('q41', 12, 14), Q('q41', 4, 8), Q('q41', 9, 11)), ORD4, 2,
 X("(A) 최악의 네 단어, 더 나은 질문 예 → (C) 점원이 신경 안 쓴다고 느낌, 몸서리, 곤경에 처한 듯 → 방어 → (D) 'No, thank you' → 압박받으면 판매 없음 → (B) 편안한 분위기, 둘러보게", ["✘", "✘", "✔ (C)-(D)-(B)", "✘ (D)의 No, thank you는 방어 이야기 뒤", "✘"], "on the defense → \"No, thank you\" → The approach has to ~"), grp='[21~22] 다음 글을 읽고 물음에 답하시오.'))
A.append(mk('9월 41~42번', '윗글의 내용과 일치하는 것은?', '', [
 '점원은 혼자 둘러보고 싶은 손님에게 명함을 주고 가까이 있어야 한다.', '"May I help you?"는 손님이 대화를 시작하도록 돕는다.', '대부분의 손님은 이 질문을 들으면 바로 도움을 요청한다.', '훈련을 잘 받은 점원일수록 이 표현을 자주 쓴다.', '손님이 압박을 느끼면 더 빨리 물건을 산다.'], 0,
 X("give customers their business cards and keep themselves accessible", ["✔", "✘ don't encourage the customer to talk", "✘ \"No, thank you\" is usually the immediate response", "✘ untrained and uninterested salespeople", "✘ won't make any sales"], "untrained ↔ 훈련 잘 받은"), pos=1))
_g22 = S(Q('d2', 13, 24), ('help improve strength', U('ⓐ', 'help improve') + ' strength'), ('can burn many', U('ⓑ', 'can burning') + ' many'), ('those who find', 'those who ' + U('ⓒ', 'finds')),
         ('fit, making it', 'fit, ' + U('ⓓ', 'making') + ' it'), ('Tending to plants', U('ⓔ', 'Tending') + ' to plants'), ('moment, reducing stress', 'moment, ' + U('ⓕ', 'reduced') + ' stress'))
A.append(mk('9월 22번', '다음 글의 밑줄 친 ⓐ~ⓕ 중, 어법상 옳은 것만을 있는 대로 고른 것은?', P(_g22), ['ⓐ, ⓓ, ⓔ', 'ⓑ, ⓒ', 'ⓐ, ⓒ, ⓕ', 'ⓓ, ⓔ, ⓕ', 'ⓐ, ⓑ, ⓓ, ⓔ'], 0,
 X("옳은 것 ⓐ help + 동사원형 · ⓓ 분사구문(결과) making · ⓔ 동명사 주어 Tending", ["ⓐ ✔ help (to) 동사원형", "ⓑ ✘ can burning → can burn", "ⓒ ✘ finds → find (선행사 those 복수)", "ⓓ ✔ / ⓔ ✔", "ⓕ ✘ reduced → reducing (분사구문, 능동)"], "조동사 + 동사원형 / 선행사 수 일치 / 분사구문 능동"), pos=4))
EX[3] = A
# ═══════════════════ 4회 ═══════════════════
B = []
B.append(mk('9월 19번', '다음 글의 내용과 일치하지 <u>않는</u> 것은?', P(Q('d1', 13, 22)), [
 '\'I\'는 오디션에서 주인공 역할을 맡게 되었다.', '벽시계를 보니 10시였다.', '결과를 기다리며 손톱을 깨물고 발을 떨었다.', '전화는 아빠가 받았다.', '어떤 작품에든 참여할 수 있다는 생각에 설렜다.'], 0,
 X("second senior munchkin(두 번째 선배 먼치킨) = 주인공이 아님", ["✘ 주인공 ✘", "✔ 10:00", "✔ chewing my thumbnail and jiggling my feet", "✔ Dad answered", "✔ whatever happened I could be involved"], "역할 이름에 속지 말기"), pos=4))
B.append(mk('9월 39번', '다음 글의 요지로 가장 적절한 것은?', P(Q('q39', 1, 8)), [
 '도덕적으로 좋은 사람이 되려면 좋은 의도와 함께 실제로 좋은 결과도 있어야 한다.', '사람은 행동의 결과만으로 도덕적으로 평가해야 한다.', '의도가 좋다면 결과와 상관없이 도덕적으로 좋은 사람이다.', '코미디 영화는 사람들의 도덕 판단을 흐리게 한다.', '칸트의 도덕 이론은 오늘날에도 그대로 적용된다.'], 0,
 X("[바꿔 말하기] intentions and motives are relevant + But actual consequences are important / some results are necessary", ["✔", "✘ 결과만 ✘ — 의도도", "✘ 결과도 필요", "✘ 함정: slapstick movies — 예", "✘ contrary to Kant"], "not only A but also B / But ~ important"), pos=0))
B.append(mk('9월 29번', '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?', insb(L('d4', 15), [L('d4', 10), L('d4', 11), '①', L('d4', 12), '②', L('d4', 13), '③', L('d4', 14), '④', L('d4', 16), '⑤', L('d4', 17), L('d4', 18)]),
 NUMS, 3, X("That's true(그건 사실이다) = 앞 문장(가두면 겁에 질려 죽거나 부딪힘) → for example, of gazelles → 가젤 이야기 시작", ["✘", "✘", "✘", "✔", "✘ 길들일 기회 이야기 뒤엔 That's true가 가리킬 말이 없음"], "That's true가 가리키는 문장")))
B.append(mk('9월 33번', '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?',
 P(S(Q('q33', 1, 7), ('uncertainty difficult for', 'uncertainty ' + U('①', 'difficult') + ' for'), ('seems relatively precise', 'seems relatively ' + U('②', 'rough')), ('is larger than', 'is ' + U('③', 'larger') + ' than'),
     ('here is fine', 'here is ' + U('④', 'fine')), ('distances more accurately', 'distances more ' + U('⑤', 'accurately')))), NUMS, 1,
 X("여섯 자리면 백만분의 일 정확도 → 비교적 '정밀해(precise)' 보임 → rough(대략적인)는 반대", ["✔ 이해하기 어렵게", "✘ rough → precise (after all ~ one part in a million)", "✔ 뉴욕~시카고보다 큰 오차", "✔ 해 뜨는 분이면 충분", "✔ 위성은 더 정확히"], "after all(어쨌든) 뒤 근거와 맞추기")))
B.append(mk('9월 21번', '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?',
 P(S(Q('d2', 1, 11), ('nearly as old as', 'nearly as ' + U('①', 'old') + ' as'), ('The remaining atoms', 'The ' + U('②', 'remaining') + ' atoms'), ('you borrow them', 'you ' + U('③', 'produce') + ' them'),
     ('a grand scale', 'a ' + U('④', 'grand') + ' scale'), ('will follow you', 'will ' + U('⑤', 'follow') + ' you'))), NUMS, 2,
 X("원자를 '소유'하지 않음 → 잠시 '빌림(borrow)' → produce(만들어 냄)는 맞지 않음", ["✔ 우주만큼 오래된", "✔ 나머지 원자", "✘ produce → borrow (You don't own ~)", "✔ 거대한 규모로 재활용", "✔ 뒤를 이을 사람들"], "own ↔ borrow")))
B.append(mk('9월 35번', '(A), (B), (C)의 각 네모 안에서 문맥에 맞는 낱말로 가장 적절한 것은?',
 P(S(Q('q35', 1, 6), ('become intelligent', 'become (A) ' + BX('intelligent', 'ignorant')), ('McCarthy coined', 'McCarthy (B) ' + BX('coined', 'rejected')), ('endowed by', '(C) ' + BX('endowed', 'deprived') + ' by'))),
 ['intelligent ····· coined ····· endowed', 'ignorant ····· coined ····· endowed', 'intelligent ····· rejected ····· endowed', 'intelligent ····· coined ····· deprived', 'ignorant ····· rejected ····· deprived'], 0,
 X("(A) 지능을 가진 기계를 꿈꿈 (B) 'artificial intelligence'라는 말을 만듦(coined) (C) 추론·학습 능력을 '부여받은'(endowed)", ["✔", "✘ (A)", "✘ (B) 거부 ✘", "✘ (C) 빼앗긴 ✘", "✘"], "replacing the previously used expression → 새로 만든 말"), en=True, pos=2))
_t38 = S(Q('q38', 1, 8), ('systems that allow random', 'systems that ' + U('ⓐ', 'allows') + ' random'), ('without having to fast forward', 'without ' + U('ⓑ', 'having') + ' to fast forward'),
         ('can create a range', 'can ' + U('ⓒ', 'create') + ' a range'), ('process that makes it easy', 'process that ' + U('ⓓ', 'makes') + ' it easy'), ('added or removed', 'added or ' + U('ⓔ', 'removing')),
         ('was like composing', 'was like ' + U('ⓕ', 'composing')), ('it is easily deleted', 'it is easily ' + U('ⓖ', 'deleting')))
B.append(mk('9월 38번', '다음 글의 밑줄 친 ⓐ~ⓖ 중, 어법상 <u>틀린</u> 것만을 있는 대로 고른 것은?', P(_t38), ['ⓐ, ⓔ, ⓖ', 'ⓑ, ⓔ', 'ⓐ, ⓒ, ⓕ', 'ⓓ, ⓔ, ⓖ', 'ⓐ, ⓑ, ⓖ'], 0,
 X("틀린 것 ⓐ allows → allow(선행사 systems 복수) · ⓔ removing → removed(can be added or removed, 수동 병렬) · ⓖ deleting → deleted(수동)",
   ["ⓐ ✘ / ⓑ ✔ without + 동명사", "ⓒ ✔ can + 동사원형", "ⓓ ✔ 선행사 process 단수", "ⓔ ✘ / ⓕ ✔ like(전치사) + 동명사", "ⓖ ✘ is easily deleted (and fixed)"], "선행사 수 일치 / be p.p. 병렬"), pos=1))
B.append(mk('9월 34번', '(A), (B), (C)의 각 네모 안에서 어법에 맞는 표현으로 가장 적절한 것은?',
 P(S(Q('q34', 1, 8), ('panels requires scarce', 'panels (A) ' + BX('requires', 'require') + ' scarce'), ('minerals which must', 'minerals (B) ' + BX('which', 'what') + ' must'), ('the faster we', 'the (C) ' + BX('faster', 'fast') + ' we'))),
 ['requires ····· which ····· faster', 'require ····· which ····· faster', 'requires ····· what ····· faster', 'requires ····· which ····· fast', 'require ····· what ····· fast'], 0,
 X("(A) 주어 Production(단수) → requires (B) 선행사 minerals → which (C) the 비교급 ~, the 비교급 → the harder ~, the faster", ["✔", "✘ (A) of solar panels에 속음", "✘ (B) 선행사 있음 → what ✘", "✘ (C) 비교급", "✘"], "of 뒤 복수명사 함정 / the 비교급 짝"), en=True, pos=4))
B.append(mk('9월 30번', '밑줄 친 <u>starts to create a disconnection or blindness to reality</u>가 다음 글에서 의미하는 바로 가장 적절한 것은?',
 P(S(Q('d5', 1, 7), ('starts to create a disconnection or blindness to reality', '<u>starts to create a disconnection or blindness to reality</u>'))), [
 'makes us lose sight of how other people actually live and what they need', 'helps us see the world more clearly than before', 'makes us travel to more places in search of food', 'forces us to build bigger houses for safety', 'teaches us to share more with strangers'], 0,
 X("[바꿔 말하기] decreased physical interaction with the 'common folk' → 다른 사람들의 실제 삶과 필요를 못 보게 됨", ["✔", "✘ 정반대", "✘ 함정: travelers — 유목 부족 예", "✘ 함정: fences — 원인일 뿐", "✘ 정반대"], "blindness = 못 봄 → 무엇을? (보통 사람들의 현실)"), en=True, pos=0))
B.append(mk('YBM 3과 ❶❷', 'Katherine Johnson에 관한 다음 글의 내용과 일치하지 <u>않는</u> 것은?', P(Q('y1', 2, 17)), [
 '스승은 그녀에게 진로 기회를 이야기하며 무척 기뻐했다.', '1918년 웨스트버지니아에서 태어났다.', '어릴 때 계단과 접시까지 셀 만큼 숫자를 좋아했다.', '대학 3학년 때 이미 학교의 모든 수학 과목을 들었다.', '1935년에 최우수로 졸업하고 교사로 일을 시작했다.'], 0,
 X("he was not happy when he had to tell ~ about her career opportunities", ["✘ not happy(기쁘지 않았다)", "✔ born on August 26, 1918, in West Virginia", "✔ I counted everything", "✔ By her junior year ~ all the math courses", "✔ graduated with highest honors ~ teacher"], "not happy ↔ 기뻐함"), pos=1))
B.append(mk('9월 40번', '다음 글의 내용과 일치하지 <u>않는</u> 것은?', P(Q('q40', 1, 9)), [
 '사진은 혼란스러운 세부 사항을 알아서 해석해 보여 준다.', '시각은 현실에 대한 선입견의 영향을 받는다.', '망치를 떠올릴 때는 보통 쓰기 좋은 각도로 떠올린다.', '카메라는 사람의 눈처럼 모양과 색만 본다.', '사진은 평평해서 알아볼 수 없는 색과 모양이 생기기도 한다.'], 0,
 X("they don't interpret confusing details but simply serve them up", ["✘ 해석하지 않음", "✔ Vision is influenced by our preconceptions", "✔ ready for use angle", "✔ sees only shapes and colors", "✔ because of their flatness"], "don't interpret ↔ 해석"), pos=2))
B.append(mk('9월 37번', '다음 글의 제목으로 가장 적절한 것은?', P(Q('q37', 1, 12)), [
 'Invisible Brakes: The Forces That Slow Moving Things Down', 'How to Ride a Bicycle Safely', 'Why Bicycles Need No Brakes', 'Air Resistance: A Force That Pushes Us Forward', 'Carts: The Oldest Machines in History'], 0,
 X("[바꿔 말하기] friction ~ tends to slow down moving things / Even without the brakes on, other friction forces → Invisible Brakes", ["✔", "✘ 함정: bicycle — 예시", "✘", "✘ 정반대(backwards)", "✘ 함정: cart — 마지막 예"], "예시(자전거·수레) 말고 개념(마찰)"), en=True, pos=0))
B.append(mk('9월 22번', '다음 글의 제목으로 가장 적절한 것은?', P(Q('d2', 13, 24)), [
 'Gardening: A Workout for Both Body and Mind', 'How to Grow Healthy Vegetables at Home', 'Why Traditional Exercise Is Too Hard for Most People', 'Meditation Without Plants', 'Burning Calories Through Careful Diet'], 0,
 X("[바꿔 말하기] physical activity + Besides physical health, profound mental health benefits → Body and Mind", ["✔", "✘", "✘ 함정: traditional exercise challenging — 일부 사람", "✘", "✘ 함정: calories — 세부"], "Besides A, B → A와 B 모두"), en=True, pos=4))
B.append(mk('9월 36번', '다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?', P(S(Q('q36', 1, 10), ('acts as a holding tank, allowing it to reabsorb water back into its body', '_' * 18))), [
 'acts as a holding tank, allowing it to reabsorb water back into its body', 'empties itself whenever the tortoise moves', 'turns water into food energy', 'keeps the tortoise cool in the summer heat', 'stores salt instead of water'], 0,
 X("긴 동면 동안 물을 공급하는 것 = 방광 → 1년 동안 물 없이도 버팀 → 물을 저장했다가 다시 흡수", ["✔", "✘ 겁에 질릴 때만 비움", "✘", "✘", "✘"], "But to stay supplied with water ~ → 방광의 역할"), en=True, pos=1))
B.append(mk('9월 32번', '다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?', P(S(Q('q32', 1, 8), ("you can’t become accustomed to getting less sleep than your body needs", '_' * 18) if "you can’t become" in Q('q32', 1, 8) else ("you can't become accustomed to getting less sleep than your body needs", '_' * 18))), [
 "you can't get used to sleeping less than your body needs", 'you can train yourself to need less sleep', 'a sleep debt disappears on its own', 'adenosine stops building up in your blood', 'you never feel sleepy at night'], 0,
 X("[바꿔 말하기] can't become accustomed to getting less sleep → can't get used to sleeping less / 근거: sleep debt를 갚아야 함, Eventually lack of sleep catches up", ["✔", "✘ 정반대", "✘ must make up", "✘", "✘"], "뒤 Eventually, a lack of sleep catches up with you"), en=True, pos=3))
B.append(mk('9월 41~42번', '다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?', P(S(Q('q41', 1, 14), ('promote a comfortable environment that makes customers feel there is no rush', '_' * 18))), [
 'help customers feel relaxed and free from any pressure', 'push customers to make their decisions quickly', 'keep customers away from the expensive products', 'offer special discounts to every customer', 'ask customers as many questions as possible'], 0,
 X("[바꿔 말하기] a comfortable environment that makes customers feel there is no rush → relaxed and free from pressure / 앞: pressured or cornered → 판매 없음", ["✔", "✘ 정반대", "✘", "✘", "✘ 질문 공세 = 압박"], "If customers feel pressured ~ won't make any sales의 반대"), en=True, pos=0))
B.append(mk('9월 24번', '다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?',
 sumb(Q('d3', 7, 14), 'Opponents argue that the link between animal experimentation and medical advances results from ___(A)___ requirements, and that ___(B)___ discoveries were more important.'),
 AB(('legal', 'clinical'), ('legal', 'animal'), ('financial', 'clinical'), ('scientific', 'accidental'), ('moral', 'animal')), 0,
 X("[바꿔 말하기] the result of legal necessity → (A) legal / clinical discoveries played a more substantial role → (B) clinical", ["✔", "✘ (B) 동물 실험 ✘", "✘ (A)", "✘", "✘"], "necessity = requirement"), en=True, pos=2))
B.append(mk('9월 18번', '다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?',
 sumb(Q('d1', 1, 11), 'The student council president asks the principal to ___(A)___ the library\'s hours so that students can have more time to ___(B)___.'),
 AB(('extend', 'study'), ('shorten', 'rest'), ('extend', 'relax'), ('reduce', 'study'), ('keep', 'play')), 0,
 X("[바꿔 말하기] extend the library's operating hours to 7 p.m. → (A) extend / additional time to focus on their academic goals → (B) study", ["✔", "✘", "✘ (B)", "✘ (A)", "✘"], "글의 목적 = 요청 문장(Therefore, I'd like to ask)"), en=True, pos=1))
_y2 = S(Q('y2', 1, 14), ('did complex calculations', 'did ' + U('ⓐ', 'complex') + ' calculations'), ('being professional women', 'being ' + U('ⓑ', 'professional') + ' women'), ('her enormous contributions', 'her ' + U('ⓒ', 'enormous') + ' contributions'),
        ('By asking questions no one had ever asked', '(A) <u>By asking questions no one had ever asked</u>'), ('Katherine ended a discriminatory', 'Katherine ' + U('ⓓ', 'strengthened') + ' a discriminatory'), ('work with courage', 'work with ' + U('ⓔ', 'courage')))
B.append(mk('YBM 3과 ❸', '윗글의 밑줄 친 ⓐ~ⓔ 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', P(_y2), ['ⓐ', 'ⓑ', 'ⓒ', 'ⓓ', 'ⓔ'], 3,
 X("법을 묻는 질문으로 회의에 들어감 → 차별적 관행을 '끝냄(ended)' → strengthened(강화했다)는 반대", ["✔ 복잡한 계산", "✔ 전문직 여성", "✔ 엄청난 기여", "✘ strengthened → ended", "✔ 용기"], "had no choice but to let her in → 관행이 깨짐"), grp='[19~20] 다음 글을 읽고 물음에 답하시오.'))
B.append(mk('YBM 3과 ❸', '윗글의 (A)가 문맥상 의미하는 바로 가장 적절한 것은?', '', [
 'by daring to challenge an unfair practice that others had simply accepted', 'by asking her colleagues for help with difficult calculations', 'by interviewing people about the history of NASA',
 'by quietly following the rules of her division', 'by writing many questions in her research paper'], 0,
 X("[바꿔 말하기] 아무도 묻지 않던 질문(\"Is there a law ~?\") → 다들 받아들이던 불공정한 관행에 감히 맞섬 → ended a discriminatory custom", ["✔", "✘", "✘", "✘ 정반대", "✘"], "questions no one had ever asked = 당연하게 여긴 것에 대한 도전"), en=True, pos=4))
B.append(mk('YBM 3과 ❹❺', '주어진 글 (A)에 이어질 내용을 순서에 맞게 배열한 것으로 가장 적절한 것은?', ordb(Q('y3', 1, 2), Q('y3', 10, 14), Q('y3', 3, 5), Q('y3', 6, 8)), ORD4, 2,
 X("(A) 손 계산을 더 믿음, 1962 Glenn 준비 → (C) 컴퓨터 오류, Glenn이 확인 부탁 → (D) 연필로 하루 반 확인, Glenn 궤도 비행, 아폴로 11 → (B) 1986 은퇴 뒤 STEM 교육, 훈장, 2020 별세", ["✘", "✘", "✔ (C)-(D)-(B)", "✘ (D)의 확인은 (C)의 부탁 다음", "✘"], "부탁(asked) → 확인(checking) → 은퇴(retired)"), grp='[21~22] 다음 글을 읽고 물음에 답하시오.'))
B.append(mk('YBM 3과 ❹❺', 'Katherine Johnson에 관한 윗글의 내용과 일치하는 것은?', '', [
 'Glenn은 컴퓨터의 계산을 손으로 다시 확인해 달라고 그녀에게 부탁했다.', 'NASA는 1962년에 처음으로 우주 계획에 전자 컴퓨터를 도입했다.', '그녀는 화성에 사람을 보내는 계획이 완료되는 것을 보았다.', 'NASA에서 20년 동안 일하고 1986년에 은퇴했다.', '2017년에 그녀의 이름을 딴 학교가 세워졌다.'], 0,
 X("Glenn ~ asked Katherine Johnson to double-check the machine's figures by hand", ["✔", "✘ first introduced a year earlier(1961)", "✘ still being worked on today", "✘ thirty-three years", "✘ Computational Research Facility(연구 시설)"], "a year earlier · thirty-three · building ≠ school"), pos=3))
_g20 = S(Q('d1', 24, 30), ('teachers overlook', 'teachers ' + U('ⓐ', 'overlook')), ('if there are many', 'if there ' + U('ⓑ', 'is') + ' many'), ('can disappear', U('ⓒ', 'can disappear')),
         ('reason to be on time', 'reason ' + U('ⓓ', 'to be') + ' on time'), ('choose to waste', 'choose ' + U('ⓔ', 'wasting')), ('time to make mental', 'time ' + U('ⓕ', 'to make') + ' mental'))
B.append(mk('9월 20번', '다음 글의 밑줄 친 ⓐ~ⓕ 중, 어법상 옳은 것만을 있는 대로 고른 것은?', P(_g20), ['ⓐ, ⓒ, ⓓ, ⓕ', 'ⓐ, ⓒ', 'ⓑ, ⓔ', 'ⓒ, ⓓ, ⓔ', 'ⓐ, ⓑ, ⓕ'], 0,
 X("옳은 것 ⓐ 주어 teachers → overlook · ⓒ can + 동사원형 · ⓓ reason to be(형용사적 to부정사) · ⓕ use this brief time to make(목적)", ["ⓐ ✔", "ⓑ ✘ is → are (there + be + many demands)", "ⓒ ✔ / ⓓ ✔", "ⓔ ✘ wasting → to waste (choose + to부정사)", "ⓕ ✔"], "there be 수 일치 / choose to V"), pos=0))
EX[4] = B
from collections import Counter
for k in (3, 4):
    assert len(EX[k]) == 23
    for it in EX[k]: assert len(it['opts']) == 5 and len(it['ex'][1]) == 5, it['src']
    print(k, '회', ''.join(C[i['ans']] for i in EX[k]), dict(sorted(Counter(C[i['ans']] for i in EX[k]).items())))

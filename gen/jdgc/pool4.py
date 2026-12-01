# 저동고1 능률(민) 4과 (+ 3·4과 문법·영작) — 2025 2학기 기말 다른 학교 기출을 새 선택지·새 표현으로 다시 만든 문항
from common import *
R = {}
GL = '다음 글을 읽고 물음에 답하시오.'
INTRO = 'Our environment is in trouble. With the planet becoming warmer, sea levels are rising and natural disasters such as forest fires and floods are increasing. More and more waste is also being produced. Plastic, in particular, is causing problems with soil and water pollution. It is clear that humans are a major contributor to the destruction of nature. Will we be able to protect the environment from mountains of plastic? Can we stop climate change from reaching dangerous levels? Achieving these goals seems difficult. Nature, however, may have provided us with solutions to these problems. Here are three areas where changes are already happening.'
PLASTIC = 'About fifty percent of plastic is produced for single-use products. That means the items are used just once and then discarded. Do you ever stop to think about where these plastic items go after you throw them away? Recycling can help reduce the amount of plastic in our landfills. However, less than ten percent of the world’s plastic waste has been recycled so far. Often, plastic waste is moved to places where it is just dumped or burned. Furthermore, between 8 and 14 million metric tons of plastic end up in the ocean every year. This puts many marine species in danger.'
MEAL = 'With this in mind, scientists are turning to mealworms. Mealworms are the larvae of a certain species of beetle. Special bacteria live inside them. These bacteria can break down plastic. This means that mealworms can actually feed on plastic. Scientists are now looking for ways to cultivate the bacteria outside of mealworms. They also want to speed up the process by which the bacteria break down plastic. This may help us keep our landfills plastic-free.'
WILLOW = 'Mining and other industries are causing soil pollution across the globe. Although polluted soil can be dug up and transported to a landfill, this process is expensive. Moreover, it only moves the problem to another area and does not really solve it. Fortunately, there is an eco-friendly and cost-effective way to restore polluted soil — planting willow trees. These amazing trees have extensive and well-developed root systems. As a result, they naturally extract a wide range of harmful materials from the soil. They can also grow quickly, even in soil with a high acidity level or a lot of heavy metals in it. Research on the effectiveness of using willow trees for this purpose is in development. Scientists have found that some species of willow trees are able to absorb harmful materials better than others. Therefore, this promising area should be further explored to find out which trees are the most effective. In time, we may be able to clean up our land with willow trees.'
COFFEE = 'Statistics show that about thirty to forty percent of people in the world drink coffee each day. The coffee-making process, however, generates used coffee grounds, which are normally sent to landfills. There, they can create a harmful greenhouse gas. Unfortunately, there’s no way to stop everyone in the world from drinking coffee. However, we can reduce greenhouse gas emissions by turning used coffee grounds into biofuel. Biofuel is a natural fuel that is made from plant or animal sources. Researchers have found that they can grow algae on old coffee grounds without adding any other nutrients. If these algae are exposed to twenty hours of light and four hours of darkness each day, they eventually produce high-quality biofuel. The biofuel is renewable and sustainable, and it creates only a small amount of emissions.'

# ── 창원남산고: 순서 + 불일치(우리말)
R['f01'] = G(GL, '<p>(A) About fifty percent of plastic is produced for single-use products. That means the items are used just once and then discarded.</p>'
    '<p>(B) Often, plastic waste is moved to places where it is just dumped or burned. Furthermore, between 8 and 14 million metric tons of plastic end up in the ocean every year. This puts many marine species in danger. With this in mind, scientists are turning to mealworms. Mealworms are the larvae of a certain species of beetle. Special bacteria live inside them. These bacteria can break down plastic.</p>'
    '<p>(C) Do you ever stop to think about where these plastic items go after you throw them away? Recycling can help reduce the amount of plastic in our landfills. However, less than ten percent of the world’s plastic waste has been recycled so far.</p>'
    '<p>(D) This means that mealworms can actually feed on plastic. Scientists are now looking for ways to cultivate the bacteria outside of mealworms. They also want to speed up the process by which the bacteria break down plastic. This may help us keep our landfills plastic-free.</p>', [
    M('창원남산고 · 4과', '윗글 (A)에 이어질 내용을 순서에 맞게 배열한 것으로 가장 적절한 것은?', '',
      ['(B) – (D) – (C)', '(C) – (D) – (B)', '(D) – (B) – (C)', '(C) – (B) – (D)', '(D) – (C) – (B)'], 3,
      '(A) 일회용 플라스틱 → (C) these plastic items는 어디로? 재활용은 10% 미만 → (B) 버려지거나 바다로, 그래서 밀웜 + 박테리아가 분해 → (D) This means 밀웜이 플라스틱을 먹는다.',
      ['(B)의 Often ~ dumped는 (C)의 재활용 이야기 뒤', '(D)의 This means가 가리킬 박테리아 이야기가 앞에 없음', '(D)로 시작할 수 없음', '(C) – (B) – (D) ✔', '(D)로 시작할 수 없음'],
      'these plastic items, This means 같은 지시어가 바로 앞 내용을 가리켜요.'),
    M('창원남산고 · 4과', '윗글의 내용과 일치하지 <u>않는</u> 것은?', '',
      ['플라스틱의 약 절반은 일회용 제품용으로 생산된다.', '해마다 많은 양의 플라스틱이 바다로 흘러든다.', '재활용은 매립지의 플라스틱 양을 줄이는 데 도움이 된다.', '바다에 사는 밀웜이 바다의 플라스틱을 먹어 없앤다.', '지금까지 재활용된 플라스틱 쓰레기는 10%도 안 된다.'], 3,
      '밀웜은 딱정벌레의 애벌레이고, 과학자들은 매립지(landfills)를 플라스틱 없는 곳으로 만드는 데 도움을 기대해요. 바다에 사는 밀웜 이야기는 없어요.',
      ['About fifty percent → 일치', '8~14 million metric tons → 일치', 'Recycling can help reduce → 일치', '바다 밀웜은 본문에 없음 ✔', 'less than ten percent → 일치'],
      '본문의 장소(landfills ↔ ocean)를 바꿔 치기 하는 함정!')])

# ── 창원남산고: 영작 2 (서술형)
R['f02'] = S(W('창원남산고 · 3과', '다음 우리말과 같은 뜻이 되도록 괄호 안의 단어를 사용하여 영작하시오.',
    BOX('그 도시의 역사는 그곳에 처음 사람들이 정착했을 때로 거슬러 올라간다.<br>(the, city, history, date, time, of, it, settle, first, when)'),
    '1. 주어진 단어를 모두 쓰고, 필요하면 단어를 더하거나 형태를 바꿀 것 &nbsp; 2. date back to를 쓸 것 &nbsp; 3. it을 주어로 하는 수동태(정착되었다)를 쓸 것',
    [('', 4, ['The history of the city dates back to the time when it was first settled', 'The history of the city dates back to the time when it was settled first'])],
    'The history of the city dates back to the time when it was first settled.',
    '핵심 ▶ ① 주어 The history of the city(단수) → dates back to ② the time + 관계부사 when ③ 도시가 ‘정착된’ → it was first settled(수동태).\n포인트 ▶ date back to(~로 거슬러 올라가다)는 현재시제로 써요. 주어가 history(단수)라 dates!'))

R['f03'] = S(W('창원남산고 · 4과', '다음 우리말과 같은 뜻이 되도록 괄호 안의 단어를 사용하여 영작하시오.',
    BOX('그녀의 휴대폰이 꺼진 채로, 그 메시지가 보내졌을 리가 없다.<br>(with, off, message, the, phone, turn, send)'),
    '1. 주어진 단어를 모두 쓰고, 필요하면 단어를 더하거나 형태를 바꿀 것 &nbsp; 2. With로 시작할 것 &nbsp; 3. ‘~했을 리가 없다’는 cannot have p.p.로',
    [('', 4, ['With her phone turned off, the message cannot have been sent'])],
    'With her phone turned off, the message cannot have been sent.',
    '핵심 ▶ ① with + 명사 + p.p.: 휴대폰이 ‘꺼진’ 상태 → with her phone turned off ② 과거에 대한 강한 부정 추측 cannot have p.p. + 메시지가 ‘보내진’(수동) → cannot have been sent.\n· can’t have been sent도 정답. 쉼표는 없어도 정답 처리.\n포인트 ▶ with + 명사 + -ing(능동) / p.p.(수동). 휴대폰은 스스로 끄지 않으니 turned!'))

# ── 창원남산고: 어법 판단 (새 문장)
R['f04'] = S(M('창원남산고 · 4과', '다음 문장 ⓐ~ⓘ 중 어법상 <u>어색한</u> 것을 있는 대로 고른 것은?',
    BOX('ⓐ I felt sick after the trip. I should have slept more the night before.<br>ⓑ The movie was so boring that half of the audience fell asleep.<br>ⓒ With the window open, I could hear the birds singing.<br>ⓓ This is the house where my grandparents used to live.<br>ⓔ The hotel which we stayed last summer has closed.<br>ⓕ He spoke so quiet that nobody could hear him.<br>ⓖ She practiced so hardly that she won first prize.<br>ⓗ He should have ate breakfast before the long test.<br>ⓘ Monday is the day when the museum is closed.'),
    ['ⓐ, ⓔ, ⓕ, ⓗ', 'ⓔ, ⓕ, ⓖ, ⓗ', 'ⓑ, ⓔ, ⓖ, ⓘ', 'ⓒ, ⓕ, ⓖ, ⓗ', 'ⓔ, ⓕ, ⓖ'], 1,
    '어색한 것: ⓔ stay는 자동사 → the hotel where(= at which) we stayed / ⓕ 동사 spoke를 꾸미는 부사 → so quietly / ⓖ hardly는 ‘거의 ~않다’ → so hard / ⓗ should have + p.p. → should have eaten.',
    ['ⓐ should have slept는 옳음', 'ⓔ, ⓕ, ⓖ, ⓗ ✔', 'ⓑ so ~ that, ⓘ the day when은 옳음', 'ⓒ with + 명사 + 형용사(open)는 옳음', 'ⓗ should have ate도 틀림'],
    'should have p.p.(~했어야 했는데) / so + 형·부 + that / 관계부사 where = 전치사 + which.'))

# ── 창원남산고: 낱말 쓰임 + 제목 (같은 지문)
R['f05'] = G(GL, P('Mining and other industries are causing soil pollution across the globe. Although polluted soil can be dug up and transported to a landfill, this process is expensive. Moreover, it only moves the problem to another area and is ' + U('ⓐ', 'ineffective') + '. Fortunately, there is an eco-friendly and cost-effective way to ' + U('ⓑ', 'regenerate') + ' polluted soil — planting willow trees. These amazing trees have extensive and well-developed root systems. As a result, they naturally extract a wide range of ' + U('ⓒ', 'beneficial') + ' materials from the soil. They can also grow quickly, even in soil with a high acidity level or a lot of heavy metals in it. Research on the effectiveness of using willow trees for this purpose is in ' + U('ⓓ', 'progress') + '. Scientists have found that some species of willow trees are able to absorb harmful materials ' + U('ⓔ', 'better') + ' than others. Therefore, this promising area should be further explored to find out which trees are the most effective. In time, we may be able to clean up our land with willow trees.'), [
    M('창원남산고 · 4과', '윗글의 밑줄 친 ⓐ~ⓔ 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', '', D5, 2,
      '버드나무가 흙에서 빨아들이는 것은 해로운(harmful) 물질이에요. 뒤 문장에도 absorb harmful materials라고 나와요.',
      ['문제를 옮길 뿐 → 효과 없음 ✓', '오염된 흙을 되살리다 ✓', '이로운 물질 ✗ → harmful ✔', '연구가 진행 중 ✓', '어떤 종은 다른 종보다 더 잘 흡수 ✓'],
      '같은 글 안에서 반복되는 말(harmful materials)을 찾으면 바뀐 낱말이 보여요.'),
    M('창원남산고 · 4과', '윗글의 제목으로 가장 적절한 것은?', '',
      ['The High Cost of Willow Trees', 'Cleaning Polluted Land with Artificial Trees', 'Why Mining Must Be Stopped', 'Willow Trees: A Natural Way to Clean the Soil', 'How Tree Roots Grow in Acidic Soil'], 3,
      '흙을 파서 옮기는 방법은 비싸고 해결이 안 됨 → 버드나무를 심는 친환경적·경제적 방법 → 버드나무로 흙을 깨끗이.',
      ['버드나무는 cost-effective(비용 효율적)', '인공 나무가 아니라 실제 버드나무', '광산을 멈추자는 글이 아님', '버드나무 = 자연의 토양 정화법 ✔', '뿌리 성장 방법은 일부 정보'],
      '제목은 글 전체를 덮어야 해요. 세부 정보(뿌리·산성 흙)만 담은 선지는 ✗.')])

# ── 천안불당고: 밀웜 제목
R['f06'] = S(M('천안불당고 · 4과', '다음 글의 제목으로 가장 적절한 것은?',
    BOX(P('These days, scientists are turning to mealworms to deal with plastic waste. Mealworms are the larvae of a certain species of beetle. Special bacteria live inside them. These bacteria can break down plastic. This means that mealworms can actually feed on plastic. Scientists are now looking for ways to cultivate the bacteria outside of mealworms. They also want to speed up the process by which the bacteria break down plastic. This may help us keep our landfills plastic-free.')),
    ['How Each Person Can Use Less Plastic', 'Small Larvae, Big Help: Mealworms That Eat Plastic', 'New Machines That Recycle Plastic', 'Why Beetles Are Disappearing', 'All Landfills Are Already Plastic-Free'], 1,
    '플라스틱 쓰레기 해결에 밀웜(애벌레)과 그 안의 박테리아를 이용하려는 연구 → {A}.',
    ['개인의 노력 이야기 아님', '작은 애벌레, 큰 도움 ✔', '기계 이야기 아님', '딱정벌레 감소 이야기 없음', '아직 ‘도움이 될 수도’ 있는 단계(may help)'],
    '제목은 핵심 소재(mealworms) + 하는 일(eat plastic)을 함께 담아요.'))

# ── 천안불당고: 낱말 쓰임 (버드나무)
R['f07'] = S(M('천안불당고 · 4과', '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?',
    BOX(P('Mining and other industries are causing soil pollution across the globe. Although polluted soil can be dug up and transported to a landfill, this process is ' + U('ⓐ', 'costly') + '. Moreover, it only moves the problem to another area and does not really solve it. Fortunately, there is an eco-friendly and cost-effective way to ' + U('ⓑ', 'restore') + ' polluted soil — planting willow trees. These amazing trees have ' + U('ⓒ', 'extensive') + ' and well-developed root systems. As a result, they naturally ' + U('ⓓ', 'add') + ' a wide range of harmful materials to the soil. They can also grow ' + U('ⓔ', 'fast') + ', even in soil with a high acidity level or a lot of heavy metals in it.')),
    D5, 3,
    '버드나무는 뿌리로 해로운 물질을 흙에서 ‘뽑아낸다(extract ~ from)’. add(더하다)는 오히려 오염시키는 뜻이라 반대예요.',
    ['파서 옮기는 건 비쌈 ✓', '오염된 흙을 되살리다 ✓', '넓게 뻗은 뿌리 ✓', '해로운 물질을 흙에 더함 ✗ → extract ~ from ✔', '산성 흙에서도 빨리 자람 ✓'],
    'extract A from B(B에서 A를 뽑아내다) ↔ add A to B.'))

# ── 천안불당고: 바이오 연료 정의 배열 (서술형)
R['f08'] = S(W('천안불당고 · 4과', '다음 글의 빈칸에 들어갈 말을 &lt;조건&gt;에 맞게 배열하여 쓰시오.',
    BOX(P('Statistics show that about thirty to forty percent of people in the world drink coffee each day. The coffee-making process, however, generates used coffee grounds, which are normally sent to landfills. There, they can create a harmful greenhouse gas. However, we can reduce greenhouse gas emissions by turning used coffee grounds into biofuel. Biofuel is ______________________________. Researchers have found that they can grow algae on old coffee grounds without adding any other nutrients.')),
    '1. 주어진 표현을 모두 한 번씩만 쓰고, 다른 말은 더하지 말 것 &nbsp; 2. 필요하면 동사의 형태를 바꿀 것<br>plant / animal sources / fuel / or / a natural / make / that / from / is',
    [('', 4, ['a natural fuel that is made from plant or animal sources'])],
    'a natural fuel that is made from plant or animal sources',
    '핵심 ▶ a natural fuel(자연 연료) + that(주격 관계대명사) + is made from(~로 만들어지다, 수동) + plant or animal sources(식물이나 동물 자원).\n포인트 ▶ 연료는 ‘만들어지는’ 것 → make를 made로. be made from(재료가 변함) / be made of(재료가 그대로).'))

# ── 수원칠보고: 어법 (관계부사)
R['f09'] = S(M('수원칠보고 · 4과', '다음 글의 밑줄 친 부분 중, 어법상 <u>어색한</u> 것은?',
    BOX(P('Our environment is in trouble. With the planet ' + U('ⓐ', 'becoming') + ' warmer, sea levels are rising and natural disasters such as forest fires and floods are increasing. More and more waste is also ' + U('ⓑ', 'being produced') + '. Plastic, in particular, is causing problems with soil and water pollution. It is clear ' + U('ⓒ', 'that') + ' humans are a major contributor to the destruction of nature. Will we be able to protect the environment from mountains of plastic? Can we stop climate change from reaching dangerous levels? Achieving these goals ' + U('ⓓ', 'seems') + ' difficult. Nature, however, may have provided us with solutions to these problems. Here are three areas ' + U('ⓔ', 'which') + ' changes are already happening.')),
    D5, 4,
    '뒤에 완전한 문장(changes are already happening)이 오고, 선행사가 장소(areas) → 관계부사 where(= in which).',
    ['with + 명사 + -ing(지구가 따뜻해지면서) ✓', '쓰레기가 ‘만들어지고 있는’ 진행 수동 ✓', '가주어 It ~ 진주어 that절 ✓', '동명사 주어 Achieving ~ → 단수 seems ✓', '완전한 문장 앞 which ✗ → where ✔'],
    '관계대명사 + 불완전한 문장 / 관계부사 + 완전한 문장.'))

# ── 수원칠보고: 표 완성 (서술형)
R['f10'] = S(W('수원칠보고 · 4과', '다음 글을 읽고, 두 가지 토양 정화 방법을 비교한 표의 빈칸 (A)~(D)에 들어갈 알맞은 말을 본문에서 찾아 한 단어로 쓰시오.',
    BOX(P(WILLOW)) +
    '<table class="cmp"><tr><th></th><th>Traditional Method</th><th>Willow-Tree Method</th></tr>'
    '<tr><td>How it works</td><td>Polluted soil is dug up and needs costly (A)__________ to landfills.</td><td>Willow trees support the natural (B)__________ of pollutants through their roots.</td></tr>'
    '<tr><td>Research</td><td>—</td><td>Scientists are studying the (C)__________ of different willow species to absorb pollutants.</td></tr>'
    '<tr><td>Impact</td><td>It only moves the problem to another area.</td><td>It is a more environmentally (D)__________ way.</td></tr></table>',
    '1. 한 칸에 한 단어 &nbsp; 2. 필요하면 형태를 바꿀 것(품사 변형 가능)',
    [('(A)', 1, ['transportation', 'transport']), ('(B)', 1, ['extraction', 'absorption']), ('(C)', 1, ['ability', 'effectiveness']), ('(D)', 1, ['friendly'])],
    '(A) transportation (B) extraction (C) ability (D) friendly',
    '핵심 ▶ 모두 명사·형용사 자리에 맞게 품사를 바꿔요.\n(A) transported → costly 뒤 명사 → transportation (transport도 명사로 정답)\n(B) extract → the natural ___ of → extraction (absorb → absorption도 정답)\n(C) are able to absorb → the ___ of A to 동사원형 → ability (effectiveness도 정답)\n(D) eco-friendly → environmentally ___ → friendly\n포인트 ▶ 관사(the)·형용사 뒤 = 명사, 부사(environmentally) 뒤 = 형용사.'))

# ── 천안청수고: 무관한 문장
R['f11'] = S(M('천안청수고 · 4과', '다음 글에서 전체 흐름과 관계<u>없는</u> 문장은?',
    BOX(P('Our environment is in trouble. With the planet becoming warmer, sea levels are rising and natural disasters such as forest fires and floods are increasing. More and more waste is also being produced. ⓐPlastic, in particular, is causing problems with soil and water pollution. ⓑThese days, more and more people enjoy taking photos at the beach on their vacations. ⓒIt is clear that humans are a major contributor to the destruction of nature. ⓓWill we be able to protect the environment from mountains of plastic? ⓔCan we stop climate change from reaching dangerous levels? Achieving these goals seems difficult. Nature, however, may have provided us with solutions to these problems.')),
    D5, 1,
    '환경 위기(온난화·쓰레기·플라스틱 오염) → 인간 책임 → 해결 가능할까? 흐름에서 ⓑ ‘해변 사진 찍기’는 관계없어요.',
    ['플라스틱 오염 ✓', '해변에서 사진 찍기 → 무관 ✔', '인간이 자연 파괴의 주범 ✓', '플라스틱 산에서 환경을 지킬 수 있을까 ✓', '기후 변화를 막을 수 있을까 ✓'],
    '‘바다·해변’ 같은 낱말이 겹쳐도 주제(환경 위기)와 관계없으면 답!'))

# ── 천안청수고: 답할 수 없는 질문
R['f12'] = S(M('천안청수고 · 4과', '다음 글을 읽고 답할 수 <u>없는</u> 질문은?', BOX(P(PLASTIC)),
    ['How much plastic ends up in the ocean every year?', 'What often happens to plastic waste that is not recycled?', 'What is the total amount of waste in the world’s landfills?', 'How much of the world’s plastic waste has been recycled?', 'What percentage of plastic is made for single-use products?'], 2,
    '매립지 쓰레기 ‘전체 양’은 나오지 않아요.',
    ['8~14 million metric tons', '버려지거나(dumped) 태워짐(burned)', '전체 쓰레기 양은 없음 ✔', 'less than ten percent', 'About fifty percent'],
    '숫자가 많은 글은 ‘어떤 숫자가 무엇을 말하는지’ 짝지어 읽어요.'))

# ── 천안청수고: 순서 (커피)
R['f13'] = S(M('천안청수고 · 4과', '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?',
    BOX(P('Statistics show that about thirty to forty percent of people in the world drink coffee each day.') +
        '<p>(A) However, we can reduce greenhouse gas emissions by turning used coffee grounds into biofuel. Biofuel is a natural fuel that is made from plant or animal sources. Researchers have found that they can grow algae on old coffee grounds without adding any other nutrients.</p>'
        '<p>(B) However, the coffee-making process generates used coffee grounds, which are normally sent to landfills. There, they can create a harmful greenhouse gas. Unfortunately, there’s no way to stop everyone in the world from drinking coffee.</p>'
        '<p>(C) If these algae are exposed to twenty hours of light and four hours of darkness each day, they eventually produce high-quality biofuel. The biofuel is renewable and sustainable, and it creates only a small amount of emissions.</p>'),
    ['(A) – (C) – (B)', '(B) – (C) – (A)', '(C) – (A) – (B)', '(B) – (A) – (C)', '(C) – (B) – (A)'], 3,
    '커피를 많이 마신다 → (B) 하지만 찌꺼기가 온실가스를 만든다, 커피를 끊게 할 수는 없다 → (A) 하지만 바이오 연료로 바꾸면 줄일 수 있다, 조류(algae)를 키운다 → (C) these algae가 연료를 만든다.',
    ['(A)의 However는 (B)의 문제 뒤에 와야 함', '(C)의 these algae가 (A)보다 먼저 나올 수 없음', '(C)로 시작할 수 없음', '(B) – (A) – (C) ✔', '(C)로 시작할 수 없음'],
    '문제(B) → 해결(A) → 결과(C). these algae처럼 ‘these + 명사’는 앞에서 이미 나온 것!'))

# ── 천안청수고: 연결어 (A)~(C) + this purpose (서술형)
R['f14'] = G(GL, P(WILLOW.replace('Moreover, it only', '(A)__________, it only').replace('As a result, they naturally', '(B)__________, they naturally').replace('Therefore, this promising', '(C)__________, this promising').replace('for this purpose', 'for <u>this purpose</u>')), [
    M('천안청수고 · 4과', '윗글의 빈칸 (A)~(C)에 들어갈 말로 가장 적절한 것은?', '',
      ['Furthermore ‥‥ Nevertheless ‥‥ Moreover', 'Therefore ‥‥ Moreover ‥‥ Nevertheless', 'Furthermore ‥‥ Consequently ‥‥ Thus', 'Furthermore ‥‥ Moreover ‥‥ Nevertheless', 'Therefore ‥‥ Nevertheless ‥‥ Moreover'], 2,
      '(A) 비싸다 + 게다가 해결도 안 된다(첨가) → Furthermore (B) 뿌리가 넓게 뻗었다 → 그 결과 해로운 물질을 뽑아낸다(결과) → Consequently (C) 어떤 종이 더 잘 흡수한다 → 따라서 더 연구해야 한다(결론) → Thus.',
      ['(B) Nevertheless(그럼에도)는 결과 관계와 안 맞음', '(A) Therefore(그러므로)는 첨가 관계와 안 맞음', '첨가 – 결과 – 결론 ✔', '(C) Nevertheless는 결론과 안 맞음', '(A)·(B) 모두 안 맞음'],
      '첨가: Moreover·Furthermore / 결과: As a result·Consequently / 결론: Therefore·Thus / 역접: Nevertheless.'),
    W('천안청수고 · 4과', '윗글의 밑줄 친 this purpose가 뜻하는 것을 다음과 같이 쓸 때, 빈칸에 들어갈 말을 윗글에서 찾아 두 단어로 쓰시오.',
      BOX('this purpose = __________ __________ polluted soil'),
      '1. 윗글에 쓰인 형태 그대로 두 단어로 쓸 것',
      [('', 4, ['to restore', 'clean up'])],
      'to restore',
      '핵심 ▶ an eco-friendly and cost-effective way to restore polluted soil → 오염된 흙을 되살리는 것(목적) = this purpose.\n· 끝 문장의 clean up(our land)도 같은 뜻이라 정답으로 받아요.\n포인트 ▶ this/that + 명사는 앞 문장에서 같은 뜻의 말을 찾아요.')])

# ── 천안청수고: 영작 2 (서술형)
R['f15'] = S(W('천안청수고 · 4과', '다음 우리말과 같은 뜻이 되도록 &lt;조건&gt;에 맞게 영작하시오.',
    BOX('안개가 그 산을 뒤덮고 있어서 우리는 그 산을 볼 수 없었다.<br>it / cover / not / see / the mountain / we / with / can / the fog'),
    '1. 주어진 단어만 모두 한 번씩 쓰고, 필요하면 형태를 바꿀 것 &nbsp; 2. We로 시작할 것 &nbsp; 3. with 분사구문을 쓸 것',
    [('', 4, ['We could not see the mountain with the fog covering it', 'We could not see the mountain, with the fog covering it'])],
    'We could not see the mountain with the fog covering it.',
    '핵심 ▶ ① 과거의 일 → can을 could로: We could not see the mountain ② with + 명사 + -ing: 안개가 산을 ‘덮고 있는’(능동) → with the fog covering it.\n· couldn’t도 정답.\n포인트 ▶ 안개가 직접 덮으니 능동 -ing. 덮인 쪽이 주어면 p.p.(with the mountain covered).'))

R['f16'] = S(W('천안청수고 · 4과', '다음 우리말과 같은 뜻이 되도록 주어진 단어만 모두 한 번씩 사용하여 영작하시오. (필요하면 형태를 바꿀 것)',
    BOX('이곳은 우리가 축구를 하곤 했던 운동장이다.<br>to / be / where / this / play / use / the playground / we / soccer'),
    '1. 주어진 단어만 모두 한 번씩 쓸 것 &nbsp; 2. 관계부사를 쓸 것',
    [('', 4, ['This is the playground where we used to play soccer'])],
    'This is the playground where we used to play soccer.',
    '핵심 ▶ ① This is the playground ② 장소 선행사 + 관계부사 where + 완전한 문장 ③ ~하곤 했다 = used to + 동사원형 → we used to play soccer.\n포인트 ▶ where = in which. used to 뒤엔 동사원형 play!'))

# ── 천안청수고: 대화 빈칸 (3과 의사소통 · 서술형)
R['f17'] = S(W('천안청수고 · 3과', '다음 대화의 빈칸 ⓐ에 들어갈 한 단어를 대화에서 찾아 알맞은 형태로 바꿔 쓰시오.',
    BOX('A: I heard you miss your home country, so I made ⓐ__________ food for you.<br>B: Wow, I can’t believe you know how to make goulash!<br>A: I found a recipe online. I heard it’s a traditional soup in Hungary.<br>B: It is! I’ve really missed it. Thank you so much.'),
    '1. 한 단어 &nbsp; 2. 대화 속 낱말의 형태를 바꿀 것',
    [('', 4, ['Hungarian'])],
    'Hungarian',
    '핵심 ▶ 굴라시는 헝가리(Hungary)의 전통 수프 → 명사 food를 꾸미는 형용사 Hungarian(헝가리의).\n포인트 ▶ 나라 이름 → 형용사: Korea → Korean, Germany → German, Hungary → Hungarian.'))

# ── 청란여고: 연결어 (A)(B)
R['f18'] = S(M('청란여고 · 4과', '다음 글의 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?',
    BOX(P(WILLOW.replace('Moreover, it only', '(A)__________, it only').replace('Therefore, this promising', '(B)__________, this promising'))),
    ['Yet ‥‥‥ Meanwhile', 'Nonetheless ‥‥‥ In other words', 'Additionally ‥‥‥ In contrast', 'Thus ‥‥‥ Furthermore', 'Moreover ‥‥‥ Consequently'], 4,
    '(A) 비싸다 + 게다가 문제를 옮길 뿐이다(첨가) → Moreover (B) 어떤 종이 더 잘 흡수함 → 그러므로 더 연구해야 한다(결과) → Consequently.',
    ['Yet(그러나)·Meanwhile(한편) 모두 안 맞음', 'Nonetheless(그럼에도)는 첨가가 아님', '(B) In contrast(대조적으로)는 안 맞음', '(A) Thus(그러므로)는 첨가가 아님', '첨가 – 결과 ✔'],
    '앞뒤가 같은 방향(단점 + 단점) → 첨가, 원인 → 결과 → 결과 연결어.'))

# ── 청란여고: 낱말 쓰임 (일회용)
R['f19'] = S(M('청란여고 · 4과', '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?',
    BOX(P('About fifty percent of plastic is produced for ' + U('ⓐ', 'long-lasting') + ' products. That means the items are used just once and then ' + U('ⓑ', 'discarded') + '. Do you ever stop to think about where these plastic items go after you throw them away? Recycling can help ' + U('ⓒ', 'reduce') + ' the amount of plastic in our landfills. However, less than ten percent of the world’s plastic waste has been recycled so far. ' + MEAL.replace('Special bacteria live inside them.', 'Special bacteria live ' + U('ⓓ', 'inside') + ' them.').replace('ways to cultivate', 'ways to ' + U('ⓔ', 'cultivate')))),
    D5, 0,
    '바로 뒤 문장: 한 번 쓰고 버린다(used just once and then discarded) → 일회용(single-use). long-lasting(오래가는)은 반대예요.',
    ['오래가는 제품 ✗ → single-use ✔', '한 번 쓰고 버려짐 ✓', '재활용이 양을 줄임 ✓', '박테리아가 밀웜 안에 삶 ✓', '박테리아를 밀웜 밖에서 배양 ✓'],
    'That means ~ 뒤 문장이 앞 낱말의 뜻을 풀어 줘요.'))

# ── 청란여고: 요약
R['f20'] = S(M('청란여고 · 4과', '다음 글의 내용을 한 문장으로 요약할 때, 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?',
    BOX(P(INTRO)) + BOX('Human activities are seriously worsening environmental (A)__________, but nature may offer (B)__________ for overcoming these challenges.'),
    ['pollution ‥‥‥ problems', 'conservation ‥‥‥ disasters', 'damage ‥‥‥ answers', 'preservation ‥‥‥ threats', 'recovery ‥‥‥ excuses'], 2,
    '(A) 인간이 자연 파괴의 주범 → 환경 피해(damage)를 악화 (B) 자연이 문제의 해결책(solutions = answers)을 줄 수도.',
    ['(B) problems는 해결책의 반대', 'conservation(보존)을 악화? 어색, disasters도 ✗', '피해 – 해답 ✔', 'preservation(보존)·threats(위협) 모두 ✗', 'recovery(회복)·excuses(핑계) 모두 ✗'],
    'destruction of nature → damage / solutions → answers. 요약문은 본문 낱말을 ‘바꿔 말하기’로 내요.'))

# ── 인천연송고: 낱말 쓰임 + 삽입
R['f21'] = S(M('인천연송고 · 4과', '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?',
    BOX(P('About fifty percent of plastic is produced for single-use products. That means the items are used just once and then ' + U('ⓐ', 'discarded') + '. Recycling can help reduce the amount of plastic in our landfills. However, less than ten percent of the world’s plastic waste has been recycled so far. Furthermore, between 8 and 14 million metric tons of plastic end up in the ocean every year. This puts many ' + U('ⓑ', 'marine') + ' species in danger. With this in mind, scientists are turning to mealworms. Special bacteria live inside them. These bacteria ' + U('ⓒ', 'break down') + ' plastic. This means that mealworms can actually feed on plastic. Scientists are now looking for ways to cultivate the bacteria outside of mealworms. They also want to ' + U('ⓓ', 'slow down') + ' the process by which the bacteria break down plastic. This may help us keep our landfills ' + U('ⓔ', 'plastic-free') + '.')),
    D5, 3,
    '매립지를 플라스틱 없는 곳으로 만들려면 분해 과정을 ‘빠르게(speed up)’ 해야 해요. slow down(늦추다)은 반대.',
    ['한 번 쓰고 버려짐 ✓', '해양 생물 ✓', '박테리아가 플라스틱을 분해 ✓', '늦추다 ✗ → speed up ✔', '플라스틱이 없는 매립지 ✓'],
    '목적(plastic-free)과 방향이 맞는지 확인: speed up ↔ slow down.'))

R['f22'] = S(M('인천연송고 · 4과', '다음 글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?',
    BOX('Nature, however, may have provided us with solutions to these problems.') +
    BOX(P('Our environment is in trouble. With the planet becoming warmer, sea levels are rising and natural disasters such as forest fires and floods are increasing. More and more waste is also being produced. Plastic, in particular, is causing problems with soil and water pollution. ( ① ) It is clear that humans are a major contributor to the destruction of nature. ( ② ) Will we be able to protect the environment from mountains of plastic? ( ③ ) Can we stop climate change from reaching dangerous levels? ( ④ ) Achieving these goals seems difficult. ( ⑤ ) Here are three areas where changes are already happening.')),
    list(C), 4,
    '‘이 목표를 이루기는 어려워 보인다’ → However(하지만) 자연이 해결책을 줬을지도 → ‘이미 변화가 일어나는 세 분야’ 소개. 그래서 ⑤.',
    ['아직 문제 제시 중', '아직 문제 제시 중', '질문 두 개 사이', '질문 뒤 ‘어렵다’는 말이 아직 안 나옴', '어렵다 ↔ 해결책, 뒤에 세 분야 소개 ✔'],
    'these problems가 가리키는 문제들이 모두 나온 뒤, 해결책 소개(Here are ~) 바로 앞!'))

# ── 인천연송고: 요약 (커피)
R['f23'] = S(M('인천연송고 · 4과', '다음 글의 내용을 한 문장으로 요약할 때, 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?',
    BOX(P(COFFEE)) + BOX('Algae grown on old coffee grounds can produce (A)__________ biofuel, which offers a nature-based way of (B)__________ greenhouse gas emissions.'),
    ['harmful ‥‥‥ increasing', 'limited ‥‥‥ measuring', 'unstable ‥‥‥ reducing', 'expensive ‥‥‥ ignoring', 'renewable ‥‥‥ reducing'], 4,
    '(A) The biofuel is renewable and sustainable → renewable (B) we can reduce greenhouse gas emissions → reducing.',
    ['해로운 연료·늘리기 → 반대', '제한된·측정하기 → 근거 없음', '(A) unstable(불안정한) ✗', '비싼·무시하기 → 근거 없음', '재생 가능한 – 줄이기 ✔'],
    'renewable(재생 가능한) = sustainable(지속 가능한) 짝으로 기억!'))

# ── 인천해송고: 순서 (버드나무)
R['f24'] = S(M('인천해송고 · 4과', '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?',
    BOX(P('Mining and other industries are causing soil pollution across the globe. Although polluted soil can be dug up and transported to a landfill, this process is expensive.') +
        '<p>(A) Scientists have found that some species of willow trees are able to absorb harmful materials better than others. Therefore, this promising area should be further explored to find out which trees are the most effective. In time, we may be able to clean up our land with willow trees.</p>'
        '<p>(B) As a result, they naturally extract a wide range of harmful materials from the soil. They can also grow quickly, even in soil with a high acidity level or a lot of heavy metals in it. Research on the effectiveness of using willow trees for this purpose is in development.</p>'
        '<p>(C) Moreover, it only moves the problem to another area and does not really solve it. Fortunately, there is an eco-friendly and cost-effective way to restore polluted soil — planting willow trees. These amazing trees have extensive and well-developed root systems.</p>'),
    ['(A) – (C) – (B)', '(C) – (B) – (A)', '(B) – (A) – (C)', '(B) – (C) – (A)', '(C) – (A) – (B)'], 1,
    '비싸다 → (C) Moreover 해결도 안 된다 + 버드나무 + 뿌리 → (B) As a result 해로운 물질 추출, 연구 진행 중 → (A) 어떤 종이 더 잘 흡수, 더 연구해야.',
    ['(A)로 시작하면 버드나무가 소개되기 전', '(C) – (B) – (A) ✔', '(B)의 they가 가리킬 버드나무가 앞에 없음', '(B)로 시작할 수 없음', '(A)의 연구 결과가 (B)의 연구 시작보다 먼저 나옴'],
    'Moreover는 앞의 단점에 단점을 더해요. As a result는 원인(뿌리) 바로 뒤!'))

# ── 인천해송고: 낱말 쓰임 + 함축 의미 (같은 지문)
R['f25'] = G(GL, P('Statistics show that about thirty to forty percent of people in the world drink coffee each day. The coffee-making process, however, generates used coffee grounds, which are normally sent to landfills. There, they can create a harmful greenhouse gas. ' + U('ⓐ', 'Unfortunately') + ', there’s no way to stop everyone in the world from drinking coffee. However, we can ' + U('ⓑ', 'decrease') + ' greenhouse gas emissions by turning used coffee grounds into biofuel. Biofuel is a natural fuel that is made from plant or animal sources. Researchers have found that they can grow algae on old coffee grounds without adding any other nutrients. If these algae are exposed to twenty hours of light and four hours of darkness each day, they eventually ' + U('ⓒ', 'yield') + ' high-quality biofuel. The biofuel is renewable and sustainable, and it ' + U('ⓓ', 'results from') + ' only a small amount of emissions.',
    'These are just a few solutions we can find in nature. There could be many more possible solutions to the problems we currently face. <u>It seems that Mother Nature has given us one more chance.</u> In return, we need to look for more ways to keep the environment healthy and clean. If we do, the future of our planet may be ' + U('ⓔ', 'bright') + ' after all.'), [
    M('인천해송고 · 4과', '윗글의 밑줄 친 ⓐ~ⓔ 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', '', D5, 3,
      '바이오 연료가 배출가스를 조금만 ‘만들어 낸다(creates / produces)’는 뜻이어야 해요. results from(~에서 생기다)은 인과가 거꾸로예요.',
      ['커피를 끊게 할 방법이 없음 → 안타깝게도 ✓', '배출을 줄이다 ✓', '연료를 생산하다(yield) ✓', '배출가스에서 생긴다 ✗ → creates ✔', '미래가 밝을 수도 ✓'],
      'A result from B: A가 B에서 생기다(B가 원인) / A result in B: A가 B를 낳다.'),
    M('인천해송고 · 4과', '윗글의 밑줄 친 문장이 뜻하는 바로 가장 적절한 것은?', '',
      ['We should develop technology to control nature completely.', 'We should look to nature for ways to restore the environment.', 'We should build systems that warn us about natural disasters.', 'We should stop using algae to fix environmental problems.', 'We should use nature to make as much money as possible.'], 1,
      '자연이 해결책(밀웜·버드나무·커피 조류)을 줬다 = 한 번 더 기회를 줬다 → 그 대가로 자연에서 환경을 지킬 방법을 더 찾아야 한다.',
      ['자연을 통제하자는 말이 아님', '자연에서 환경 회복 방법 찾기 ✔', '재해 경보 이야기 없음', '조류 이용을 멈추자는 반대 내용', '돈벌이 이야기 없음'],
      '함축 의미는 바로 앞뒤 문장(solutions in nature / In return, look for more ways)으로 풀어요.')])

# ── 인천해송고: 빈칸 (플라스틱)
R['f26'] = S(M('인천해송고 · 4과', '다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?',
    BOX(P(PLASTIC + ' ' + MEAL.replace('This may help us keep our landfills plastic-free.', 'This may help us ______________________________.'))),
    ['make a perfect home for mealworms by removing bacteria', 'move plastic to other landfills for free', 'save our planet from being buried under plastic', 'feed mealworms every kind of waste to grow them fast', 'realize that recycling is the only answer'], 2,
    '밀웜 속 박테리아가 플라스틱을 분해 → 배양하고 속도를 높이려 함 → 플라스틱 산에 묻히지 않게 지구를 지킬 수 있다.',
    ['박테리아를 없애면 분해가 안 됨', '옮기는 건 해결이 아님(본문 비판)', '플라스틱 산에서 지구를 구함 ✔', '모든 쓰레기를 먹인다는 내용 없음', '재활용은 10% 미만이라 한계'],
    '빈칸은 글의 결론 자리: 밀웜 연구가 가져올 좋은 결과.'))

# ── 충북여고: 요지 (밀웜)
R['f27'] = S(M('충북여고 · 4과', '다음 글의 요지로 가장 적절한 것은?', BOX(P(PLASTIC + ' ' + MEAL)),
    ['일회용 플라스틱을 줄이려는 개인의 노력이 필요하다.', '재활용 기술의 발전이 바다 오염을 막는 열쇠이다.', '밀웜의 플라스틱 분해 능력이 매립지 문제 해결에 도움이 될 수 있다.', '플라스틱 생산을 막는 국제 협력이 시급하다.', '해양 생물을 지키려면 플라스틱 투기를 금지해야 한다.'], 2,
    '재활용은 한계가 있다 → 그래서 과학자들은 밀웜(속 박테리아)의 분해 능력에 주목 → 매립지를 플라스틱 없이 지키는 데 도움.',
    ['개인 노력 이야기 아님', '재활용은 10% 미만이라 한계', '밀웜의 분해 능력 → 매립지 문제 ✔', '국제 협력 이야기 없음', '투기 금지 주장 없음'],
    'With this in mind(이 점을 고려하여) 뒤에 글쓴이가 말하려는 해결책이 나와요.'))

# ── 천안여고: with 분사구문 개수 (3·4과)
R['f28'] = S(M('천안여고 · 3·4과', '다음 중 어법상 <u>틀린</u> 문장의 개수는?',
    BOX('ⓐ I still remember the day when my sister was born.<br>ⓑ She sat on the sofa with her arms crossing.<br>ⓒ He ran down the street with a dog chasing him.<br>ⓓ With the lights turned off, the room became completely dark.<br>ⓔ With winter coming, the days got shorter and shorter.'),
    ['1개', '2개', '3개', '4개', '5개'], 0,
    '틀린 것은 ⓑ 하나. 팔이 ‘꼬아진’ 상태 → with her arms crossed.',
    ['ⓑ 1개 ✔', 'ⓐ the day when(관계부사) 옳음', 'ⓒ 개가 쫓는(능동) chasing 옳음', 'ⓓ 불이 꺼진(수동) turned off 옳음', 'ⓔ 겨울이 오는(능동) coming 옳음'],
    'with + 명사 + -ing(명사가 ~하는) / p.p.(명사가 ~된). 팔·다리·눈은 스스로 꼬지 않으니 crossed, folded, closed!'))

# ── 청원여고: 요약 첫 글자 (서술형)
R['f29'] = S(W('청원여고 · 4과', '다음 글의 내용을 한 문장으로 요약할 때, 빈칸 (A), (B)에 들어갈 말을 본문에서 찾아 쓰시오. (주어진 철자로 시작할 것)',
    BOX(P(WILLOW)) + BOX('Planting willow trees is a(n) (A) c__________ solution for soil pollution, as their extensive root systems naturally (B) e__________ harmful materials from polluted soil.'),
    '1. 각 한 단어(하이픈으로 이어진 말은 한 단어) &nbsp; 2. 본문에 쓰인 형태 그대로',
    [('(A)', 2, ['cost-effective', 'cost effective']), ('(B)', 2, ['extract'])],
    '(A) cost-effective (B) extract',
    '핵심 ▶ (A) an eco-friendly and cost-effective way → c로 시작 → cost-effective(비용 효율적인) (B) they naturally extract ~ from the soil → extract(뽑아내다).\n포인트 ▶ 본문 표기는 하이픈(-)이 있는 cost-effective. 하이픈 없이 쓴 cost effective도 이번엔 정답으로 받지만, 시험에서는 하이픈까지 정확히 쓰세요.'))

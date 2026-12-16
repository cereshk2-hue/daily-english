# 12/16 대진고2 약점 보완 (최종 예상 1회 오답 유사) — djvx6
# 1회 오답: 3(요약 어휘) 4(관계사 생략절 능동/수동) 5·11(빈칸) 6(반의어 함정 gaze/glance) 16(시간 부사절 will) · 논술1(pay for·복수) 2(D)(부정어 도치) 4(C)(품사 dividing→division) 5(수동 are designed·good→better·복수)
# → 어법 6(능동/수동·시간조건절·도치) · 문맥 어휘 5(반의어 함정) · 빈칸 6 · 요약 3 / 논술 5(가정법 도치+have O p.p.·어법 고쳐 쓰기·품사 변형 요약·수동 조건문·배열 수동/비교급)
from xcommon import *
KEY = '③④②⑤①③②④⑤①④②⑤③①②⑤④①③'
I = []
# ───── 1. 3과 ❺ 어법(관계사 생략절 능동/수동) ─────
I.append(M('3과 ❺', '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', BOX(P(
 "The AV method was the next one that the council members ① " + U('applied') + " to the ballots. Under this method, an option must win over half of the first-preference votes ② " + U('to be declared') + " the winner in the first round. Because the charity concert had captured only 40% of the aggregate votes, a second round was necessary. The art show, which had collected the fewest first-preference votes, was eliminated, and the votes it had ③ " + U('been obtained') + " were reallocated according to the second preferences ④ " + U('written') + " on those slips. As a result, the bake sale, ⑤ " + U('supported') + " by 11 members in total, came out ahead of the concert.")),
 list(C), 2,
 "the votes (that) it had obtained — 미술 전시회가 표를 '얻은' 것(능동) → had been obtained ✘",
 ['✔ the next one (that) the members applied — 구성원들이 방식을 적용(능동)', '✔ 우승자로 선언되는(수동) to be declared', '✘ had been obtained → had obtained (목적격 관계대명사가 생략돼도 주어 it이 한 일 = 능동)', '✔ 선호가 용지에 쓰인(수동) 과거분사', '✔ 빵 바자회가 지지받은(수동) 분사구문'],
 "1회 4번과 같은 함정: 관계사 생략 → 앞 명사가 목적어 → 절 안 동사는 능동"))
# ───── 2. 4과 ❻ 문맥 어휘(반의어 함정) ─────
I.append(M('4과 ❻', '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', BOX(P(
 "When consumers are provided with proper tools and materials, plus some useful advice, they can fix much of the damage that ① " + U('arises') + " in electronic products on their own. That is the reason Repair Cafés were launched: free meeting places where people gather to mend their broken devices with help from volunteer experts. The first one opened in Amsterdam in 2009, and it proved so successful that the idea quickly spread to ② " + U('adjacent') + " countries. Besides keeping broken items from turning into e-waste, the cafés motivate people to share their ③ " + U('priceless') + " skills and knowledge about repairing electronics. By offering places to learn, they help individuals take care of their devices and ④ " + U('curtail') + " their life spans. They also ⑤ " + U('nurture') + " an eco-friendly outlook that could greatly benefit the generations to come.")),
 list(C), 3,
 "수리 카페 = 기기를 관리해 수명을 '늘림'(extend) → curtail(줄이다)은 반대",
 ['✔ occur = arise(발생하다)', '✔ neighboring = adjacent(인접한)', '✔ invaluable = priceless(매우 귀중한) — 가치 없는 ✘', '✘ curtail(줄이다) ↔ extend · prolong(연장하다)', '✔ foster = nurture(기르다) ↔ stifle'],
 "어휘 프린트 반의어 끼우기: extend ↔ curtail · invaluable ↔ worthless · foster ↔ stifle"))
# ───── 3. 10월 33 빈칸 ─────
I.append(M('10월 모고 33', '다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "These days, human development is increasingly regarded as a continuous, adaptable process that keeps changing, not a rigid series of stages. Central to this view is the idea of plasticity — our capacity to alter, adapt, and reorganize how we think, feel, and behave as our experiences, surroundings, and bodies change. In this light, people are no mere passive receivers of development; instead, they are ________. Older theories assumed that development took place chiefly in childhood, with adulthood regarded as a plateau and old age as a slide downhill. Plasticity challenges this rigid picture: the extent of change may vary from stage to stage, yet every period of life leaves room for adaptation and renewal.")),
 ['products of the stages they pass through in childhood', 'active agents capable of growing at any age', 'observers who simply record the changes in their bodies',
  'learners whose growth stops once they reach adulthood', 'followers of a fixed sequence set by biology'], 1,
 "no mere passive receivers ↔ 빈칸 = 능동적으로 평생 성장하는 주체 (every period of life leaves room for adaptation)",
 ['✘ 어린 시절 단계의 산물 = 옛 이론', '✔ active agents ↔ passive receivers · at any age = throughout life', '✘ 그저 기록 = 수동적', '✘ 성인기에 멈춤 = 옛 이론(plateau)', '✘ fixed sequence = 본문이 부정한 관점'],
 "빈칸 앞 'no mere A; instead, ___' → A의 반대가 정답. 1회 5·11번처럼 '반대 관점·옛 이론' 선지 거르기"))
# ───── 4. 3과 ❻ 요약(어휘) ─────
I.append(M('3과 ❻', '다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "Lastly, the student council tallied the ballots with the Condorcet method, which involves comparing the members' preferences between every possible pair of options. With three options — the art show (A), the bake sale (B), and the charity concert (C) — there were three such pairings to weigh. The members favored A over B by 11 to 9, B over C by the same count, and A over C by 11 to 9 as well. Because the art show beat each of its two rivals, it was declared the victor. Yet the Condorcet method has its own drawbacks. On top of being intricate, it sometimes fails to select any winner at all, especially in elections that include numerous options, because no single option may be clearly favored over all the others.")) +
 BOX("→ The Condorcet method can identify the option that beats every other one in (A) ________ comparisons, but it is far from (B) ________, since it may fail to produce a winner when many options compete."),
 ['separate – intricate', 'random – flawless', 'pairwise – complex', 'collective – faultless', 'pairwise – impeccable'], 4,
 "(A) 가능한 모든 '쌍'을 비교 → pairwise (B) 우승자를 못 뽑을 때도 있음 = 완벽과 거리가 멂 → far from impeccable",
 ['✘ (B) far from intricate = 단순하다 → 본문(intricate)과 반대', '✘ (A) random(무작위) 비교 아님', '✘ (B) far from complex = 단순 → 반대', '✘ (A) collective(전체를 한꺼번에) ✘ — 쌍으로 비교', '✔ pairwise · impeccable = flawless = faultless(완벽한)'],
 "far from + 형용사 = 전혀 ~하지 않은 → 형용사를 '반대로' 읽기. 어휘 프린트: flawless = faultless = impeccable ↔ flawed · complex = intricate ↔ straightforward"))
# ───── 5. 3과 ❼ 어법(시간·조건 부사절) ─────
I.append(M('3과 ❼', '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', BOX(P(
 "Selecting an ideal voting method is plainly a demanding task. Once we ① " + U('will understand') + " the strengths and weaknesses of each method, however, we can make more informed choices. Some people favor a simple process in which no one ranks the options, while others keep ② " + U('devising') + " new methods, arguing that more intricate ones ③ " + U('yield') + " more precise results. These efforts are not meant to make decision-making complicated; rather, they are intended ④ " + U('to help') + " us decide better as a society. In the end, weighing the pros and cons of every method enables us to understand decision-making better, and the better we grasp it, the wiser the choices we tend to make ⑤ " + U('ourselves') + ".")),
 list(C), 0,
 "Once(일단 ~하면)가 이끄는 시간 부사절 → 미래 의미라도 현재시제 → understand",
 ['✘ will understand → understand', '✔ keep + 동명사(계속 ~하다)', '✔ ones(= methods) 복수 주어 → yield', '✔ be intended to부정사', '✔ 재귀대명사 강조 용법'],
 "1회 16번과 같은 함정: when · once · if · until · as soon as 절 안의 will ✘"))
# ───── 6. 4과 ❸ 빈칸 ─────
I.append(M('4과 ❸', '다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "A major reason many people throw away their broken devices is that they are too hard to fix. A device may be tough to dismantle, or its maker may demand that it be taken to an official service center. Many companies do not even permit customers to bring damaged items to third-party repair shops, and some products are deliberately made difficult to repair. On top of that, consumers often cannot obtain repair manuals or the components required to finish a repair. The right-to-repair movement seeks to tackle these problems by promoting laws stating that ________.")),
 ['manufacturers alone should be allowed to repair the products they sell', 'consumers must return broken devices to the original seller for recycling', 'whoever owns a product is entitled to repair it personally or to take it to a technician of their choosing',
  'every damaged device should be replaced with a newer, more efficient model', 'official service centers should lower the cost of their repairs'], 2,
 "문제 = 제조사만 고칠 수 있게 막음 → 해결 법 = 소유자가 직접 고치거나 원하는 기술자에게 맡길 권리",
 ['✘ 본문이 비판하는 현실(반대)', '✘ 재활용 반납 — 언급 없음', '✔ have the right = be entitled · fix it yourself = repair it personally', '✘ 교체는 오히려 e-waste', '✘ 수리비 인하 — 언급 없음'],
 "어휘 프린트: empower = entitle · disassemble = dismantle · address = tackle · acquire = obtain"))
# ───── 7. 10월 41 네모 어휘 ─────
I.append(M('10월 모고 41', '(A), (B), (C)의 각 네모 안에서 문맥에 맞는 낱말로 가장 적절한 것은?', BOX(P(
 "Left unattended, boredom can (A) [ <b>engender</b> / <b>eradicate</b> ] damaging feelings like gloom, hopelessness, and annoyance. When we believe that the only path to happiness lies in seeking fun, we grow dependent on entertainment, and negative thoughts arise. The key is to regard idle time not as waste but as a perfect chance for self-improvement and reflection. Boredom never appears in the presence of danger; it is a pastime we can (B) [ <b>indulge in</b> / <b>be deprived of</b> ] only in a safe zone. It typically emerges in calm, inactive situations, giving us an occasion to appreciate and comprehend our surroundings. In (C) [ <b>hazardous</b> / <b>secure</b> ] circumstances, the luxury of boredom is unavailable, so idle moments should be used for profound self-reflection.")),
 ['engender – be deprived of – secure', 'engender – indulge in – hazardous', 'eradicate – indulge in – secure', 'eradicate – be deprived of – hazardous', 'engender – indulge in – secure'], 1,
 "(A) 해로운 감정을 '낳음' (B) 안전할 때만 '즐기는' 소일거리 (C) '위험한' 상황에선 지루함이라는 사치가 없음",
 ['✘ (B)(C) 반대', '✔ engender = generate · indulge in(마음껏 즐기다) · hazardous = 위험한', '✘ (A)(C) 반대', '✘ (A)(B) 반대', '✘ (C) 안전한 상황엔 지루함이 있음'],
 "어휘 프린트: generate = engender · eliminate = eradicate · hazard = peril → hazardous"))
# ───── 8. 10월 29 어법(도치) ─────
I.append(M('10월 모고 29', '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', BOX(P(
 "Survival can be imagined as a yearly obstacle course in which a new hurdle ① " + U('has to be cleared') + " each year. The early hurdles were once extremely high, and many people fell before getting over the first few. In population terms, humanity lived much as wild animals do, and the natural world squanders life on a vast scale. Only from a tiny fraction of figs ② " + U('does') + " even one of the many seeds grow into a fig tree. Close to 25 percent of wild-born baboons do not survive their first year, ③ " + U('which') + " is fairly typical for primates. Our hunter-gatherer ancestors fared little better: a quarter of them failed to reach their first birthday, and another quarter never lived long enough to reproduce. Not until the nineteenth century ④ " + U('the situation did change') + " in most places. Had it been otherwise, the population boom of recent times ⑤ " + U('would have occurred') + " far sooner.")),
 list(C), 3,
 "Not until + 시간 표현이 문두 → 조동사 + 주어 + 동사원형 도치 → did the situation change",
 ['✔ 허들이 넘어지는(수동) has to be cleared', '✔ Only + 부사구 문두 → does + 주어 + grow (도치)', '✔ 앞 절 전체를 받는 계속적 용법 which', '✘ the situation did change → did the situation change', '✔ Had it been otherwise(If 생략 가정법 과거완료) → would have p.p.'],
 "1회 논술2 (D)와 같은 함정: Rarely · Never · Little · Only · Not until 문두 → 조동사 + 주어"))
# ───── 9. 10월 34 요약 ─────
I.append(M('10월 모고 34', '다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "Going viral has become an everyday expression now that social media has reshaped commerce, politics, and friendship. Global finance ties every bank to countless households, so an error made by someone on the other side of the planet can reach us. In the past, as strategy professor Rita McGrath notes, most institutions operated apart from one another, and their walls protected them from mistakes made elsewhere. Today that protection is gone. Cheaper computing has allowed the digitization of information to grow at an enormous rate, and smart systems that talk to each other without human help have created countless new ways for things to break down. Such interdependence breeds complex failures: once systems that used to be kept apart begin to collide, forecasting what comes next becomes far more difficult, because a small breakdown in one place travels instantly to many others.")) +
 BOX("→ As institutions have become (A) ________ through technology, small errors that once stayed (B) ________ can now spread instantly, making failures harder to foresee."),
 ['isolated – contained', 'independent – widespread', 'interconnected – visible', 'separated – isolated', 'interdependent – contained'], 4,
 "(A) 서로 연결·의존하게 됨 (B) 예전엔 벽 안에 '갇혀' 있던 작은 오류가 이제 즉시 퍼짐",
 ['✘ (A) isolated = 예전 상태', '✘ (A) independent ↔ interdependence · (B) widespread는 지금 상태', '✘ (B) visible — 언급 없음', '✘ (A) separated = 예전 상태', '✔ interdependence → interdependent · walls protected → contained'],
 "요약문은 '예전(B) vs 지금(A)' 대비 구조 — 시간 순서를 헷갈리지 않기. 어휘 프린트: predict = forecast = foresee"))
# ───── 10. 10월 22 빈칸 ─────
I.append(M('10월 모고 22', '다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "Now that people care more and more about social and ecological problems, content creators are increasingly expected to act responsibly toward society and the planet. Many of them are now expected to think about the wider impact of their work, addressing subjects like global warming, fairness, and responsible shopping. Because creators have a platform that can shape their audience's attitudes and behaviors, they bear a responsibility to ________. Promoting eco-friendly products or backing causes related to equality, for instance, can raise awareness and bring about meaningful social change. Ethical creators therefore look beyond selling their products and services, making sure that their content is consistent with their social and environmental principles.")),
 ['use that influence to bring about positive change', 'keep their personal values out of their content', 'focus mainly on increasing their number of followers', 'avoid discussing controversial social issues', 'promote whatever products their sponsors choose'], 0,
 "영향력 있는 플랫폼 → 그 영향력을 긍정적 변화에 쓸 책임 (뒤 예시: 친환경 제품 홍보·평등 지지)",
 ['✔ use that platform for positive change', '✘ 가치와 내용을 일치시켜야 함(반대)', '✘ 팔로워 늘리기 — 언급 없음', '✘ 오히려 사회 문제를 다룸', '✘ 판매만 보지 않음(반대)'],
 "빈칸 바로 뒤 'for instance' 예시가 빈칸을 풀어 줌 → 예시의 공통점 찾기"))
# ───── 11. 10월 24 빈칸 ─────
I.append(M('10월 모고 24', '다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "However consistent his reasoning, some of Aristotle's views strike us today as strange. He found no difficulty in justifying slavery, and the philosophers of his day held highly privileged positions. Because they devoted themselves to contemplating the highest human good, they were thought to deserve all the finest things in life — a claim that seems oddly self-serving. We should remember that every great thinker is a child of her age, addressing a specific audience, and Aristotle is no exception. His idea of human flourishing would hardly be as inclusive as we would want today. Therefore, his understanding of what is right and good is best regarded as ________. For all its strengths, it is also deeply flawed.")),
 ['a timeless standard that every society should follow', 'proof that philosophers were indifferent to privilege', 'a rejection of the values held by ancient Greek elites',
  'a reflection of how the privileged elite of his society saw such matters', 'evidence that slavery was rare in ancient Greece'], 3,
 "위대한 사상가도 자기 시대·청중에 속함 → 그의 옳고 그름 관념 = 당대 특권층의 시각을 '반영'한 것",
 ['✘ deeply flawed와 반대', '✘ 특권을 누림(반대)', '✘ 거부 ✘ → 반영', '✔ an indicator of how the privileged elite tended to understand right and good', '✘ 노예제를 정당화 — 드물다는 말 없음'],
 "1회 11번과 같은 지문·다른 빈칸: '시대의 산물/반영' 주제 → 거부·초월 선지는 반대"))
# ───── 12. 10월 36 어법(시간·조건 부사절) ─────
I.append(M('10월 모고 36', '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', BOX(P(
 "A simple truth that designers must accept is that they are not the users. They are too close to what they build ① " + U('to see') + " it objectively. The most successful interfaces grow out of careful observation of actual users. Usability testing is especially effective: participants are asked to carry out realistic tasks, and designers watch closely until problems in the design ② " + U('will become') + " clear. This method shows how smoothly a design will function once it ③ " + U('is') + " used by ordinary people, which ④ " + U('makes it possible') + " to improve the work through later revisions. If designers ⑤ " + U('rely') + " only on their own judgment, they will miss many problems that ordinary users would notice at once.")),
 list(C), 1,
 "until(~할 때까지) 시간 부사절 → 현재시제 → become",
 ['✔ too ~ to부정사(너무 ~해서 …할 수 없다)', '✘ will become → become', '✔ once 절 현재시제 is', '✔ make it(가목적어) possible to부정사', '✔ 조건절 If + 현재시제'],
 "until · once · if 절은 미래라도 현재 — 1회 16번 재확인"))
# ───── 13. 10월 37 요약 ─────
I.append(M('10월 모고 37', '다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "Reappraisal, or reinterpreting an emotional situation, may be an especially powerful way of managing emotions, since it changes them at their source. Imagine a person going through a divorce. Although the event is usually painful, it can be understood in more than one way. One person may regard it as a crushing loss that will scar the family forever, while another may see it as hurtful yet capable of leading to better relationships over time. The first interpretation is likely to bring intense sadness and anger. The second may bring the same feelings but at milder levels, along with some positive emotions such as hope and gratitude. When repeated over time, these short-term effects can build up and shape a person's psychological health, making reappraisal a key to resilience.")) +
 BOX("→ By (A) ________ how we interpret difficult events, reappraisal can ease our negative emotions, and its effects, as they (B) ________ over time, may help build resilience."),
 ['ignoring – accumulate', 'changing – vanish', 'repeating – fluctuate', 'hiding – increase', 'altering – accumulate'], 4,
 "(A) 해석을 '바꿈'(reinterpreting) (B) 단기 효과가 '쌓여'(build up) 회복력이 됨",
 ['✘ (A) 무시 ✘ → 바꿈', '✘ (B) vanish(사라지다) ↔ build up', '✘ (A) 반복이 아니라 바꿈 · (B) fluctuate = 오르내리다', '✘ (A) 숨김 ✘', '✔ alter = change · build up = accumulate'],
 "어휘 프린트: alter · range = vary, fluctuate(변동하다) — '쌓이다'와 구별"))
# ───── 14. 10월 35 문맥 어휘(반의어 함정) ─────
I.append(M('10월 모고 35', '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', BOX(P(
 "Scientific advances in medicine have brought enormous progress in treating and preventing infectious diseases. Alexander Fleming's discovery of penicillin in 1928 was one of the greatest ① " + U('breakthroughs') + " in the fight against such diseases. Around 1796, Edward Jenner found that people became ② " + U('immune') + " to the deadly smallpox virus after being exposed to cowpox. Cowpox was ③ " + U('lethal') + " to humans, so it could safely be used to protect them. Vaccines developed in laboratories have greatly ④ " + U('reduced') + " the toll of illnesses caused by bacteria and viruses and have even brought about the ⑤ " + U('eradication') + " of the smallpox virus.")),
 list(C), 2,
 "우두는 사람에게 '무해해서' 안전하게 쓸 수 있었음 → lethal(치명적인)은 반대 → innocuous",
 ['✔ 큰 돌파구', '✔ immune(면역이 된) = protected', '✘ lethal ↔ innocuous · harmless (so it could safely be used와 모순)', '✔ reduce(줄이다) — 피해를 줄임', '✔ eradication = elimination(박멸)'],
 "어휘 프린트: toxic = lethal ↔ harmless · innocuous · eliminate = eradicate — 문장 안 'so safely'가 단서"))
# ───── 15. 10월 31 빈칸 ─────
I.append(M('10월 모고 31', '다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "A person who lives to eighty spends roughly twenty-nine thousand days, and most of what fills them runs on habits formed decades earlier and seldom examined since. This need not be a gloomy thought. If you had to consciously choose every step, every grip of your fork, and every word, you would never get out of bed; deliberate thinking is far too slow and costly to steer an entire life moment by moment, and any creature that tried would lose out to one that did not. Automation is exactly what lets the captain stay below and climb up on deck only for the rare problems that truly need him. Thus, the default is not a defect in human design but ________.")),
 ['the very feature that makes a complex life manageable', 'a weakness that we should try to overcome through effort', 'a habit that slows down our decision-making',
  'the reason we cannot adapt to new situations', 'an outdated system left over from our ancestors'], 0,
 "not A(결함) but B → 자동화된 기본 설정 = 복잡한 삶을 감당할 수 있게 하는 핵심 기능",
 ['✔ the central feature that makes a complex life affordable', '✘ 결함 쪽(반대)', '✘ 오히려 빠르게 함', '✘ 언급 없음', '✘ 낡은 체계 — 반대'],
 "not A but ___ → A(defect)의 반대 의미가 정답"))
# ───── 16. 10월 39 어법(능동/수동 분사) ─────
I.append(M('10월 모고 39', '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', BOX(P(
 "Like all historians, social historians draw on a wide range of primary sources. Social history tends to focus on ordinary people rather than elites, yet non-elites in most places and periods had little access to education and so left few written records. Even when they did, those papers rarely reached archives, places where they could ① " + U('be preserved') + " and consulted. Given these gaps in the surviving evidence, social historians must be highly inventive. They examine texts ② " + U('producing') + " by officials, employers, and other elites, but instead of taking them literally, they read them \"against the grain.\" A social historian ③ " + U('studying') + " legal documents, for example, will look not only at the \"facts\" ④ " + U('supplied') + " by slaveowners but also at the silences, gaps, and rumors ⑤ " + U('that') + " hint at the attitudes and actions of the enslaved.")),
 list(C), 1,
 "texts는 관리들에 의해 '만들어진'(수동) → produced (뒤에 by + 행위자)",
 ['✔ 자료가 보존되는(수동)', '✘ producing → produced', '✔ 역사가가 연구하는(능동) 현재분사', '✔ 사실이 제공된(수동) + by', '✔ 주격 관계대명사(rumors가 암시함)'],
 "분사 뒤에 목적어 없이 by ~가 오면 과거분사 — 꾸밈받는 명사가 '하는'지 '당하는'지"))
# ───── 17. 4과 ❹❺ 빈칸 ─────
I.append(M('4과 ❹❺', '다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "In January 2021, France began obliging makers to display a \"repairability index\" on five kinds of products, from smartphones to lawn mowers. With a score ranging from 0 to 10 and a color code, the index shows at a glance how easily a product can be repaired. The index was created to have two positive effects. First, it helps shoppers choose wisely when purchasing new devices. Second, it ________. As fewer electronic items end up in landfills, France can expect to shift toward a more sustainable society.")),
 ['requires consumers to repair their devices by themselves', 'lowers the price of spare parts sold in France', 'bans products with low scores from the French market',
  'helps manufacturers sell more new devices each year', 'pushes manufacturers to design products that are easier to fix'], 4,
 "두 번째 효과 = 제조사가 제품을 더 수리하기 쉽게 만들도록 권장 → 매립지로 가는 제품 감소",
 ['✘ 강제 수리 — 언급 없음', '✘ 부품 가격 인하 — 언급 없음', '✘ 판매 금지 — 언급 없음', '✘ 새 기기 판매 증가 = 반대', '✔ encourages manufacturers to make their products easier to repair'],
 "1회 5번처럼 '언급 없는 그럴듯한 해결책' 선지 거르기 — 본문 근거(fewer items in landfills)와 연결"))
# ───── 18. 10월 38 문맥 어휘 ─────
I.append(M('10월 모고 38', '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', BOX(P(
 "When we call water \"clean,\" we mean more than its clear appearance. Its quality depends on meeting a ① " + U('specific') + " set of criteria, or benchmarks, that specify precisely the amount of physical, chemical, or biological matter allowed. These rules ② " + U('ensure') + " that water is safe for whatever we want to do with it, whether drinking it at home, irrigating crops, or running it through an industrial boiler. Since water serves so many ③ " + U('diverse') + " purposes, we cannot apply a single \"one size fits all\" rule to everyone. For instance, tap water meant for drinking may meet ④ " + U('looser') + " standards than the water that cools a huge power plant generator. That is why different \"safety limits\" are set ⑤ " + U('depending') + " on how the water will be used.")),
 list(C), 3,
 "마시는 수돗물이 발전기 냉각수보다 더 깨끗해야 함 → looser(더 느슨한) ✘ → stricter",
 ['✔ 특정한 기준', '✔ ensure(보장하다)', '✔ diverse(다양한) = so many 용도', '✘ looser ↔ stricter — 마시는 물의 기준이 더 엄격', '✔ depending on(~에 따라)'],
 "비교 표현(looser·stricter)도 '반대로 바꾸기' 함정 — 예시(For instance) 문장 의미 꼭 확인"))
# ───── 19. 10월 23 어법(도치) ─────
I.append(M('10월 모고 23', '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', BOX(P(
 "Studies of octopus neurobiology show that an octopus has roughly five hundred million neurons. Not only ① " + U('more than half of them are spread') + " throughout the arms, but each arm also contains networks of nerve cells ② " + U('capable of') + " directing complex movements. As a result, many actions do not call for detailed commands from the brain, ③ " + U('allowing') + " the arms to deal with their surroundings directly. The suckers ④ " + U('lining') + " each arm play a crucial part in this. They provide a firm grip and also detect chemical signals on the surfaces they touch, ⑤ " + U('which') + " lets the animal collect chemical information through contact.")),
 list(C), 0,
 "Not only가 문두 → be동사 + 주어 도치 → are more than half of them spread",
 ['✘ more than half of them are spread → are more than half of them spread', '✔ 형용사구 capable of(~할 수 있는)가 뒤에서 수식', '✔ 결과 분사구문(능동)', '✔ 빨판이 팔을 따라 늘어선(능동) 현재분사', '✔ 앞 절 전체를 받는 계속적 용법 which'],
 "Not only 문두 도치: be동사면 be + 주어, 일반동사면 do/does/did + 주어 + 원형"))
# ───── [20, 논술형 1] 4과 ❶ ─────
I.append(G('[20, 논술형 1] 다음 글을 읽고 물음에 답하시오.', P(
 "While heading to meet her study group, Liz ① " + U('accidentally') + " let her laptop fall onto the pavement, badly damaging it. It still turns on, but the screen is cracked and some keys no longer work. ______________________________ Repairs are sometimes costly and often take a long time, and the laptop is already about five years old. In this case, ② " + U('discarding') + " the old machine and getting a new one could look like the more sensible path. Yet that may actually not be the wisest choice. If Liz throws her laptop away, she will be ③ " + U('preventing') + " a serious problem: e-waste. Because of ④ " + U('toxic') + " materials such as lead contained in these products, e-waste is a grave health and environmental ⑤ " + U('hazard') + ".")))
I.append(M('4과 ❶❷', '위 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', '',
 list(C), 2,
 "노트북을 버리면 전자 쓰레기 문제에 '기여하는(원인이 되는)' 것 → preventing(막는)은 반대",
 ['✔ accidentally = by mistake', '✔ discard = get rid of(버리다)', '✘ preventing → contributing to', '✔ toxic = noxious(유독한)', '✔ hazard = peril(위험)'],
 "어휘 프린트: contribute to N = N의 원인이 되다 · discard = dispose of · hazard = peril"))
I.append(W('4과 ❶', '위 글의 빈칸에 들어갈 말을 아래 조건에 맞게 영작하시오.',
 BOX('[만약 수리가 그렇게 비용이 많이 들지 않는다면, 그녀는 노트북을 수리 맡기는 것을 망설이지 않을 텐데]'),
 '조건1. 위 우리말을 참고하여 정확하게 영작할 것.<br>조건2. [보기]의 단어를 모두 이용할 것. (교과서 본문의 expensive 대신 costly)<br>조건3. 필요시 단어를 문맥 및 어법에 맞게 변형하거나 추가할 것.<br>조건4. 가정법 과거를 쓰고, If를 생략한 문장으로 쓸 것. (Were로 시작)<br>[보기] repair / not / so / costly / hesitate / have / laptop / repair',
 [('', 5, ["Were repairs not so costly, she wouldn't hesitate to have her laptop repaired", 'Were repairs not so costly, she would not hesitate to have her laptop repaired',
           "Were the repairs not so costly, she wouldn't hesitate to have her laptop repaired", 'Were the repairs not so costly, she would not hesitate to have her laptop repaired'], [], True)],
 "Were repairs not so costly, she wouldn't hesitate to have her laptop repaired",
 "핵심 ▶ If repairs were not so costly, … → If 생략 도치: Were repairs not so costly\n· repair(명사) → 일반적인 수리 = 복수 repairs (1회 논술1에서 놓친 부분)\n· hesitate to부정사 · 가정법 과거 → would not + 동사원형\n· have + 목적어 + 과거분사: 노트북이 '수리되는'(수동) → have her laptop repaired\n포인트 ▶ not의 위치(Were + 주어 + not) · 복수 · 사역 수동 세 군데가 감점 포인트"))
# ───── 논술형 2. 10월 21 → 어법 4문장 고쳐 쓰기 ─────
I.append(W('10월 모고 21', '다음 글을 읽고, 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "To see how borrowing and lending shape the way people view the world, consider what an interest rate does to our sense of time. (A) " + U('If you lend money at 10 percent a year, the money lent carries a cost that is reflected the risk of not being repaid.') + " (B) " + U('Little we realize how strongly this rate shapes our perception of time.') + " (C) " + U('You cannot spend the money yourself until the borrower will pay it back, so waiting itself has a price.') + " (D) " + U("The longer the loan lasts, the more likely it is what you won't be paid back, since the future is unknowable.") + " A bird in the hand, in other words, is worth two in the bush.")),
 '조건1. 밑줄 친 각 문장의 어법상 오류인 부분 한 개를 찾아 고쳐 쓸 것.<br>조건2. 어법상 오류 부분을 수정하여 문장 전체를 다시 작성할 것.',
 [('(A)', 1, ['If you lend money at 10 percent a year, the money lent carries a cost that reflects the risk of not being repaid.'], [], True),
  ('(B)', 1, ['Little do we realize how strongly this rate shapes our perception of time.'], [], True),
  ('(C)', 1, ['You cannot spend the money yourself until the borrower pays it back, so waiting itself has a price.'], [], True),
  ('(D)', 1, ["The longer the loan lasts, the more likely it is that you won't be paid back, since the future is unknowable."], [], True)],
 '(A) is reflected → reflects (B) Little we realize → Little do we realize (C) will pay → pays (D) what → that',
 "핵심 ▶ (A) a cost that reflects the risk — 비용이 위험을 '반영하는'(능동), 뒤에 목적어(the risk) → reflects\n(B) 부정어 Little이 문두 → do + 주어 + 동사원형 → Little do we realize\n(C) until 시간 부사절 → 현재시제 pays\n(D) it(가주어) is likely + that절(진주어, 완전한 문장) → what ✘\n포인트 ▶ 1회에서 틀린 능동/수동·도치·시간절을 모두 한 번 더"))
# ───── 논술형 3. 10월 20 → 요약(품사·형태 변형) ─────
I.append(W('10월 모고 20', '다음 글을 아래와 같이 요약하고자 한다. 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "Life overflows with possibilities. If parents, like gardeners, offer a suitable setting and allow children to develop at a pace of their own, the children will explore the world spontaneously, developing curiosity, creativity, and independence. Such children cherish life and dare to take on challenges. If, however, parents behave like carpenters and keep trying to shape children into an ideal image, the children will gradually lose their autonomy and grow used to following instructions. As they mature, they easily lose their sense of direction, since they are accustomed to having things arranged for them rather than choosing their own path.")) +
 BOX("Children whose parents act like gardeners (A) ________ the world on their own and become (B) " + first('curious') + ", creative, and (C) " + first('independent') + ", whereas children (D) ________ by carpenter-like parents lose their (E) ________ and simply follow others."),
 '조건1. 요약문에 들어갈 어휘를 본문에서 찾아 쓸 것. ((B)·(C)는 주어진 철자로 시작)<br>조건2. 필요시 문맥 및 어법에 맞게 변형할 것(품사·시제·태 변형 포함). (※칸당 한 단어)',
 [('(A)', 1, ['explore'], [], False), ('(B)', 1, ['curious'], [], False), ('(C)', 1, ['independent'], [], False), ('(D)', 1, ['shaped'], [], False), ('(E)', 1, ['autonomy'], [], False)],
 '(A) explore (B) curious (C) independent (D) shaped (E) autonomy',
 "핵심 ▶ (A) explore the world (현재시제 복수 주어 Children)\n(B) curiosity(명사) → become + 형용사 curious (C) independence → independent (creative와 나란히 형용사)\n(D) shape → 아이들이 '형성되는'(수동) → children shaped by ~ (과거분사)\n(E) lose their autonomy (명사 그대로)\n포인트 ▶ 1회 논술4 (C)처럼 '본문 단어 그대로' 쓰면 틀리는 칸: 품사(명사↔형용사)·태(능동↔수동) 확인"))
# ───── 논술형 4. 4과 ❸ → 조건 영작(수동·시간조건절·비교급) ─────
I.append(W('4과 ❸', '다음 글을 읽고, 밑줄 친 우리말에 맞게 아래 조건에 따라 영작하시오.', BOX(P(
 "To protect consumers' rights, the right-to-repair movement makes four demands: companies must share product information with everyone; individuals and other third parties should have access to the components and equipment that repairs require; blocking consumers from putting their own software on devices should be banned; and manufacturers should design devices so that repairs are as easy as possible. <u>그 운동의 지지자들은 만약 이 모든 목표가 달성된다면, 훨씬 더 적은 전자 쓰레기가 발생될 것이라고 말한다.</u>")),
 '조건1. [보기]의 단어를 모두 한 번씩만 사용할 것. (accomplish 대신 achieve)<br>조건2. 문맥과 어법에 맞게 [보기]의 단어 중 3개의 형태를 반드시 변형할 것.<br>조건3. 단어 4개(that, are, will, be)를 추가할 것.<br>[보기] advocates of the movement / say / if / all these goals / achieve / far / little / e-waste / generate',
 [('', 5, ['Advocates of the movement say that if all these goals are achieved, far less e-waste will be generated', 'Advocates of the movement say that if all these goals are achieved far less e-waste will be generated'], [], True)],
 'Advocates of the movement say that if all these goals are achieved, far less e-waste will be generated',
 "핵심 ▶ 본문: Advocates of the movement say that if all these goals are accomplished, far less e-waste will be generated.\n· 변형 3개: achieve → achieved(목표가 '달성되는' 수동 are achieved) · little → less(비교급, far가 강조) · generate → generated(쓰레기가 '발생되는' 수동 will be generated)\n· 조건절 if는 현재시제(are achieved) — will be achieved ✘\n· 추가: that, are, will, be\n포인트 ▶ 1회 논술5에서 놓친 '수동태 + 비교급 변형' 그대로 연습"))
# ───── 논술형 5. 3과 ❶ → 배열 영작(수동·비교급·복수) ─────
I.append(W('3과 ❶', '다음 글을 읽고, 밑줄 친 우리말에 맞게 아래 조건에 따라 영작하시오.', BOX(P(
 "We make countless personal choices in our lives, from whom to eat lunch with to which career to pursue. In many situations, however, we must reach decisions as a group, and group decision-making is far from simple because it involves numerous voices with differing opinions. <u>투표는 집단 결정을 더 공정하고 더 생산적으로 만들기 위해 흔히 사용되며, 시간이 흐르면서 다양한 투표 방법들이 개발되어 왔다.</u>")),
 '조건1. 아래 [보기]에 주어진 단어를 모두 한 번씩만 사용할 것. (교과서 본문의 often 대신 commonly, efficient 대신 productive)<br>조건2. 문맥과 어법에 맞게 [보기]의 단어 중 5개의 형태를 반드시 변형할 것.<br>조건3. 단어 4개(be동사 2개, to, have)를 추가할 것.<br>[보기] voting / commonly / use / make / group decision / fair / and more productive / and / various voting method / develop / over time',
 [('', 6, ['Voting is commonly used to make group decisions fairer and more productive, and various voting methods have been developed over time', 'Voting is commonly used to make group decisions fairer and more productive and various voting methods have been developed over time'], [], True)],
 'Voting is commonly used to make group decisions fairer and more productive, and various voting methods have been developed over time',
 "핵심 ▶ 본문: Voting is often used to make group decisions fairer and more efficient, and various voting methods have been developed over time.\n· 어휘 변형: often → commonly · efficient → productive(어휘 프린트 efficient = productive)\n· 변형 5개: use → used(수동 is used) · group decision → group decisions(복수) · fair → fairer(비교급, more productive와 병렬) · various voting method → methods(복수) · develop → developed(현재완료 수동 have been developed)\n· make + 목적어 + 형용사(fairer and more productive)\n포인트 ▶ 1회 논술5 감점(수동태·비교급·복수)을 그대로 다시"))
check(I, KEY)

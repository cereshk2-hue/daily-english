# 실전 1회 — 정답 ④②①⑤①④③⑤①⑤④⑤③②③④②③①②
from xcommon import *
KEY = '④②①⑤①④③⑤①⑤④⑤③②③④②③①②'
I = []
# ───────── [1~3] 3과 ❹❺ (FPTP · AV) ─────────
I.append(G('[1~3] 다음 글을 읽고 물음에 답하시오.', P(
 "The FPTP method is the most straightforward of the three methods. Voters are given several options, and whichever gets the most first-preference votes wins. Neither the second nor third preference ① " + U('counts') + " at all, so they are ② " + U('disregarded') + ". This method is ③ " + U('frequently') + " used in political elections around the world. The student council quickly ascertained that the winner would be option C, the charity concert. This was because it received 8 first-preference votes, while option A received 5 and option B received 7. The FPTP method is uncomplicated and easy to understand, but it has a significant ④ " + U('strength') + ". It is possible to win a vote without the support of the majority. That was the case here.",
 "Next, the council members scrutinized the votes using the AV method, and they soon realized that there would be a different result. The AV method can ⑤ " + U('possibly') + " include more than one round of counting. For an option to win in the first round, it needs to get more than 50% of the first-preference votes. As the charity concert only received 40% of the total votes, a second round of counting was required. Option A, the art show, received the fewest first-preference votes, with only 5 council members voting for it. Therefore, option A was eliminated, and the 5 council members' votes were reallocated based on their second preferences. As a result, 4 votes for option B (ABC) and 1 for option C (ACB) were added to the total. This meant that option B had 11 total votes, while option C had only 9. As a result, the bake sale would be the winner. Unfortunately, the AV method is not impeccable either. It sometimes allows second-preference votes to have a greater influence than first-preference votes. In this case, the bake sale won, but ________________________.")))
I.append(M('3과 ❹❺', '위 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', '', list(C), 3,
 "본문 낱말을 어휘 프린트 유의어로 바꿔 쓴 글이에요. 바로 뒤 문장 '과반의 지지 없이도 이길 수 있다'는 FPTP의 '약점'이에요.",
 ['counts = matters(중요하다) ✔ 2·3지망은 전혀 중요하지 않다', 'disregarded = ignored(무시되는) ✔', 'frequently = commonly(흔히) ✔ 정치 선거에서 흔히 쓰임',
  'strength(강점) ✘ → weakness(약점)의 반의어. drawback·flaw·shortcoming이어야 해요', 'possibly = potentially(잠재적으로) ✔'],
 "어휘 프린트 weakness = flaw, drawback, shortcoming ↔ strength, advantage — 반의어를 하나 끼워 넣는 게 대진고 단골"))
I.append(M('3과 ❹❺', '위 글의 내용과 일치하지 <u>않는</u> 것끼리 짝지은 것은?',
 BOX(P("ⓐ Under the FPTP method, only the voters' top choices are taken into account.",
       "ⓑ The charity concert won under the FPTP method despite lacking the backing of most council members.",
       "ⓒ In the AV method, an option needs exactly half of the first-preference votes to win in the first round.",
       "ⓓ The art show was eliminated because it had the smallest number of first-preference votes.",
       "ⓔ All five votes cast for the art show were transferred to the bake sale in the second round.",
       "ⓕ After the redistribution, the bake sale outnumbered the charity concert by two votes.")),
 ['ⓐ, ⓒ', 'ⓒ, ⓔ', 'ⓑ, ⓔ', 'ⓒ, ⓓ', 'ⓓ, ⓕ'], 1,
 "ⓒ 1차에서 이기려면 '절반'이 아니라 50% '초과'(more than 50%)가 필요해요. ⓔ 5표 중 4표는 B(빵 바자회), 1표는 C(자선 콘서트)로 갔어요. → 틀린 것은 ⓒ, ⓔ",
 ['ⓐ는 맞는 내용(2·3지망은 무시)', 'ⓒ·ⓔ 둘 다 틀린 내용', 'ⓑ는 맞는 내용(8/20 = 40%, 과반 아님)', 'ⓓ는 맞는 내용(5표로 가장 적음)', 'ⓓ·ⓕ 모두 맞는 내용(11 대 9)'],
 "선지가 고급 어휘로 통째로 바뀌어요: take into account = consider, backing = support, outnumber = 수가 더 많다. 숫자(50% 초과, 4표+1표, 11 대 9)는 꼭 확인!"))
I.append(M('3과 ❺', '위 글의 빈칸에 들어갈 말로 가장 적절한 것은?', '',
 ['it owed its victory largely to the second choices it collected', 'it gained the most first-preference votes of all the options', 'the art show was preferred to both of the other options',
  'the majority of members chose it as their top preference', "the charity concert's supporters switched their first choices to it"], 0,
 "본문: In this case, the bake sale won, but this was mainly due to the second-preference votes it received. → AV 방식은 2지망 표가 1지망보다 더 큰 영향을 줄 수 있다는 약점의 예",
 ['✔ owe A to B = A는 B 덕분이다(owed its victory to ~) · second choices = second-preference votes', '✘ 1지망 표가 가장 많은 건 C(8표), B는 7표', '✘ 콩도르세 방식의 결과(미술 전시회 승리)',
  '✘ 과반이 1지망으로 고른 선택지는 없음', '✘ 재분배된 건 미술 전시회(A) 지지자들의 표'],
 "빈칸 바로 앞 문장(It sometimes allows second-preference votes to have a greater influence)이 단서"))
# ───────── 4. 3과 ❼ 어법 ─────────
I.append(M('3과 ❼', '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', BOX(P(
 "Instead of all methods ① " + U('pointing') + " toward a single option and making the council's choice easier, the winner differed with each method. After a long, intense discussion with Ms. Akers, the student council members decided to choose the Condorcet method, as they liked the idea of ② " + U('directly') + " comparing each option with the others. Everyone agreed that they learned a lot about different voting systems through this experience. It is obvious that choosing an ideal voting method ③ " + U('is') + " a complex and challenging task. No voting system is flawless or clearly superior to another. ④ " + U('Whichever') + " we choose will have pros and cons. (…) When we understand decision-making better, we are more likely ⑤ " + U('becoming') + " better decision-makers ourselves.")),
 list(C), 4,
 "be likely to-V(~할 가능성이 높다) → becoming ✘ to become ⭕",
 ['✔ instead of + 의미상 주어(all methods) + 동명사 pointing', '✔ 동명사 comparing을 꾸미는 부사', '✔ 주어가 동명사구(choosing ~ method) → 단수 is',
  '✔ 복합관계대명사 Whichever(어느 것이든) = 주어 역할', '✘ be likely + to부정사 → to become'],
 "be likely to-V / be able to-V / be willing to-V — 형용사 + to부정사 짝은 통째로 외우기"))
# ───────── 5. 4과 ❸ 네모 ─────────
I.append(M('4과 ❸', '(A), (B), (C)의 각 네모 안에서 문맥에 맞는 낱말로 가장 적절한 것은?', BOX(P(
 "Many companies do not allow their customers to take their damaged items to third-party repair shops. What is more, some products are (A) [ <b>deliberately</b> / <b>coincidentally</b> ] designed to be difficult to repair. It is common for consumers to be unable to (B) [ <b>procure</b> / <b>forfeit</b> ] the instructions for how to fix their items or the parts needed to complete repairs. (…) Third, the practice of preventing consumers from installing custom software on their own devices should be (C) [ <b>banned</b> / <b>permitted</b> ] by law.")),
 ['deliberately – procure – banned', 'deliberately – forfeit – banned', 'coincidentally – procure – permitted', 'coincidentally – forfeit – banned', 'deliberately – procure – permitted'], 0,
 "(A) 수리하기 어렵게 '일부러' 설계 (B) 설명서를 '구할' 수 없다 (C) 막는 관행은 법으로 '금지'되어야",
 ['✔ intentionally = deliberately / acquire = procure / prohibit = ban', '✘ forfeit(잃다, 몰수당하다) = acquire의 반의어', '✘ coincidentally(우연히)는 intentionally의 반의어, permit(허용하다)은 prohibit의 반대',
  '✘ coincidentally·forfeit 모두 반의어', '✘ permitted(허용되다) → 소비자 권리 보호와 반대'],
 "어휘 프린트 ↔ 칸: intentionally ↔ coincidentally · acquire ↔ forfeit · prohibit(= ban) ↔ permit 짝이 네모로 그대로 나와요"))
# ───────── 6. 4과 ❹❺ 요약 ─────────
I.append(M('4과 ❹❺', '다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "Using a score ranging from 0 to 10, as well as a color-coded system, the index lets consumers see how easily the product can be repaired before they purchase it. The index takes into account several elements, including the availability of repair information, the ease of disassembly, and the price of spare parts. (…) The index was designed to have two positive effects. Firstly, it allows consumers to make informed decisions when purchasing new devices and appliances. Secondly, it encourages manufacturers to make their products easier to repair.")) +
 BOX("→ France's repairability index (A) ________ how repairable a product is, which enables consumers to make (B) ________ purchases and motivates manufacturers to design more repairable products."),
 ['displays – impulsive', 'conceals – well-informed', 'exaggerates – costly', 'displays – well-informed', 'conceals – impulsive'], 3,
 "지수는 수리 용이성을 '보여 주고'(lets consumers see), 소비자가 '정보에 근거한'(informed) 결정을 하게 해요",
 ['✘ impulsive(충동적인) — 정보에 근거한 결정과 반대', '✘ conceals(숨기다) — 보여 주는 것과 반대', '✘ 과장한다는 내용 없음 · costly 무관', '✔ well-informed = informed(정보에 근거한)', '✘ 둘 다 반대'],
 "informed decisions(정보에 근거한 결정) — 요약문에선 well-informed purchases로 바뀌어 나와요 · 사람을 꾸밀 땐 knowledgeable(어휘 프린트)"))
# ───────── 7. 4과 ❷ 주제 ─────────
I.append(M('4과 ❷', '다음 글의 주제로 가장 적절한 것은?', BOX(P(
 "What exactly is e-waste? The term refers to discarded electronic devices and electrical appliances. Due to toxic materials contained in these products, such as lead, e-waste is a serious health and environmental hazard. To make matters worse, the amount of e-waste produced each year is increasing at an alarming rate. In 2021, a total of 57.4 million metric tons of e-waste was generated worldwide, which was a 37% increase from 2014, the year when data about e-waste was first collected. Experts predict that by 2030, the amount of e-waste generated annually will have doubled in just 16 years. For this reason, efforts are being made to address this problem, most of which are focused on making products easier to repair.")),
 ['health benefits of recycling heavy metals such as lead', 'practical tips for repairing broken laptops at home', 'the alarming growth of e-waste and efforts to tackle it', 'the history of electronic device manufacturing since 2014', 'reasons why electronic devices are becoming cheaper'], 2,
 "전자 쓰레기의 정의 → 유해성 → 걱정스러운 증가 속도(수치) → 그래서 해결 노력(수리하기 쉽게)",
 ['✘ 납은 유독 물질의 예일 뿐', '✘ 수리 방법은 나오지 않음', '✔ alarming growth(급증) + tackle(= address, 다루다)', '✘ 2014년은 자료를 처음 모은 해일 뿐', '✘ 가격 이야기는 없음'],
 "address = deal with, handle, tackle, confront (어휘 프린트) — 주제 선지 속 유의어 확인"))
# ───────── 8. 10월 20 → 빈칸 ─────────
I.append(M('10월 모고 20', '다음 빈칸에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "Life is full of possibilities. If we, like gardeners, provide a suitable environment and let children grow at their own pace, they will spontaneously explore the world, developing curiosity, creativity, and independence. Such children love life, dare to challenge, and possess initiative. But if we, like carpenters, always try to “shape” children into our ideal image, they will gradually lose autonomy, becoming accustomed to following others’ instructions. Such children quickly lose their sense of direction as they grow, because they are used to being arranged for, rather than actively choosing their path. As parents, our role should be that of gardeners, providing sunlight, rain, and fertile soil. It should not be that of carpenters, trying to carve out a “perfect” piece according to our will. The core of education starts with understanding life and helping children ________________________.")),
 ['follow the ideal path their parents have carefully designed', 'master the instructions given by experienced adults', 'compete with others to reach a fixed goal', 'shape themselves into a flawless piece of work', 'chart their own course through a complicated world'], 4,
 "정원사형 부모 = 환경만 마련하고 아이가 스스로 길을 찾게. 원문: find their own “map” to find their direction in a complex world",
 ['✘ 목수형 부모(부모가 만든 이상형에 맞춤)', '✘ 남의 지시를 따르는 데 익숙해지는 것은 부정적 결과', '✘ 경쟁·고정된 목표는 언급 없음', "✘ 'perfect piece'를 깎아 만드는 건 목수형", '✔ chart one\'s own course = 스스로 진로를 정하다 · complicated = complex'],
 "대조 구조(gardeners ↔ carpenters)에서 필자가 지지하는 쪽의 표현을 고르기"))
# ───────── 9. 10월 21 → 주제 ─────────
I.append(M('10월 모고 21', '다음 글의 주제로 가장 적절한 것은?', BOX(P(
 "To see how borrowing and lending changes a person’s worldview, consider what the rate of interest does to people’s perception of time. Imagine you are lending to somebody at an interest rate of 10 percent per year for five years. This rate tells us that the money lent has a cost that reflects the risk of you not being repaid and the opportunity cost of not spending that money yourself. The longer the term of the loan, the higher the chance you won’t be paid back because it is further into the future — which by definition is unknowable — and the longer you will have to wait before spending the money yourself. In order to make this worthwhile for the lender, money has to have a price — a cost to the borrower and income to the lender. This price factors in the value of time.")),
 ['how interest puts a price on time and uncertainty in lending', 'ways to avoid the risks of lending money to friends', 'why people prefer spending money to saving it', 'the history of interest rates in modern banking', 'the dangers that long-term loans pose to borrowers'], 0,
 "이자율 = 돌려받지 못할 위험 + 그 돈을 직접 쓰지 못하는 기회비용 → 돈의 '가격'에 시간의 가치가 들어감",
 ['✔ put a price on ~ = ~에 값을 매기다 · uncertainty = 미래는 알 수 없음(unknowable)', '✘ 친구 사이 대출 이야기 없음', '✘ 저축·소비 선호 비교 없음', '✘ 역사 서술 없음', '✘ 위험은 빌려주는 사람(lender) 쪽 이야기'],
 "원래 21번(밑줄 함축: a bird in the hand ~)은 '지금 가진 것이 더 가치 있다' = 시간의 가치 → 주제로 바뀌어 출제"))
# ───────── 10. 10월 23 → 요약 ─────────
I.append(M('10월 모고 23', '다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "Research on cephalopod neurobiology suggests that an octopus possesses roughly five hundred million neurons. What makes this system unusual is where many of those neurons are located. More than half are distributed throughout the arms rather than concentrated entirely in the central brain. Each arm contains networks of nerve cells capable of controlling complex movements and responding to sensory input locally. This means that many actions do not require detailed instructions from the brain itself. Instead, the arms function as highly capable extensions of the nervous system that interact with the environment directly. The suckers lining each arm play an important role in this process. These structures provide strong grip but also detect chemical signals on surfaces they contact. In practical terms, an octopus can effectively taste what it touches.")) +
 BOX("→ Because an octopus's nervous system is largely (A) ________, its arms can act (B) ________ of the brain and even sense chemicals through touch."),
 ['centralized – independently', 'decentralized – passively', 'simplified – collectively', 'centralized – dependently', 'decentralized – independently'], 4,
 "뉴런의 절반 이상이 중앙 뇌가 아니라 팔에 퍼져 있음 → 분산된 신경계 · 뇌의 자세한 지시 없이 팔이 스스로 움직이고 반응",
 ['✘ centralized(중앙 집중된) — 반대', '✘ passively(수동적으로) — 직접 환경과 상호작용', '✘ 단순화·집단적 언급 없음', '✘ 둘 다 반대', '✔ decentralized = distributed rather than concentrated · independently of ~ = ~와 독립적으로'],
 "원래 주제(23번) 지문이 요약문으로 — rather than concentrated / do not require instructions from the brain이 (A)(B) 단서"))
# ───────── 11. 10월 24 → 네모 ─────────
I.append(M('10월 모고 24', '(A), (B), (C)의 각 네모 안에서 문맥에 맞는 낱말로 가장 적절한 것은?', BOX(P(
 "Consistent though he may be, some of Aristotle's ideas meet us today as strange. He had no difficulty justifying slavery, for example, and in his era, philosophers enjoyed positions of high privilege and influence. Because of their practice of contemplation for the highest human good, philosophers were considered worthy to have all the best things in life. Somehow that assertion seems oddly (A) [ <b>self-serving</b> / <b>selfless</b> ]. It serves us to remember that every great thinker is of her own time and speaks to a particular audience, and certainly Aristotle is no exception. Human flourishing as he understood it probably would not be nearly as (B) [ <b>inclusive</b> / <b>exclusive</b> ] as we would want it to be today. How he understood right and good is best taken to be an indicator of how the privileged elite of ancient Greek society tended to understand right and good. As a result, for all it does well, it is also deeply (C) [ <b>flawed</b> / <b>flawless</b> ].")),
 ['self-serving – exclusive – flawed', 'selfless – inclusive – flawed', 'self-serving – inclusive – flawless', 'self-serving – inclusive – flawed', 'selfless – exclusive – flawless'], 3,
 "(A) 철학자 자신이 최고의 것을 누릴 자격이 있다는 주장 → '자기 잇속만 차리는' (B) 노예제를 정당화 → 오늘날 바라는 만큼 '포용적'이지 않음 (C) for all it does well(잘한 점에도 불구하고) → '결함 있는'",
 ['✘ (B) exclusive — 우리가 오늘날 원하는 건 배타성이 아님', '✘ (A) selfless(이타적인) — 반대', '✘ (C) flawless — for all ~ 양보 뒤에는 부정적 평가', '✔ self-serving – inclusive – flawed', '✘ (A)(B)(C) 모두 반대'],
 "flawless ↔ flawed (3과 어휘 프린트 46번) — 교과서 반의어 짝이 모고 지문 네모에도 들어가요"))
# ───────── 12. 10월 29 → 함축 ─────────
I.append(M('10월 모고 29', '밑줄 친 <u>a race in which a hurdle has to be jumped every year</u>가 다음 글에서 의미하는 바로 가장 적절한 것은?', BOX(P(
 "You might think of survival as " + U('a race in which a hurdle has to be jumped every year') + ". The early hurdles were once very high, and many people fell before clearing the first few. Demographically, humankind was living close to a state of nature, and nature is extremely wasteful of life. From only a very small number of figs will even one of many seeds become a fig tree. Almost a quarter of baboons born in the wild die before they are a year old, which is fairly typical for primates. Infant mortality rates for humans in pre-modern agricultural societies were similar to, and sometimes higher than, those of apes. Things were little better for our hunter-gatherer ancestors, a quarter of whom failed to reach their first birthday, while another quarter didn’t live long enough to reproduce. Had it been otherwise, the huge recent growth in human population would have occurred much earlier.")),
 ['a sports competition that early humans held every year', 'a yearly struggle to gather enough wealth to survive', 'a steady rise in population since ancient times', 'a test of the hunting skills that ancestors needed', 'an annual challenge of staying alive that many failed to pass'], 4,
 "허들 = 해마다 넘어야 하는 생존의 고비. 옛날엔 허들이 높아 많은 사람(특히 아기)이 첫 몇 개를 넘기 전에 넘어졌다(= 죽었다)",
 ['✘ 실제 운동 경기가 아님(비유)', '✘ 재산 이야기 없음', '✘ 오히려 인구 증가는 최근에야 일어남', '✘ 사냥 기술 시험 아님', '✔ annual = every year · failed to pass = fell before clearing'],
 "함축 의미는 바로 뒤 문장(The early hurdles were once very high, and many people fell ~)이 풀어 줌"))
# ───────── 13. 10월 31 → 어휘 ─────────
I.append(M('10월 모고 31', '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', BOX(P(
 "A person who lives eighty years lives some twenty-nine thousand days, and the ① " + U('bulk') + " of the behaviour packed into them runs on settings laid down, most of them, decades earlier and ② " + U('seldom') + " inspected since. This need not be a ③ " + U('hopeful') + " thought. In one light it is a triumph of engineering. If you had to consciously decide every footstep and every fork-grip and every word, you would never make it out of bed; the deliberate mind is far too slow and too ④ " + U('costly') + " to run a whole life in real time, and any creature that tried would be outcompeted by a creature that didn't. The automation is precisely what ⑤ " + U('liberates') + " the captain to come up on deck for the few problems that actually require him. The default is not a flaw in the human design. It is arguably the central feature, the thing that makes a complex life affordable at all.")),
 list(C), 2,
 "바로 뒤 '공학의 승리'라는 긍정 평가 → 이 생각이 '절망적일(hopeless)' 필요는 없다. hopeful(희망적인)은 반대",
 ['✔ bulk = majority(대부분) — 3과 어휘 프린트 유의어', '✔ seldom = rarely(거의 ~ 않다)', '✘ hopeful → hopeless여야 해요', '✔ 의식적인 마음은 너무 느리고 비용이 큼', '✔ liberate = free(자유롭게 하다)'],
 "원래 빈칸(31번) 지문이 어휘 문제로 — 1차 시험 31번도 이렇게 출제(유의어 넷 + 반의어 하나)"))
# ───────── 14. 10월 33 → 어법 모두 ─────────
I.append(M('10월 모고 33', '다음 글의 밑줄 친 ⓐ~ⓔ 중, 어법상 <u>틀린</u> 것을 모두 고른 것은?', BOX(P(
 "Human development ⓐ " + U('is now increasingly understood') + " as an ongoing, flexible, and evolving process rather than a fixed sequence of stages. At the core of this perspective ⓑ " + U('lie') + " the concept of plasticity. Plasticity ⓒ " + U('refers to') + " the human capacity to change, adapt, and reorganize cognitive, emotional, and behavioural patterns in response to life experiences, environmental demands, and biological changes. It highlights that individuals are not merely passive recipients of development but active agents ⓓ " + U('capable of') + " growth throughout their lives. In earlier views, development was believed ⓔ " + U('occurring') + " mainly during childhood, with adulthood seen as a period of stability and old age as a phase of decline.")),
 ['ⓐ, ⓒ', 'ⓑ, ⓔ', 'ⓑ, ⓓ', 'ⓒ, ⓔ', 'ⓑ, ⓒ, ⓔ'], 1,
 "ⓑ 장소 부사구 도치(At the core ~ + 동사 + 주어) → 주어 the concept(단수) → lies ⓔ be believed + to부정사 → to occur",
 ['ⓐ 수동태 맞음, ⓒ refer to 맞음', '✔ ⓑ lie → lies · ⓔ occurring → to occur', 'ⓓ capable of + 명사 맞음', 'ⓒ는 맞음', 'ⓒ는 맞음'],
 "도치 문장은 동사 뒤의 '진짜 주어'에 수 일치 · believe/think/say의 수동태 뒤에는 to부정사"))
# ───────── 15. 10월 35 → 삽입 ─────────
I.append(M('10월 모고 35', '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?', BOX(
 "Building on Jenner’s finding, vaccines developed in laboratories have contributed enormously to the reduction of the burden of bacterial and viral diseases and have even led to the elimination of poxvirus.") + BOX(P(
 "Scientific developments and technologies in medical practice have brought us enormous progress in the treatment and prevention of infectious diseases. ( ① ) The discovery of penicillin in 1928 by Alexander Fleming, for which he later received the Nobel Prize, was one of the biggest breakthroughs in the battle against infectious diseases. ( ② ) Edward Jenner discovered around 1796 that humans were protected against the deadly smallpox virus after exposure to the cowpox virus, which is harmless to humans. ( ③ ) For other infectious diseases (for example cholera and malaria), control and hygiene management measures have reduced their burden. ( ④ ) For still others, treatment therapies have turned viral diseases that were deadly into chronic manageable diseases. ( ⑤ )")),
 list(C), 2,
 "Building on Jenner’s finding(제너의 발견을 바탕으로) → 제너 문장 바로 뒤 · 제너의 우두(cowpox) 발견 = 백신의 시작 → 실험실 백신 → 천연두 바이러스(poxvirus) 박멸 → For other infectious diseases(다른 질병들은) 위생 관리로",
 ['✘ 제너가 아직 나오지 않음', '✘ 페니실린(항생제)은 백신의 출발점이 아님 — 제너의 발견보다 먼저 올 수 없음', '✔ smallpox → poxvirus 연결 + 뒤의 other infectious diseases와 대조', '✘ cholera·malaria(위생 관리) 사이에 끼면 흐름이 끊김', '✘ 글의 맨 끝은 치료법 이야기로 마무리'],
 "주어진 문장의 Jenner’s finding·vaccines·poxvirus를 앞 문장(Jenner, smallpox, cowpox)과, 뒤 문장의 'other'와 연결"))
# ───────── 16. 10월 37 → 제목 ─────────
I.append(M('10월 모고 37', '다음 글의 제목으로 가장 적절한 것은?', BOX(P(
 "Reappraisal—changing the way one thinks about emotional situations—might present a particularly effective avenue to regulating emotions because it transforms emotions at their root. Take, for example, someone who is going through a divorce. This is often an adverse event, and yet, it can be construed in different ways. One might view it as an overpowering loss that will mark one's family for life. Alternatively, one might see it as something that is painful but that might lead to positive outcomes in the long run, such as improved relationships. As a result of these different construals, one might feel different emotions. The first construal may bring intense sadness and anger. The second construal might also bring sadness and anger but perhaps at lower levels. Crucially, it might also bring some positive emotions, such as hope, strength, or gratitude. When repeated over time, these short-term emotional consequences of reappraisal might accumulate to shape people's psychological health. Thereby, reappraisal might be a key to resilience.")),
 ['Why Divorce Always Leaves Lasting Emotional Scars', 'The Hidden Costs of Suppressing Negative Feelings', 'Positive Emotions: Enemies of Realistic Thinking', 'Rethinking Situations: A Root-Level Path to Resilience', 'How Short-Term Moods Determine Long-Term Success'], 3,
 "재평가(상황을 다르게 생각하기)는 감정을 뿌리부터 바꾸고, 반복되면 회복탄력성의 열쇠가 된다",
 ["✘ 이혼은 예시일 뿐, 'always'도 틀림", '✘ 감정 억누르기 이야기 아님', '✘ 긍정 감정을 적으로 보지 않음', '✔ rethinking = reappraisal · root-level = at their root · resilience', '✘ 성공 이야기 없음'],
 "제목 = 첫 문장 주제(reappraisal) + 마지막 결론(key to resilience)을 함께 담은 것"))
# ───────── 17. 10월 38 → 요지 ─────────
I.append(M('10월 모고 38', '다음 글의 요지로 가장 적절한 것은?', BOX(P(
 "When we say that water is “clean,” we don’t just mean that it looks like a glass of water. Water quality is about following a certain set of criteria, or “benchmarks.” These guidelines inform us exactly how much physical, chemical, or biological stuff can be in the water. These rules ensure the water is safe for anything we want to do with it, whether that’s drinking it at home, watering crops on a farm, or running it through a huge industrial boiler. We can’t utilize the same “one size fits all” rule for everyone because we use water for so many diverse things. For instance, the water that cools down a huge power plant generator doesn’t need to be as clean as the water you drink from the kitchen tap. This is why groups set different “safety limits” for the water dependent on how it will be utilized.")),
 ['물의 화학적 성분보다 생물학적 오염이 더 위험하다.', '물의 수질 기준은 용도에 따라 다르게 정해야 한다.', '산업용수도 식수와 같은 수준으로 관리해야 한다.', '수질 기준은 전 세계적으로 하나로 통일해야 한다.', '발전소 냉각수는 정화하여 식수로 다시 써야 한다.'],
 1,
 "'one size fits all' 규칙은 안 된다 → 용도(식수·농업·산업)에 따라 다른 안전 기준",
 ['✘ 오염 종류 비교 없음', '✔ dependent on how it will be utilized', '✘ 발전소 물은 식수만큼 깨끗할 필요 없음', '✘ 통일 기준(one size fits all)은 쓸 수 없다고 함', '✘ 재사용 이야기 없음'],
 "마지막 문장 This is why ~ 가 결론(요지)"))
# ───────── 18. 10월 39 → 빈칸 ─────────
I.append(M('10월 모고 39', '다음 빈칸에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "Like all historians, social historians draw from a variety of primary sources. Social history often emphasizes ordinary people rather than elites. Yet, in most places and times, non-elites lacked access to education and, thus, did not produce substantial amounts of documentation. Even when they did produce documentation, these materials rarely ended up in archives where they could be preserved and made available to researchers. Because of such biases in the historical record, social historians have to be very creative in their work. Like other historians, social historians analyze textual sources produced by government officials, employers, and other elites. Yet rather than simply take such sources at face value, they read them “against the grain.” So, for example, a social historian will read legal documents not only for the “facts” provided by slaveowners; she will also examine the silences, interruptions, rumors, and other details that offer hints about ________________________.")),
 ['the legal reasoning behind court decisions', 'the economic success of slaveowners', 'how the enslaved themselves thought and behaved', 'the official records kept by the government', 'the education of elite historians'], 2,
 "엘리트가 남긴 기록을 '결을 거슬러' 읽어, 기록을 남기지 못한 보통 사람(노예)의 태도와 행동의 단서를 찾는다",
 ['✘ 법적 논리는 엘리트 관점', '✘ 노예 소유주의 성공 아님', "✔ 원문: the enslaved peoples' attitudes and actions", '✘ 공식 기록 자체가 아니라 그 틈을 읽음', '✘ 역사가 교육 이야기 없음'],
 "social history = ordinary people 중심 → 빈칸도 '보통 사람(노예)' 쪽"))
# ───────── 19. 10월 41~42 → 어법 ─────────
I.append(M('10월 모고 41~42', '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', BOX(P(
 "It is crucial to recognize that boredom can give rise to harmful emotions such as depression, despair, and irritation if not adequately ① " + U('addressing') + ". When we believe that the only way to be happy is by searching for fun activities, then we become dependent on those activities, and negative thoughts and emotions ② " + U('arise') + ". It is suggested that 'Idle time is the devil's workshop' implies that those with too much time on their hands ③ " + U('may fill') + " that time with troubling thoughts and behavior. (…) Boredom ④ " + U("doesn't exist") + " in the presence of danger, as it is only an indulgence pastime in a safe zone. Boredom can be perceived as a luxury that typically ⑤ " + U('manifests') + " in safe and inactive situations, providing an occasion to appreciate and comprehend the environment.")),
 list(C), 0,
 "if not adequately addressed = if it(boredom) is not adequately addressed → 지루함이 '다뤄지는' 것이므로 과거분사",
 ['✘ addressing → addressed (생략된 주어 boredom과 수동 관계)', '✔ 자동사 arise, 주어 thoughts and emotions(복수)', '✔ 주어 those(사람들) + 조동사 may + 동사원형', '✔ 주어 Boredom 단수 → doesn\'t', '✔ 선행사 a luxury(단수) → manifests'],
 "접속사 + 분사(if not addressed / when finished)는 생략된 주어와의 능동·수동 관계로 판단"))
# ───────── [20, 논술형 1] 4과 ❼ ─────────
I.append(G('[20, 논술형 1] 다음 글을 읽고 물음에 답하시오.', P(
 "Do you remember Liz, the girl who dropped her laptop? Imagine she lived in a world where repairing damaged devices and appliances was simply part of everyday life. ____________________________ to paying for expensive repairs or throwing away her laptop and buying a new one. She would be able to order the necessary parts online and replace them herself. Alternatively, she could bring her damaged device to the nearest Repair Café to get advice on how to fix it. Repairing it probably wouldn't be very hard, as she likely would have purchased a laptop with a high repairability score. In fact, this sustainable world is a future we can all enjoy if we work toward it together. Even more importantly, it is a future in which people will generate far less e-waste, making our planet a cleaner, healthier place for everyone.")))
I.append(M('4과 ❼', '위 글의 내용과 일치하지 <u>않는</u> 것은?', '',
 ['In the imagined world, Liz could procure the required parts online and replace them on her own.', 'In the imagined world, Liz would inevitably have to pay a technician for costly repairs.',
  'A nearby Repair Café could offer Liz guidance on how to mend her device.', "Liz's laptop would likely have a high repairability score, making the repair less demanding.",
  'The writer claims that such a world would bring about a substantial reduction in e-waste.'], 1,
 "상상 속 세상에서는 비싼 수리비를 내거나 버리는 것 '말고도' 선택지가 있어요(직접 부품 교체, 수리 카페).",
 ['✔ 일치: order the necessary parts online and replace them herself (procure = acquire)', '✘ 불일치: 비싼 수리비를 낼 수밖에 없는(inevitably) 게 아님', '✔ 일치: get advice on how to fix it (mend = repair)', '✔ 일치: wouldn\'t be very hard (demanding = challenging)', '✔ 일치: far less e-waste (bring about = generate)'],
 "선지 어휘 바꿔치기: procure·mend·demanding·bring about — 뜻이 같은지 하나씩 대조"))
I.append(W('4과 ❼', '위 글의 빈칸에 들어갈 문장을 아래 조건에 맞게 영작하시오.',
 BOX('[만약 그렇다면, 그녀의 선택지는 비싼 수리비를 내거나 노트북을 버리고 새것을 사는 것에 한정되지 않을 것이다.]'),
 '조건1. 빈칸에 들어갈 말을 위 우리말을 참고하여 정확하게 영작할 것.<br>조건2. [보기]의 단어를 모두 이용할 것.<br>조건3. 필요시 단어를 문맥 및 어법에 맞게 변형하거나 추가할 것.<br>조건4. 가정법을 사용하고, If를 생략한 표현으로 작성할 것.<br>조건5. 10개 단어로 작성할 것. (축약형 쓰지 말 것)<br>[보기] be / that / the case / her options / would / not / restricted',
 [('', 5, ['Were that the case, her options would not be restricted'], [], True)],
 'Were that the case, her options would not be restricted',
 "핵심 ▶ 본문: If that were the case, her options wouldn't be limited to ~ (가정법 과거)\n· If 생략 → 동사(Were)가 주어(that) 앞으로: Were that the case\n· 주절: 주어 + would + not + be + p.p.(be restricted to = be limited to: ~에 한정되다, 어휘 프린트 limit = restrict)\n· 단어 수: Were(1) that(2) the(3) case(4) her(5) options(6) would(7) not(8) be(9) restricted(10)\n채점 ▶ 문장이 정확해야 5점 · 표기만 다르면 선생님 확인\n포인트 ▶ If I were → Were I / If I had p.p. → Had I p.p. / If I should → Should I"))
# ───────── 논술형 2. 10월 34 → 어법 4문장 고쳐 쓰기 ─────────
I.append(W('10월 모고 34', '다음 글을 읽고, 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "Social media has altered business, politics, and friendships, making going viral a household term. (A) " + U('The global financial industry links every bank and countless households in every country, makes us vulnerable to human error taking place on the other side of the world.') + " As Columbia University strategy professor Rita McGrath explains, (B) " + U('years ago most of our institutions were separate and thereby buffering from the effects of errors outside their walls.') + " That is no longer the case. (C) " + U('The digitization of massive amounts of information have continued to grow enormously as the cost of computing power has decreased.') + " (D) " + U('The development of smart systems that communicates autonomously gave rise to an infinite variety of potential breakdowns.') + " This interdependence is a breeding ground for complex failure.")),
 '조건1. 밑줄 친 각 문장의 어법상 오류인 부분 한 개를 찾아 고쳐 쓸 것.<br>조건2. 어법상 오류 부분을 수정하여 문장 전체를 다시 작성할 것.',
 [('(A)', 1, ['The global financial industry links every bank and countless households in every country, making us vulnerable to human error taking place on the other side of the world.'], [], True),
  ('(B)', 1, ['years ago most of our institutions were separate and thereby buffered from the effects of errors outside their walls.', 'Years ago most of our institutions were separate and thereby buffered from the effects of errors outside their walls.'], [], True),
  ('(C)', 1, ['The digitization of massive amounts of information has continued to grow enormously as the cost of computing power has decreased.'], [], True),
  ('(D)', 1, ['The development of smart systems that communicate autonomously gave rise to an infinite variety of potential breakdowns.'], [], True)],
 '(A) makes → making (B) buffering → buffered (C) have → has (D) communicates → communicate',
 "핵심 ▶ 문장마다 오류는 딱 하나\n(A) 접속사 없이 동사 두 개(links, makes) ✘ → 분사구문 making ⭕\n(B) were separate and (were) buffered — 기관이 '보호받는' 수동 → buffered ⭕\n(C) 주어 The digitization(단수) → has ⭕ (of 뒤 information에 속지 않기)\n(D) 관계대명사 that의 선행사 smart systems(복수) → communicate ⭕\n채점 ▶ 문장마다 1점 · 표기만 다르면 선생님 확인\n포인트 ▶ 분사구문 · 수동 · 주어-동사 수 일치 · 선행사 수 일치 = 대진고 고쳐 쓰기 4대 단골"))
# ───────── 논술형 3. 10월 40 → 첫 글자 요약어 ─────────
I.append(W('10월 모고 40', '다음 글을 아래와 같이 요약하고자 한다. 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "Dolphins’ brains have evolved specialized areas dedicated to echolocation, allowing them to process acoustic information more quickly and with less energy. One key adaptation is the structure of the dolphin’s auditory pathway. The signals from the ears are rapidly transmitted to the auditory cortex, the brain region responsible for processing sound. However, unlike many other mammals, dolphins have a highly specialized auditory cortex with distinct areas dedicated to processing different aspects of echolocation signals. Some areas may be responsible for analyzing the timing of echoes, while others focus on the frequency content or the intensity of the sound. This specialization allows the dolphin’s brain to process echo information in parallel, rather than sequentially. Imagine a factory assembly line, where different workers are responsible for different tasks. By dividing the work among specialized areas, the brain can process information much faster and more efficiently. This parallel processing reduces the cognitive load associated with echolocation, allowing dolphins to react quickly to changes in their environment.")) +
 BOX("Dolphins' auditory cortex contains (A) " + first('specialized') + " areas, each (B) " + first('dedicated') + " to a different aspect of echoes, so that echo information is handled (C) " + first('simultaneously') + " rather than one step at a time. Like workers on an (D) " + first('assembly') + " line, these areas share the work, which (E) " + first('reduces') + " the mental burden and lets dolphins respond quickly."),
 '조건1. 요약문 (A)~(E)에 들어갈 말로 가장 적절한 것을 주어진 철자로 시작하여 쓰시오. (밑줄 수 = 나머지 글자 수)<br>조건2. 한 단어로만 쓰시오.',
 [('(A)', 1, ['specialized'], ['specialised'], False), ('(B)', 1, ['dedicated'], [], False), ('(C)', 1, ['simultaneously'], [], False), ('(D)', 1, ['assembly'], [], False), ('(E)', 1, ['reduces'], [], False)],
 '(A) specialized (B) dedicated (C) simultaneously (D) assembly (E) reduces',
 "핵심 ▶ (A)(B) specialized areas dedicated to ~ (특화된 영역, ~에 전념하는) (C) in parallel(병렬로) = simultaneously(동시에) ↔ sequentially(차례로) = one step at a time (D) a factory assembly line (E) reduces the cognitive load = 정신적 부담을 줄인다 · 주어 which(= 앞 절 전체) → 3인칭 단수 reduces\n채점 ▶ 칸마다 1점, 철자가 틀리면 0점\n포인트 ▶ 원래 요약문(40번) 지문은 '첫 글자 요약어'로 — 1차 시험 논술형 3과 같은 형식"))
# ───────── 논술형 4. 10월 30 → 요약문 빈칸(본문 단어 변형) ─────────
I.append(W('10월 모고 30', '다음 글을 아래와 같이 요약하고자 한다. 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "A study by Eva McMahan, professor of speech communication, confirmed the dominance of nonverbal signals. The phenomenon, however, was especially pronounced when adults found themselves in situations with conflicting messages (i.e., situations in which the contents of the verbal and nonverbal messages differ). Attempts to manipulate another person verbally are therefore likely to fail if the accompanying nonverbal communication does not match the spoken message. This is because people trust nonverbal messages more than verbal ones. When somebody tells you that they enjoy spending time with you, but you notice how they are looking away and are forcing a smile, you are probably less inclined to believe their words.")) +
 BOX("When what people say and how they act (A) ________, listeners rely more on nonverbal signals, which shows their (B) ________. That is why verbal (C) ________ tends to fail unless body language and facial expressions (D) ________ the words, since people place more (E) ________ in nonverbal messages."),
 '조건1. 요약문에 들어갈 어휘를 본문에서 찾아 쓸 것.<br>조건2. 빈칸 단어는 각기 다른 단어로 쓸 것.<br>조건3. 필요시 문맥 및 어법에 맞게 변형할 것. (※칸당 한 단어)',
 [('(A)', 1, ['conflict', 'differ'], [], False), ('(B)', 1, ['dominance'], [], False), ('(C)', 1, ['manipulation'], [], False), ('(D)', 1, ['match'], [], False), ('(E)', 1, ['trust'], [], False)],
 '(A) conflict (또는 differ) (B) dominance (C) manipulation (D) match (E) trust',
 "핵심 ▶ (A) conflicting messages / contents differ → 주어가 복수(what people say and how they act) → conflict 또는 differ (B) the dominance of nonverbal signals (C) 동사 manipulate → 주어 자리 명사 manipulation (D) does not match → 주어 body language and facial expressions(복수) → match (E) people trust ~ → place trust in(~을 신뢰하다)의 명사 trust\n채점 ▶ 칸마다 1점 · (A)는 conflict·differ 둘 다 정답\n포인트 ▶ 본문 동사 → 명사(manipulate → manipulation, trust → trust) 품사 바꾸기가 대진고 요약 서술형 핵심"))
# ───────── 논술형 5. 3과 ❼ → 배열 영작 ─────────
I.append(W('3과 ❼', '다음 글을 읽고, 투표 방식을 개발하고 시험하는 노력의 목적을 요약한 아래 문장의 빈칸을 조건에 맞게 완성하시오.', BOX(P(
 "It is obvious that choosing an ideal voting method is a complex and challenging task. No voting system is flawless or clearly superior to another. Whichever we choose will have pros and cons. Some people believe that it is best to keep the process simple by not ranking our choices at all. Others continue to develop and test new ways of voting, arguing that more complex methods deliver more accurate results. All of these efforts are designed not to make decision-making difficult and inefficient, but to help us make better decisions as a society.")) +
 BOX('All of the efforts to develop and test voting techniques focus ______________________________________.'),
 '조건1. 아래 [보기]에 주어진 단어 및 어구들을 모두 한 번씩만 사용할 것. (단어 추가 불가)<br>조건2. 문맥과 어법에 맞게 [보기]에 주어진 단어 중 4개의 형태를 반드시 변형할 것.<br>조건3. 변형 시 to부정사는 사용하지 말 것.<br>조건4. not A but B 구문을 활용할 것.<br>조건5. 답안 작성 시 요약문 전체를 쓰지 말고, 빈칸에 들어갈 내용만 기재할 것.<br>[보기] not / but / on / on / complicate / decision-making / help / us / make / good / decision / as a society',
 [('', 6, ['not on complicating decision-making but on helping us make better decisions as a society'], [], True)],
 'not on complicating decision-making but on helping us make better decisions as a society',
 "핵심 ▶ 본문: designed not to make decision-making difficult and inefficient, but to help us make better decisions as a society\n· focus on + 동명사 → not on A but on B (to부정사 금지)\n· 변형 4개: complicate → complicating, help → helping, good → better, decision → decisions\n· help + 목적어(us) + 동사원형(make) — make는 그대로\n· complicate decision-making = make decision-making difficult(의사 결정을 복잡하게 하다)\n채점 ▶ 빈칸 전체가 맞아야 6점 · 표기만 다르면 선생님 확인\n포인트 ▶ not A but B는 A와 B의 형태를 똑같이(on -ing / on -ing)"))
check(I, KEY)

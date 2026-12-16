# 12/16 대진고2 기말 최종 예상 3회 (djvx7) — 선생님: 1회(변형 1차, 아이가 어려웠다고 함) 난이도로 최종 한 세트
# set4와 같은 방침: 어휘 프린트 유의어·반의어를 모고 변형 지문에 녹임 · 모고 문법은 다른 지문에 비틀어 냄 · 교과서 영작은 어휘 변형 · 1~6회와 다른 지문×유형 짝
from xcommon import *
I = []
# ───── [1~3] 4과 ❸ ─────
I.append(G('[1~3] 다음 글을 읽고 물음에 답하시오.', P(
 "A key reason so many people throw out their broken gadgets is that mending them is simply too (A) [ <b>effortless</b> / <b>demanding</b> ]. A device may be awkward to dismantle, or its maker may insist that only an authorized service center handle it. Many firms even (B) [ <b>sanction</b> / <b>prohibit</b> ] customers from taking damaged items to independent repair shops, and certain products are built on purpose to resist repair. On top of that, buyers often cannot procure the manuals or spare components a repair calls for.",
 "The right-to-repair movement is attempting to tackle these problems by promoting laws declaring that anyone who owns a product is entitled to fix it personally or to entrust it to a technician of his or her choosing. To safeguard such rights, the movement makes four demands: makers must share product information with the public; individuals should be able to (C) [ <b>obtain</b> / <b>forfeit</b> ] the parts and tools that repairs require; blocking users from installing their own software should be outlawed; and devices should be engineered so that repairs are as simple as possible. Thanks to its advocates, over 40 U.S. states have started drafting right-to-repair legislation, and the cause is gaining ground across Europe as well.")))
I.append(M('4과 ❸', '위 글의 (A), (B), (C)의 각 네모 안에서 문맥에 맞는 낱말로 가장 적절한 것은?', '',
 ['effortless – prohibit – obtain', 'demanding – prohibit – obtain', 'demanding – sanction – forfeit', 'effortless – sanction – obtain', 'demanding – sanction – obtain'], 1,
 "(A) 버리는 이유 = 고치기가 '힘들어서' (B) 제삼자 수리점 이용을 '금지' (C) 부품·도구를 '얻을' 수 있어야",
 ['✘ (A) effortless(쉬운) ↔ demanding', '✔ challenging = demanding · prohibit = ban · obtain = acquire', '✘ (B)(C) 반대', '✘ (A)(B) 반대', '✘ (B) sanction(허가하다) ↔ prohibit'],
 "어휘 프린트: challenging = demanding ↔ effortless · prohibit ↔ sanction · obtain ↔ forfeit"))
I.append(M('4과 ❸', '위 글의 내용과 일치하지 <u>않는</u> 것은?', '',
 ['Some products are made difficult to repair on purpose.', 'The movement wants makers to share product information with everyone.', 'Individuals should be able to get the tools needed for repairs.',
  'More than 40 states in the U.S. have begun working on related laws.', 'The movement argues that only certified technicians should be allowed to fix devices.'], 4,
 "소유자가 직접 고치거나 '원하는' 기술자에게 맡길 권리 → 공인 기술자만 ✘",
 ['✔ built on purpose to resist repair', '✔ makers must share product information with the public', '✔ obtain the parts and tools', '✔ over 40 U.S. states', '✘ fix it personally or a technician of his or her choosing'],
 "선지 바꿔 말하기: on purpose = intentionally = by design · get = obtain = procure"))
I.append(M('4과 ❸', '위 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?',
 BOX("→ Because many devices are hard to repair, the right-to-repair movement seeks laws that (A) ________ owners to fix their products freely and that require repairs to be as (B) ________ as possible."),
 ['entitle – straightforward', 'forbid – straightforward', 'entitle – demanding', 'discourage – costly', 'prohibit – intricate'], 0,
 "(A) 고칠 권리를 '부여' (B) 수리를 최대한 '쉽게(simple)'",
 ['✔ empower = entitle · simple = straightforward', '✘ (A) 금지 ✘', '✘ (B) demanding(힘든) ↔ simple', '✘ (A) 단념시키다 · (B) 비싼', '✘ 둘 다 반대 · intricate = complex'],
 "어휘 프린트: empower = entitle, authorize · uncomplicated = simple = straightforward ↔ complex, intricate"))
# ───── 4. 3과 ❹ 어법 ─────
I.append(M('3과 ❹', '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', BOX(P(
 "Of the three systems, the FPTP method is the most straightforward. Voters are offered several options, and ① " + U('whichever') + " gains the largest number of first-choice ballots wins. Neither the second nor the third preference ② " + U('matters') + " at all, so both are simply disregarded. Using this method, the council promptly ascertained that the charity concert would be the winner, because it ③ " + U('had been received') + " 8 first-preference votes, while the art show and the bake sale gained 5 and 7 respectively. Uncomplicated as it ④ " + U('is') + ", however, the method has a considerable drawback: an option can triumph without the backing of the majority. Only 8 of the 20 members chose the concert first, ⑤ " + U('which') + " meant that the winner had secured a mere 40% of the aggregate votes.")),
 list(C), 2,
 "콘서트가 1순위 표 8표를 '받은'(능동, 뒤에 목적어 8 votes) → had received",
 ['✔ whichever(~하는 것은 무엇이든) = 명사절 주어', '✔ Neither A nor B → B(the third preference)에 수 일치 → 단수 matters', '✘ had been received → had received', '✔ 형용사 + as + 주어 + 동사(양보 도치: ~이긴 하지만)', '✔ 앞 절 전체를 받는 계속적 용법 which'],
 "뒤에 목적어가 있으면 능동 — 1회 4번(was received) 함정 다시"))
# ───── 5. 10월 29 빈칸 ─────
I.append(M('10월 모고 29', '다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "Imagine survival as an obstacle course with a new barrier to clear each year. In the distant past, the early barriers stood extremely high, and a great many people fell before getting over even the first few. In population terms, humankind lived much as wild creatures do, and nature squanders life on a vast scale: of the countless seeds a fig produces, hardly one grows into a tree. Close to one in four wild-born baboons perish before their first birthday, a rate typical among primates, and infant mortality in pre-modern farming societies was scarcely lower. Our hunter-gatherer ancestors fared little better; a quarter of them died as infants, and another quarter never reached the age of reproduction. In short, ________. Had it been otherwise, the explosive growth of the human population would have taken place much earlier.")),
 ['humans have always been far better at surviving than other primates', 'farming quickly solved the problem of infant death', 'population growth was held back mainly by wars and conflicts',
  'for most of our past, the early hurdles of life kept our numbers from rising', 'hunter-gatherers lived far longer lives than people do today'], 3,
 "영아·유아 사망이 매우 높았음 → 초기 장애물이 인구 증가를 막음 → 그렇지 않았다면 인구 폭증이 더 일찍",
 ['✘ 영장류와 비슷했음(반대)', '✘ 농경 사회도 사망률이 비슷', '✘ 전쟁 — 언급 없음', '✔ early barriers + Had it been otherwise(그렇지 않았다면 더 일찍 증가)', '✘ 언급 없음'],
 "빈칸 뒤 Had it been otherwise가 빈칸 내용을 뒤집어 말함 → '인구가 늘지 못했다'가 빈칸"))
# ───── 6. 4과 ❺ 문맥 어휘 ─────
I.append(M('4과 ❺', '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', BOX(P(
 "France's repairability label was devised with two favorable effects in mind. Firstly, it lets shoppers make ① " + U('informed') + " choices when acquiring new devices and appliances. Secondly, it ② " + U('motivates') + " manufacturers to build goods that are simpler to fix. As fewer electronic items end up buried in landfills, the country can ③ " + U('anticipate') + " a shift toward a more sustainable society. The label's influence, however, will probably reach far ④ " + U('beyond') + " France, since any firm hoping to sell appliances on the French market must label its products accordingly. If the scheme succeeds, we may soon see more nations ⑤ " + U('abandoning') + " France's ground-breaking lead.")),
 list(C), 4,
 "제도가 성공하면 다른 나라들이 프랑스를 '따를' 것 → abandoning(버리다)은 반대 → following",
 ['✔ informed(정보에 근거한) = knowledgeable', '✔ encourage = motivate', '✔ expect = anticipate', '✔ 프랑스를 넘어', '✘ abandon ↔ pursue · follow'],
 "어휘 프린트: pursue = follow ↔ abandon · innovative = ground-breaking · anticipate = expect"))
# ───── 7. 10월 30 순서 ─────
I.append(M('10월 모고 30', '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?', BOX("Communication researcher Eva McMahan found that nonverbal cues carry more weight than spoken words.") + BOX(P(
 "(A) In such situations, efforts to manipulate someone through words alone tend to fail, because people put more faith in body language than in speech.",
 "(B) This was particularly evident when adults were confronted with mixed messages, that is, when what was said and what was shown did not correspond.",
 "(C) This preference for the nonverbal explains why, if a coworker with a sour face claims to have been glad to cover your work while you were ill, you would hardly take the claim at face value.")),
 ['(A) – (C) – (B)', '(B) – (A) – (C)', '(B) – (C) – (A)', '(C) – (A) – (B)', '(C) – (B) – (A)'], 1,
 "비언어 우위 → (B) This = 그 우위가 특히 두드러진 때(말과 몸짓이 다를 때) → (A) In such situations 말만으론 실패, 몸짓을 더 믿음 → (C) This preference for the nonverbal = (A)의 '몸짓을 더 믿음'",
 ['✘ (A) In such situations가 가리킬 상황이 아직 없음', '✔ (B) → (A) → (C)', '✘ (C) This preference가 가리킬 (A)보다 먼저 나옴', '✘ (C)가 맨 앞 — preference가 아직 안 나옴', '✘ (C)가 맨 앞'],
 "This preference for the nonverbal = 앞 문장의 put more faith in body language — 지시어 + 바꿔 말하기"))
# ───── 8. 10월 38 네모 ─────
I.append(M('10월 모고 38', '(A), (B), (C)의 각 네모 안에서 문맥에 맞는 낱말로 가장 적절한 것은?', BOX(P(
 "Describing water as \"clean\" involves more than noting that it looks clear in a glass. Its quality is judged against a set of criteria, or benchmarks, that (A) [ <b>specify</b> / <b>obscure</b> ] precisely how much physical, chemical, or biological matter it may hold. These standards guarantee that water is safe for whatever purpose we have in mind, be it drinking at home, irrigating farmland, or feeding a massive industrial boiler. Since water serves such (B) [ <b>diverse</b> / <b>uniform</b> ] purposes, no single \"one size fits all\" rule can apply. The water cooling a power plant generator, for instance, need not be as pure as what flows from the kitchen tap for drinking; this is why safety limits are set (C) [ <b>identically</b> / <b>differently</b> ] according to how the water will be used.")),
 ['specify – diverse – differently', 'obscure – diverse – identically', 'specify – uniform – differently', 'obscure – uniform – differently', 'specify – diverse – identically'], 0,
 "(A) 기준이 양을 '명시' (B) 용도가 '다양' (C) 그래서 용도에 따라 '다르게' 정함",
 ['✔ state = specify · various = diverse', '✘ (A)(C) 반대', '✘ (B) uniform(획일적인) ↔ diverse', '✘ (A)(B) 반대', '✘ (C) identically(똑같이) — one size fits all 부정과 모순'],
 "어휘 프린트: state = specify · obvious ↔ obscure"))
# ───── 9. 10월 22 제목 ─────
I.append(M('10월 모고 22', '다음 글의 제목으로 가장 적절한 것은?', BOX(P(
 "As concern about social, environmental, and sustainability problems spreads around the globe, social and ecological responsibility has emerged as a key ethical issue for content creators. More and more of them are urged to weigh the wider consequences of what they produce, taking up subjects such as climate change, social justice, and conscientious consumption. Since creators possess platforms capable of shaping the attitudes and conduct of their audiences, they are obliged to employ those platforms for the common good. Promoting sustainable goods or championing causes tied to equality, for example, can heighten awareness and generate genuine social impact. Ethical creators, therefore, do not merely advertise their products or services; they also reflect on the values they endorse and make sure their content is consistent with their social and environmental principles.")),
 ['How to Gain More Followers on Social Media', 'Why Creators Should Stay Neutral on Social Issues', 'With Influence Comes Responsibility: Creators and Social Change',
  'The Rising Cost of Producing Online Content', 'Ethical Consumers: The Real Drivers of Change'], 2,
 "영향력 있는 플랫폼 → 공익을 위해 써야 할 책임 → 영향력에는 책임이 따른다",
 ['✘ 팔로워 늘리기 — 언급 없음', '✘ 오히려 사회 문제를 다룸(반대)', '✔ platforms capable of shaping attitudes + obliged to employ them for the common good', '✘ 제작 비용 — 언급 없음', '✘ 주체는 소비자가 아니라 크리에이터'],
 "제목 = 주제(책임) + 대상(크리에이터) 둘 다 담은 것"))
# ───── 10. 10월 40 불일치 ─────
I.append(M('10월 모고 40', '다음 글의 내용과 일치하지 <u>않는</u> 것은?', BOX(P(
 "Over the course of evolution, dolphins' brains have acquired specialized regions devoted to echolocation, which let them handle acoustic information more rapidly and with less energy. A crucial adaptation lies in the auditory pathway, along which signals from the ears are swiftly conveyed to the auditory cortex, the part of the brain in charge of sound. Unlike many other mammals, dolphins possess a highly specialized auditory cortex divided into distinct zones, each dedicated to a different aspect of echolocation signals: some may analyze the timing of echoes, whereas others concentrate on frequency or intensity. Such specialization enables the dolphin brain to deal with echo information in parallel rather than one piece after another, much like an assembly line on which each worker takes charge of a separate task. By splitting the work among specialized zones, the brain processes information far more efficiently, lightening the cognitive load of echolocation and allowing dolphins to react swiftly to changes in their surroundings.")),
 ["Dolphins' brains have regions specialized for echolocation.", 'Signals from the ears travel quickly to the auditory cortex.', "Different zones of a dolphin's auditory cortex handle different features of echoes.",
  'Dolphins process echo information one piece at a time, like most mammals.', 'Dividing the work among zones helps dolphins respond rapidly to their surroundings.'], 3,
 "병렬(in parallel) 처리 — 하나씩(one piece after another)이 아님 · 다른 포유류와 '다름'",
 ['✔ specialized regions devoted to echolocation', '✔ swiftly conveyed to the auditory cortex', '✔ distinct zones, each dedicated to a different aspect', '✘ in parallel rather than one piece after another · Unlike many other mammals', '✔ react swiftly to changes'],
 "선지 바꿔 말하기: one piece at a time = sequentially ↔ in parallel"))
# ───── 11. 10월 21 빈칸 ─────
I.append(M('10월 모고 21', '다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "To grasp how borrowing and lending reshape the way people see the world, consider what an interest rate does to our sense of time. Suppose you lend money at 10 percent a year for five years. That rate signifies that the money carries a cost, reflecting both the danger that you may never be repaid and the opportunity you forgo by not spending it yourself. The more prolonged the loan, the likelier it is that repayment will fail, since the future is by definition unknowable, and the longer you must wait to use the money. For lending to be worth the lender's while, money must therefore carry a price, paid by the borrower and earned by the lender. In this sense, interest is essentially ________.")),
 ['a reward for borrowers who repay their loans early', 'the price we attach to time and the uncertainty it brings', 'a fee that only banks are allowed to charge',
  'a way of making the future more predictable', 'proof that saving money is always wiser than lending it'], 1,
 "기다리는 시간(기회비용) + 미래의 불확실성(못 받을 위험)에 매기는 값 = 이자",
 ['✘ 빌린 사람에 대한 보상 아님', '✔ 시간의 값 + 불확실성(unknowable future)', '✘ 은행만 — 언급 없음', '✘ 미래는 알 수 없음(반대)', '✘ 언급 없음'],
 "빈칸 앞 두 근거(위험·기다림)를 모두 담은 선지가 정답. 어휘 프린트: extend = prolong"))
# ───── 12. 10월 35 어법(비틀기) ─────
I.append(M('10월 모고 35', '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', BOX(P(
 "Advances in medical science have brought remarkable progress in curing and preventing infectious diseases. Alexander Fleming's discovery of penicillin in 1928, ① " + U('for which') + " he was later awarded the Nobel Prize, ranks among the greatest breakthroughs in this battle. Around 1796, Edward Jenner noticed that people became immune to deadly smallpox after ② " + U('being exposed') + " to cowpox, a virus that is innocuous to humans. Vaccines ③ " + U('developed') + " in laboratories have since greatly lessened the burden of viral and bacterial diseases, even ④ " + U('leading') + " to the eradication of smallpox. For other infections, such as cholera and malaria, hygiene measures have reduced the burden, while for still others, treatments have turned once-lethal diseases into chronic conditions that ⑤ " + U('can manage') + ".")),
 list(C), 4,
 "chronic conditions는 '관리되는'(수동) 대상 → can be managed",
 ['✔ receive the prize for the discovery → for which', '✔ 사람이 우두에 노출되는(수동) 동명사 being exposed', '✔ 백신이 개발된(수동) 과거분사', '✔ 결과 분사구문(능동)', '✘ can manage → can be managed'],
 "선행사가 동사의 '목적어'면 수동 — 관계절·분사 안의 태를 항상 확인"))
# ───── 13. 10월 33 요약 ─────
I.append(M('10월 모고 33', '다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "Rather than a set sequence of steps, human development is now regarded more and more as a process that keeps unfolding and changing. Central to this outlook is plasticity: our ability to alter, adapt, and reorganize how we think, feel, and behave as our experiences, surroundings, and bodies shift. It stresses that people are not mere receivers of development but agents who remain able to grow over the whole course of life. Older theories located development chiefly in childhood, treating adulthood as a plateau and old age as a slide into decline. Plasticity overturns this rigid picture; the amount of change may differ from one period to another, yet no stage of life is closed to adjustment and renewal.")) +
 BOX("→ According to the concept of plasticity, human development is a(n) (A) ________ process, and people remain capable of (B) ________ at every stage of life."),
 ['fixed – decline', 'ongoing – stability', 'continuous – adaptation', 'rigid – transformation', 'predictable – growth'], 2,
 "(A) 계속 펼쳐지는(unfolding) 과정 (B) 모든 시기에 적응·쇄신 가능",
 ['✘ 둘 다 옛 관점', '✘ (B) stability = 옛 관점의 성인기', '✔ keeps unfolding = continuous · adjustment = adaptation', '✘ (A) rigid = 본문이 뒤집은 관점', '✘ (A) 예측 가능 — 언급 없음'],
 "요약 빈칸은 둘 다 맞아야 — 한쪽만 맞는 선지(②⑤④) 거르기"))
# ───── 14. 10월 23 삽입 ─────
I.append(M('10월 모고 23', '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?', BOX("What makes this system unusual, however, is not the number of neurons but where they are located.") + BOX(P(
 "Studies of cephalopods indicate that an octopus has around half a billion nerve cells. ( ① ) Over half of them lie in the arms instead of being packed into the central brain. ( ② ) Every arm holds its own web of neurons able to steer complicated movements and respond to sensory input on the spot. ( ③ ) Consequently, many actions do not call for detailed commands from the brain itself. ( ④ ) The suckers lining each arm play a key role here, providing a firm grip while also detecting chemical signals on the surfaces they touch. ( ⑤ ) In practical terms, an octopus can taste whatever it touches.")),
 list(C), 0,
 "뉴런 수(5억) → however, 특이한 건 수가 아니라 '위치' → More than half가 팔에",
 ['✔ the number of neurons = 바로 앞 five hundred million · where they are located → 뒤 distributed throughout the arms', '✘ 이미 위치를 말한 뒤', '✘ 팔의 기능 설명 중', '✘ Consequently 결과 뒤', '✘ 빨판 설명 중'],
 "주어진 문장이 '앞(수)'과 '뒤(위치)'를 동시에 잇는 자리"))
# ───── 15. 10월 39 주제 ─────
I.append(M('10월 모고 39', '다음 글의 주제로 가장 적절한 것은?', BOX(P(
 "Like other historians, social historians draw on a broad array of primary sources. Their field, however, centers on ordinary people rather than elites, and in most places and periods non-elites had little schooling and therefore left scant written evidence. Even the records they did produce rarely made it into archives where they could be stored and consulted. Faced with such gaps in the historical record, social historians must be remarkably inventive. They study texts written by officials, employers, and other members of the elite, but instead of accepting them literally, they read them \"against the grain.\" A historian examining court documents, for instance, looks not only at the \"facts\" recorded by slaveowners but also at the silences, gaps, and rumors that reveal the attitudes and actions of the enslaved.")),
 ['the reasons elites kept more records than ordinary people', 'the importance of preserving government archives', 'the decline of social history as an academic field',
  "the creative methods social historians use to recover ordinary people's voices", 'the reliability of legal documents written by slaveowners'], 3,
 "평민 기록 부족 → 창의적으로 엘리트 문서를 '결을 거슬러' 읽어 평민의 목소리를 찾음",
 ['✘ 배경일 뿐 주제 아님', '✘ 보관소 보존 — 주제 아님', '✘ 쇠퇴 — 언급 없음', '✔ inventive + read against the grain → reveal the attitudes of the enslaved', '✘ 오히려 그대로 믿지 않음'],
 "주제 = 문제(기록 부족) + 해결(창의적 읽기) 중 '해결' 쪽"))
# ───── 16. 10월 37 어법(비틀기) ─────
I.append(M('10월 모고 37', '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', BOX(P(
 "Reappraisal — altering the way one thinks about an emotional situation — may offer a particularly effective route to ① " + U('regulating') + " emotions, since it transforms them at their root. Take, for example, a divorce, an event ② " + U('what') + " is usually painful yet can be construed in different ways. One person might view it as an overwhelming loss that will ③ " + U('mark') + " the family for life; another might see it as hurtful but ④ " + U('capable') + " of leading to positive outcomes, such as improved relationships. The first reading may stir up deep sorrow and fury, while the second may bring the same feelings at milder levels, along with hope and gratitude. When ⑤ " + U('repeated') + " over time, such short-term effects may accumulate to shape a person's psychological health.")),
 list(C), 1,
 "선행사 an event가 있음 → 관계대명사 what ✘ → that/which",
 ['✔ route to + 동명사(to는 전치사)', '✘ what → that(which)', '✔ 조동사 will + 동사원형', '✔ hurtful but capable — 형용사끼리 병렬', '✔ When (they are) repeated — 효과가 반복되는(수동)'],
 "what = 선행사를 품은 관계대명사 → 앞에 명사가 있으면 ✘ (1회 논술2 (B)와 같은 함정)"))
# ───── 17. 10월 36 순서 ─────
I.append(M('10월 모고 36', '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?', BOX("One simple truth designers must accept in order to create better products is that they are not the user.") + BOX(P(
 "(A) Its aim is to uncover flaws, spot hidden opportunities, and learn about users' habits by having volunteers carry out realistic tasks, so that designers can refine their work in later versions.",
 "(B) How, then, can designers mold their work to be more effective? One remarkably powerful tool is usability testing.",
 "(C) Being so close to their own creations, they can hardly judge them objectively or predict how people will actually interact with them. That is why the most successful interfaces are those shaped by watching genuine users.")),
 ['(A) – (C) – (B)', '(B) – (A) – (C)', '(B) – (C) – (A)', '(C) – (A) – (B)', '(C) – (B) – (A)'], 4,
 "디자이너는 사용자가 아님 → (C) 이유(너무 가까움) → (B) 그럼 어떻게?(질문) usability testing → (A) Its aim = 그 테스트의 목적",
 ['✘ (A) Its가 가리킬 usability testing이 없음', '✘ (B) then이 받을 이유(C)가 먼저 와야', '✘ (B)가 맨 앞', '✘ (C) 다음 (A) — Its가 가리킬 testing이 아직 없음', '✔ (C) → (B) → (A)'],
 "질문(How, then?) → 답(usability testing) → Its aim: 질문-답-부연"))
# ───── 18. 10월 24 문맥 어휘 ─────
I.append(M('10월 모고 24', '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', BOX(P(
 "Consistent as he may be, some of Aristotle's ideas strike us today as ① " + U('odd') + ". He found no difficulty in justifying slavery, and in his day philosophers enjoyed positions of great ② " + U('privilege') + ". Because they devoted themselves to contemplating the highest human good, they were considered ③ " + U('unworthy') + " of all the finest things in life — a claim that now seems curiously self-serving. We should remember that every great thinker belongs to her own era and speaks to a ④ " + U('particular') + " audience, and Aristotle is no exception. His view of right and good is best taken as a sign of how the privileged class of ancient Greece viewed such matters; for all its strengths, it is also profoundly ⑤ " + U('flawed') + ".")),
 list(C), 2,
 "철학자는 최고의 것을 누릴 '자격이 있다'고 여겨짐 → 그래서 self-serving(자기 이익만 챙기는) 주장 → unworthy ✘ → worthy",
 ['✔ odd = strange', '✔ 특권', '✘ unworthy ↔ worthy (self-serving과 모순)', '✔ 특정한 청중', '✔ flawed ↔ flawless · impeccable'],
 "뒤의 평가어(self-serving)가 단서 — 앞 내용을 반대로 바꾸면 평가가 안 맞음"))
# ───── 19. 10월 20 요지 ─────
I.append(M('10월 모고 20', '다음 글의 요지로 가장 적절한 것은?', BOX(P(
 "Life overflows with possibilities. When parents behave like gardeners, offering suitable conditions and allowing children to mature at a pace of their own, the children spontaneously explore the world and cultivate curiosity, creativity, and independence; they cherish life, dare to take on challenges, and show initiative. When parents instead act like carpenters, constantly trying to carve children into an ideal image, the children gradually forfeit their autonomy and grow accustomed to obeying instructions, so they easily lose their bearings as they mature. Our task as parents, then, is that of the gardener who supplies sunlight, rain, and fertile soil, not that of the carpenter who shapes a \"perfect\" piece to suit his own will.")),
 ['아이들은 부모의 명확한 지시를 따를 때 가장 잘 성장한다.', '부모는 아이의 장래 진로를 일찍 정해 주어야 한다.', '창의성은 타고나는 것이므로 교육으로 바꿀 수 없다.',
  '부모는 아이가 스스로의 속도로 자라도록 환경을 마련해 주어야 한다.', '아이의 자율성보다 규칙을 지키는 습관이 더 중요하다.'], 3,
 "정원사(환경 제공·자기 속도) vs 목수(원하는 모양으로 깎기) → 부모는 정원사가 되어야",
 ['✘ 지시 따르기 = 목수형(부정)', '✘ 진로 결정 — 언급 없음', '✘ 언급 없음', '✔ suitable conditions + at a pace of their own + our task is that of the gardener', '✘ 반대'],
 "어휘 프린트: foster = cultivate · acquire ↔ forfeit(잃다)"))
# ───── [20, 논술형 1] 4과 ❹ ─────
I.append(G('[20, 논술형 1] 다음 글을 읽고 물음에 답하시오.', P(
 "In January 2021, France passed a bill that ① " + U('requiring') + " every manufacturer to display a \"repairability index\" on five kinds of products, from smartphones and laptops to washing machines, TVs, and lawn mowers. With a score ② " + U('ranging') + " from 0 to 10 plus a color code, ______________________________. The index weighs several factors, ③ " + U('including') + " the availability of repair manuals, the ease of dismantling, and the cost of extra parts. A low score shown on a red label signals that fixing the product will be hard, ④ " + U('whereas') + " a high score shown on a green label tells buyers that the product is easy ⑤ " + U('to repair') + ".")))
I.append(M('4과 ❹', '위 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', '',
 list(C), 0,
 "a bill that + 동사 — 관계절에 동사가 없음 → requiring ✘ → requires",
 ['✘ requiring → requires (주격 관계대명사 that 뒤에는 동사)', '✔ 점수가 0~10에 걸치는(능동) 현재분사', '✔ 전치사 including(~을 포함하여)', '✔ 대조 접속사 whereas', '✔ easy to repair(난이 형용사 + to부정사, 목적어 the product가 주어로)'],
 "관계대명사 바로 뒤 -ing는 동사 자리인지 확인"))
I.append(W('4과 ❹', '위 글의 빈칸에 들어갈 말을 아래 조건에 맞게 영작하시오.',
 BOX('[그 지수는 소비자들이 제품을 사기 전에 그것이 얼마나 쉽게 수리될 수 있는지를 한눈에 알 수 있게 해 준다]'),
 '조건1. 위 우리말을 참고하여 정확하게 영작할 것.<br>조건2. [보기]의 단어를 모두 이용할 것. at a glance는 see 바로 뒤에, the product는 how절의 주어로, it은 buy의 목적어로 쓸 것.<br>조건3. 필요시 단어를 문맥 및 어법에 맞게 변형하거나 추가할 것. (간접의문문 · 수동태)<br>[보기] the index / let / consumer / see / at a glance / how / easy / the product / can / repair / before / they / buy / it',
 [('', 5, ['the index lets consumers see at a glance how easily the product can be repaired before they buy it', 'The index lets consumers see at a glance how easily the product can be repaired before they buy it'], [], True)],
 'the index lets consumers see at a glance how easily the product can be repaired before they buy it',
 "핵심 ▶ 본문: the index lets consumers see how easily the product can be repaired before they purchase it\n· let(사역) + 목적어 + 동사원형 see · 주어 the index 3인칭 단수 → lets · consumer → consumers(복수)\n· 간접의문문: how + 부사(easy → easily) + 주어 + 동사 — 동사 repaired를 꾸미므로 부사\n· 제품이 '수리되는'(수동) → can be repaired\n· before 시간 부사절 → 현재시제 buy\n포인트 ▶ easy → easily(품사) · be repaired(태) · lets(수 일치) 세 군데가 감점 포인트"))
# ───── 논술형 2. 10월 34 → 어법 4문장 고쳐 쓰기 ─────
I.append(W('10월 모고 34', '다음 글을 읽고, 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "Social media has transformed business, politics, and friendship, turning \"going viral\" into a household phrase. (A) " + U('The global financial system now links every bank and countless households, leaving us expose to human errors made on the far side of the world.') + " (B) " + U('Never before institutions have been so closely tied to one another.') + " As strategy professor Rita McGrath points out, years ago most organizations stood apart and were shielded from mistakes outside their walls. (C) " + U('Today, however, smart systems that communicate on their own have engendered an endless variety of breakdowns, most of what are hard to foresee.') + " (D) " + U('Once things that used to be kept separate will collide, predicting what will happen next becomes far more difficult.'))),
 '조건1. 밑줄 친 각 문장의 어법상 오류인 부분 한 개를 찾아 고쳐 쓸 것.<br>조건2. 어법상 오류 부분을 수정하여 문장 전체를 다시 작성할 것.',
 [('(A)', 1, ['The global financial system now links every bank and countless households, leaving us exposed to human errors made on the far side of the world.'], [], True),
  ('(B)', 1, ['Never before have institutions been so closely tied to one another.'], [], True),
  ('(C)', 1, ['Today, however, smart systems that communicate on their own have engendered an endless variety of breakdowns, most of which are hard to foresee.'], [], True),
  ('(D)', 1, ['Once things that used to be kept separate collide, predicting what will happen next becomes far more difficult.'], [], True)],
 '(A) expose → exposed (B) Never before institutions have → Never before have institutions (C) most of what → most of which (D) will collide → collide',
 "핵심 ▶ (A) leave + 목적어 + 보어: 우리가 '노출된' 상태 → 과거분사 exposed\n(B) 부정어 Never before 문두 → 조동사(have) + 주어 도치\n(C) 콤마 뒤 '대부분의 그것들' = most of which (what은 콤마 뒤·전치사 of 뒤 불가)\n(D) Once 시간 부사절 → 현재시제 collide\n포인트 ▶ 분사 보어 · 부정어 도치 · 관계사 which/what · 시간절 시제 — 대진고 단골 넷"))
# ───── 논술형 3. 10월 31 → 첫 글자 요약어 ─────
I.append(W('10월 모고 31', '다음 글을 아래와 같이 요약하고자 한다. 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "Someone who reaches eighty experiences roughly twenty-nine thousand days, and the overwhelming bulk of what fills them is governed by habits set down decades earlier and seldom reexamined. There is no reason to find this gloomy; from one angle, it is a remarkable feat of design. If you had to choose every footstep, every grip on your fork, and every word consciously, you would never leave your bed. The deliberate mind is far too sluggish and costly to steer an entire life moment by moment, and any creature that tried would lose out to one that did not. Automation is exactly what frees the conscious mind, like a ship's captain, to come up on deck only for the rare problems that genuinely need it. The default, then, is not a flaw in human design; it is arguably its central feature, the very thing that makes a complex life affordable.")) +
 BOX("Although most of our daily behavior runs on (A) " + first('habits') + " formed long ago, this automation is not a (B) " + first('flaw') + " but a remarkable design feature, since (C) " + first('deliberate') + " thinking is too slow and (D) " + first('costly') + " to manage every moment, leaving the mind free to focus on the (E) " + first('rare') + " problems that truly need it."),
 '조건1. 요약문 (A)~(E)에 들어갈 말로 가장 적절한 것을 주어진 철자로 시작하여 본문에서 찾아 쓰시오. (밑줄 수 = 나머지 글자 수)<br>조건2. 한 단어로만 쓰시오.',
 [('(A)', 1, ['habits'], [], False), ('(B)', 1, ['flaw'], [], False), ('(C)', 1, ['deliberate'], [], False), ('(D)', 1, ['costly'], [], False), ('(E)', 1, ['rare'], [], False)],
 '(A) habits (B) flaw (C) deliberate (D) costly (E) rare',
 "핵심 ▶ (A) governed by habits (복수 — 밑줄 5칸 = h + abits) (B) not a flaw in human design (C) the deliberate mind = 의식적 사고 (D) sluggish and costly (E) the rare problems\n포인트 ▶ 글자 수로 단복수 확인(habits) · 어휘 프린트: flaw = drawback = weakness"))
# ───── 논술형 4. 10월 32 → 요약 빈칸(품사 변형) ─────
I.append(W('10월 모고 32', '다음 글을 아래와 같이 요약하고자 한다. 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "If mass culture is seen as a force that loosens the ties binding people to their traditions, it can be said to weaken society's intermediary institutions, such as the family and the school, shrinking their role and overlapping with them. Courts, for instance, are traditional institutions crucial to the orderly and harmonious working of collective life. Yet when people turn to social networks to pressure judges in certain mediated and politicized cases, the practice spreads and turns into a habitual form of culture, and a harmful one at that. Justice must not be done in the town square, a space that today exists largely online. In a democratic state governed by law, the proper place to judge is the court, and it must reach its rulings in a way that remains immune to public pressure.")) +
 BOX("The (A) " + first('weakening') + " of intermediary institutions by mass culture is a concern: when people use social networks to (B) ________ judges, the practice turns into a cultural (C) " + first('habit') + ", so justice must be (D) ________ in courts in a way that is (E) ________ to public pressure."),
 '조건1. 요약문에 들어갈 어휘를 본문에서 찾아 쓸 것. ((A)·(C)는 주어진 철자로 시작)<br>조건2. 빈칸 단어는 각기 다른 단어로 쓸 것.<br>조건3. 필요시 문맥 및 어법에 맞게 변형할 것(품사 변형 포함). (※칸당 한 단어)',
 [('(A)', 1, ['weakening'], [], False), ('(B)', 1, ['pressure'], [], False), ('(C)', 1, ['habit'], [], False), ('(D)', 1, ['done'], [], False), ('(E)', 1, ['immune'], [], False)],
 '(A) weakening (B) pressure (C) habit (D) done (E) immune',
 "핵심 ▶ (A) The + 명사 + of → 동사 weaken → 명사 weakening(약화)\n(B) to + 동사원형: to pressure judges (본문 그대로 동사)\n(C) a cultural + 명사 → habitual(형용사) → habit\n(D) must be done(수동) — 본문 must not be done을 긍정으로\n(E) immune to public pressure\n포인트 ▶ 1회 논술4 (C)처럼 품사 바꾸기(weaken → weakening, habitual → habit)가 핵심"))
# ───── 논술형 5. 3과 ❻ → 배열 영작(어휘 변형) ─────
I.append(W('3과 ❻', '다음 글을 읽고, 밑줄 친 우리말에 맞게 아래 조건에 따라 영작하시오.', BOX(P(
 "Through the Condorcet method, the council discovered that its members favored option A over option B by 11 to 9. Interestingly, the members also favored B over C, and A over C, by the same count. <u>미술 전시회인 선택지 A가 나머지 두 선택지보다 더 선호되었으므로, 그것은 승자로 여겨질 것이었다.</u>")),
 '조건1. 아래 [보기]에 주어진 단어를 모두 한 번씩만 사용하고, As로 시작할 것. (교과서 본문의 consider 대신 regard)<br>조건2. 문맥과 어법에 맞게 [보기]의 단어 중 3개의 형태를 반드시 변형할 것.<br>조건3. 단어 4개(be동사 2개, to, as)를 추가할 것.<br>[보기] as / option A, the art show / prefer / both of the other option / it / would / regard / the winner',
 [('', 6, ['As option A, the art show, was preferred to both of the other options, it would be regarded as the winner', 'As option A, the art show was preferred to both of the other options, it would be regarded as the winner'], [], True)],
 'As option A, the art show, was preferred to both of the other options, it would be regarded as the winner',
 "핵심 ▶ 본문: As option A, the art show, was preferred to both of the other options, it would be considered the winner.\n· 어휘 변형: consider A (B) = regard A as B → be regarded as the winner (as 추가)\n· 변형 3개: prefer → preferred(수동 was preferred) · option → options(both of the other + 복수) · regard → regarded(수동 be regarded)\n· prefer A to B → 수동: A is preferred to B (to 추가)\n· 추가: was, to, be, as\n포인트 ▶ 수동태 2번 + 복수 + regard A as B — 1회 논술5 감점 유형 그대로"))
KEY = ''.join(C[x['ans']] for x in I if x['t'] == 'mc')
check(I, KEY)

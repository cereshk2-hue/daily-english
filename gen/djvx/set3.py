# 대진고2 실전 기출 어휘변형 모의고사 3회
from xcommon import *
KEY = '③⑤②①④②⑤③①④⑤③①④⑤②④①③②'
I = []
STD = ['(A) – (C) – (B)', '(B) – (A) – (C)', '(B) – (C) – (A)', '(C) – (A) – (B)', '(C) – (B) – (A)']
# ───── [1~3] 4과 ❹❺ ─────
I.append(G('[1~3] 다음 글을 읽고 물음에 답하시오.', P(
 "In January 2021, France passed a bill ① " + U('requiring') + " that every manufacturer include a \"repairability index\" on five types of electronic devices and electrical appliances: smartphones, laptops, washing machines, televisions, and lawn mowers. Combining a score from 0 to 10 with a color-coded system, the index lets shoppers see how easily a product can be repaired before they buy it. It takes several factors into account, including the availability of repair information, the ease of disassembly, and the price of spare parts. A low number on a bright red label means that repairing the product will be difficult, ② " + U('whereas') + " a high number on a green label indicates that it is easy to fix.",
 "The index was intended to have two beneficial effects. First, it enables consumers ③ " + U('making') + " informed decisions when buying new devices and appliances. Second, it encourages manufacturers to make their products easier to repair. As a result, with fewer electronic and electrical goods ④ " + U('ending up') + " in its landfills, France can expect to make the transition to a more sustainable society soon. Moreover, the impact of the index is likely to ____________________. We live in a global economy, and any company ⑤ " + U('that wishes') + " to sell its appliances on the French market will need to label its products according to the index. If the index proves successful, we may well see more nations around the world following France's innovative lead.")))
I.append(M('4과 ❹❺', '위 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', '', list(C), 2,
 "enable + O + to-V → making ✘ to make ⭕",
 ['✔ 명사 a bill을 꾸미는 현재분사(요구하는 법안) + that절 동사원형 include', '✔ 대조 접속사 whereas', '✘ to make', '✔ with + 명사 + -ing(goods가 끝나게 되는 능동)', '✔ 선행사 any company(단수) → wishes'],
 "enable / allow / encourage + O + to-V"))
I.append(M('4과 ❹❺', '위 글을 읽고 답할 수 <u>없는</u> 질문은?', '',
 ['Which products must carry the repairability index in France?', 'What factors does the index take into account?', 'What does a high number on a green label mean?',
  'What must foreign companies do to sell appliances in France?', 'How many countries have already adopted the index?'], 4,
 "다른 나라들이 따라올 것을 '기대'할 뿐, 이미 몇 나라가 도입했는지는 나오지 않아요.",
 ['✔ 스마트폰·노트북·세탁기·TV·잔디 깎는 기계', '✔ 수리 정보·분해 용이성·부품 가격', '✔ 수리하기 쉬움', '✔ 지수에 따라 라벨 표시', '✘ 답할 수 없음'],
 "may well see ~ following = 앞으로의 기대 ≠ 이미 일어난 일"))
I.append(M('4과 ❹❺', '위 글의 빈칸에 들어갈 말로 가장 적절한 것은?', '',
 ['remain limited to French manufacturers', "extend well beyond France's borders", 'raise the prices of spare parts worldwide',
  'discourage companies from entering the French market', 'be replaced by a simpler labeling system'], 1,
 "세계 경제 → 프랑스에 팔려는 모든 회사가 라벨 표시 → 영향이 프랑스 밖으로 퍼짐",
 ['✘ 반대', '✔ 원문 spread far beyond France', '✘ 가격 이야기 없음', '✘ 진출을 막는다는 말 없음', '✘ 다른 제도로 바뀐다는 말 없음'],
 "빈칸 뒤 근거(global economy · any company)가 '확산'을 말해요"))
# ───── 4. 4과 ❷ 어법 ─────
I.append(M('4과 ❷', '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', BOX(P(
 "What exactly does the term e-waste mean? It refers to electronic devices and electrical appliances that ① " + U('have discarded') + ". Because of the toxic materials ② " + U('contained') + " in these products, such as lead, e-waste poses a serious threat to health and the environment. To make matters worse, the amount of e-waste produced each year is rising at an alarming rate. In 2021, a total of 57.4 million metric tons of e-waste was generated worldwide, a 37% increase from 2014, the year ③ " + U('when') + " data about e-waste were first gathered. Experts forecast that by 2030, the annual amount of e-waste ④ " + U('will have doubled') + " in just 16 years. For this reason, various efforts are being made to address the problem, most of ⑤ " + U('which') + " focus on making products easier to repair.")),
 list(C), 0,
 "기기들이 '버려진' 것 → 수동 have been discarded ⭕ (have discarded ✘)",
 ['✘ have been discarded', '✔ 물질이 '"'"'포함된'"'"' 수동 과거분사', '✔ 선행사 the year + 관계부사 when', '✔ by 2030(미래 기준) → 미래완료', '✔ most of + which(efforts)'],
 "주어(devices)가 동작을 '받는' 쪽이면 be + p.p."))
# ───── 5. 3과 ❸ 네모 ─────
I.append(M('3과 ❸', '(A), (B), (C)의 각 네모 안에서 문맥에 맞는 낱말로 가장 적절한 것은?', BOX(P(
 "On the day of the vote, each possible event was (A) [ <b>assigned</b> / <b>deprived of</b> ] a letter: A represented the art show, the letter B (B) [ <b>indicated</b> / <b>concealed</b> ] the bake sale, and C stood for the charity concert. Each of the 20 council members was handed a voting slip and told to write down the options in order of (C) [ <b>preference</b> / <b>arrival</b> ]. For example, a member whose first choice was the charity concert, followed by the bake sale and then the art show, would write CBA. After all the members had voted, the slips were counted.")),
 ['deprived of – indicated – preference', 'assigned – concealed – arrival', 'assigned – indicated – arrival', 'assigned – indicated – preference', 'deprived of – concealed – preference'], 3,
 "(A) 행사마다 글자를 '부여받음' (B) B는 빵 바자회를 '나타냄' (C) 1지망·2지망… '선호' 순서대로",
 ['✘ (A) deprived of(빼앗긴)', '✘ (B)(C) 반대', '✘ (C) arrival(도착) 순서 아님', '✔ assigned – indicated – preference', '✘ (A)(B) 반대'],
 "indicate = signify ↔ hide·conceal (어휘 프린트)"))
# ───── 6. 4과 ❻ 요약 ─────
I.append(M('4과 ❻', '다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "Given the proper tools and materials plus some helpful advice, consumers can fix a great deal of the damage that happens to electronic products themselves. This idea gave rise to Repair Cafés — free meeting spaces where people gather to repair their broken devices with the help of volunteer experts who provide technical advice and teach repair skills. The first café opened in Amsterdam in 2009 and was so successful that the concept quickly spread to neighboring countries and, before long, to more than 30 countries worldwide. In addition to keeping broken items out of the e-waste stream, the cafés encourage people to share their valuable know-how about repairing and maintaining electronics, and they keep attracting more volunteers. By providing places to learn, Repair Cafés help people maintain their devices and extend their lifespans, nurturing a sustainable outlook that could benefit our future enormously.")) +
 BOX("→ Repair Cafés, staffed by (A) ________ experts, help people repair their own devices and share repair skills, thereby (B) ________ the lifespan of electronics and reducing e-waste."),
 ['paid – prolonging', 'unpaid – prolonging', 'unpaid – shortening', 'foreign – shortening', 'paid – limiting'], 1,
 "자원봉사(volunteer) 전문가 → '무보수의' / 기기 수명을 '늘림'(extend their lifespans)",
 ['✘ (A) 돈을 받는 전문가 아님', '✔ unpaid = volunteer · prolong = extend', '✘ (B) 반대', '✘ 둘 다 아님', '✘ 둘 다 반대'],
 "volunteer → unpaid · extend → prolong 바꿔 말하기"))
# ───── 7. 3과 ❻ 순서 ─────
I.append(M('3과 ❻', '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?',
 BOX("Finally, the student council counted the votes using the Condorcet method, which compares voters' preferences between every possible pair of options.") + BOX(P(
 "(A) Since the art show was favored over both of the other options, it would be declared the winner. However, apart from being complicated, this method sometimes fails to produce a winner at all, especially when there are many options.",
 "(B) In other words, 11 members ranked A above B by voting ABC, ACB, or CAB, while the other 9 ranked B above A. Interestingly, B beat C and A beat C by the same margin of 11 to 9.",
 "(C) In this case, there were three pairs to examine: A vs. B, B vs. C, and A vs. C. The council found that its members favored A over B by a count of 11 to 9.")),
 STD, 4,
 "콩도르세 방식 → (C) 비교할 세 쌍 + A가 B를 11:9로 → (B) 다시 말해(In other words) 11명이… / B>C, A>C도 → (A) A가 둘 다 이겨서 승자 + 약점",
 ['✘', '✘ In other words가 가리킬 결과가 없음', '✘', '✘ (A)의 '"'"'둘 다 이김'"'"'은 (B)의 A>C 뒤', '✔ (C) – (B) – (A)'],
 "In other words(앞 내용 풀어 말하기) · both of the other options(모든 비교가 끝난 뒤)"))
# ───── 8. 10월 20 → 빈칸 ─────
I.append(M('10월 모고 20', '다음 빈칸에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "Life is filled with possibilities. If, like gardeners, we create a suitable environment and let children grow at their own pace, they will explore the world on their own, building curiosity, creativity, and independence; such children love life, dare to take on challenges, and take initiative. If, however, we act like carpenters, forever trying to carve children into our ideal image, they will slowly lose their autonomy and become used to following orders. As they grow up, these children readily lose their sense of direction, because they have grown used to ____________________. As parents, our role should be that of gardeners, offering sunlight, rain, and fertile soil so that children can grow naturally, not that of carpenters shaping a \"perfect\" piece according to our will.")),
 ['making difficult choices without any adult help', 'exploring the world at their own pace', 'having their lives arranged for them rather than choosing their own path',
  'challenging the instructions of their parents', 'growing in an environment full of sunlight and rain'], 2,
 "목수형 부모 밑에서 자란 아이 → 남의 지시에 익숙 → 스스로 길을 고르지 않고 '정해 주는 대로' 사는 데 익숙",
 ['✘ 정원사형 아이의 모습', '✘ 정원사형', '✔ 원문 being arranged for, rather than actively choosing their path', '✘ 지시를 따르는 데 익숙', '✘ 정원사형 환경'],
 "빈칸이 목수형(carpenters) 쪽 설명인지 정원사형 쪽인지 먼저 구분"))
# ───── 9. 10월 21 → 요약 ─────
I.append(M('10월 모고 21', '다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "Consider how the rate of interest shapes people's perception of time, and you will see how borrowing and lending alter a person's outlook. If you lend money at 10 percent a year for five years, that rate reflects two costs: the risk that you may never be repaid and the opportunity cost of being unable to spend the money yourself. A longer loan means a greater chance of not being paid back, because repayment lies further in an inherently unpredictable future, as well as a longer wait before you can use your money. To make lending worthwhile, then, money must carry a price — a cost for the borrower and income for the lender — and this price accounts for the value of time.")) +
 BOX("→ Interest exists because lending involves (A) ________ about the future and the (B) ________ of waiting, so it puts a price on time."),
 ['uncertainty – cost', 'certainty – cost', 'uncertainty – pleasure', 'confidence – benefit', 'certainty – reward'], 0,
 "미래는 예측할 수 없음(돌려받을지 모름) → '불확실성' / 그동안 돈을 못 씀 → 기다림의 '비용'(기회비용)",
 ['✔ uncertainty = unpredictable future · cost = opportunity cost', '✘ (A) certainty 반대', '✘ (B) 기다림이 즐거움?', '✘ 둘 다 반대', '✘ 둘 다 반대'],
 "unknowable → unpredictable → uncertainty 로 계속 바뀌어 나와요"))
# ───── 10. 10월 22 → 무관한 문장 ─────
I.append(M('10월 모고 22', '다음 글에서 전체 흐름과 관계 <u>없는</u> 문장은?', BOX(P(
 "Social and environmental responsibility has become an increasingly important ethical issue for content creators. ① As global awareness of social, environmental, and sustainability problems grows, many creators are being asked to consider the wider impact of their work. ② This includes covering topics such as climate change, social justice, and ethical consumerism in their content. ③ Because creators have a platform that can shape their audience's attitudes and behaviors, they have a duty to use it for positive change. ④ Most viewers, however, prefer short videos that can be watched in less than a minute. ⑤ Ethical creators thus not only promote their products or services but also think about the values they support, making sure their content is in line with their principles.")),
 list(C), 3,
 "제작자의 사회·환경적 책임 → ④ 짧은 영상 선호는 흐름 밖",
 ['✔ 흐름 안', '✔ 흐름 안', '✔ 흐름 안', '✘ 관계없는 문장', '✔ 결론'],
 "however가 있어도 주제(책임)와 상관없으면 무관한 문장"))
# ───── 11. 10월 24 → 순서 ─────
I.append(M('10월 모고 24', '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?',
 BOX("Consistent as he may be, some of Aristotle's ideas strike us today as strange.") + BOX(P(
 "(A) His idea of human flourishing, therefore, would hardly be as inclusive as we would like today. It is best taken as a sign of how the privileged elite of ancient Greece understood right and good — admirable in many ways, yet deeply flawed.",
 "(B) That claim seems oddly self-serving. We should remember that every great thinker belongs to her own time and speaks to a particular audience, and Aristotle is no exception.",
 "(C) He saw no problem in justifying slavery, and in his time philosophers held positions of great privilege and influence. Because they contemplated the highest human good, they were thought to deserve all the best things in life.")),
 STD, 4,
 "이상한 생각 → (C) 노예제 정당화 + 철학자는 최고를 누릴 자격 → (B) 그 주장(That claim)은 자기 잇속 · 사상가도 자기 시대 사람 → (A) 그러므로(therefore) 오늘날만큼 포용적이지 않음",
 ['✘', '✘', '✘', '✘ That claim(B)이 가리킬 주장이 앞에 없음', '✔ (C) – (B) – (A)'],
 "That claim ← (C)의 deserve all the best things / therefore ← (B)의 '시대의 한계'"))
# ───── 12. 10월 29 → 제목 ─────
I.append(M('10월 모고 29', '다음 글의 제목으로 가장 적절한 것은?', BOX(P(
 "Picture survival as a race with a hurdle to jump each year. The earliest hurdles were once extremely high, and many fell before clearing the first few. Demographically, humanity lived near a state of nature, which wastes life on a vast scale: only a handful of a fig's many seeds ever become trees, and close to a quarter of wild baboons die before their first birthday — normal for primates. Human infant mortality in pre-modern agricultural societies was comparable to, and sometimes worse than, that of apes, and among our hunter-gatherer ancestors a quarter never reached age one while another quarter died before reproducing, almost everywhere until the nineteenth century. Had it been otherwise, the huge recent boom in human population would have come much earlier.")),
 ['Hurdles as a Training Method for Early Athletes', 'How Farming Ended Infant Deaths Long Ago', 'The High Hurdles of Early Life in Human History',
  'Why Baboons Outlive Most Other Primates', 'The Fig Tree: A Symbol of Endless Growth'], 2,
 "생존 = 해마다 넘는 허들 → 옛날엔 초반 허들(영아기)이 너무 높아 많이 죽음",
 ['✘ 실제 육상 아님', '✘ 농경 사회도 영아 사망률 높음', '✔ 초기 생애의 높은 허들', '✘ 개코원숭이 1/4이 첫해에 죽음', '✘ 무화과는 낭비의 예'],
 "비유(허들)와 내용(영아 사망)을 함께 담은 제목"))
# ───── 13. 10월 30 → 주제 ─────
I.append(M('10월 모고 30', '다음 글의 주제로 가장 적절한 것은?', BOX(P(
 "Eva McMahan, a speech communication professor, found in her study that nonverbal signals carry more weight than words — an effect that was especially strong when adults received mixed messages, in which what was said did not agree with what was shown. Attempts to manipulate others with words alone are therefore likely to fail if body language contradicts the spoken message, because people trust nonverbal cues more than verbal ones. When someone says they enjoy your company while avoiding eye contact and forcing a smile, you are unlikely to take their words at face value; likewise, a colleague who, with a sour expression, claims to have been glad to handle your workload during your sick leave will hardly convince you.")),
 ['the greater credibility of nonverbal cues over words', 'how to hide one\'s true feelings at work', 'the importance of choosing polite words',
  'why smiling makes people more trustworthy', 'ways to reduce conflicts with colleagues'], 0,
 "말과 몸짓이 엇갈리면 사람들은 몸짓(비언어)을 더 믿는다",
 ['✔ credibility(믿을 만함) = trust', '✘ 감정 숨기는 법 아님', '✘ 말보다 몸짓', '✘ 억지 미소는 오히려 의심을 삼', '✘ 갈등 줄이는 법 아님'],
 "원문 dominance of nonverbal signals → greater credibility of nonverbal cues"))
# ───── 14. 10월 32 → 어휘 ─────
I.append(M('10월 모고 32', '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', BOX(P(
 "If we view mass culture as a force that ① " + U('erodes') + " the cultural ties binding people to their traditions, it also weakens intermediary institutions such as the family or the school, ② " + U('diminishing') + " their role and encroaching on them. Courts, for example, are traditional institutions that are ③ " + U('vital') + " to the normal and harmonious functioning of collective life. However, when people use social networks to pressure judicial decisions in certain mediated and politicized cases, the practice becomes popular and turns into a habitual form of culture — something ④ " + U('beneficial') + ". Justice must not be delivered in the public square, which today has become a virtual space: social networks. In a democratic state of law, the proper place to judge is the court, and justice must be ⑤ " + U('immune') + " to popular pressure.")),
 list(C), 3,
 "However 뒤: 소셜 미디어로 재판에 압력을 넣는 문화는 '해로운'(harmful) 것 → beneficial(이로운)은 반대",
 ['erodes = weakens ✔', 'diminishing = reducing ✔', 'vital = important ✔', 'beneficial ✘ → harmful', 'immune(영향받지 않는) ✔'],
 "필자의 주장(must not ~)과 반대 방향의 평가어가 함정"))
# ───── 15. 10월 34 → 어법 ─────
I.append(M('10월 모고 34', '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', BOX(P(
 "Social media has changed business, politics, and friendships, ① " + U('making') + " \"going viral\" a household term. The global financial industry links every bank and countless households across the world, leaving us vulnerable to human errors ② " + U('occurring') + " on the other side of the planet. According to Columbia University professor Rita McGrath, most institutions used to be separate and were thus buffered from the effects of errors outside ③ " + U('their') + " walls, but that is no longer the case. As the cost of computing power has fallen, the digitization of huge amounts of information ④ " + U('has kept') + " growing, and smart systems that communicate autonomously have created countless potential breakdowns. Such mutual dependence provides fertile soil for complex failures. Information technology creates new vulnerabilities because interconnectedness ⑤ " + U('spreading') + " the impact of small failures.")),
 list(C), 4,
 "because 뒤 절에 동사가 없음 → interconnectedness(단수) + spreads ⭕",
 ['✔ 분사구문(결과) making', '✔ errors가 일어나는(능동) occurring', '✔ institutions를 받는 their', '✔ 주어 the digitization(단수) → has kept', '✘ spreads (절의 동사 자리)'],
 "접속사(because) 뒤에는 주어 + 동사 — -ing만으로는 동사가 될 수 없음"))
# ───── 16. 10월 36 → 요지 ─────
I.append(M('10월 모고 36', '다음 글의 요지로 가장 적절한 것은?', BOX(P(
 "One plain truth designers must accept to build more effective products and experiences is that they are not the user. Being so close to what they create, designers cannot judge it objectively or predict how users will engage with it. The finest user interfaces are those refined by watching real users and how they interact with them. How, then, can designers make their work more effective? A remarkably powerful way is usability testing, which asks participants to carry out realistic tasks in order to reveal flaws in a design, spot existing opportunities, and learn about users' behaviors and preferences. This approach shows how well a design will work once real users have it in their hands, and designers can then refine their work through later revisions based on what representative users reveal.")),
 ['디자이너는 자신의 직관을 가장 믿어야 한다.', '실제 사용자를 관찰하는 사용성 테스트로 디자인을 개선해야 한다.', '좋은 디자인은 단순하고 아름다워야 한다.',
  '사용자의 의견보다 전문가의 평가가 더 정확하다.', '디자인 수정은 출시 후에 하는 것이 효율적이다.'], 1,
 "디자이너는 사용자가 아니다 → 실제 사용자 관찰(사용성 테스트)로 개선",
 ['✘ 너무 가까워서 객관적으로 못 봄', '✔', '✘ 단순·아름다움 이야기 없음', '✘ 대표 사용자의 결과로 수정', '✘ 출시 후 이야기 없음'],
 "we are not the user → 자기 직관 ✘, 사용자 관찰 ⭕"))
# ───── 17. 10월 38 → 삽입 ─────
I.append(M('10월 모고 38', '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?', BOX(
 "The water used to cool a giant power plant generator, for instance, does not need to be as clean as the water you drink from your kitchen tap.") + BOX(P(
 "When we call water \"clean,\" we mean more than that it looks like a glass of water. ( ① ) Water quality is about meeting a particular set of criteria, or \"benchmarks,\" that tell us exactly how much physical, chemical, or biological material the water may contain. ( ② ) These rules ensure that the water is safe for whatever we want to do with it, whether that is drinking it at home, watering crops on a farm, or running it through an enormous industrial boiler. ( ③ ) We cannot apply the same \"one size fits all\" rule to everyone, because we use water for such a wide range of purposes. ( ④ ) This is why organizations set different \"safety limits\" for water depending on how it will be used. ( ⑤ )")),
 list(C), 3,
 "'하나의 기준을 모두에게 쓸 수 없다' → 예(for instance): 발전기 냉각수는 수돗물만큼 깨끗할 필요 없음 → 그래서(This is why) 다른 안전 기준",
 ['✘', '✘', '✘ 아직 one size fits all이 안 나옴', '✔', '✘ This is why 결론 뒤는 어색'],
 "for instance는 바로 앞 주장의 예 — 어떤 주장을 뒷받침하는지 찾기"))
# ───── 18. 10월 40 → 빈칸 ─────
I.append(M('10월 모고 40', '다음 빈칸에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "Dolphins have evolved brain regions specialized for echolocation, which let them process sound information faster and more economically. A key adaptation lies in their auditory pathway: signals from the ears travel quickly to the auditory cortex, the part of the brain that processes sound. Unlike that of many mammals, the dolphin's auditory cortex is highly specialized, with distinct areas devoted to different aspects of echolocation signals — some may analyze the timing of echoes, while others handle their frequency or intensity. Just as workers on a factory assembly line each take charge of a different task, ____________________. This reduces the cognitive load of echolocation and enables dolphins to react swiftly to changes around them.")),
 ['these areas share the work and handle echo information all at once', 'a single region processes every echo one after another', 'dolphins rely on their eyes more than on their ears',
  'the ears analyze echoes before the brain receives them', 'dolphins must rest after every act of echolocation'], 0,
 "조립 라인처럼 영역마다 맡은 일 → 일을 나눠 '동시에'(병렬) 처리 → 인지 부담 감소",
 ['✔ 원문 process echo information in parallel, rather than sequentially', '✘ 순차 처리 = 반대', '✘ 시각 이야기 없음', '✘ 분석은 청각 피질(뇌)에서', '✘ 휴식 이야기 없음'],
 "Just as A, B — A(조립 라인)와 같은 구조가 B"))
# ───── 19. 10월 41~42 → 함축 ─────
I.append(M('10월 모고 41~42', "밑줄 친 <u>'Idle time is the devil's workshop'</u>이 다음 글에서 의미하는 바로 가장 적절한 것은?", BOX(P(
 "We need to recognize that boredom, if left unaddressed, can breed harmful emotions such as depression, despair, and irritation. If we think fun activities are the only route to happiness, we grow dependent on them, and negative thoughts and feelings arise. The old saying " + U("'Idle time is the devil's workshop'") + " warns us of this danger. The remedy is to treat such time not as idle, wasted, or boring, but as an ideal moment for self-improvement, self-discovery, and positive reflection. After all, boredom never arises in the face of danger; it is a luxury that appears only in safe and inactive situations, giving us a chance to appreciate and understand our surroundings. It is therefore essential to use idle moments for deep self-reflection — to listen, observe, and appreciate before speaking.")),
 ['People who work too hard tend to make more mistakes.', 'Having free time is a privilege that only the rich enjoy.', 'Empty time without purpose can lead people into harmful thoughts and actions.',
  'Boredom is a sign that someone is in a dangerous situation.', 'Rest is the most effective way to boost creativity.'], 2,
 "할 일 없는 시간은 악마의 작업장 → 목적 없이 비어 있는 시간에 해로운 생각·행동이 끼어든다",
 ['✘ 과로 이야기 아님', '✘ 사치(luxury)는 안전할 때라는 뜻', '✔ 원문 those with too much time may fill that time with troubling thoughts and behavior', '✘ 위험할 때는 지루함이 없음', '✘ 창의성 이야기 없음'],
 "앞 문장(부정적 생각이 생김)과 이 '위험(this danger)'을 연결"))
# ───── [20, 논술형 1] 3과 ❹❺ ─────
I.append(G('[20, 논술형 1] 다음 글을 읽고 물음에 답하시오.', P(
 "The FPTP method is the simplest of the three: voters choose among several options, and whichever wins the most first-preference votes is the winner, while second and third preferences are ignored entirely. Under this method, the charity concert won with 8 first-preference votes, compared with 7 for the bake sale and 5 for the art show. However, the concert was the top choice of only 40% of the members, which shows that an option can win without majority support.",
 "Next, the council examined the votes using the AV method. Because no option had won more than 50% of the first-preference votes, a second round was needed. The art show, which had the fewest first-preference votes, was eliminated, and its five votes were redistributed according to second preferences: four went to the bake sale and one to the charity concert. The bake sale thus won by 11 votes to 9. In short, the result depended on the method: ______________________________.")))
I.append(M('3과 ❹❺', '위 글의 내용과 일치하지 <u>않는</u> 것은?', '',
 ['Under the FPTP method, the bake sale came second in first-preference votes.', 'More than half of the members chose the charity concert as their first preference.',
  'A second round of counting was required under the AV method.', "Most of the art show's votes moved to the bake sale in the second round.", 'The bake sale won under the AV method by a margin of two votes.'], 1,
 "자선 콘서트를 1지망으로 고른 건 40%(20명 중 8명) — 절반을 넘지 못했어요.",
 ['✔ 7표로 2위', '✘ 40% < 50%', '✔ 50% 넘은 선택지가 없어서', '✔ 5표 중 4표', '✔ 11 대 9'],
 "숫자 선지: 8/20 = 40% · 4+1 · 11:9를 꼭 계산"))
I.append(W('3과 ❹❺', '위 글의 빈칸에 들어갈 말을 아래 조건에 맞게 영작하시오.',
 BOX('[만약 학생회가 FPTP 방식만 사용했더라면, 자선 콘서트가 선택되었을 것이다]'),
 '조건1. 위 우리말을 참고하여 정확하게 영작할 것.<br>조건2. [보기]의 단어를 모두 이용할 것.<br>조건3. 필요시 단어를 문맥 및 어법에 맞게 변형하거나 추가할 것.<br>조건4. 가정법을 사용하고, If를 생략한 문장으로 쓸 것.<br>[보기] council / use / only / FPTP method / charity concert / choose',
 [('', 5, ['had the council used only the FPTP method, the charity concert would have been chosen', 'had the student council used only the FPTP method, the charity concert would have been chosen',
           'had the council only used the FPTP method, the charity concert would have been chosen'], [], True)],
 'had the council used only the FPTP method, the charity concert would have been chosen',
 "핵심 ▶ 과거 사실의 반대 → 가정법 과거완료 If + 주어 + had p.p., 주어 + would have p.p.\n· If 생략 → Had + 주어 + p.p.: had the council used only the FPTP method\n· 콘서트가 '선택되는' 수동 → would have been chosen\n포인트 ▶ Had + 주어 + p.p. ~, would have (been) p.p."))
# ───── 논술형 2. 10월 35 → 어법 4문장 고쳐 쓰기 ─────
I.append(W('10월 모고 35', '다음 글을 읽고, 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "Scientific developments and medical technologies have brought enormous progress in treating and preventing infectious diseases. (A) " + U('The discovery of penicillin in 1928 by Alexander Fleming, for that he later received the Nobel Prize, was one of the biggest breakthroughs in this battle.') + " (B) " + U('Around 1796, Edward Jenner discovered that humans were protected against the deadly smallpox virus after exposing to the cowpox virus.') + " (C) " + U('Vaccines developed in laboratories have contributed enormously to the reduction of disease burdens and have even led to the eliminate of poxvirus.') + " (D) " + U('For other infectious diseases, control and hygiene measures have reduced their burden, while for others, treatments have turned viral diseases that was deadly into chronic manageable diseases.'))),
 '조건1. 밑줄 친 각 문장의 어법상 오류인 부분 한 개를 찾아 고쳐 쓸 것.<br>조건2. 어법상 오류 부분을 수정하여 문장 전체를 다시 작성할 것.',
 [('(A)', 1, ['The discovery of penicillin in 1928 by Alexander Fleming, for which he later received the Nobel Prize, was one of the biggest breakthroughs in this battle.'], [], True),
  ('(B)', 1, ['Around 1796, Edward Jenner discovered that humans were protected against the deadly smallpox virus after exposure to the cowpox virus.',
              'Around 1796, Edward Jenner discovered that humans were protected against the deadly smallpox virus after being exposed to the cowpox virus.'], [], True),
  ('(C)', 1, ['Vaccines developed in laboratories have contributed enormously to the reduction of disease burdens and have even led to the elimination of poxvirus.'], [], True),
  ('(D)', 1, ['For other infectious diseases, control and hygiene measures have reduced their burden, while for others, treatments have turned viral diseases that were deadly into chronic manageable diseases.'], [], True)],
 '(A) for that → for which (B) exposing → exposure (또는 being exposed) (C) eliminate → elimination (D) was → were',
 "핵심 ▶ (A) 전치사 + that ✘ → for which\n(B) 사람이 '노출되는' 것 → after exposure to / after being exposed to\n(C) 관사 the 뒤 → 명사 elimination\n(D) 선행사 viral diseases(복수) → were\n포인트 ▶ 전치사 뒤 관계대명사는 which/whom만"))
# ───── 논술형 3. 10월 37 → 첫 글자 요약어 ─────
I.append(W('10월 모고 37', '다음 글을 아래와 같이 요약하고자 한다. 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "Reappraisal, or changing how one thinks about an emotional situation, may be an especially effective way to regulate emotions because it changes them at their root. Consider a divorce. Though often an adverse event, it can be interpreted in different ways: as an overwhelming loss that will mark one's family for life, or as something painful that might nonetheless lead to positive outcomes in the long run, such as improved relationships. These different interpretations produce different emotions. The first may bring intense sadness and anger; the second may bring sadness and anger at lower levels, along with positive emotions such as hope, strength, or gratitude. Repeated over time, such short-term effects of reappraisal may build up and shape people's psychological health, making reappraisal a key to resilience.")) +
 BOX("By (A) " + first('interpreting') + " an adverse event in a more hopeful way, people can (B) " + first('change') + " their emotions at the root, and when this is (C) " + first('repeated') + " over time, its effects (D) " + first('accumulate') + " and strengthen their (E) " + first('resilience') + "."),
 '조건1. 요약문 (A)~(E)에 들어갈 말로 가장 적절한 것을 주어진 철자로 시작하여 쓰시오. (밑줄 수 = 나머지 글자 수)<br>조건2. 한 단어로만 쓰시오.',
 [('(A)', 1, ['interpreting'], [], False), ('(B)', 1, ['change'], [], False), ('(C)', 1, ['repeated'], [], False), ('(D)', 1, ['accumulate'], [], False), ('(E)', 1, ['resilience'], [], False)],
 '(A) interpreting (B) change (C) repeated (D) accumulate (E) resilience',
 "핵심 ▶ (A) by + 동명사 interpreting (can be interpreted) (B) can + 동사원형 change (changes them at their root) (C) be repeated (D) build up = accumulate(쌓이다) (E) a key to resilience\n포인트 ▶ 본문의 build up이 요약문에선 accumulate로 — 바꿔 말하기 첫 글자"))
# ───── 논술형 4. 10월 33 → 요약 빈칸(본문 단어 변형) ─────
I.append(W('10월 모고 33', '다음 글을 아래와 같이 요약하고자 한다. 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "Today, human development is increasingly seen as an ongoing, flexible, and evolving process rather than a fixed set of stages. Central to this view is plasticity, the human capacity to change, adapt, and reorganize cognitive, emotional, and behavioral patterns in response to life experiences, environmental demands, and biological changes. It highlights that people are not merely passive recipients of development but active agents capable of growth throughout life. Earlier theories held that development occurred mainly in childhood, viewing adulthood as stable and old age as a period of decline, but plasticity challenges this rigid outlook by emphasizing that development continues across the entire lifespan. Although the extent of change may vary at different stages, every phase of life allows room for adaptation.")) +
 BOX("Unlike earlier views that saw development as (A) ________ and limited mainly to childhood, the concept of plasticity shows that people are active (B) ________ who can (C) ________ to new demands at every stage, since development (D) ________ across the entire lifespan, though its (E) ________ may vary."),
 '조건1. 요약문에 들어갈 어휘를 본문에서 찾아 쓸 것.<br>조건2. 빈칸 단어는 각기 다른 단어로 쓸 것.<br>조건3. 필요시 문맥 및 어법에 맞게 변형할 것(품사·시제·단복수 변형 포함). (※칸당 한 단어)',
 [('(A)', 1, ['fixed', 'rigid'], [], False), ('(B)', 1, ['agents'], [], False), ('(C)', 1, ['adapt'], [], False), ('(D)', 1, ['continues'], [], False), ('(E)', 1, ['extent'], [], False)],
 '(A) fixed (또는 rigid) (B) agents (C) adapt (D) continues (E) extent',
 "핵심 ▶ (A) a fixed set of stages / this rigid outlook (B) active agents (복수 — people) (C) can + 동사원형 adapt (adaptation → adapt) (D) 주어 development(단수) → continues (E) the extent of change\n포인트 ▶ 단·복수(agents)와 동사 수 일치(continues)까지"))
# ───── 논술형 5. 4과 ❻ → 배열 영작 ─────
I.append(W('4과 ❻', '다음 글을 읽고, 리페어 카페의 역할을 정리한 아래 문장의 빈칸을 조건에 맞게 완성하시오.', BOX(P(
 "Repair Cafés are free gathering places where people can fix their broken devices with help from volunteer experts. Since the first café opened in Amsterdam in 2009, the idea has spread to more than 30 countries, and more and more people are signing up to volunteer. By offering spaces for learning, the cafés help individuals maintain their devices and foster a sustainable outlook.")) +
 BOX('Repair Cafés ______________________________ about the repair of electronics.'),
 '조건1. 아래 [보기]에 주어진 단어 및 어구들을 모두 한 번씩만 사용할 것. (단어 추가 불가)<br>조건2. 문맥과 어법에 맞게 [보기]에 주어진 단어 중 4개의 형태를 반드시 변형할 것.<br>[보기] not only / prevent / damage / item / from / become / e-waste / but also / encourage / people / to / share / their / skill',
 [('', 6, ['not only prevent damaged items from becoming e-waste but also encourage people to share their skills'], [], True)],
 'not only prevent damaged items from becoming e-waste but also encourage people to share their skills',
 "핵심 ▶ 본문(교과서): Along with preventing damaged items from becoming e-waste, these cafés also encourage people to share their invaluable skills and knowledge about ~\n· prevent A from -ing · encourage + O + to-V · 주어 Repair Cafés(복수) → prevent / encourage 원형\n· 변형 4개: damaged, items, becoming, skills\n포인트 ▶ not only A but also B 병렬(동사 원형끼리)"))
check(I, KEY)

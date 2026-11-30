# 실전 4회 — 정답 ③⑤②⑤②①④③①⑤③④①⑤②①④③④②
from xcommon import *
KEY = '③⑤②⑤②①④③①⑤③④①⑤②①④③④②'
I = []
# ───────── [1~3] 4과 ❻❼ (수리 카페 · 지속 가능한 세상) ─────────
I.append(G('[1~3] 다음 글을 읽고 물음에 답하시오.', P(
 "When consumers are given the right tools and materials, along with some helpful advice, they can repair much of the damage that occurs to electronic products by themselves. That is why Repair Cafés were started. They are free meeting places where people can gather together and fix their broken devices. The cafés are staffed by volunteer experts who can give technical advice and teach people how to fix things. The first Repair Café was opened in the Netherlands in the city of Amsterdam in 2009. It was such a success that the idea soon spread to ① " + U('adjacent') + " countries. Before long, there were Repair Cafés in over 30 countries around the world. Along with preventing damaged items from becoming e-waste, these cafés also encourage people to share their ② " + U('priceless') + " skills and knowledge about the repair and maintenance of electronics. They continue to grow in popularity, with more and more people signing up to volunteer. By providing spaces where people can learn, Repair Cafés enable individuals to maintain their devices and ③ " + U('curtail') + " their life spans. Furthermore, they ④ " + U('nurture') + " a sustainable ⑤ " + U('outlook') + " that can have a huge positive impact on our future.",
 "Do you remember Liz, the girl who dropped her laptop? Imagine she lived in a world where repairing damaged devices and appliances was simply part of everyday life. If that were the case, her options wouldn't be restricted to paying for expensive repairs or throwing away her laptop and buying a new one. She would be able to order the necessary parts online and replace them herself. Alternatively, she could bring her damaged device to the nearest Repair Café to get advice on how to fix it. Repairing it probably wouldn't be very hard, as she likely would have purchased a laptop with a high repairability score. In fact, this sustainable world is a future we can all enjoy if we work toward it together. Even more importantly, it is a future in which ________________________.")))
I.append(M('4과 ❻', '위 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', '', list(C), 2,
 "기기를 관리하게 해 주면 수명은 '늘어나요(extend)'. curtail(줄이다)은 extend의 반의어",
 ['adjacent = neighboring(인접한) ✔', 'priceless = invaluable(매우 귀중한) ✔', 'curtail ✘ → prolong·lengthen·elongate여야 해요', 'nurture = foster(육성하다) ✔', 'outlook = perspective(관점) ✔'],
 "extend = lengthen, prolong, elongate ↔ curtail, condense (4과 어휘 프린트 57번)"))
I.append(M('4과 ❻❼', '위 글의 내용과 일치하지 <u>않는</u> 것끼리 짝지은 것은?',
 BOX(P("ⓐ Repair Cafés are places where people can mend their broken devices without paying.",
       "ⓑ The first Repair Café opened in Amsterdam in 2009.",
       "ⓒ Repair Cafés are run mainly by paid professional technicians.",
       "ⓓ The number of people volunteering at Repair Cafés keeps rising.",
       "ⓔ In the imagined world, Liz could order parts online and replace them herself.",
       "ⓕ In the imagined world, Liz's laptop would probably have a low repairability score.")),
 ['ⓐ, ⓒ', 'ⓑ, ⓕ', 'ⓓ, ⓔ', 'ⓒ, ⓓ', 'ⓒ, ⓕ'], 4,
 "ⓒ 수리 카페는 '자원봉사' 전문가들(volunteer experts)이 운영 ⓕ 수리 점수가 '높은' 노트북을 샀을 것(a high repairability score) → 틀린 것은 ⓒ, ⓕ",
 ['ⓐ는 맞는 내용(free meeting places)', 'ⓑ는 맞는 내용', 'ⓓ·ⓔ 모두 맞는 내용', 'ⓓ는 맞는 내용(more and more people signing up)', 'ⓒ·ⓕ 둘 다 틀린 내용'],
 "volunteer ↔ paid / high ↔ low — 선지에서 한 낱말만 반대로 바꾸는 함정"))
I.append(M('4과 ❼', '위 글의 빈칸에 들어갈 말로 가장 적절한 것은?', '',
 ['every device will be replaced with a new one each year', 'far less e-waste will be produced, leaving the planet cleaner and healthier', 'repair costs will rise along with demand', 'only experts will be allowed to fix electronic devices', 'Repair Cafés will no longer be needed'], 1,
 "원문: people will generate far less e-waste, making our planet a cleaner, healthier place for everyone.",
 ['✘ 오히려 고쳐 쓰는 세상', '✔ produce = generate · leaving the planet cleaner = making our planet a cleaner place', '✘ 수리비 상승 언급 없음', '✘ 누구나 직접 고칠 수 있음', '✘ 근거 없음'],
 "Even more importantly(더 중요하게는) 뒤 = 글 전체의 최종 결론 — e-waste 감소"))
# ───────── 4. 4과 ❶ 어법 ─────────
I.append(M('4과 ❶', '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', BOX(P(
 "On her way to a study group meeting, Liz accidentally dropped her laptop on the street, seriously ① " + U('damaging') + " it. Although it still turns on, the screen is cracked, and some keys are not working. She can have it ② " + U('repaired') + ", but she is hesitating ③ " + U('to do so') + ". Sometimes repairs are expensive, and they often take a long time. Besides, the laptop is about five years old. In this case, getting rid of the old one and purchasing a new one ④ " + U('might seem') + " like a more reasonable option. In reality, however, it may not be the best thing ⑤ " + U('doing') + ".")),
 list(C), 4,
 "명사(the best thing)를 뒤에서 꾸미는 건 to부정사 → doing ✘ to do ⭕",
 ['✔ 분사구문(그리고 심하게 손상시켰다) — Liz가 손상시킨 능동', '✔ have + 목적어 + 과거분사(노트북이 수리되는)', '✔ hesitate + to부정사', '✔ 동명사구 주어 + 조동사 might', '✘ the best thing to do(할 가장 좋은 일)'],
 "사역 have + O + p.p.(사물이 ~되게) / the thing to do(to부정사의 형용사적 용법)"))
# ───────── 5. 3과 ❶ 어휘 ─────────
I.append(M('3과 ❶', '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', BOX(P(
 "We make many personal choices in our lives, from who to have lunch with to what career to ① " + U('seek') + ". However, there are many situations where we must make decisions as a group. Group decision-making is not as simple as our personal choices, as it involves numerous voices with ② " + U('corresponding') + " opinions. Voting is often used to make group decisions more ③ " + U('impartial') + " and more ④ " + U('economical') + ", and various voting methods have been developed over time. The following story ⑤ " + U('demonstrates') + " how these different voting methods work.")),
 list(C), 1,
 "집단 결정이 간단하지 않은 이유 = 수많은 목소리가 '서로 다른(differing)' 의견을 가져서. corresponding(일치하는)은 differ의 반의어",
 ['seek = pursue(추구하다) ✔', 'corresponding ✘ → diverging·varying이어야 해요', 'impartial = fair(공정한) ✔', 'economical = efficient(효율적인) ✔', 'demonstrate = illustrate(보여 주다) ✔'],
 "differ = vary, diverge ↔ match, correspond (3과 어휘 프린트 3번)"))
# ───────── 6. 3과 ❹❺ 내용 불일치 ─────────
I.append(M('3과 ❹❺', '다음 글의 내용과 일치하지 <u>않는</u> 것은?', BOX(P(
 "The FPTP method is the simplest of the three methods. Voters are given several options, and whichever gets the most first-preference votes wins. Neither the second nor third preference matters at all, so they are ignored. (…) According to the results of the FPTP method, the council's choice was to hold a charity concert. However, only 8 out of 20 council members chose the charity concert as their first preference, which equaled 40% of the total votes.",
 "Next, the council members examined the votes using the AV method, and they soon realized that there would be a different result. The AV method can potentially include more than one round of counting. For an option to win in the first round, it needs to get more than 50% of the first-preference votes. As the charity concert only received 40% of the total votes, a second round of counting was required. Option A, the art show, received the fewest first-preference votes, with only 5 council members voting for it. Therefore, option A was eliminated.")),
 ['FPTP 방식에서는 2지망 표도 일부 반영된다.', 'FPTP 방식에 따르면 자선 콘서트가 승자였다.', '자선 콘서트를 1지망으로 고른 사람은 전체의 40%였다.', 'AV 방식에서는 1차 집계에서 과반을 얻지 못하면 집계를 다시 한다.', 'AV 방식에서는 1지망 표를 가장 적게 받은 선택지가 제외된다.'], 0,
 "FPTP 방식은 2·3지망이 전혀 중요하지 않아 무시돼요(Neither the second nor third preference matters at all).",
 ['✘ 불일치: 2지망은 전혀 반영되지 않음', '✔ 일치: the council\'s choice was to hold a charity concert', '✔ 일치: 8 out of 20 = 40%', '✔ 일치: more than 50% 못 얻으면 a second round', '✔ 일치: the fewest → eliminated'],
 "neither A nor B = A도 B도 아니다 → '일부 반영'은 정반대"))
# ───────── 7. 3과 ❻ 삽입 ─────────
I.append(M('3과 ❻', '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?', BOX(
 "Meanwhile, 9 people preferred B to A by voting BAC, BCA, or CBA.") + BOX(P(
 "Finally, the student council counted the votes using the Condorcet method. ( ① ) This method involves comparing the voters' preferences between each possible pair of options. ( ② ) In this case, there were three pairs to consider: A vs. B, B vs. C, and A vs. C. ( ③ ) Through this method, the student council discovered that its members preferred option A to option B by a count of 11 to 9. In other words, 11 people preferred A to B, voting either ABC, ACB, or CAB. ( ④ ) Interestingly, the voters preferred option B to option C by the same count of 11 to 9. ( ⑤ ) They also preferred option A to option C by 11 to 9.")),
 list(C), 3,
 "A 대 B = 11 대 9 → A를 고른 11명(ABC·ACB·CAB) 다음에, Meanwhile(한편) B를 고른 9명(BAC·BCA·CBA)",
 ['✘ 아직 방식 설명 전', '✘ 짝 비교 설명 전', '✘ A 대 B 결과(11 대 9)가 나오기 전', '✔ 11명 → 한편 9명', '✘ B 대 C 이야기 중간 — 주어진 문장은 A 대 B'],
 "Meanwhile = in the meantime(한편) — 앞 문장과 대비되는 짝(11명 ↔ 9명) 바로 뒤"))
# ───────── 8. 10월 21 → 어법 ─────────
I.append(M('10월 모고 21', '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', BOX(P(
 "To see how borrowing and lending changes a person’s worldview, consider what the rate of interest ① " + U('does') + " to people’s perception of time. Imagine you ② " + U('are lending') + " to somebody at an interest rate of 10 percent per year for five years. This rate tells us that the money lent has a cost that reflects the risk of you not ③ " + U('repaying') + " and the opportunity cost of not spending that money yourself. The longer the term of the loan, ④ " + U('the higher') + " the chance you won’t be paid back because it is further into the future — which by definition is unknowable — and the longer you will have to wait before spending the money yourself. In order to make this ⑤ " + U('worthwhile') + " for the lender, money has to have a price — a cost to the borrower and income to the lender.")),
 list(C), 2,
 "빌려준 사람(you)이 돈을 '돌려받지' 못할 위험 → 의미상 주어 you + 수동 동명사 not being repaid",
 ['✔ what이 이끄는 명사절, 주어 the rate(단수) → does', '✔ 진행형(빌려주고 있다)', '✘ repaying → being repaid (돌려받는 수동)', '✔ The 비교급 ~, the 비교급 …', '✔ make + 목적어 + 형용사 보어'],
 "동명사의 의미상 주어(you) + 능동/수동 판단: 갚는 게 아니라 '돌려받는' 것"))
# ───────── 9. 10월 22 → 제목 ─────────
I.append(M('10월 모고 22', '다음 글의 제목으로 가장 적절한 것은?', BOX(P(
 "Social and environmental responsibility has become an increasingly important ethical consideration for content creators. As global awareness of social, environmental, and sustainability issues grows, many content creators are being called upon to consider the broader impact of their work. This includes addressing topics such as climate change, social justice, and ethical consumerism in their content. Content creators have a platform that can influence their audience’s attitudes and behaviors, and they have a responsibility to use that platform for positive change. For example, promoting environmentally sustainable products or supporting causes related to equality and justice can help raise awareness and drive meaningful social impact. Ethical content creators not only focus on promoting their products or services but also consider the values and causes they support.")),
 ["Content Creators' Growing Duty to Society and the Planet", 'How to Earn More as a Content Creator', 'Climate Change: The Most Popular Topic Online', 'Why Audiences Ignore Ethical Messages', 'Advertising Techniques for Sustainable Products'], 0,
 "콘텐츠 제작자에게 사회적·환경적 책임이 점점 중요해짐 → 영향력을 긍정적 변화에 쓸 책임",
 ['✔ growing duty = increasingly important responsibility · society and the planet = social and environmental', '✘ 수입 이야기 없음', '✘ 기후 변화는 다룰 주제의 예일 뿐', '✘ 반대(태도와 행동에 영향을 줌)', '✘ 광고 기법 아님'],
 "원래 요지(22번) 지문 → 제목. 첫 문장(주제문)의 핵심어를 바꿔 쓴 선지"))
# ───────── 10. 10월 23 → 삽입 ─────────
I.append(M('10월 모고 23', '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?', BOX(
 "In practical terms, an octopus can effectively taste what it touches.") + BOX(P(
 "Research on cephalopod neurobiology suggests that an octopus possesses roughly five hundred million neurons. ( ① ) What makes this system unusual is where many of those neurons are located. More than half are distributed throughout the arms rather than concentrated entirely in the central brain. ( ② ) Each arm contains networks of nerve cells capable of controlling complex movements and responding to sensory input locally. ( ③ ) This means that many actions do not require detailed instructions from the brain itself. Instead, the arms function as highly capable extensions of the nervous system that interact with the environment directly. ( ④ ) The suckers lining each arm play an important role in this process. These structures provide strong grip but also detect chemical signals on surfaces they contact. Marine biologists studying octopus behavior have shown that this allows the animal to gather chemical information through touch. ( ⑤ )")),
 list(C), 4,
 "'만지는 것을 맛볼 수 있다'는 '촉각으로 화학 정보를 모은다'를 쉽게 풀어 쓴 말 → 그 문장 바로 뒤(글의 끝)",
 ['✘ 뉴런 수 이야기 뒤', '✘ 뉴런 분포 이야기 뒤', '✘ 팔의 신경망 이야기 뒤', '✘ 빨판(화학 신호 감지)이 나오기 전', '✔ gather chemical information through touch → In practical terms(실제로 말하면) taste what it touches'],
 "In practical terms / In other words 로 시작하는 문장은 '앞 문장을 쉽게 다시 말하기'"))
# ───────── 11. 10월 29 → 요지 ─────────
I.append(M('10월 모고 29', '다음 글의 요지로 가장 적절한 것은?', BOX(P(
 "You might think of survival as a race in which a hurdle has to be jumped every year. The early hurdles were once very high, and many people fell before clearing the first few. Demographically, humankind was living close to a state of nature, and nature is extremely wasteful of life. From only a very small number of figs will even one of many seeds become a fig tree. Almost a quarter of baboons born in the wild die before they are a year old, which is fairly typical for primates. Infant mortality rates for humans in pre-modern agricultural societies were similar to, and sometimes higher than, those of apes. Things were little better for our hunter-gatherer ancestors, a quarter of whom failed to reach their first birthday, while another quarter didn’t live long enough to reproduce.")),
 ['인류는 자연 상태에서 다른 영장류보다 훨씬 잘 살아남았다.', '농경 사회는 수렵 채집 사회보다 영아 사망률이 낮았다.', '과거에는 생존 자체가 매우 어려워 많은 사람이 어린 나이에 죽었다.', '인구 증가는 농업의 발달과 함께 곧바로 시작되었다.', '자연은 생명을 소중히 보존하는 방향으로 작동한다.'], 2,
 "생존 = 해마다 넘는 허들, 옛날엔 허들이 높아 많은 사람이 첫 몇 개도 못 넘음(영아 사망률이 영장류와 비슷하거나 더 높음)",
 ['✘ 유인원과 비슷하거나 더 높았음', '✘ 수렵 채집인도 나을 게 없었음(little better)', '✔ many people fell before clearing the first few', '✘ 인구 급증은 최근에야', '✘ 자연은 생명을 낭비함(wasteful of life)'],
 "원래 어법(29번) 지문 → 요지. 비유(허들)의 뜻을 풀면 요지"))
# ───────── 12. 10월 30 → 요약 ─────────
I.append(M('10월 모고 30', '다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "A study by Eva McMahan, professor of speech communication, confirmed the dominance of nonverbal signals. The phenomenon, however, was especially pronounced when adults found themselves in situations with conflicting messages. Attempts to manipulate another person verbally are therefore likely to fail if the accompanying nonverbal communication does not match the spoken message. This is because people trust nonverbal messages more than verbal ones. When somebody tells you that they enjoy spending time with you, but you notice how they are looking away and are forcing a smile, you are probably less inclined to believe their words.")) +
 BOX("→ People rely more on (A) ________ cues than on words, so spoken messages that are not (B) ________ by matching body language are likely to be doubted."),
 ['verbal – contradicted', 'verbal – supported', 'nonverbal – contradicted', 'nonverbal – supported', 'written – ignored'], 3,
 "사람들은 말보다 비언어 메시지를 더 신뢰 → 비언어가 말과 맞지 않으면(does not match) 말을 믿지 않음",
 ['✘ 둘 다 반대', '✘ (A) 반대', '✘ (B) not contradicted(모순되지 않으면 의심받는다)는 반대', '✔ nonverbal · not supported = does not match', '✘ 글 이야기 아님'],
 "원래 어휘(30번) 지문 → 요약. not + (B)의 이중 부정 구조 조심"))
# ───────── 13. 10월 32 → 어휘 ─────────
I.append(M('10월 모고 32', '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', BOX(P(
 "If we understand mass culture as a weakening factor of the cultural ties that unite people to their traditions, mass culture ① " + U('strengthens') + " the intermediary institutions in society (e.g. the family or the school), ② " + U('diminishing') + " their role and overlapping these institutions. For example, courts are traditional social institutions and ③ " + U('crucial') + " for the normal and harmonious functioning of collective life. However, when people turn to social networks to put pressure on judicial decisions in certain mediated and politicized processes, this practice is popularized and becomes a ④ " + U('habitual') + " form of culture, which is harmful. Justice must not be done in the public square, which today is converted into a virtual dimension, the social networks. In a democratic state of law, the appropriate place to judge and make justice is the court and in a way that is ⑤ " + U('immune') + " to popular pressure.")),
 list(C), 0,
 "대중문화를 '약화시키는 요인'으로 보면 → 중간 기관들을 '약화시킨다(weakens)'. strengthens는 반대 — 바로 뒤 diminishing their role과도 모순",
 ['✘ strengthens → weakens여야 해요', '✔ 역할을 줄이며', '✔ crucial = important (3과 어휘 프린트 significant = crucial, important)', '✔ 습관적인 문화 형태', '✔ 대중의 압력에 영향받지 않는'],
 "같은 문장 안의 단서(weakening factor, diminishing)와 충돌하는 낱말 찾기"))
# ───────── 14. 10월 33 → 주제 ─────────
I.append(M('10월 모고 33', '다음 글의 주제로 가장 적절한 것은?', BOX(P(
 "Human development is now increasingly understood as an ongoing, flexible, and evolving process rather than a fixed sequence of stages. At the core of this perspective lies the concept of plasticity. Plasticity refers to the human capacity to change, adapt, and reorganize cognitive, emotional, and behavioural patterns in response to life experiences, environmental demands, and biological changes. It highlights that individuals are not merely passive recipients of development but active agents capable of growth throughout their lives. In earlier views, development was believed to occur mainly during childhood, with adulthood seen as a period of stability and old age as a phase of decline. The concept of plasticity challenges this rigid outlook by emphasizing that development continues across the entire lifespan.")),
 ['why childhood is the most important stage of development', 'the inevitable decline of abilities in old age', 'biological changes that limit human growth', 'the fixed stages of human development', 'plasticity as the basis for lifelong development'], 4,
 "발달은 고정된 단계가 아니라 평생 이어지는 과정 — 그 핵심이 가소성(변화·적응 능력)",
 ['✘ 예전 관점(발달은 주로 어린 시절)', '✘ 예전 관점(노년 = 쇠퇴)', '✘ 생물학적 변화는 적응의 계기일 뿐', '✘ rather than a fixed sequence — 반대', '✔ plasticity + development continues across the entire lifespan'],
 "원래 빈칸(33번) 지문 → 주제. rather than(~가 아니라) 앞이 필자의 관점"))
# ───────── 15. 10월 34 → 네모 ─────────
I.append(M('10월 모고 34', '(A), (B), (C)의 각 네모 안에서 문맥에 맞는 낱말로 가장 적절한 것은?', BOX(P(
 "Social media has altered business, politics, and friendships, making going viral a household term. The global financial industry links every bank and countless households in every country, making us (A) [ <b>vulnerable</b> / <b>immune</b> ] to human error taking place on the other side of the world. As Columbia University strategy professor Rita McGrath explains, years ago most of our institutions were (B) [ <b>separate</b> / <b>interconnected</b> ] and thereby buffered from the effects of errors outside their walls. That is no longer the case. The digitization of massive amounts of information has continued to grow enormously as the cost of computing power has (C) [ <b>decreased</b> / <b>increased</b> ].")),
 ['vulnerable – interconnected – decreased', 'vulnerable – separate – decreased', 'immune – separate – increased', 'immune – interconnected – decreased', 'vulnerable – separate – increased'], 1,
 "(A) 모든 은행과 가정이 연결 → 먼 곳의 실수에 '취약' (B) 예전엔 '분리되어' 있어서 보호받음 (C) 컴퓨팅 비용이 '줄어들면서' 디지털화가 급증",
 ['✘ (B) interconnected면 보호받지 못함(thereby buffered와 모순)', '✔ vulnerable – separate – decreased', '✘ (A) immune(면역된) — 반대', '✘ (A)(B) 반대', '✘ (C) 비용이 늘면 디지털화가 급증할 수 없음'],
 "thereby(그로 인해) = 앞 내용이 원인 → separate(분리) 덕분에 buffered(보호받은)"))
# ───────── 16. 10월 35 → 빈칸 ─────────
I.append(M('10월 모고 35', '다음 빈칸에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "Scientific developments and technologies in medical practice have brought us enormous progress in the treatment and prevention of infectious diseases. The discovery of penicillin in 1928 by Alexander Fleming, for which he later received the Nobel Prize, was one of the biggest breakthroughs in the battle against infectious diseases. Edward Jenner discovered around 1796 that humans were protected against the deadly smallpox virus after ________________________. Vaccines developed in laboratories have contributed enormously to the reduction of the burden of bacterial and viral diseases and have even led to the elimination of poxvirus.")),
 ['being exposed to a related virus that is harmless to humans', 'taking penicillin developed in laboratories', 'improving the hygiene of their homes', 'surviving a mild case of cholera', 'avoiding all contact with infected animals'], 0,
 "원문: after exposure to the cowpox virus, which is harmless to humans. → 백신(예방 접종)의 원리",
 ['✔ exposed to a related virus(우두) + harmless to humans', '✘ 페니실린은 1928년(제너보다 훨씬 뒤)', '✘ 위생 관리는 콜레라·말라리아 이야기', '✘ 콜레라 무관', '✘ 오히려 노출되어 보호받음'],
 "뒤 문장의 Vaccines(백신)와 이어지는 내용 → 약한 바이러스 노출로 면역"))
# ───────── 17. 10월 36 → 함축 ─────────
I.append(M('10월 모고 36', '밑줄 친 <u>we are not the user</u>가 다음 글에서 의미하는 바로 가장 적절한 것은?', BOX(P(
 "A simple truth that designers must embrace in order to create more effective products and experiences is the fact that " + U('we are not the user') + ". We’re much too close to what we build to objectively see it and understand how users will interact with it. The best user interfaces are those that have been shaped by observations of real users and their interactions with them. So how can designers shape their work to be more effective? An incredibly effective way is with usability testing.")),
 ['Designers rarely use the products they create.', 'Users should not take part in the design process.', "Designers' preferences matter more than users' needs.", 'Designers are too familiar with their products to judge them as real users would.', 'Real users are unable to evaluate interfaces properly.'], 3,
 "바로 뒤 문장: 우리는 만든 것에 너무 가까워서 객관적으로 보지 못하고 사용자가 어떻게 쓸지 이해하지 못함",
 ['✘ 실제 사용 여부 이야기가 아님', '✘ 반대(실제 사용자 관찰이 핵심)', '✘ 반대', '✔ too familiar = much too close · judge as real users would = objectively see ~ how users will interact', '✘ 반대(사용자 관찰로 설계를 다듬음)'],
 "원래 순서(36번) 지문 → 함축. 밑줄 바로 다음 문장이 풀이"))
# ───────── 18. 10월 39 → 순서 ─────────
I.append(M('10월 모고 39', '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?', BOX(P(
 "Like all historians, social historians draw from a variety of primary sources. Social history often emphasizes ordinary people rather than elites.")) + BOX(P(
 "(A) Like other historians, social historians analyze textual sources produced by government officials, employers, and other elites. Yet rather than simply take such sources at face value, they read them “against the grain.”",
 "(B) Yet, in most places and times, non-elites lacked access to education and, thus, did not produce substantial amounts of documentation. Even when they did produce documentation, these materials rarely ended up in archives.",
 "(C) Because of such biases in the historical record, social historians have to be very creative in their work.")),
 ['(A) – (C) – (B)', '(B) – (A) – (C)', '(B) – (C) – (A)', '(C) – (A) – (B)', '(C) – (B) – (A)'], 2,
 "보통 사람 중심 → (B) 그런데 보통 사람은 기록을 거의 남기지 못함 → (C) such biases(그런 편향) 때문에 창의적이어야 → (A) 엘리트 기록을 결을 거슬러 읽기(창의적 방법)",
 ['✘ (A)가 먼저면 (B)의 Yet이 어색', '✘ (C)의 such biases는 (B) 바로 뒤', '✔ (B) – (C) – (A)', '✘ such biases가 가리킬 내용이 없음', '✘ (C)가 먼저 올 수 없음'],
 "지시어 such biases = 앞의 기록 부족(B) → (B) 다음에 (C)"))
# ───────── 19. 10월 40 → 빈칸 ─────────
I.append(M('10월 모고 40', '다음 빈칸에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "Dolphins’ brains have evolved specialized areas dedicated to echolocation, allowing them to process acoustic information more quickly and with less energy. (…) Unlike many other mammals, dolphins have a highly specialized auditory cortex with distinct areas dedicated to processing different aspects of echolocation signals. Some areas may be responsible for analyzing the timing of echoes, while others focus on the frequency content or the intensity of the sound. This specialization allows the dolphin’s brain to process echo information ________________________, rather than sequentially. Imagine a factory assembly line, where different workers are responsible for different tasks. By dividing the work among specialized areas, the brain can process information much faster and more efficiently.")),
 ['more slowly but more accurately', 'one aspect at a time', 'only when danger appears', 'simultaneously across different areas', 'by relying mainly on vision'], 3,
 "원문: in parallel(병렬로). 영역마다 다른 측면(시간·주파수·세기)을 '동시에' 처리 ↔ sequentially(차례로)",
 ['✘ 오히려 더 빠름', '✘ = sequentially(차례로) — rather than 뒤와 같은 뜻이라 모순', '✘ 근거 없음', '✔ simultaneously = in parallel · across different areas = dividing the work among specialized areas', '✘ 청각(반향) 이야기'],
 "A rather than B — 빈칸(A)은 B(sequentially)의 반대"))
# ───────── [20, 논술형 1] 3과 ❷❸ ─────────
I.append(G('[20, 논술형 1] 다음 글을 읽고 물음에 답하시오.', P(
 "The members of the Greenville High School student council needed to decide how to raise money for children in need. Their three options were an art show, a bake sale, and a charity concert, but there were conflicting opinions. So they decided to put it to a vote. When they asked for advice from Ms. Akers, the council's advisor, she encouraged them not to use the familiar voting method, but to try something different instead. After doing some research, the council members decided to try three different voting systems: the FPTP method, the AV method, and the Condorcet method. The entire council was curious to find out if the different methods would yield different results.",
 "On the day of the vote, each possible event was given a letter: “art show” was represented by the letter A, the letter B indicated “bake sale,” and C stood for “charity concert.” Each of the 20 council members was given a voting slip and instructed to write down the options in order of preference. For example, ____________________________, they would write CBA. After every member had voted, the voting slips were counted.")))
I.append(M('3과 ❷❸', '위 글의 내용과 일치하는 것은?', '',
 ['The council members agreed on a single fundraising option from the outset.', 'Ms. Akers advised the council to try an unfamiliar way of voting.', 'The council decided to use only the most familiar voting method.', 'Each council member was allowed to vote for just one option.', 'The votes were counted before every member had voted.'], 1,
 "Ms. Akers는 익숙한 방식 말고 '다른 것(something different)'을 시도해 보라고 권했어요.",
 ['✘ 의견이 엇갈렸음(conflicting opinions)', '✔ 일치: not to use the familiar voting method, but to try something different', '✘ 세 가지 방식을 모두 시도', '✘ 선택지를 선호 순서대로 모두 씀', '✘ 모두 투표한 뒤(After every member had voted) 집계'],
 "from the outset(처음부터) · unfamiliar = not familiar — 선지 어휘를 본문과 1:1 대조"))
I.append(W('3과 ❸', '위 글의 빈칸에 들어갈 말을 아래 조건에 맞게 영작하시오.',
 BOX('[만약 자선 콘서트가 그들의 1순위이고, 그다음이 빵 바자회와 미술 전시회라면]'),
 '조건1. 빈칸에 들어갈 말을 위 우리말을 참고하여 정확하게 영작할 것.<br>조건2. [보기]의 단어를 모두 이용할 것.<br>조건3. 필요시 단어를 문맥 및 어법에 맞게 변형하거나 추가할 것.<br>조건4. 가정법을 사용하고, If를 생략한 표현으로 작성할 것.<br>조건5. 16개 단어로 작성할 것.<br>[보기] be / the charity concert / their first choice / follow / by / the bake sale / and / the art show',
 [('', 5, ['Were the charity concert their first choice, followed by the bake sale and the art show'], [], True)],
 'Were the charity concert their first choice, followed by the bake sale and the art show',
 "핵심 ▶ 본문: if the charity concert was their first choice, followed by the bake sale and the art show, they would write CBA.\n· 가정법 과거 If the charity concert were ~ → If 생략 → Were the charity concert their first choice\n· followed by ~(그 뒤를 ~가 따르는) — 분사구문, follow → followed\n· 단어 수: Were(1) the(2) charity(3) concert(4) their(5) first(6) choice(7) followed(8) by(9) the(10) bake(11) sale(12) and(13) the(14) art(15) show(16)\n채점 ▶ 정확해야 5점 · 표기만 다르면 선생님 확인\n포인트 ▶ 가정법 과거의 be동사는 주어와 상관없이 were → 도치하면 Were + 주어"))
# ───────── 논술형 2. 10월 20 → 어법 4문장 고쳐 쓰기 ─────────
I.append(W('10월 모고 20', '다음 글을 읽고, 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "Life is full of possibilities. (A) " + U('If we, like gardeners, provide a suitable environment and let children to grow at their own pace, they will spontaneously explore the world, developing curiosity, creativity, and independence.') + " Such children love life, dare to challenge, and possess initiative. (B) " + U('But if we, like carpenters, always try to “shape” children into our ideal image, they will gradually lose autonomy, becoming accustomed to follow others’ instructions.') + " (C) " + U('Such children quickly loses their sense of direction as they grow, because they are used to being arranged for, rather than actively choosing their path.') + " (D) " + U('As parents, our role should be those of gardeners, providing sunlight, rain, and fertile soil, allowing children to grow naturally at their own pace.'))),
 '조건1. 밑줄 친 각 문장의 어법상 오류인 부분 한 개를 찾아 고쳐 쓸 것.<br>조건2. 어법상 오류 부분을 수정하여 문장 전체를 다시 작성할 것.',
 [('(A)', 1, ['If we, like gardeners, provide a suitable environment and let children grow at their own pace, they will spontaneously explore the world, developing curiosity, creativity, and independence.'], [], True),
  ('(B)', 1, ['But if we, like carpenters, always try to “shape” children into our ideal image, they will gradually lose autonomy, becoming accustomed to following others’ instructions.', 'But if we, like carpenters, always try to "shape" children into our ideal image, they will gradually lose autonomy, becoming accustomed to following others\' instructions.'], [], True),
  ('(C)', 1, ['Such children quickly lose their sense of direction as they grow, because they are used to being arranged for, rather than actively choosing their path.'], [], True),
  ('(D)', 1, ['As parents, our role should be that of gardeners, providing sunlight, rain, and fertile soil, allowing children to grow naturally at their own pace.'], [], True)],
 '(A) let children to grow → let children grow (B) to follow → to following (C) loses → lose (D) those → that',
 "핵심 ▶ (A) 사역동사 let + 목적어 + 동사원형 → grow ⭕\n(B) become accustomed to + 동명사(to는 전치사) → following ⭕\n(C) 주어 Such children(복수) → lose ⭕\n(D) 앞의 단수 명사 our role을 받는 대명사 → that ⭕\n채점 ▶ 문장마다 1점 · 표기만 다르면 선생님 확인\n포인트 ▶ be used to / be accustomed to / look forward to + -ing (to = 전치사)"))
# ───────── 논술형 3. 10월 38 → 첫 글자 요약어 ─────────
I.append(W('10월 모고 38', '다음 글을 아래와 같이 요약하고자 한다. 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "When we say that water is “clean,” we don’t just mean that it looks like a glass of water. Water quality is about following a certain set of criteria, or “benchmarks.” These guidelines inform us exactly how much physical, chemical, or biological stuff can be in the water. These rules ensure the water is safe for anything we want to do with it, whether that’s drinking it at home, watering crops on a farm, or running it through a huge industrial boiler. We can’t utilize the same “one size fits all” rule for everyone because we use water for so many diverse things. For instance, the water that cools down a huge power plant generator doesn’t need to be as clean as the water you drink from the kitchen tap. This is why groups set different “safety limits” for the water dependent on how it will be utilized.")) +
 BOX("Water quality is judged by specific (A) " + first('criteria') + " rather than by appearance. Since water serves many (B) " + first('diverse') + " purposes, a single standard cannot (C) " + first('apply') + " to all of them, so groups set (D) " + first('different') + " safety limits (E) " + first('depending') + " on how the water will be used."),
 '조건1. 요약문 (A)~(E)에 들어갈 말로 가장 적절한 것을 주어진 철자로 시작하여 쓰시오. (밑줄 수 = 나머지 글자 수)<br>조건2. 한 단어로만 쓰시오.',
 [('(A)', 1, ['criteria'], [], False), ('(B)', 1, ['diverse'], [], False), ('(C)', 1, ['apply'], [], False), ('(D)', 1, ['different'], [], False), ('(E)', 1, ['depending', 'dependent'], [], False)],
 '(A) criteria (B) diverse (C) apply (D) different (E) depending (또는 dependent)',
 "핵심 ▶ (A) following a certain set of criteria (criterion의 복수) (B) we use water for so many diverse things (C) one size fits all 규칙은 모두에게 적용될 수 없다 → apply to (D) groups set different safety limits (E) depending on = dependent on(~에 따라) — 둘 다 정답\n채점 ▶ 칸마다 1점, 철자가 틀리면 0점\n포인트 ▶ criterion(단수) – criteria(복수) · phenomenon – phenomena"))
# ───────── 논술형 4. 10월 41~42 → 요약문 빈칸(본문 단어 변형) ─────────
I.append(W('10월 모고 41~42', '다음 글을 아래와 같이 요약하고자 한다. 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "It is crucial to recognize that boredom can give rise to harmful emotions such as depression, despair, and irritation if not adequately addressed. (…) Boredom doesn't exist in the presence of danger, as it is only an indulgence pastime in a safe zone. Boredom can be perceived as a luxury that typically manifests in safe and inactive situations, providing an occasion to appreciate and comprehend the environment. In hazardous circumstances, the luxury of boredom is unavailable. Thus, it is paramount to utilize idle moments for profound self-reflection. Rather than viewing boredom as unproductive, it should be regarded as an opportunity for personal development and constructive contemplation.")) +
 BOX("Boredom, if not (A) ________ properly, can lead to harmful emotions. However, since it (B) ________ only in safe situations, it should be (C) ________ not as unproductive time but as an (D) ________ for personal (E) ________."),
 '조건1. 요약문에 들어갈 어휘를 본문에서 찾아 쓸 것.<br>조건2. 빈칸 단어는 각기 다른 단어로 쓸 것.<br>조건3. 필요시 문맥 및 어법에 맞게 변형할 것. (※칸당 한 단어)',
 [('(A)', 1, ['addressed'], [], False), ('(B)', 1, ['exists', 'manifests'], [], False), ('(C)', 1, ['regarded', 'viewed', 'perceived'], [], False), ('(D)', 1, ['opportunity', 'occasion'], [], False), ('(E)', 1, ['development'], [], False)],
 '(A) addressed (B) exists (또는 manifests) (C) regarded (또는 viewed·perceived) (D) opportunity (또는 occasion) (E) development',
 "핵심 ▶ (A) if not adequately addressed → if (it is) not addressed (과거분사) (B) doesn't exist in the presence of danger / manifests in safe situations → 주어 it(단수) → exists·manifests (C) it should be regarded as ~ → be + 과거분사 (D) an opportunity(an 뒤 모음) / an occasion (E) personal development\n채점 ▶ 칸마다 1점 · 괄호 속 낱말도 정답\n포인트 ▶ an + 모음 소리로 시작하는 명사(opportunity·occasion) — 관사가 힌트"))
# ───────── 논술형 5. 4과 ❼ → 배열 영작 ─────────
I.append(W('4과 ❼', '다음 글을 읽고, 수리가 일상인 세상에서 Liz가 문제를 해결하는 방법을 요약한 아래 문장의 빈칸을 조건에 맞게 완성하시오.', BOX(P(
 "Imagine she lived in a world where repairing damaged devices and appliances was simply part of everyday life. If that were the case, her options wouldn't be limited to paying for expensive repairs or throwing away her laptop and buying a new one. She would be able to order the necessary parts online and replace them herself. Alternatively, she could bring her damaged device to the nearest Repair Café to get advice on how to fix it.")) +
 BOX("Living in a world where repair is part of everyday life, Liz ______________________________________."),
 '조건1. 아래 [보기]에 주어진 단어 및 어구들을 모두 한 번씩만 사용할 것. (단어 추가 불가)<br>조건2. 문맥과 어법에 맞게 [보기]에 주어진 단어 중 3개의 형태를 반드시 변형할 것. (명사의 단·복수 변화 포함 · 본문 내용대로)<br>조건3. 변형 시 to부정사는 사용하지 말 것.<br>조건4. not A but B 구문을 활용할 것.<br>조건5. 답안 작성 시 요약문 전체를 쓰지 말고, 빈칸에 들어갈 내용만 기재할 것.<br>[보기] could / solve / her problem / not / but / by / by / throw away / her laptop / replace / the broken part / herself',
 [('', 6, ['could solve her problem not by throwing away her laptop but by replacing the broken parts herself'], ['could solve her problem not by throwing her laptop away but by replacing the broken parts herself'], True)],
 'could solve her problem not by throwing away her laptop but by replacing the broken parts herself',
 "핵심 ▶ 본문: her options wouldn't be limited to ~ throwing away her laptop ~ / order the necessary parts online and replace them herself\n· not A but B: not by -ing / but by -ing (by + 동명사 = ~함으로써)\n· 변형 3개: throw → throwing, replace → replacing, part → parts(본문: the necessary parts ~ replace them → 복수)\n· could + 동사원형(solve)\n채점 ▶ 빈칸 전체가 맞아야 6점 · 표기만 다르면 선생님 확인\n포인트 ▶ 전치사(by) 뒤 동명사 · not A but B는 A·B 형태를 똑같이"))
check(I, KEY)

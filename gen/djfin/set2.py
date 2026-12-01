# 실전 2회 — 정답 ③②⑤④①④③①②③⑤②④②①③①⑤④⑤
from xcommon import *
KEY = '③②⑤④①④③①②③⑤②④②①③①⑤④⑤'
I = []
# ───────── [1~3] 4과 ❸ (수리할 권리 운동) ─────────
I.append(G('[1~3] 다음 글을 읽고 물음에 답하시오.', P(
 "One reason many people dispose of their damaged devices is that they are too difficult to repair. For example, a device may be difficult to ① " + U('dismantle') + ", or its manufacturer may require that it be brought to an official service center to be fixed. Many companies do not allow their customers to take their damaged items to third-party repair shops. What is more, some products are ② " + U('deliberately') + " designed to be difficult to repair. It is common for consumers to be unable to ③ " + U('relinquish') + " the instructions for how to fix their items or the parts needed to complete repairs. The right-to-repair movement is trying to solve these problems by promoting legislation that ④ " + U('specifies') + " the following: If you own a product, you have the right to fix it yourself or bring it to a technician of your choice.",
 "To protect the rights of consumers, the right-to-repair movement demands four things. First, companies must make information about their products available to everyone. Second, third parties, including individuals, should be able to secure the parts and tools required to make repairs. Third, the practice of preventing consumers from ⑤ " + U('setting up') + " custom software on their own devices should be prohibited by law. Finally, it demands that manufacturers design devices in a way that makes repairs as easy as possible. Proponents of the movement say that if all these goals are accomplished, ________________________.")))
I.append(M('4과 ❸', '위 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', '', list(C), 2,
 "수리 설명서나 부품을 '구할(acquire)' 수 없다는 문제 상황이에요. relinquish(포기하다, 내주다)는 acquire의 반의어",
 ['dismantle = disassemble(분해하다) ✔', 'deliberately = intentionally(의도적으로) ✔', 'relinquish ✘ → procure·attain·garner(얻다)여야 해요', 'specify = state(명시하다) ✔', 'set up = install(설치하다) ✔'],
 "acquire = attain, procure, garner ↔ forfeit, relinquish / obtain = acquire, secure ↔ forfeit, relinquish"))
I.append(M('4과 ❸', '위 글의 내용과 일치하지 <u>않는</u> 것끼리 짝지은 것은?',
 BOX(P("ⓐ Some manufacturers insist that their products be repaired only at authorized service centers.",
       "ⓑ Most companies encourage their customers to visit third-party repair shops.",
       "ⓒ The movement holds that owners have the right to fix their products themselves or to choose a technician.",
       "ⓓ The movement calls for product information to be accessible to everyone.",
       "ⓔ According to the movement, individuals should be barred from obtaining repair tools.",
       "ⓕ The movement asks manufacturers to design devices so that they can be repaired as easily as possible.")),
 ['ⓐ, ⓓ', 'ⓑ, ⓔ', 'ⓑ, ⓒ', 'ⓒ, ⓕ', 'ⓓ, ⓔ'], 1,
 "ⓑ 많은 회사가 제삼자 수리점에 가져가는 것을 '허락하지 않는다'(do not allow). ⓔ 개인을 포함한 제삼자도 부품과 도구를 '구할 수 있어야' 한다. → 틀린 것은 ⓑ, ⓔ",
 ['ⓐ·ⓓ 모두 맞는 내용', 'ⓑ·ⓔ 둘 다 틀린 내용', 'ⓒ는 맞는 내용', 'ⓒ·ⓕ 모두 맞는 내용', 'ⓓ는 맞는 내용'],
 "barred = prohibited(금지된) — 운동이 요구하는 것과 정반대. insist that + (should) 동사원형(be repaired)도 체크"))
I.append(M('4과 ❸', '위 글의 빈칸에 들어갈 말로 가장 적절한 것은?', '',
 ['consumers will have to pay more for official repairs', 'manufacturers will stop producing new devices', 'third-party repair shops will gradually disappear', 'devices will become harder to disassemble', 'the amount of discarded electronics will drop dramatically'], 4,
 "본문: if all these goals are accomplished, far less e-waste will be generated. → 버려지는 전자 제품이 크게 줄어든다",
 ['✘ 공식 수리비 이야기 없음', '✘ 신제품 생산 중단 아님', '✘ 오히려 제삼자 수리를 허용하자는 운동', '✘ 수리하기 쉽게 설계하자는 요구와 반대', '✔ discarded electronics = e-waste · drop dramatically = far less'],
 "e-waste = discarded electronic devices (4과 ❷ 정의) — 빈칸 선지가 정의로 바뀌어 나와요"))
# ───────── 4. 3과 ❼ 요지 ─────────
I.append(M('3과 ❼', '다음 글의 요지로 가장 적절한 것은?', BOX(P(
 "It is obvious that choosing an ideal voting method is a complex and challenging task. No voting system is flawless or clearly superior to another. Whichever we choose will have pros and cons. Some people believe that it is best to keep the process simple by not ranking our choices at all. Others continue to develop and test new ways of voting, arguing that more complex methods deliver more accurate results. (…) Ultimately, understanding all of the possible voting methods and weighing their pros and cons allows us to better understand the process of decision-making. When we understand decision-making better, we are more likely to become better decision-makers ourselves.")),
 ['투표 방식은 단순할수록 공정한 결과를 낸다.', '복잡한 투표 방식일수록 더 정확한 결과를 보장한다.', '학생 자치회는 콩도르세 방식을 채택해야 한다.', '여러 투표 방식의 장단점을 이해하면 더 나은 의사 결정자가 될 수 있다.', '완벽한 투표 방식을 찾을 때까지 노력을 멈추지 말아야 한다.'], 3,
 "완벽한 방식은 없다 → 장단점을 따져 이해하면 의사 결정 과정을 더 잘 이해하고, 더 나은 의사 결정자가 된다(마지막 두 문장)",
 ['✘ 일부 사람들의 의견일 뿐', '✘ 일부 사람들의 주장(arguing)일 뿐, 필자의 결론 아님', '✘ 이야기 속 결정일 뿐 요지 아님', '✔ weighing their pros and cons → better decision-makers', '✘ No voting system is flawless — 완벽한 방식은 없다고 함'],
 "Some people ~ / Others ~ 는 여러 의견 소개, Ultimately 뒤가 필자의 결론"))
# ───────── 5. 3과 ❷❸ 네모 ─────────
I.append(M('3과 ❷❸', '(A), (B), (C)의 각 네모 안에서 문맥에 맞는 낱말로 가장 적절한 것은?', BOX(P(
 "Their three options were an art show, a bake sale, and a charity concert, but there were (A) [ <b>clashing</b> / <b>harmonizing</b> ] opinions. So they decided to put it to a vote. When they asked for advice from Ms. Akers, the council's advisor, she (B) [ <b>encouraged</b> / <b>discouraged</b> ] them not to use the familiar voting method, but to try something different instead. (…) On the day of the vote, each possible event was given a letter: “art show” was represented by the letter A, the letter B (C) [ <b>signified</b> / <b>hid</b> ] “bake sale,” and C stood for “charity concert.”")),
 ['clashing – encouraged – signified', 'clashing – discouraged – hid', 'harmonizing – encouraged – hid', 'harmonizing – discouraged – signified', 'clashing – encouraged – hid'], 0,
 "(A) 의견이 엇갈려서 투표에 부침 → 상충하는 (B) 익숙한 방식 말고 다른 것을 해 보라고 '권장함'(encouraged) (C) B는 빵 바자회를 나타냄",
 ['✔ conflict = clash / encouraged / indicate = signify', '✘ discourage는 encourage의 반의어, hide는 indicate의 반의어', '✘ harmonize는 conflict의 반의어', '✘ (A)(B) 반의어', '✘ (C) hid(숨기다) — 나타내다와 반대'],
 "conflict ↔ harmonize, accord / encourage ↔ discourage, dissuade / indicate ↔ hide"))
# ───────── 6. 3과 ❻ 요약 ─────────
I.append(M('3과 ❻', '다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "Finally, the student council counted the votes using the Condorcet method. This method involves comparing the voters' preferences between each possible pair of options. In this case, there were three pairs to consider: A vs. B, B vs. C, and A vs. C. (…) As option A, the art show, was preferred to both of the other options, it would be considered the winner. The Condorcet method's weakness is that, along with being complex, it sometimes fails to select a winner. This is especially true in elections that contain numerous options. It is possible that no option will be clearly preferred over the others.")) +
 BOX("→ The Condorcet method chooses a winner by (A) ________ voters' preferences for every pair of options, but apart from being intricate, it may (B) ________ to identify a winner when there are many options."),
 ['averaging – fail', 'ranking – manage', 'ignoring – fail', 'contrasting – fail', 'contrasting – manage'], 3,
 "모든 짝을 '비교'해서 승자를 정함 · 약점: 복잡하고, 선택지가 많으면 승자를 정하지 '못할' 수 있음",
 ['✘ 평균을 내는 방식 아님', '✘ manage to(해내다)는 반대', '✘ 무시하는 게 아니라 비교', '✔ compare = contrast(어휘 프린트) · fails to select → fail to identify', '✘ (B) 반대'],
 "complex = complicated, intricate / select = choose, elect ↔ reject — 요약문 속 유의어"))
# ───────── 7. 3과 ❺ 순서 ─────────
I.append(M('3과 ❺', '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?', BOX(P(
 "Next, the council members examined the votes using the AV method, and they soon realized that there would be a different result. The AV method can potentially include more than one round of counting.")) + BOX(P(
 "(A) Therefore, option A was eliminated, and the 5 council members' votes were redistributed based on their second preferences. As a result, 4 votes for option B (ABC) and 1 for option C (ACB) were added to the total.",
 "(B) For an option to win in the first round, it needs to get more than 50% of the first-preference votes. As the charity concert only received 40% of the total votes, a second round of counting was required.",
 "(C) Option A, the art show, received the fewest first-preference votes, with only 5 council members voting for it.")),
 ['(A) – (C) – (B)', '(B) – (A) – (C)', '(B) – (C) – (A)', '(C) – (A) – (B)', '(C) – (B) – (A)'], 2,
 "집계가 한 번 이상 → (B) 1차 승리 조건(과반) 못 채워 2차 필요 → (C) 1지망 표가 가장 적은 A → (A) Therefore A 제거, 표 재분배",
 ['✘ (A)의 Therefore는 (C)의 이유(가장 적은 표) 뒤에', '✘ (A)가 (C)보다 먼저 올 수 없음', '✔ (B) – (C) – (A)', '✘ 2차 집계가 필요한 이유(B)가 먼저', '✘ (B) 앞에 (C)가 오면 흐름이 끊김'],
 "연결어 Therefore와 지시어(a second round → 누가 탈락?)로 순서 고정"))
# ───────── 8. 10월 20 → 제목 ─────────
I.append(M('10월 모고 20', '다음 글의 제목으로 가장 적절한 것은?', BOX(P(
 "Life is full of possibilities. If we, like gardeners, provide a suitable environment and let children grow at their own pace, they will spontaneously explore the world, developing curiosity, creativity, and independence. Such children love life, dare to challenge, and possess initiative. But if we, like carpenters, always try to “shape” children into our ideal image, they will gradually lose autonomy, becoming accustomed to following others’ instructions. Such children quickly lose their sense of direction as they grow, because they are used to being arranged for, rather than actively choosing their path. As parents, our role should be that of gardeners, providing sunlight, rain, and fertile soil, allowing children to grow naturally at their own pace. It should not be that of carpenters, trying to carve out a “perfect” piece according to our will.")),
 ['Be a Gardener, Not a Carpenter: Let Children Grow on Their Own', 'How to Shape Children into Their Parents’ Ideal Image', 'Why Children Need Clear Instructions from Adults', 'The Importance of Fertile Soil for Healthy Gardens', 'Careers That Develop Children’s Creativity'], 0,
 "부모는 환경을 마련해 주고 스스로 자라게 하는 '정원사'가 되어야지, 자기 뜻대로 깎는 '목수'가 되면 안 된다",
 ['✔ 대조(gardener ↔ carpenter) + 주장(아이 스스로 자라게)', '✘ 목수형 부모 — 필자가 반대하는 것', '✘ 남의 지시에 익숙해지는 건 부정적 결과', '✘ 비유를 글자 그대로 받아들인 함정', '✘ 직업 이야기 없음'],
 "원래 주장(20번) 지문 → 제목으로. 비유어(gardener, soil)를 문자 그대로 쓴 선지는 함정"))
# ───────── 9. 10월 22 → 어휘 ─────────
I.append(M('10월 모고 22', '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', BOX(P(
 "Social and environmental responsibility has become an increasingly important ethical consideration for content creators. As global awareness of social, environmental, and sustainability issues ① " + U('expands') + ", many content creators are being called upon to consider the ② " + U('narrower') + " impact of their work. This includes addressing topics such as climate change, social justice, and ethical consumerism in their content. Content creators have a platform that can ③ " + U('shape') + " their audience’s attitudes and behaviors, and they have a responsibility to use that platform for positive change. For example, promoting ④ " + U('eco-friendly') + " products or supporting causes related to equality and justice can help raise awareness and drive meaningful social impact. Ethical content creators not only focus on promoting their products or services but also consider the values and causes they support, ensuring that their content ⑤ " + U('aligns') + " with their social and environmental principles.")),
 list(C), 1,
 "기후 변화·사회 정의까지 다루라는 것 → 자기 작업의 '더 넓은(broader)' 영향을 고려하라는 요구. narrower(더 좁은)는 반대",
 ['✔ 인식이 커질수록(grows = expands)', '✘ narrower → broader여야 해요', '✔ 태도와 행동에 영향을 줌(influence = shape)', '✔ eco-friendly = sustainable (4과 어휘 프린트 유의어)', '✔ 콘텐츠가 원칙과 일치하도록'],
 "원래 요지(22번) 지문 → 어휘 문제. 4과 어휘 프린트 sustainable = eco-friendly가 모고 지문에도 들어감"))
# ───────── 10. 10월 23 → 빈칸 ─────────
I.append(M('10월 모고 23', '다음 빈칸에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "Research on cephalopod neurobiology suggests that an octopus possesses roughly five hundred million neurons. What makes this system unusual is where many of those neurons are located. More than half are distributed throughout the arms rather than concentrated entirely in the central brain. Each arm contains networks of nerve cells capable of controlling complex movements and responding to sensory input locally. This means that many actions do not require detailed instructions from the brain itself. (…) The suckers lining each arm play an important role in this process. These structures provide strong grip but also detect chemical signals on surfaces they contact. Marine biologists studying octopus behavior have shown that this allows the animal to gather chemical information through touch. In practical terms, an octopus can effectively ________________________.")),
 ['see clearly in complete darkness', 'control its arms only through its brain', 'taste whatever it touches', 'change color to match any surface', 'regrow lost arms within days'], 2,
 "빨판이 접촉한 표면의 화학 신호를 감지 → 촉각으로 화학 정보를 모음 → 만지는 것을 맛볼 수 있다",
 ['✘ 시각 이야기 없음', '✘ 오히려 뇌의 지시 없이 팔이 스스로 반응', '✔ gather chemical information through touch = taste what it touches', '✘ 색 변화 언급 없음', '✘ 재생 언급 없음'],
 "In practical terms(실제로 말하자면) = 바로 앞 문장을 쉽게 풀어 쓴 말"))
# ───────── 11. 10월 24 → 어법 ─────────
I.append(M('10월 모고 24', '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', BOX(P(
 "① " + U('Consistent though he may be') + ", some of Aristotle's ideas meet us today as strange. He had no difficulty ② " + U('justifying') + " slavery, for example, and in his era, philosophers enjoyed positions of high privilege and influence. Because of their practice of contemplation for the highest human good, philosophers were considered ③ " + U('worthy') + " to have all the best things in life. Somehow that assertion seems oddly self-serving. It serves us to remember that every great thinker is of her own time and speaks to a particular audience, and certainly Aristotle is no exception. Human flourishing as he understood it probably would not be nearly as inclusive as we would want it ④ " + U('to be') + " today. How he understood right and good ⑤ " + U('are') + " best taken to be an indicator of how the privileged elite of ancient Greek society tended to understand right and good.")),
 list(C), 4,
 "명사절(How he understood right and good)이 주어 → 단수 취급 → are ✘ is ⭕",
 ['✔ 형용사 + though + 주어 + 동사 = 양보(~이긴 하지만)', '✔ have difficulty (in) -ing', '✔ 5형식 수동(be considered + 형용사 보어)', '✔ want + 목적어 + to부정사', '✘ 명사절 주어는 단수 → is'],
 "의문사절·what절·that절·동명사구 주어 = 단수 동사"))
# ───────── 12. 10월 29 → 요약 ─────────
I.append(M('10월 모고 29', '다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "You might think of survival as a race in which a hurdle has to be jumped every year. The early hurdles were once very high, and many people fell before clearing the first few. Demographically, humankind was living close to a state of nature, and nature is extremely wasteful of life. (…) Almost a quarter of baboons born in the wild die before they are a year old, which is fairly typical for primates. Infant mortality rates for humans in pre-modern agricultural societies were similar to, and sometimes higher than, those of apes. Things were little better for our hunter-gatherer ancestors, a quarter of whom failed to reach their first birthday, while another quarter didn’t live long enough to reproduce. Had it been otherwise, the huge recent growth in human population would have occurred much earlier.")) +
 BOX("→ In the past, survival was so (A) ________ that many died before adulthood, which explains why the human population (B) ________ only recently."),
 ['secure – declined', 'precarious – surged', 'secure – surged', 'precarious – stagnated', 'predictable – declined'], 1,
 "옛날엔 허들(생존의 고비)이 높아 4분의 1은 첫 돌 전, 또 4분의 1은 번식 전에 죽음 → 생존이 '불안정' · 그렇지 않았다면 인구 급증이 훨씬 일찍 → 인구는 최근에야 '급증'",
 ['✘ 둘 다 반대', '✔ precarious(불안정한) · surge(급증하다) = huge recent growth', '✘ (A) secure(안전한) 반대', '✘ stagnate(정체되다) — 최근 급증과 반대', '✘ 둘 다 반대'],
 "가정법 과거완료(Had it been otherwise ~ would have occurred much earlier) = 실제로는 인구 증가가 최근에야 일어났다"))
# ───────── 13. 10월 30 → 삽입 ─────────
I.append(M('10월 모고 30', '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?', BOX(
 "The same is probably true when you are back at the office after a sickness and your colleague tells you with a grumpy expression that they were happy to take over your workload.") + BOX(P(
 "A study by Eva McMahan, professor of speech communication, confirmed the dominance of nonverbal signals. The phenomenon, however, was especially pronounced when adults found themselves in situations with conflicting messages. ( ① ) Attempts to manipulate another person verbally are therefore likely to fail if the accompanying nonverbal communication does not match the spoken message. ( ② ) This is because people trust nonverbal messages more than verbal ones. ( ③ ) When somebody tells you that they enjoy spending time with you, but you notice how they are looking away and are forcing a smile, you are probably less inclined to believe their words. ( ④ ) You might not believe that they enjoyed replacing you while you were gone. ( ⑤ )")),
 list(C), 3,
 "The same(마찬가지)는 앞의 예(시선을 피하며 억지 미소)와 같은 상황 · 뒤 문장의 they enjoyed replacing you는 주어진 문장의 동료(colleague)와 대신 맡은 업무 이야기",
 ['✘ 아직 예시가 나오기 전', '✘ 일반적 설명 사이', '✘ 첫 번째 예시보다 먼저 올 수 없음', '✔ 첫 예시 → The same ~ 두 번째 예시 → 동료 이야기 마무리', '✘ replacing you의 대상(동료)이 먼저 나와야 함'],
 "주어진 문장의 The same(앞 내용 받기) + 뒤 문장의 they·replacing you(주어진 문장 받기) 양쪽 확인"))
# ───────── 14. 10월 31 → 주제 ─────────
I.append(M('10월 모고 31', '다음 글의 주제로 가장 적절한 것은?', BOX(P(
 "A person who lives eighty years lives some twenty-nine thousand days, and the overwhelming majority of the behaviour packed into them runs on settings laid down, most of them, decades earlier and rarely inspected since. This need not be a hopeless thought. In one light it is a triumph of engineering. If you had to consciously decide every footstep and every fork-grip and every word, you would never make it out of bed; the deliberate mind is far too slow and too costly to run a whole life in real time, and any creature that tried would be outcompeted by a creature that didn't. The automation is precisely what frees the captain to come up on deck for the few problems that actually require him. The default is not a flaw in the human design. It is arguably the central feature, the thing that makes a complex life affordable at all.")),
 ['the danger of living on habits without reflection', 'automatic behaviour as an essential feature that makes life manageable', 'ways to change bad habits through conscious effort', 'why humans decide more slowly than other creatures', 'the engineering behind modern automated machines'], 1,
 "대부분의 행동은 오래전 정해진 기본 설정으로 돌아감 → 절망할 일이 아니라 '공학의 승리', 복잡한 삶을 감당할 수 있게 하는 핵심 기능",
 ['✘ 필자는 위험이 아니라 장점으로 봄(need not be hopeless)', '✔ the central feature that makes a complex life affordable', '✘ 습관 바꾸기 방법 없음', '✘ 다른 생물과 속도 비교가 주제 아님', '✘ engineering은 비유'],
 "The default is not a flaw ~ It is the central feature — not A but B 구조의 B가 주제"))
# ───────── 15. 10월 34 → 순서 ─────────
I.append(M('10월 모고 34', '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?', BOX(P(
 "Social media has altered business, politics, and friendships, making going viral a household term. The global financial industry links every bank and countless households in every country, making us vulnerable to human error taking place on the other side of the world.")) + BOX(P(
 "(A) As Columbia University strategy professor Rita McGrath explains, years ago most of our institutions were separate and thereby buffered from the effects of errors outside their walls. That is no longer the case.",
 "(B) The development of smart systems that communicate autonomously gave rise to an infinite variety of potential breakdowns. This interdependence is a breeding ground for complex failure.",
 "(C) The digitization of massive amounts of information has continued to grow enormously as the cost of computing power has decreased.")),
 ['(A) – (C) – (B)', '(B) – (A) – (C)', '(B) – (C) – (A)', '(C) – (A) – (B)', '(C) – (B) – (A)'], 0,
 "지금은 서로 연결되어 먼 곳의 실수에도 취약 → (A) 예전엔 분리되어 보호받았지만 이제는 아님 → (C) 정보 디지털화 급증 → (B) 스스로 소통하는 시스템 → This interdependence(이 상호 의존)가 복잡한 실패의 온상",
 ['✔ (A) – (C) – (B)', '✘ (B)의 This interdependence가 가리킬 내용이 아직 없음', '✘ (B)가 먼저 올 수 없음', '✘ (A)의 That is no longer the case는 주어진 글의 대비', '✘ (C) 다음 (B)는 맞지만 (A)가 마지막이면 흐름이 끊김'],
 "This interdependence = 앞에 나온 연결(디지털화·자율 소통 시스템)을 묶는 말 → 맨 끝"))
# ───────── 16. 10월 35 → 요지 ─────────
I.append(M('10월 모고 35', '다음 글의 요지로 가장 적절한 것은?', BOX(P(
 "Scientific developments and technologies in medical practice have brought us enormous progress in the treatment and prevention of infectious diseases. The discovery of penicillin in 1928 by Alexander Fleming, for which he later received the Nobel Prize, was one of the biggest breakthroughs in the battle against infectious diseases. Edward Jenner discovered around 1796 that humans were protected against the deadly smallpox virus after exposure to the cowpox virus, which is harmless to humans. Vaccines developed in laboratories have contributed enormously to the reduction of the burden of bacterial and viral diseases and have even led to the elimination of poxvirus. For other infectious diseases (for example cholera and malaria), control and hygiene management measures have reduced their burden, while for others treatment therapies turned viral diseases that were deadly into chronic manageable diseases.")),
 ['백신 개발보다 위생 관리가 감염병 예방에 더 효과적이다.', '페니실린의 발견은 우연한 사건에서 비롯되었다.', '의학의 과학적 발전은 감염병의 치료와 예방에 큰 진보를 가져왔다.', '만성 질환의 관리는 감염병 치료보다 훨씬 어렵다.', '감염병을 완전히 없애는 것은 불가능하다.'], 2,
 "첫 문장이 요지(과학 발전 → 감염병 치료·예방의 큰 진보), 나머지는 예시(페니실린·제너·백신·위생·치료법)",
 ['✘ 둘을 비교하지 않음', '✘ 우연 이야기 없음', '✔ enormous progress in the treatment and prevention of infectious diseases', '✘ 비교 없음', '✘ 오히려 천연두 바이러스는 박멸됨'],
 "원래 무관한 문장(35번) 지문 → 요지. 두괄식: 첫 문장 + 예시 나열"))
# ───────── 17. 10월 36 → 네모 ─────────
I.append(M('10월 모고 36', '(A), (B), (C)의 각 네모 안에서 문맥에 맞는 낱말로 가장 적절한 것은?', BOX(P(
 "A simple truth that designers must (A) [ <b>embrace</b> / <b>reject</b> ] in order to create more effective products and experiences is the fact that we are not the user. We’re much too close to what we build to (B) [ <b>objectively</b> / <b>subjectively</b> ] see it and understand how users will interact with it. The best user interfaces are those that have been shaped by observations of real users and their interactions with them. (…) The goal of usability testing is to uncover problems in a design, discover existing opportunities, and learn more about the behaviors and preferences of users by asking participants to engage in realistic activities. Designers can use this method to improve their work through (C) [ <b>subsequent</b> / <b>previous</b> ] revisions based on the findings from representative users.")),
 ['embrace – objectively – subsequent', 'embrace – subjectively – previous', 'reject – objectively – previous', 'reject – subjectively – subsequent', 'embrace – objectively – previous'], 0,
 "(A) 더 나은 제품을 만들려면 '받아들여야' 할 진실 (B) 너무 가까워서 '객관적으로' 보지 못함 (C) 테스트 결과를 바탕으로 '이후의' 수정",
 ['✔ embrace – objectively – subsequent', '✘ subjectively·previous 반대', '✘ reject(거부하다)는 반대', '✘ (A)(B) 반대', '✘ (C) 결과(findings)를 바탕으로 한 수정은 이후에'],
 "too ~ to-V(너무 ~해서 …할 수 없다) 구문: too close to objectively see = 객관적으로 볼 수 없다"))
# ───────── 18. 10월 38 → 빈칸 ─────────
I.append(M('10월 모고 38', '다음 빈칸에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "When we say that water is “clean,” we don’t just mean that it looks like a glass of water. Water quality is about following a certain set of criteria, or “benchmarks.” These guidelines inform us exactly how much physical, chemical, or biological stuff can be in the water. These rules ensure the water is safe for anything we want to do with it, whether that’s drinking it at home, watering crops on a farm, or running it through a huge industrial boiler. We can’t utilize the same “________________” rule for everyone because we use water for so many diverse things. For instance, the water that cools down a huge power plant generator doesn’t need to be as clean as the water you drink from the kitchen tap. This is why groups set different “safety limits” for the water dependent on how it will be utilized.")),
 ['first come, first served', 'better safe than sorry', 'less is more', 'seeing is believing', 'one size fits all'], 4,
 "용도가 다양하니 '모두에게 같은' 규칙은 쓸 수 없다 → 용도마다 다른 안전 기준",
 ['✘ 선착순', '✘ 조심해서 나쁠 것 없다 — 오히려 발전소 물은 덜 깨끗해도 됨', '✘ 적을수록 좋다', '✘ 보는 것이 믿는 것 — 첫 문장(보이는 것만이 아님)의 함정', '✔ one size fits all = 하나로 모두에게 맞춤'],
 "빈칸 뒤 because(다양한 용도)와 For instance(용도별 차이)가 단서"))
# ───────── 19. 10월 41~42 → 함축 ─────────
I.append(M('10월 모고 41~42', '밑줄 친 <u>how lucky are we to be bored</u>가 다음 글에서 의미하는 바로 가장 적절한 것은?', BOX(P(
 "It is crucial to recognize that boredom can give rise to harmful emotions such as depression, despair, and irritation if not adequately addressed. (…) The balance is to not see it as idle time, wasted time, or boredom but rather as a perfect time for self-improvement, self-identification, and positive reflection time. Reflecting, just " + U('how lucky are we to be bored') + "? Boredom doesn't exist in the presence of danger, as it is only an indulgence pastime in a safe zone. Boredom can be perceived as a luxury that typically manifests in safe and inactive situations, providing an occasion to appreciate and comprehend the environment. In hazardous circumstances, the luxury of boredom is unavailable.")),
 ['We should avoid boredom by constantly searching for fun.', 'Boredom inevitably leads to depression and despair.', 'Lucky people rarely have time to feel bored.', 'Being bored is a privilege that exists only when we are safe.', 'Bored people tend to seek out dangerous situations.'], 3,
 "지루함은 위험이 있을 때는 없고, 안전한 곳에서만 누리는 사치(luxury) → 지루할 수 있다는 건 안전하다는 뜻이니 운이 좋은 것",
 ['✘ 재미만 찾으면 오히려 의존하게 됨', '✘ 제대로 다루지 않을 때(if not addressed)의 이야기', '✘ 반대', '✔ privilege = luxury · only when we are safe = in a safe zone', '✘ 위험을 찾는다는 내용 없음'],
 "함축 의미는 바로 뒤 근거 문장(Boredom doesn't exist in the presence of danger ~)이 풀어 줌"))
# ───────── [20, 논술형 1] 4과 ❻ ─────────
I.append(G('[20, 논술형 1] 다음 글을 읽고 물음에 답하시오.', P(
 "When consumers are given the right tools and materials, along with some helpful advice, they can repair much of the damage that occurs to electronic products by themselves. That is why Repair Cafés were started. They are free meeting places where people can gather together and fix their broken devices. The cafés are staffed by volunteer experts who can give technical advice and teach people how to fix things. The first Repair Café was opened in the Netherlands in the city of Amsterdam in 2009. It was such a success that the idea soon spread to neighboring countries. Before long, there were Repair Cafés in over 30 countries around the world. They continue to grow in popularity, with more and more people signing up to volunteer. By providing spaces where people can learn, Repair Cafés enable individuals to maintain their devices and extend their life spans. ____________________________ as e-waste.")))
I.append(M('4과 ❻', '위 글의 내용과 일치하지 <u>않는</u> 것은?', '',
 ['Repair Cafés offer people a place to fix their devices free of charge.', 'Volunteer experts at the cafés provide technical guidance.', 'The concept originated in Amsterdam and soon spread to adjacent countries.',
  'Within a short time, Repair Cafés were established in more than 30 countries.', 'The number of volunteers at the cafés has been steadily declining.'], 4,
 "수리 카페는 계속 인기가 높아지고, 자원봉사 신청자도 점점 늘고 있어요(more and more people signing up to volunteer).",
 ['✔ 일치: free meeting places', '✔ 일치: staffed by volunteer experts who can give technical advice', '✔ 일치: Amsterdam → neighboring(= adjacent) countries', '✔ 일치: Before long(= within a short time), over 30 countries', '✘ 불일치: 줄어드는 게 아니라 늘어남'],
 "neighboring = adjacent, nearby (4과 어휘 프린트) — 선지 속 유의어 확인"))
I.append(W('4과 ❻', '위 글의 빈칸에 들어갈 말을 아래 조건에 맞게 영작하시오.',
 BOX('[수리 카페가 없다면, 이 기기들 중 다수는 결국 전자 쓰레기가 될 것이다.]'),
 '조건1. 빈칸에 들어갈 말을 위 우리말을 참고하여 정확하게 영작할 것. (빈칸 뒤 as e-waste는 쓰지 말 것)<br>조건2. [보기]의 단어를 모두 이용할 것.<br>조건3. 필요시 단어를 문맥 및 어법에 맞게 변형하거나 추가할 것.<br>조건4. 가정법을 사용하고, If를 생략한 표현으로 작성할 것.<br>조건5. 13개 단어로 작성할 것. (Repair Cafés는 2단어)<br>[보기] be / it / not / for / Repair Cafés / many of / these devices / would / end up',
 [('', 5, ['Were it not for Repair Cafés, many of these devices would end up', 'Were it not for Repair Cafes, many of these devices would end up'], [], True)],
 'Were it not for Repair Cafés, many of these devices would end up',
 "핵심 ▶ If it were not for ~(~이 없다면, 가정법 과거) → If 생략 → Were it not for ~\n· 주절: 주어(many of these devices) + would + 동사원형(end up) + as e-waste(~로 끝나다)\n· 단어 수: Were(1) it(2) not(3) for(4) Repair(5) Cafés(6) many(7) of(8) these(9) devices(10) would(11) end(12) up(13)\n· 본문 근거: Along with preventing damaged items from becoming e-waste ~ (수리 카페가 전자 쓰레기를 막아 줌)\n채점 ▶ 정확해야 5점 · 표기만 다르면 선생님 확인\n포인트 ▶ Were it not for = But for = Without (현재 사실 반대) / Had it not been for (과거 사실 반대)"))
# ───────── 논술형 2. 10월 37 → 어법 4문장 고쳐 쓰기 ─────────
I.append(W('10월 모고 37', '다음 글을 읽고, 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "(A) " + U('Reappraisal might present a particularly effective avenue to regulating emotions because of it transforms emotions at their root.') + " Take, for example, someone who is going through a divorce. (B) " + U('This is often an adverse event, and yet, it can construe in different ways.') + " One might view it as an overpowering loss that will mark one's family for life. (C) " + U('Alternatively, one might see it as something that is painful but that might lead to positively outcomes in the long run.') + " As a result of these different construals, one might feel different emotions. (…) (D) " + U("When repeating over time, these short-term emotional consequences of reappraisal might accumulate to shape people's psychological health.") + " Thereby, reappraisal might be a key to resilience.")),
 '조건1. 밑줄 친 각 문장의 어법상 오류인 부분 한 개를 찾아 고쳐 쓸 것.<br>조건2. 어법상 오류 부분을 수정하여 문장 전체를 다시 작성할 것.',
 [('(A)', 1, ['Reappraisal might present a particularly effective avenue to regulating emotions because it transforms emotions at their root.'], [], True),
  ('(B)', 1, ['This is often an adverse event, and yet, it can be construed in different ways.'], ['This is often an adverse event, and yet it can be construed in different ways.'], True),
  ('(C)', 1, ['Alternatively, one might see it as something that is painful but that might lead to positive outcomes in the long run.'], [], True),
  ('(D)', 1, ["When repeated over time, these short-term emotional consequences of reappraisal might accumulate to shape people's psychological health."], [], True)],
 '(A) because of → because (B) can construe → can be construed (C) positively → positive (D) repeating → repeated',
 "핵심 ▶ (A) 뒤에 절(it transforms ~)이 오므로 전치사 because of ✘ 접속사 because ⭕\n(B) 이혼이 '해석되는' 것 → 수동태 can be construed ⭕\n(C) 명사 outcomes를 꾸미는 건 형용사 → positive ⭕\n(D) 결과들이 '반복되는' 것 → When (they are) repeated ⭕\n채점 ▶ 문장마다 1점 · 표기만 다르면 선생님 확인\n포인트 ▶ because + 절 / because of + 명사(구) · 접속사 뒤 분사는 주어와 능동·수동 관계로"))
# ───────── 논술형 3. 10월 32 → 첫 글자 요약어 ─────────
I.append(W('10월 모고 32', '다음 글을 아래와 같이 요약하고자 한다. 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "If we understand mass culture as a weakening factor of the cultural ties that unite people to their traditions, mass culture weakens the intermediary institutions in society (e.g. the family or the school), diminishing their role and overlapping these institutions. For example, courts are traditional social institutions and important for the normal and harmonious functioning of collective life. However, when people turn to social networks to put pressure on judicial decisions in certain mediated and politicized processes, this practice is popularized and becomes a habitual form of culture, which is harmful. Justice must not be done in the public square, which today is converted into a virtual dimension, the social networks. In a democratic state of law, the appropriate place to judge and make justice is the court and in a way that is immune to popular pressure.")) +
 BOX("Mass culture (A) " + first('weakens') + " intermediary institutions such as courts. When people use social networks to (B) " + first('influence') + " judicial decisions, the practice turns into a (C) " + first('habitual') + " form of culture, which is harmful. In a democratic state, justice should be done in (D) " + first('courts') + ", which must remain (E) " + first('immune') + " to popular pressure."),
 '조건1. 요약문 (A)~(E)에 들어갈 말로 가장 적절한 것을 주어진 철자로 시작하여 쓰시오. (밑줄 수 = 나머지 글자 수)<br>조건2. 한 단어로만 쓰시오.',
 [('(A)', 1, ['weakens'], [], False), ('(B)', 1, ['influence'], [], False), ('(C)', 1, ['habitual'], [], False), ('(D)', 1, ['courts'], [], False), ('(E)', 1, ['immune'], [], False)],
 '(A) weakens (B) influence (C) habitual (D) courts (E) immune',
 "핵심 ▶ (A) mass culture weakens the intermediary institutions (주어 단수 → weakens) (B) put pressure on judicial decisions = 판결에 영향을 주다 → influence (C) becomes a habitual form of culture (D) the appropriate place to judge ~ is the court → in courts (E) in a way that is immune to popular pressure\n채점 ▶ 칸마다 1점, 철자가 틀리면 0점\n포인트 ▶ 원래 빈칸(32번) 지문 → 첫 글자 요약어. 동사는 주어 수에 맞게(weakens)"))
# ───────── 논술형 4. 10월 39 → 요약문 빈칸(본문 단어 변형) ─────────
I.append(W('10월 모고 39', '다음 글을 아래와 같이 요약하고자 한다. 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "Like all historians, social historians draw from a variety of primary sources. Social history often emphasizes ordinary people rather than elites. Yet, in most places and times, non-elites lacked access to education and, thus, did not produce substantial amounts of documentation. Even when they did produce documentation, these materials rarely ended up in archives where they could be preserved and made available to researchers. Because of such biases in the historical record, social historians have to be very creative in their work. Like other historians, social historians analyze textual sources produced by government officials, employers, and other elites. Yet rather than simply take such sources at face value, they read them “against the grain.” So, for example, a social historian will read legal documents not only for the “facts” provided by slaveowners; she will also examine the silences, interruptions, rumors, and other details that offer hints about the enslaved peoples’ attitudes and actions.")) +
 BOX("Because non-elites (A) ________ access to education and their records were (B) ________ preserved in archives, social historians, who (C) ________ ordinary people, must (D) ________ elite sources against the grain, treating silences and rumors as (E) ________ of the enslaved peoples' attitudes."),
 '조건1. 요약문에 들어갈 어휘를 본문에서 찾아 쓸 것.<br>조건2. 빈칸 단어는 각기 다른 단어로 쓸 것.<br>조건3. 필요시 문맥 및 어법에 맞게 변형할 것. (※칸당 한 단어)',
 [('(A)', 1, ['lacked'], [], False), ('(B)', 1, ['rarely'], [], False), ('(C)', 1, ['emphasize'], ['emphasise'], False), ('(D)', 1, ['read', 'analyze'], ['analyse'], False), ('(E)', 1, ['hints'], [], False)],
 '(A) lacked (B) rarely (C) emphasize (D) read (또는 analyze) (E) hints',
 "핵심 ▶ (A) non-elites lacked access to education (과거) (B) these materials rarely ended up in archives → rarely preserved (C) Social history emphasizes ordinary people → 주어 who(= social historians, 복수) → emphasize (D) they read them against the grain (analyze도 정답) (E) details that offer hints about ~ → as hints of(복수)\n채점 ▶ 칸마다 1점 · (D)는 read·analyze 둘 다 정답\n포인트 ▶ 관계대명사 who의 선행사(social historians, 복수)에 동사 수 맞추기 — emphasizes ✘"))
# ───────── 논술형 5. 3과 ❹ → 배열 영작 ─────────
I.append(W('3과 ❹', '다음 글을 읽고, FPTP 방식의 약점을 요약한 아래 문장의 빈칸을 조건에 맞게 완성하시오.', BOX(P(
 "The FPTP method is the simplest of the three methods. Voters are given several options, and whichever gets the most first-preference votes wins. Neither the second nor third preference matters at all, so they are ignored. (…) The FPTP method is uncomplicated and easy to understand, but it has a significant weakness. It is possible to win a vote without the support of the majority. That was the case here. According to the results of the FPTP method, the council's choice was to hold a charity concert. However, only 8 out of 20 council members chose the charity concert as their first preference, which equaled 40% of the total votes.")) +
 BOX("Under the FPTP technique, the charity concert won ______________________________________."),
 '조건1. 아래 [보기]에 주어진 단어 및 어구들을 모두 한 번씩만 사용할 것. (단어 추가 불가)<br>조건2. 문맥과 어법에 맞게 [보기]에 주어진 단어 중 3개의 형태를 반드시 변형할 것.<br>조건3. 변형 시 to부정사는 사용하지 말 것.<br>조건4. not A but B 구문을 활용할 것.<br>조건5. 답안 작성 시 요약문 전체를 쓰지 말고, 빈칸에 들어갈 내용만 기재할 것.<br>[보기] not / but / because / because of / it / garner / the support of / the majority / the / many / first-preference vote / simply',
 [('', 6, ['not because of the support of the majority but simply because it garnered the most first-preference votes'], [], True)],
 'not because of the support of the majority but simply because it garnered the most first-preference votes',
 "핵심 ▶ 본문: It is possible to win a vote without the support of the majority. / whichever gets the most first-preference votes wins\n· not A but B: not because of + 명사구 / but (simply) because + 절\n· 변형 3개: garner → garnered(과거, garner = acquire 어휘 프린트: 표를 얻다), many → most(최상급 the most), vote → votes(복수) · simply는 because 앞\n· 앞부분: 과반의 지지 때문이 아니라 / 뒷부분: 단지 1지망 표를 가장 많이 받았기 때문에\n채점 ▶ 빈칸 전체가 맞아야 6점 · 표기만 다르면 선생님 확인\n포인트 ▶ because of + 명사(구) / because + 주어 + 동사 — not A but B로 둘을 짝지을 때 형태 구분"))
check(I, KEY)

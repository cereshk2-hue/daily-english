# 12/16 대진고2 최종 예상 2회 (djvx5) — set4와 같은 방침, 다른 지문·다른 유형
from xcommon import *
KEY = '①②③①②④⑤①②③⑤④①③②④⑤③④⑤'
import xcommon as _xc
_k = [0]
def M(src, stem, body, opts, ans, core, notes, point):   # 정답 위치를 KEY에 맞게 옮김(번호 선지·순서 선지는 그대로 — KEY가 맞춰져 있음)
    t = C.index(KEY[_k[0]]); _k[0] += 1
    if opts != list(C) and '(A) – (C) – (B)' not in opts:
        o = list(opts); n = list(notes); a, an = o.pop(ans), n.pop(ans); o.insert(t, a); n.insert(t, an); opts, notes, ans = o, n, t
    return _xc.M(src, stem, body, opts, ans, core, notes, point)
I = []
# ───── [1~3] 4과 ❻ ─────
I.append(G('[1~3] 다음 글을 읽고 물음에 답하시오.', P(
 "When consumers are provided with the right tools and materials, along with some useful advice, they can mend much of the damage that (A) [ <b>arises</b> / <b>vanishes</b> ] in electronic products by themselves. This is precisely why Repair Cafés were launched. They are free meeting spots where people can gather and fix their broken devices, staffed by volunteer experts who offer technical advice and show visitors how to repair things. The first Repair Café opened in Amsterdam, the Netherlands, in 2009, and it was such a success that the idea soon spread to (B) [ <b>adjacent</b> / <b>remote</b> ] countries. Before long, Repair Cafés were operating in more than 30 countries.",
 "Besides keeping damaged items from turning into e-waste, the cafés encourage people to share their (C) [ <b>priceless</b> / <b>worthless</b> ] skills and knowledge about the repair and upkeep of electronics. Their popularity keeps growing, with more and more people signing up as volunteers. By offering spaces for learning, Repair Cafés enable individuals to maintain their devices and prolong their lifespans, while cultivating a sustainable outlook that could have an enormous positive impact on our future.")))
I.append(M('4과 ❻', '위 글의 (A), (B), (C)의 각 네모 안에서 문맥에 맞는 낱말로 가장 적절한 것은?', '',
 ['vanishes – remote – worthless', 'arises – remote – priceless', 'arises – adjacent – priceless', 'vanishes – adjacent – priceless', 'arises – adjacent – worthless'], 2,
 "(A) 제품에 '생기는' 손상 (B) 곧 '이웃' 나라로 퍼짐 (C) 나눌 만한 '매우 귀중한' 기술",
 ['✘ 셋 다 반대', '✘ (B) remote(먼)는 soon spread와 어울리지 않음(원문 neighboring)', '✔ arises – adjacent – priceless', '✘ (A) vanish(사라지다)면 고칠 필요 없음', '✘ (C) worthless(가치 없는) ↔ invaluable'],
 "어휘 프린트: occur = arise · neighboring = adjacent · invaluable = priceless ↔ worthless (invaluable은 '가치 없는'이 아님!)"))
I.append(M('4과 ❻', '위 글의 내용과 일치하는 것을 [보기]에서 모두 고른 것은?',
 BOX(P("ⓐ Visitors to Repair Cafés must pay a small fee for expert advice.",
       "ⓑ The experts at Repair Cafés teach people how to fix things themselves.",
       "ⓒ The first Repair Café appeared outside Europe before reaching the Netherlands.",
       "ⓓ Repair Cafés help keep damaged items out of the e-waste stream.",
       "ⓔ The number of volunteers at Repair Cafés has been declining.")),
 ['ⓐ, ⓑ', 'ⓑ, ⓒ', 'ⓒ, ⓔ', 'ⓐ, ⓓ', 'ⓑ, ⓓ'], 4,
 "ⓑ show visitors how to repair things ✔ · ⓓ keeping damaged items from turning into e-waste ✔",
 ['✘ ⓐ free meeting spots', '✘ ⓒ 첫 카페는 암스테르담', '✘ 둘 다 틀림(ⓔ 자원봉사자는 늘고 있음)', '✘ ⓐ 틀림', '✔ ⓑ, ⓓ'],
 "선지 바꿔 말하기: keep ~ out of the e-waste stream = keep ~ from turning into e-waste"))
I.append(M('4과 ❻', '위 글의 제목으로 가장 적절한 것은?', '',
 ['Why Electronic Devices Break So Easily', 'Fixing Together: Cafés That Keep Devices Alive Longer', 'How Volunteers Make Money by Fixing Devices',
  'Amsterdam: The World Capital of Recycling', 'The Rising Cost of Professional Repair Services'], 1,
 "함께 모여 고치는 무료 공간 → 기기 수명 연장 + 지속 가능한 관점",
 ['✘ 고장 원인 아님', '✔ fixing together · keep devices alive longer = prolong lifespans', '✘ 자원봉사 = 무보수', '✘ 재활용 수도 아님', '✘ 수리비 언급 없음'],
 "어휘 프린트: extend = prolong · foster = cultivate · perspective = outlook"))
I.append(M('3과 ❻', '다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "Finally, the council tallied the ballots with the Condorcet method, which contrasts voters' preferences between every possible pair of options. There were three pairs to weigh: A vs. B, B vs. C, and A vs. C. The members favored A over B by 11 to 9; 11 people put A ahead of B, voting ABC, ACB, or CAB, while 9 put B ahead of A. Curiously, B beat C by the identical margin, and A also beat C by 11 to 9. Since option A, the art show, was favored over both of the other options, it was declared the winner. Besides being intricate, however, the Condorcet method sometimes fails to produce a winner, which is especially likely in elections encompassing numerous options, where no option may be clearly favored over the rest.")) +
 BOX("→ The Condorcet method picks the option that (A) ________ every other option in one-on-one comparisons, but its complexity and occasional (B) ________ to choose a winner are drawbacks."),
 ['loses to – ability', 'loses to – inability', 'defeats – willingness', 'defeats – inability', 'matches – ability'], 3,
 "짝끼리 비교해 다른 모든 선택지를 '이기는'(defeats) 것 / 가끔 승자를 못 고르는 '무능'(inability = fails to)",
 ['✘ 둘 다 반대', '✘ (A) loses to(~에게 지다)', '✘ (B) willingness', '✔ defeats – inability', '✘ (A)(B)'],
 "어휘 프린트: compare = contrast · contain = encompass · complex = intricate · weakness = drawback"))
I.append(M('3과 ❶', '다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "We make countless personal choices in our lives, from whom to eat lunch with to which career to strive for. There are many occasions, however, when we must reach decisions as a group, and group decision-making is ________, since it encompasses numerous voices with diverging views. Voting is frequently employed to make collective decisions more impartial and economical, and a variety of voting techniques have been devised over time. The following story demonstrates how these different methods operate.")),
 ['far less demanding than choosing alone', 'not as straightforward as our individual choices', 'usually decided by a single leader',
  'the most efficient way to settle conflicts', 'rarely affected by differing opinions'], 1,
 "여러 목소리·다른 의견이 얽힘 → 개인의 선택만큼 '단순하지 않다'",
 ['✘ 반대 — 더 힘듦', '✔ not as simple as our personal choices', '✘ 투표로 결정', '✘ 효율은 투표의 목적일 뿐', '✘ 반대 — 의견이 다름'],
 "어휘 프린트: pursue = strive for · differ = diverge · fair = impartial · efficient = economical · uncomplicated = straightforward"))
I.append(M('4과 ❶', '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?',
 BOX("On her way to a study group meeting, Liz unintentionally dropped her laptop on the street, badly impairing it.") + BOX(P(
 "(A) Under such circumstances, dumping the old laptop and buying a new one might look like the more sensible option.",
 "(B) In reality, though, that may not be the wisest move, for if Liz throws it in the trash, she will be playing a part in a serious problem: e-waste.",
 "(C) It still turns on, but the screen is fractured and several keys do not work. She could get it fixed, yet she is wavering, since repairs are often costly and slow, and the laptop is about five years old anyway.")),
 ['(A) – (C) – (B)', '(B) – (A) – (C)', '(B) – (C) – (A)', '(C) – (A) – (B)', '(C) – (B) – (A)'], 3,
 "고장 → (C) 상태·망설임 이유 → (A) 그런 상황(such circumstances)에선 새로 사는 게 나아 보임 → (B) 하지만 실제로는 e-waste 문제",
 ['✘ (A)의 such circumstances는 (C) 뒤', '✘ (B)의 that은 (A)의 선택', '✘ (B) 먼저 ✘', '✔ (C) – (A) – (B)', '✘ (B)가 (A) 앞에 올 수 없음'],
 "어휘 프린트: accidentally = unintentionally · damage = impair · crack = fracture · hesitate = waver · reasonable = sensible · contribute = play a part in"))
I.append(M('4과 ❺', '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', BOX(P(
 "The index was created to have two beneficial effects. First, it allows consumers ① " + U('to make') + " informed decisions when ② " + U('purchasing') + " new devices and appliances. Second, it motivates manufacturers to make their products ③ " + U('easier') + " to repair. Consequently, with fewer electronic and electrical goods ④ " + U('ending up') + " in its landfills, France can expect to shift toward a more sustainable society. The index's impact, however, is likely to extend far beyond France: in a global economy, any company that ⑤ " + U('want') + " to sell its appliances on the French market will have to label its products according to the index.")),
 list(C), 4,
 "주격 관계대명사 that의 선행사 any company(단수) → wants",
 ['✔ allow + O + to-v', '✔ when + -ing(능동 분사)', '✔ make + O + 비교급 형용사', '✔ with + 명사 + 현재분사', '✘ want → wants'],
 "관계사절 동사는 선행사에 수일치"))
I.append(M('10월 모고 21', '(A), (B), (C)의 각 네모 안에서 문맥에 맞는 낱말로 가장 적절한 것은?', BOX(P(
 "To see how borrowing and lending alter a person's outlook, consider what an interest rate does to our perception of time. Suppose you lend to someone at 10 percent a year for five years. This rate (A) [ <b>signifies</b> / <b>hides</b> ] that the money lent has a cost reflecting the risk of your not being repaid and what you give up by not spending it yourself. The longer the loan is (B) [ <b>prolonged</b> / <b>curtailed</b> ], the greater the chance that you won't be paid back, as repayment lies further in an unknowable future, and the longer you must wait to spend the money. To make lending worthwhile, money must carry a price, one that (C) [ <b>excludes</b> / <b>incorporates</b> ] the value of time. A bird in the hand is worth two in the bush.")),
 ['hides – curtailed – excludes', 'signifies – curtailed – incorporates', 'hides – prolonged – incorporates', 'signifies – prolonged – incorporates', 'signifies – prolonged – excludes'], 3,
 "(A) 이자율이 비용을 '나타냄' (B) 대출이 '길어질수록' (C) 가격이 시간의 가치를 '포함함'(factors in)",
 ['✘ 셋 다 반대', '✘ (B) curtail(줄이다) ↔ extend', '✘ (A) hide ↔ indicate', '✔ signifies – prolonged – incorporates', '✘ (C) exclude ↔ contain'],
 "어휘 프린트: indicate = signify ↔ hide · extend = prolong ↔ curtail · contain = incorporate ↔ exclude"))
I.append(M('10월 모고 22', '다음 글의 요지로 가장 적절한 것은?', BOX(P(
 "Social and environmental responsibility has become an increasingly crucial ethical concern for content creators. As global awareness of social, environmental, and sustainability issues grows, many creators are urged to consider the broader impact of their work, which includes tackling topics such as climate change, social justice, and ethical consumerism. Since creators have a platform that can sway their audience's attitudes and behaviors, they bear a responsibility to use it for positive change; promoting eco-friendly products or backing causes related to equality and justice can raise awareness and bring about meaningful social impact. Ethical creators, therefore, not only promote their products or services but also weigh the values and causes they support, making sure their content corresponds with their social and environmental principles.")),
 ['콘텐츠 제작자는 사회 문제보다 제품 홍보에 집중해야 한다.', '콘텐츠 제작자는 영향력을 활용해 사회·환경에 긍정적인 변화를 이끌 책임이 있다.', '기후 변화 문제는 전문가가 다루어야 할 영역이다.',
  '친환경 제품은 가격이 높아 대중화가 어렵다.', '제작자의 수익은 시청자의 태도 변화에 달려 있다.'], 1,
 "제작자는 청중에게 영향을 미치는 플랫폼이 있으므로 그것을 긍정적 변화에 쓸 책임이 있다",
 ['✘ 홍보만이 아니라 가치도 고려', '✔ responsibility to use it for positive change', '✘ 언급 없음', '✘ 가격 언급 없음', '✘ 수익 언급 없음'],
 "어휘 프린트: significant = crucial · address = tackle · generate = bring about · weigh = evaluate · match = correspond"))
# ───── 10. 10월 20 → 문맥상 낱말 ─────
I.append(M('10월 모고 20', '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', BOX(P(
 "Every life holds countless potentials. When parents behave like gardeners — preparing good ground and letting children develop in their own time — children will ① " + U('spontaneously') + " investigate their world, growing curious, inventive, and self-reliant; they embrace life, welcome challenges, and take the lead. When parents act like carpenters instead, forever cutting children to fit a pattern in their heads, the children steadily give up their autonomy and grow ② " + U('accustomed') + " to obeying orders. Later, such children easily lose their way, having relied on others to plan for them rather than ③ " + U('passively') + " selecting their own route. Parents, then, should offer what gardeners offer — sunshine, water, and rich earth — so that children may ④ " + U('flourish') + " naturally, instead of sculpting a \"flawless\" product to suit themselves. Education ⑤ " + U('ultimately') + " begins with understanding life and helping each child draw a personal \"map\" for an intricate world.")),
 list(C), 2,
 "스스로 길을 '능동적으로'(actively) 고르는 대신 → passively(수동적으로)는 반대",
 ['✔ 자발적으로', '✔ 익숙해진', '✘ passively → actively', '✔ 번성하다(grow naturally)', '✔ 결국(ultimately = in the end)'],
 "어휘 프린트: ultimately = eventually · complex = intricate"))
# ───── 11. 10월 31 → 어법(비틀기) ─────
I.append(M('10월 모고 31', '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', BOX(P(
 "Eighty years of life amount to roughly twenty-nine thousand days, and most of the conduct ① " + U('crammed') + " into them follows routines formed long ago and hardly ever checked. That is no cause for despair; from another angle, it is a marvel of design. If you ② " + U('had') + " to pick every step, every grip of a fork, and every word on purpose, you would never get up in the morning. Deliberate thought is much too slow and expensive ③ " + U('to manage') + " an entire life as it happens, and a creature that attempted it would lose to one that didn't. Automation is exactly ④ " + U('what') + " lets the captain come up on deck only for the rare problems that demand his attention. Running on autopilot is no defect in our makeup; it is perhaps our key feature, the very thing that ⑤ " + U('make') + " a complicated life manageable.")),
 list(C), 4,
 "선행사 the thing(단수) → 주격 관계대명사 that + makes",
 ['✔ the conduct (which is) crammed — 행동이 담긴(수동)', '✔ 가정법 과거 If + 과거, would + 원형', '✔ too ~ to-v', '✔ what = the thing that(선행사 없음)', '✘ make → makes'],
 "관계사절 동사 수일치 · what vs that"))
# ───── 12. 10월 30 → 빈칸 ─────
I.append(M('10월 모고 30', '다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "A study by Eva McMahan, a professor of speech communication, confirmed the dominance of nonverbal signals. The effect was particularly evident when adults faced conflicting messages, in which the content of the verbal and nonverbal messages diverged. Attempts to manipulate someone with words are therefore likely to fail if ________. When someone says they enjoy spending time with you while looking away and forcing a smile, you are less inclined to believe them. Likewise, when a colleague tells you with a grumpy face that they were happy to cover your workload during your illness, you may doubt that they enjoyed filling in for you.")),
 ['the listener has known the speaker for a long time', 'the words are spoken too quickly to understand', 'the body language that goes with them contradicts the spoken message',
  'the message contains too many difficult expressions', 'the speaker repeats the same message several times'], 2,
 "사람들은 비언어 메시지를 더 믿음 → 말을 '따르는 몸짓이 말과 모순되면' 조종 시도는 실패",
 ['✘ 언급 없음', '✘ 속도 언급 없음', '✔ the accompanying nonverbal communication does not match the spoken message', '✘ 어려운 표현 언급 없음', '✘ 반복 언급 없음'],
 "어휘 프린트: obvious = evident · differ = diverge · conflict = contradict ↔ match"))
# ───── 13. 10월 32 → 요약 ─────
I.append(M('10월 모고 32', '다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "If we regard mass culture as a factor that loosens the bonds connecting people to their traditions, it weakens society's intermediary institutions, such as the family or the school, diminishing their role. Courts, for instance, are traditional institutions crucial to the harmonious functioning of collective life. Yet when people turn to social networks to pressure judicial decisions in certain politicized cases, the practice spreads and becomes a habitual part of culture, which is harmful. Justice must not be done in the public square, now converted into the virtual realm of social networks; in a democratic state of law, the proper place to judge is the court, in a manner immune to popular pressure.")) +
 BOX("→ Mass culture can (A) ________ traditional institutions, and courts in particular should remain (B) ________ by the online pressure of the public."),
 ['strengthen – unaffected', 'undermine – influenced', 'undermine – unaffected', 'restore – influenced', 'strengthen – shaped'], 2,
 "대중문화는 전통 기관을 '약화시킴' / 법원은 대중 압력에 '영향받지 않아야'(immune)",
 ['✘ (A) 반대', '✘ (B) 반대', '✔ undermine = weaken · unaffected = immune', '✘ 둘 다 반대', '✘ 둘 다 반대'],
 "immune to ~ = unaffected by ~"))
# ───── 14. 10월 33 → 순서 ─────
I.append(M('10월 모고 33', '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?',
 BOX("Instead of a set staircase of stages, human growth is now pictured as a continuous, adaptable journey, and at the center of this viewpoint stands the idea of plasticity.") + BOX(P(
 "(A) This concept challenges that rigid outlook by emphasizing that development continues across the entire lifespan, so every phase of life leaves room for adaptation, even if the extent of change varies.",
 "(B) Plasticity denotes the human capacity to change, adapt, and reorganize patterns of thinking, feeling, and behaving, showing that people are active agents rather than passive recipients of development.",
 "(C) In earlier views, by contrast, development was thought to occur mainly in childhood, with adulthood regarded as a period of stability and old age as a phase of decline.")),
 ['(A) – (C) – (B)', '(B) – (A) – (C)', '(B) – (C) – (A)', '(C) – (A) – (B)', '(C) – (B) – (A)'], 2,
 "가소성 소개 → (B) 정의 → (C) 그와 달리 예전 관점 → (A) This concept가 그 경직된 관점(that rigid outlook)에 도전",
 ['✘ (A)의 that rigid outlook은 (C) 뒤', '✘ (A)가 (C) 앞에 올 수 없음', '✔ (B) – (C) – (A)', '✘ (C)의 by contrast는 (B) 뒤', '✘ (A)가 마지막이어야'],
 "어휘 프린트: perspective = viewpoint, outlook"))
# ───── 15. 10월 34 → 제목 ─────
I.append(M('10월 모고 34', '다음 글의 제목으로 가장 적절한 것은?', BOX(P(
 "Social media has altered business, politics, and friendship, making \"going viral\" a household phrase, and the global financial system links every bank and countless households, leaving us vulnerable to errors made across the world. As professor Rita McGrath explains, institutions were once separate and so buffered from mistakes beyond their walls, but that is no longer the case. As computing power has grown cheaper, the digitization of information has expanded hugely, and smart systems that communicate autonomously have spawned endless potential breakdowns. This interdependence breeds complex failure: when things that used to be kept apart collide, it becomes far harder to foresee what will happen next, because interconnection instantly spreads the impact of small failures.")),
 ['Going Viral: The Secret of Successful Social Media', 'Smart Systems That Never Break Down', 'How Banks Protect Households from Global Risks',
  'Connected and Exposed: Why Small Errors Now Spread Fast', 'Separate Institutions: A Thing of the Past Worth Restoring'], 3,
 "연결(상호 의존)이 커질수록 작은 실패가 곧바로 퍼져 복잡한 실패의 온상이 됨",
 ['✘ 바이럴 성공 비결 아님', '✘ 반대 — 고장 가능성 증가', '✘ 반대 — 취약해짐', '✔ connected and exposed(vulnerable) · small errors spread fast', '✘ 되돌리자는 주장 없음'],
 "어휘 프린트: generate = spawn · predict = foresee · conflict = collide"))
# ───── 16. 10월 35 → 불일치 ─────
I.append(M('10월 모고 35', '다음 글의 내용과 일치하지 <u>않는</u> 것은?', BOX(P(
 "Scientific developments and new technologies in medicine have yielded enormous progress in the treatment and prevention of infectious diseases. Alexander Fleming's discovery of penicillin in 1928, for which he was later awarded the Nobel Prize, was one of the greatest breakthroughs in the fight against them. Around 1796, Edward Jenner found that people were shielded from the deadly smallpox virus after being exposed to cowpox, which is innocuous to humans. Laboratory-developed vaccines have contributed hugely to reducing the burden of bacterial and viral diseases and have even eradicated the smallpox virus. For other infectious diseases, such as cholera and malaria, control and hygiene measures have eased their burden, while for still others, treatment therapies have turned once-deadly viral diseases into chronic but manageable ones.")),
 ['Fleming received the Nobel Prize some time after discovering penicillin.', 'Jenner\'s finding came more than a century before Fleming\'s discovery.', 'Cowpox causes serious illness in humans who are exposed to it.',
  'Vaccines have helped eliminate a type of virus completely.', 'Some viral diseases that used to be fatal can now be managed.'], 2,
 "cowpox는 인간에게 무해(innocuous) → 심각한 병 ✘",
 ['✔ later awarded', '✔ 1796 → 1928(130년 넘게 차이)', '✘ innocuous = harmless ↔ toxic', '✔ eradicated poxvirus', '✔ once-deadly → manageable'],
 "어휘 프린트: toxic = lethal ↔ innocuous, harmless · eliminate = eradicate"))
# ───── 17. 10월 40 → 어법(비틀기) ─────
I.append(M('10월 모고 40', '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', BOX(P(
 "Over time, dolphin brains have developed regions set aside for echolocation, ① " + U('enabling') + " the animals to handle sound information faster and at lower energy cost. Signals picked up by the ears race to the auditory cortex, the part of the brain ② " + U('responsible') + " for sound. What sets dolphins apart from most mammals is that this cortex is divided into separate zones, some of ③ " + U('which') + " track when echoes return while others attend to their pitch or strength. Thanks to this division, echoes are dealt with in parallel rather than ④ " + U('one by one') + ". Much as workers on an assembly line share out tasks, the zones split the job, which eases the mental burden and lets dolphins ⑤ " + U('to react') + " swiftly to shifts around them.")),
 list(C), 4,
 "사역동사 let + 목적어 + 동사원형 → to react ✘ react ⭕",
 ['✔ 결과의 분사구문(능동)', '✔ the part of the brain (which is) responsible for', '✔ 수량 + of which(접속사 역할)', '✔ in parallel과 대조(하나씩)', '✘ to react → react'],
 "let / make / have + O + 동사원형 · some of which는 맞는 표현(them이면 틀림)"))
# ───── 18. 10월 38 → 삽입 ─────
I.append(M('10월 모고 38', '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?',
 BOX("We cannot apply a single \"one size fits all\" standard to everyone, because water serves so many diverse purposes.") + BOX(P(
 "Calling water \"clean\" means more than saying it looks like an ordinary glass of water. ( ① ) Water quality hinges on meeting a particular set of criteria, or \"benchmarks,\" which specify how much physical, chemical, or biological material may be present. ( ② ) These guidelines ensure that water is safe for whatever we intend to do with it, whether drinking it at home, irrigating crops on a farm, or running it through a huge industrial boiler. ( ③ ) The water that cools a giant power plant generator, for instance, need not be as pure as the water you drink from your kitchen tap. ( ④ ) That is why organizations set different \"safety limits\" depending on how the water will be used. ( ⑤ )")),
 list(C), 2,
 "용도가 다양함(마시기·관개·보일러) → 주어진 문장(하나의 기준 불가) → for instance 발전기 냉각수 예",
 ['✘ 아직 용도 이야기 전', '✘ 기준 설명 중', '✔ 다양한 용도 나열 뒤, for instance 예시 앞', '✘ 예시 뒤 결론 앞이면 for instance가 근거 없이 나옴', '✘ 결론 뒤'],
 "주어진 문장(일반 원칙) → for instance(구체 예) 순서"))
# ───── 19. 10월 39 → 빈칸 ─────
I.append(M('10월 모고 39', '다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?', BOX(P(
 "Like all historians, social historians rely on a variety of primary sources. Social history often centers on ordinary people rather than elites, yet in most times and places non-elites lacked access to education and seldom produced much documentation; even when they did, such materials rarely ended up in archives. Because of these biases in the historical record, social historians must ________. They study texts written by officials, employers, and other elites, but instead of taking them at face value, they read them \"against the grain,\" scrutinizing not only the \"facts\" offered by slaveowners but also the silences, rumors, and other details that hint at the attitudes of the enslaved.")),
 ['rely solely on official government records', 'be especially inventive in how they use their sources', 'avoid documents written by the powerful',
  'focus on the lives of elites instead', 'wait until new archives are discovered'], 1,
 "기록이 엘리트 쪽으로 치우침 → 자료를 다루는 데 매우 창의적이어야(have to be very creative)",
 ['✘ 결을 거슬러 읽음', '✔ inventive = creative', '✘ 엘리트 문서도 분석함', '✘ 반대 — 평범한 사람 중심', '✘ 언급 없음'],
 "어휘 프린트: innovative = inventive · examine = scrutinize"))
# ───── [20, 논술형 1] 3과 ❼ ─────
I.append(G('[20, 논술형 1] 다음 글을 읽고 물음에 답하시오.', P(
 "Rather than all the methods converging on a single option and simplifying the council's choice, the winner varied with each method. After a long, passionate discussion with Ms. Akers, the members opted for the Condorcet method, as they liked the idea of contrasting each option directly with the others, and everyone agreed they had learned a great deal about voting systems. ______________________________. No voting system is impeccable or plainly superior to another, and whichever we select will have pros and cons. Ultimately, understanding all the possible methods and evaluating their strengths and drawbacks allows us to grasp the decision-making process better, and the better we understand it, the more likely we are to become better decision-makers ourselves.")))
I.append(M('3과 ❼', '위 글의 요지로 가장 적절한 것은?', '',
 ['The Condorcet method is clearly superior to all other voting systems.', 'Voting systems should be kept as simple as possible to avoid conflict.',
  'Understanding the strengths and weaknesses of voting methods makes us better decision-makers.', 'Student councils should always follow their advisor\'s advice.', 'Voters prefer methods that compare each option directly.'], 2,
 "완벽한 방식은 없음 → 여러 방식의 장단점을 이해하면 더 나은 의사 결정자가 됨",
 ['✘ 어느 것도 확실히 우월하지 않음', '✘ 일부 사람들의 의견일 뿐', '✔ understanding ~ and evaluating ~ → better decision-makers', '✘ 언급 없음', '✘ 이 학생회의 이유일 뿐'],
 "어휘 프린트: weigh = evaluate · weakness = drawback · flawless = impeccable · intense = passionate"))
I.append(W('3과 ❼', '위 글의 빈칸에 들어갈 말을 아래 조건에 맞게 영작하시오.',
 BOX('[이상적인 투표 방법을 선택하는 것이 복잡하고 힘든 과제라는 것은 분명하다]'),
 '조건1. 위 우리말을 참고하여 정확하게 영작할 것.<br>조건2. 가주어 It을 쓸 것.<br>조건3. [보기]의 단어(어휘 프린트 유의어)를 모두 이용하되, 필요시 형태를 바꾸거나 단어를 추가할 것.<br>[보기] evident / select / optimal / voting method / intricate / demanding / task',
 [('', 5, ['It is evident that selecting an optimal voting method is an intricate and demanding task', 'It is evident that selecting the optimal voting method is an intricate and demanding task', 'It is evident that selecting an optimal voting method is a demanding and intricate task', 'It is evident that selecting the optimal voting method is a demanding and intricate task'], [], True)],
 'It is evident that selecting an optimal voting method is an intricate and demanding task',
 "핵심 ▶ 본문: It is obvious that choosing an ideal voting method is a complex and challenging task.\n· 어휘 변형: obvious = evident · choose = select · ideal = optimal · complex = intricate · challenging = demanding\n· 가주어 It ~ that절 · 동명사 주어 selecting → 단수 is · an intricate(모음 소리 → an)\n포인트 ▶ 본문 단어(obvious·choosing·ideal…) 그대로 쓰면 조건 위반"))
# ───── 논술형 2. 10월 37 → 어법 4문장 고쳐 쓰기 ─────
I.append(W('10월 모고 37', '다음 글을 읽고, 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "(A) " + U('Reappraisal, which means changing the way one thinks about emotional situations, may be an especially effective way to regulate emotions because of it transforms emotions at their root.') + " Take, for example, someone going through a divorce. (B) " + U('Though often an adverse event, it can construe in different ways.') + " One might view it as an overwhelming loss, while another might see it as painful but capable of leading to positive outcomes. (C) " + U('The first construal may bring intense sadness and anger, whereas the second might bring the same emotions at lower levels, along with hope, strength, or gratitude, all of them are positive.') + " (D) " + U('When repeating over time, these short-term emotional effects might accumulate to shape people\'s psychological health.'))),
 '조건1. 밑줄 친 각 문장의 어법상 오류인 부분 한 개를 찾아 고쳐 쓸 것.<br>조건2. 어법상 오류 부분을 수정하여 문장 전체를 다시 작성할 것.',
 [('(A)', 1, ['Reappraisal, which means changing the way one thinks about emotional situations, may be an especially effective way to regulate emotions because it transforms emotions at their root.'], [], True),
  ('(B)', 1, ['Though often an adverse event, it can be construed in different ways.'], [], True),
  ('(C)', 1, ['The first construal may bring intense sadness and anger, whereas the second might bring the same emotions at lower levels, along with hope, strength, or gratitude, all of which are positive.', 'The first construal may bring intense sadness and anger, whereas the second might bring the same emotions at lower levels, along with hope, strength, or gratitude, all of them being positive.'], [], True),
  ('(D)', 1, ["When repeated over time, these short-term emotional effects might accumulate to shape people's psychological health.", "When they are repeated over time, these short-term emotional effects might accumulate to shape people's psychological health."], [], True)],
 '(A) because of it → because it (B) can construe → can be construed (C) all of them → all of which (D) repeating → repeated',
 "핵심 ▶ (A) because of + 명사 / because + 절 → 뒤에 주어 it + 동사가 있으므로 because\n(B) 사건이 '해석되는' 것 → 수동 can be construed\n(C) 접속사 없이 두 절 → all of which\n(D) 효과가 '반복되는' 것 → When (they are) repeated\n포인트 ▶ 다른 모고 지문에 접속사/전치사 · 수동 · 수량 + of which · 분사구문을 비틀어 넣음"))
# ───── 논술형 3. 10월 24 → 첫 글자 요약어 ─────
I.append(W('10월 모고 24', '다음 글을 아래와 같이 요약하고자 한다. 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "Consistent as he may be, some of Aristotle's ideas strike us today as strange. He had no trouble justifying slavery, and in his era philosophers enjoyed positions of great privilege and influence; because they devoted themselves to contemplating the highest human good, they were thought to deserve all the best things in life — an assertion that seems oddly self-serving. We should remember that every great thinker belongs to her own time and speaks to a particular audience, and Aristotle is certainly no exception. His idea of human flourishing would hardly be as inclusive as we would wish today, and his notion of right and good is best taken as an indicator of how the privileged elite of ancient Greece tended to see such matters. So, for all its merits, it is also deeply flawed.")) +
 BOX("Since every thinker is shaped by his or her own (A) " + first('time') + ", Aristotle's ideas reflect the (B) " + first('privileged') + " elite of ancient Greece; his view of human flourishing is not as (C) " + first('inclusive') + " as we would like, so although it has (D) " + first('merits') + ", it remains deeply (E) " + first('flawed') + "."),
 '조건1. 요약문 (A)~(E)에 들어갈 말로 가장 적절한 것을 주어진 철자로 시작하여 쓰시오. (밑줄 수 = 나머지 글자 수)<br>조건2. 한 단어로만 쓰시오.',
 [('(A)', 1, ['time'], [], False), ('(B)', 1, ['privileged'], [], False), ('(C)', 1, ['inclusive'], [], False), ('(D)', 1, ['merits'], [], False), ('(E)', 1, ['flawed'], [], False)],
 '(A) time (B) privileged (C) inclusive (D) merits (E) flawed',
 "핵심 ▶ (A) belongs to her own time (B) the privileged elite (C) not as inclusive as (D) for all its merits(장점, 복수) (E) deeply flawed\n포인트 ▶ 어휘 프린트: ideal ↔ flawed · flawless ↔ flawed"))
# ───── 논술형 4. 10월 23 → 요약 빈칸(본문 단어 변형) ─────
I.append(W('10월 모고 23', '다음 글을 아래와 같이 요약하고자 한다. 아래 조건에 맞게 답안을 작성하시오.', BOX(P(
 "Scientists who study the nervous systems of cephalopods estimate that an octopus has some five hundred million neurons. Remarkably, most of them are not concentrated in the central brain; more than half are distributed through the eight arms. Within each arm, clusters of nerve cells can steer intricate motions and respond to what the arm senses without waiting for orders, so the brain need not micromanage many actions. In this way the arms serve as smart extensions of the nervous system that handle the world first-hand. The suckers along each arm hold on tightly and can also detect chemicals on whatever they press against; marine biologists have found that this lets the animal collect chemical clues by contact. Put simply, an octopus can taste the things it touches.")) +
 BOX("An octopus's neurons are not (A) ________ in its brain but (B) ________ across its arms, which can (C) ________ to sensory input on their own; its suckers also (D) ________ chemical signals, so the octopus effectively gains a sense of (E) ________ through touch."),
 '조건1. 요약문에 들어갈 어휘를 본문에서 찾아 쓸 것.<br>조건2. 빈칸 단어는 각기 다른 단어로 쓸 것.<br>조건3. 필요시 문맥 및 어법에 맞게 변형할 것(품사·시제·단복수 변형 포함). (※칸당 한 단어)',
 [('(A)', 1, ['concentrated'], [], False), ('(B)', 1, ['distributed'], [], False), ('(C)', 1, ['respond'], [], False), ('(D)', 1, ['detect'], [], False), ('(E)', 1, ['taste'], [], False)],
 '(A) concentrated (B) distributed (C) respond (D) detect (E) taste',
 "핵심 ▶ (A) concentrated in the central brain (B) distributed throughout the arms (C) can + 동사원형 respond (D) suckers(복수) + detect (E) taste 동사 → 명사 a sense of taste\n포인트 ▶ 품사 바꾸기(taste 동사 → 명사)와 not A but B 병렬"))
# ───── 논술형 5. 4과 ❸ → 배열 영작(어휘 변형) ─────
I.append(W('4과 ❸', '다음 글을 읽고, 밑줄 친 우리말에 맞게 아래 조건에 따라 영작하시오.', BOX(P(
 "To safeguard consumer rights, the right-to-repair movement calls for four things. First, companies must make information about their products accessible to everyone. Second, third parties, individuals included, should be able to secure the parts and tools required for repairs. Third, the practice of preventing consumers from installing customized software on their own devices should be banned by law. Finally, <u>그것은 제조사들이 수리를 가능한 한 간단하게 만드는 방식으로 기기를 설계할 것을 요구한다.</u>")),
 '조건1. 아래 [보기]에 주어진 단어를 모두 한 번씩만 사용할 것. (단어 추가 불가)<br>조건2. 문맥과 어법에 맞게 [보기]의 단어 중 5개의 형태를 반드시 변형할 것.<br>[보기] it / require / that / manufacturer / design / device / in a way / that / render / repair / as / simple / as / possible',
 [('', 6, ['it requires that manufacturers design devices in a way that renders repairs as simple as possible'], [], True)],
 'it requires that manufacturers design devices in a way that renders repairs as simple as possible',
 "핵심 ▶ 본문: it demands that manufacturers design devices in a way that makes repairs as easy as possible\n· 어휘 변형: demand = require · make → render(yield = render) · easy → simple\n· require that + 주어 + (should) 동사원형 → design 그대로(designs ✘) — 변형하면 안 되는 함정\n· 변형 5개: requires · manufacturers · devices · renders(선행사 a way 단수) · repairs\n포인트 ▶ 요구 동사 that절의 동사원형 + 어휘 프린트 유의어"))
check(I, KEY)

# 12/10 20:00 안곡고2 적중예상 3회 (변형 지문 · 난이도 두 단계 ↑ · 논술 없음 · 선택형 24) — 실제 나올 만한 유형만, 선지를 촘촘하게
from spec import *
SUMB = lambda s: '<div class="sum"><p style="text-align:center;text-indent:0">⇩</p>%s</div>' % s
def blank(k, old, rep=None): return P(T(k, (old, rep if rep is not None else BL)))
I = []
I.append(free(src('ax5', '요지'), STEM['yoji'], P(T('ax5')), [
 '의학의 과학적 발전은 여러 방식으로 감염병의 위협을 크게 줄여 왔다.', '백신 개발은 감염병을 줄이는 유일하게 효과적인 방법이다.', '우연한 발견이 의학 발전의 가장 큰 원동력이었다.',
 '감염병을 없애려면 치료보다 위생 관리가 더 중요하다.', '만성 질환 관리가 감염병 예방보다 더 시급한 과제가 되었다.'],
 ['✔ 페니실린·백신·위생 조치·치료법 → 여러 방식의 큰 진전', "✘ '유일하게' ✘ — 위생·치료법도 효과", '✘ 우연 언급 없음', '✘ 둘을 비교하지 않음', '✘ 치명적 질병 → 관리 가능한 만성 질환이 된 것은 진전의 예'],
 'Scientific progress and new technologies in medicine have brought huge advances in treating and preventing infectious diseases.', '원래 무관 → 요지 [상]: 사례 하나만 말하는 선지·“유일한” 선지 지우기', en=False, hard=True))
I.append(mug(src('e10', '무관한 문장'), 'e10', 2, 'The clothing industry has recently begun using recycled fabrics to reduce the amount of waste it produces.',
 '기술의 매끄러움(seamlessness) 이야기 — 옷 솔기는 비유일 뿐, 의류 산업의 재활용 섬유는 무관', '원래 장문 → 무관한 문장 [상]: 비유 소재(옷)를 이용한 함정 문장'))
t3a_sl = [('and joined him', 'joined', 'joined', '', ''), ('trees were planted', 'were planted', 'planted', '', ''), ('protected them from', 'them', 'them', '', ''),
          ('were willing to', 'willing', 'willingly', '', ''), ('worked toward it', 'it', 'it', '', '')]
def cnt_build(pos):
    subs = []
    for i, (frag, ok, bad, a, b) in enumerate(t3a_sl):
        subs.append((frag, frag.replace(ok, '%s %s' % (CL[i], U(bad)), 1)))
    body = P(T('t3a', *(subs + [('a sense of community and belonging', BL)])))
    opts = ['1개', '2개', '3개', '4개', '5개']
    notes = ['✘', '✔ 정답 — 틀린 것 ⓑ · ⓓ 두 개', '✘', '✘', '✘']
    return body, opts, notes, '[상] ⓑ planted → were planted(나무가 심어진 것 · 수동) · ⓓ willingly → willing(be willing to)', '교과서 어법 틀린 것 개수 — ⓐ changed ~ and joined 병렬 ✔ · ⓒ trees → them ✔ · ⓔ a common goal → it ✔'
q = dict(src=src('t3a', '어법 개수·빈칸'), stem='윗글의 밑줄 친 ⓐ~ⓔ 중, 어법상 <u>틀린</u> 것의 개수는?', en=False, hard=True, allowed={1}, build=cnt_build, grp=GRP[3]); I.append(q)
q4 = free(src('t3a', '빈칸'), STEM['b34'], '', [
 'a feeling that they truly belonged together', 'a sense of pride in their artistic talent', 'a deeper understanding of how to care for trees', 'a way to earn extra money by planting trees', 'a stronger interest in local politics'],
 ['✔ brought the community together · shared a common goal → 함께 속해 있다는 느낌(소속감)', '✘ 예술적 재능 언급 없음', '✘ 나무를 돌봤지만 얻은 것은 공동체 의식', '✘ 돈 언급 없음', '✘ 정치 ✘'],
 'a sense of community and belonging', '교과서(바꿔 쓴 본문) 빈칸 — 정답은 본문 말을 바꿔 말한 것'); q4['shared'] = True; I.append(q4)
I.append(free(src('t2b', '일치 모두'), '다음 글의 내용과 일치하는 것을 &lt;보기&gt;에서 모두 고른 것은?', P(T('t2b')) +
 '<div class="given"><p class="dl">ⓐ The city of Kassel provided money for the project.</p><p class="dl">ⓑ Some people opposed the project because they thought trees would damage buildings.</p><p class="dl">ⓒ Many people doubted that 7,000 trees could really be planted in the city.</p><p class="dl">ⓓ Beuys stopped the project for a while because of the opposition.</p><p class="dl">ⓔ Beuys talked with people individually to encourage them to take part.</p></div>',
 ['ⓐ, ⓒ, ⓔ', 'ⓐ, ⓑ, ⓒ', 'ⓑ, ⓓ, ⓔ', 'ⓒ, ⓓ', 'ⓐ, ⓔ'],
 ['✔ ⓐ financial support · ⓒ doubted whether 7,000 trees could actually be planted · ⓔ spoke to people one by one', '✘ ⓑ 반대 이유 = 세금 낭비·쓸모없음(건물 피해 ✘)', '✘ ⓑ ⓓ(kept his faith — 멈춘 적 없음)', '✘ ⓓ', '✘ ⓒ도 일치 — 모두 골라야 함'],
 '일치 = ⓐ ⓒ ⓔ', '교과서 일치 모두 고르기 [상](영어 보기 · 바꿔 말하기)', hard=True))
I.append(free(src('t4', '주제'), STEM['topic'], P(T('t4')), [
 "how ordinary people's united efforts turned a disaster into a miracle", 'how volunteers helped rescue the birds and sea creatures of Taean', 'why the government asked citizens to clean the shoreline',
 "the effects of the oil spill on local residents' daily lives", 'the methods used to remove oil from sandy beaches'],
 ['✔ ordinary people · human chain · combined efforts → 기적 같은 회복', '✘ 생물은 피해 예시 — 구조 이야기 아님', '✘ 정부는 재난 지역 선포만 · 자발적으로 모임', '✘ 피해는 배경', '✘ 인간 띠는 수단일 뿐 — 방법 소개 글 아님'],
 'their combined efforts gradually washed away the toxic pollution', '교과서 Read More 주제 [상]: 배경(사고)·세부(밤낮)로 만든 함정 지우기', hard=True))
I.append(ins(src('e7', '삽입'), 'e7', 6, 1, '레스토랑 등장 → 미식가 집단의 탄생(given) → these “culinary philosophers”가 그 집단을 받음', '원래 제목 → 삽입 [상]: these가 가리킬 명사(diners)가 바로 앞에 있어야 함', hard=True))
I.append(slots(src('e8', '어휘'), STEM['voc'], 'e8', [
 ("has to be permanent", 'permanent', 'temporary', '진짜 빙하 = 영구적', 'temporary → 뒤의 “녹는 양을 메워야” 하는 조건과 모순 → permanent'),
 ("to make up for the melting", 'make up for', 'add to', '겨울 눈이 여름에 녹는 양을 메움', 'add to(더하다) → 녹는 걸 늘린다는 뜻이 되어 모순 → make up for'),
 ("seems to be increasing", 'increasing', 'slowing', '녹는 속도가 빨라짐', 'slowing → 뒤의 급격한 감소·10~20년 안 소멸과 모순 → increasing'),
 ("have shrunk dramatically", 'shrunk', 'expanded', '산악 빙하가 크게 줄어듦', 'expanded → 온난화 흐름과 모순 → shrunk'),
 ("expected to disappear completely", 'disappear', 'recover', '작은 산악 빙하는 완전히 사라질 것', 'recover → unless 조건(추세가 바뀌지 않으면)과 모순 → disappear')],
 '문맥상 틀린 낱말: %s', '원래 무관 → 어휘 [상]: 구동사(make up for)까지 바꿔치기', hard=True))
I.append(free(src('ax6', '일치'), '다음 글의 내용과 일치하는 것은?', P(T('ax6')), [
 '물이 어디에 쓰이느냐에 따라 허용되는 물질의 양이 달라진다.', '깨끗해 보이는 물이라면 대부분의 용도에 안전하다.', '수질 기준은 물속 생물학적 물질의 양을 중심으로 정해진다.', '공장 보일러용 물은 가정의 식수와 같은 기준을 따른다.', '물을 많이 쓰는 기관일수록 더 엄격한 기준을 적용받는다.'],
 ['✔ 일치 — set different "safety limits" … depending on how it will be used', '✘ 보이는 것 이상(more than that it looks like ~)', '✘ physical, chemical, or biological 모두', '✘ 용도마다 기준이 다름', '✘ 사용량 언급 없음 — 용도가 기준'],
 'cannot apply a single "one size fits all" rule', '원래 삽입 → 일치(우리말 선지 · 10/1 9번 자리)', en=False))
q = free(src('e4', '제목'), STEM['title'], P(T('e4')), [
 'Plasticity: Development Without an Expiration Date', 'From Childhood to Old Age: The Stages of Human Growth', 'How Adulthood Brings Stability to Our Lives', 'Biological Change: The Main Driver of Development', 'Adapting to Demands: Why Children Learn Faster'],
 ['✔ 발달은 전 생애에 걸쳐 계속(유효 기간 없음)', '✘ 단계로 보는 옛 관점', '✘ 옛 관점(성인기 = 안정)', '✘ 생물학적 변화는 여러 원인 중 하나', '✘ 아동 비교 ✘'],
 'development goes on across the whole lifespan', '원래 빈칸 → 제목 [상]: 옛 관점 단어로 만든 선지 지우기', hard=True); q['grp'] = GRP[10]; I.append(q)
I.append(free(src('ax2', '제목'), STEM['title'], P(T('ax2')), [
 'Designed to Sit Still: The Hidden Cost of Modern Convenience', 'Evolution Has Made Humans Less Active by Nature', 'Machines Free Us to Live Longer, Healthier Lives', 'How Hunting Shaped Our Bodies a Century Ago', 'Chronic Diseases: Why Genes Matter More Than Habits'],
 ['✔ 현대 세계가 활동을 설계로 없앰(designed such activity out) → 건강 문제', '✘ 진화는 높은 활동이 필요했던 과거 얘기', '✘ 이점은 인정하지만 문제가 핵심', '✘ 한 세기 전 = 활동적이었다는 예', '✘ 유전자 언급 없음'],
 'Our modern world has designed such activity out of our lives.', '원래 순서 → 제목 [상]', hard=True))
I.append(free(src('e5', '제목'), STEM['title'], P(T('e5')), [
 'Reframing Pain: How a New Lens Reshapes Emotions', 'Divorce and Its Lasting Effects on Family Relationships', 'Controlling Emotions by Avoiding Painful Events', 'Positive Thinking: A Way to Erase Sadness and Anger', 'How Short-Term Emotions Differ from Long-Term Moods'],
 ['✔ 해석(렌즈)을 바꾸면 감정이 바뀜 → 회복력', '✘ 이혼은 예시', '✘ 사건은 피하지 않음 — 해석을 바꿈', '✘ 슬픔·분노가 사라지지 않음(덜할 뿐)', '✘ 둘의 차이 비교 ✘ — 쌓여서 영향'],
 'reappraisal can powerfully change short-term emotional responses … a key to resilience', '원래 순서 → 제목'))
q = free(src('e3', '빈칸'), STEM['blank'], blank('e3', 'a great achievement of engineering'), [
 'a remarkable success of design', 'an unavoidable failure of the mind', 'a sign that we rarely learn anything new', 'proof that habits should be checked often', 'evidence that life is too complex to manage'],
 ['✔ need not be a depressing thought → 긍정 / 자동화 = 설계의 성공(The default is not a flaw)', '✘ 결함 ✘', '✘ 언급 없음', '✘ rarely checked를 문제 삼지 않음', '✘ 자동화 덕분에 복잡한 삶이 감당 가능'],
 'This need not be a depressing thought. … The default is not a flaw in human design.', '원래 빈칸 → 다른 자리 빈칸 [상]: 앞(우울할 필요 없음)·뒤(결함 아님) 단서로 방향(+) 잡기', hard=True); q['grp'] = GRP[13]; I.append(q)
I.append(free(src('q29', '빈칸'), STEM['blank'], blank('q29', 'new places where cheap things can be grabbed and where the cheap work of people and other natures can be taken by force'), [
 'fresh sources of low-cost nature and labor that can be seized', 'opportunities for workers to demand higher wages', 'ways to share the wealth of the cash economy equally', 'protection against the effects of climate change', 'places where money becomes involved in everything'],
 ['✔ 값싼 자연·노동을 새로 빼앗을 곳', '✘ 노동자 요구는 비용 상승의 원인', '✘ 언급 없음', '✘ 기후 변화도 비용 상승 원인', '✘ 정반대 — 자본주의는 모든 게 돈인 세계가 아님'],
 'cheap things can be grabbed … taken by force', '원래 어법 → 빈칸 [상]', hard=True))
I.append(free(src('ax4', '빈칸'), STEM['blank'], blank('ax4', 'pay is tied to only one of them'), [
 'rewards are linked to just a single aspect', 'managers value all of them equally', 'employees prefer to focus on quality', 'customers notice only the speed of service', 'pay rises with every one of them'],
 ['✔ one-aspect pay → 보상은 한 측면에만', '✘ 정반대', '✘ 직원 선호 ✘', '✘ 고객 ✘', '✘ 정반대'],
 'Simple "one-aspect" pay sends workers a clear message', '원래 순서 → 빈칸 [상]: 뒤 문장의 one-aspect가 단서', hard=True))
I.append(free(src('q30', '어법 모두'), STEM['gall'], P(T('q30', ('after buying', 'after ⓐ <u>buying</u>'), ('to behave badly', 'to behave ⓑ <u>badly</u>'), ('licensing has also been found', 'licensing ⓒ <u>have</u> also been found'),
 ('actions that they know damaged', 'actions ⓓ <u>that</u> they know damaged'), ('Those who feel this guilt look for', 'Those who feel this guilt ⓔ <u>looks</u> for'), ('more willing to sign', 'more willing ⓕ <u>signing</u>'))),
 ['ⓒ, ⓔ, ⓕ', 'ⓒ, ⓔ', 'ⓐ, ⓒ, ⓔ', 'ⓑ, ⓓ, ⓕ', 'ⓒ, ⓓ, ⓔ, ⓕ'],
 ['✔ ⓒ have → has(주어 This kind 단수) · ⓔ looks → look(주어 Those 복수) · ⓕ signing → to sign(be willing to)', '✘ ⓕ도 틀림 — 모두 골라야 함', '✘ ⓐ 전치사 after + 동명사 맞음', '✘ ⓑ 동사 behave 수식 부사 badly 맞음 · ⓓ 주격 관계대명사 that(they know 삽입) 맞음', '✘ ⓓ 맞음'],
 '[상] 수일치 2개(This kind of ~ has / Those who ~ look) + be willing to', '원래 어휘 → 어법 모두 고르기 [상](10/1 16번 · 5.0점) — 틀린 것 3개', hard=True))
I.append(free(src('e2', '함축'), '밑줄 친 oddly self-serving이 다음 글에서 의미하는 바로 가장 적절한 것은?', P(T('e2', ('oddly self-serving', U('oddly self-serving')))), [
 'conveniently benefiting the very people who made the claim', 'surprisingly generous toward ordinary citizens', 'strangely critical of ancient philosophers', 'unexpectedly fair to people of all classes', 'oddly humble about the value of contemplation'],
 ['✔ 철학자가 “철학자는 좋은 것을 다 누릴 자격이 있다”고 주장 → 주장하는 사람에게 이익', '✘ 정반대', '✘ 철학자 스스로의 주장', '✘ 특권층 관점', '✘ 겸손 ✘'],
 'philosophers were thought to deserve all the best things in life', '원래 제목 → 함축 [상]', hard=True))
q = free(src('e6', '주제'), STEM['topic'], P(T('e6')), [
 'the value of boredom as a chance for growth and reflection', 'the dangers of spending free time on fun activities', 'why boredom leads to depression and despair', 'how dangerous situations make people more creative', 'ways to avoid idle time in everyday life'],
 ['✔ 지루함 = 자기 계발·성찰의 기회(안전할 때만의 사치)', '✘ 재미만 찾으면 의존 — 일부', '✘ 첫 문장(다루지 않으면) 함정', '✘ 위험할 땐 지루함 자체가 없음', '✘ 정반대 — 활용해야'],
 'we should regard it as an opportunity for personal growth and meaningful thought', '원래 장문 → 주제 [상]: 첫 문장 함정', hard=True); q['grp'] = GRP[18]; I.append(q)
I.append(free(src('ax1', '주제'), STEM['topic'], P(T('ax1')), [
 'the cost of dividing attention between eating and digital messages', 'the benefits of eating quickly during busy workdays', 'skills needed to text clearly while multitasking', 'the health effects of eating sandwiches every day', 'reasons people misunderstand online messages'],
 ['✔ 먹으면서 문자 → 과부하 · 오해 · 소화불량 → 먼저 먹고 문자', '✘ 빨리 먹기 ✘', '✘ 잘하는 사람 언급뿐', '✘ 샌드위치는 예', '✘ 결과 일부'],
 'If we do all this while eating, our multitasking overloads us.', '원래 요지 → 주제'))
q = order(src('q24', '순서'), 'q24', 2, [(2, 4), (4, 6), (6, 7)], '수업 내용(클릭베이트·알고리즘·주의 습관 + 과제 전환 세기) → In another lesson(앱 디자인 분해) → these features를 의도된 선택으로', '원래 제목 → 순서 [상]: In another lesson · these features가 연결 고리', hard=True); q['grp'] = GRP[20]; I.append(q)
I.append(order(src('ax3', '순서'), 'ax3', 1, [(1, 3), (3, 5), (5, 6)], '앞줄 → 가운데 → 옆·뒤 / 실험(이름표 → 자리 바꾸기) → We found', '원래 요지 → 순서'))
I.append(free(src('q34', '요약'), STEM['sum3'], P(T('q34')) + SUMB("Because the microwave oven's (A) ________ benefits were easy to see, its (B) ________ effect on family dinners went unnoticed, showing that the most important changes brought by technology are often (C) ________."), [
 'immediate …… long-term …… subtle', 'immediate …… positive …… obvious', 'hidden …… long-term …… subtle', 'hidden …… temporary …… dramatic', 'immediate …… temporary …… subtle'],
 ['✔ immediate and obvious benefit / long-term result / overlook what is subtle', '✘ (B) 가족 식사 감소 = 부정적 (C) obvious ✘', '✘ (A) 이점은 눈에 보임', '✘ (A)(B)(C)', '✘ (B) 오래 이어진 변화'],
 'the immediate and obvious benefit of convenience made it easy to miss the long-term result', '원래 빈칸 → 요약 (A)(B)(C) [상]', hard=True))
I.append(free(src('e9', '빈칸'), STEM['blank'], blank('e9', 'the sense of fulfillment some people are lucky enough to find in their work might disappear'), [
 'work might no longer provide the meaning some people find in it', 'people might lose the income they rely on most', 'jobs might become more stressful and less secure', 'inequality might grow even more extreme than before', 'workers might have more free time than they want'],
 ['✔ 일 = 소득 + 의미 → 의미(성취감)마저 사라짐', '✘ 소득 상실은 not only 쪽(첫 번째 위협)', '✘ 언급 없음', '✘ 경제적 위협(앞에서 말함)', '✘ 언급 없음'],
 'For many people, work provides both income and meaning.', '원래 요약 → 빈칸 [상]', hard=True))
I.append(free(src('q38', '요약'), '다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것은?', P(T('q38')) + SUMB("Some psychologists see crowding not as harmful in itself but as something that (A) ________ people's existing moods, so in communities it can make (B) ________ worse, while well-designed public spaces can lift the general mood."), [
 'intensifies …… aggression', 'reduces …… aggression', 'intensifies …… loneliness', 'creates …… cooperation', 'replaces …… boredom'],
 ['✔ moods simply become stronger / aggressive group → violent', '✘ (A)', '✘ (B) 외로움 ✘', '✘ (A)(B)', '✘ (A)(B)'],
 'moods and behaviors simply become stronger as density rises', '원래 삽입 → 요약 (A)(B)'))
H3 = I

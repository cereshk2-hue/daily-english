from spec import *
SUMB = lambda s: '<div class="sum"><p style="text-align:center;text-indent:0">⇩</p>%s</div>' % s
BOX = lambda ws: '<div class="given" style="text-align:center">&lt;보 기&gt;<br>%s</div>' % ' / '.join(ws)
CONDW = '<div class="cond">&lt;조건&gt; ◦ &lt;보기&gt;의 단어(구)만을 모두 한 번씩 사용할 것 ◦ 단어의 형태를 바꾸지 말 것</div>'
CONDF = '<div class="cond">&lt;조건&gt; ◦ 본문에서 찾아 각각 한 단어로 쓸 것 ◦ 본문의 형태 그대로 쓸 것</div>'
def blank(k, old, rep=None): return P(T(k, (old, rep if rep is not None else BL)))
H = {}
# ═════════ 1회 ═════════
I = []
I.append(free(src('ax2', '요지'), STEM['yoji'], P(T('ax2')), [
 '현대 사회는 생활 속 신체 활동을 없애 왔고, 그 결과 활동 부족이 건강을 위협하고 있다.', '인류는 진화 과정에서 신체 활동을 줄이는 방향으로 적응해 왔다.', '가사 노동의 기계화는 수명 연장에 가장 크게 기여했다.',
 '만성 질환을 예방하려면 육체노동 중심의 직업을 가져야 한다.', '공중 보건 정책은 개인의 잠재력 개발에 초점을 맞춰야 한다.'],
 ['✔ designed such activity out of our lives → 활동 부족이 17가지 건강 문제와 연결', '✘ 과거엔 생존에 높은 활동이 필요 — 진화적 적응 얘기 아님', "✘ 이점은 인정하지만 '가장' 기여 ✘ · 글의 중심 아님", '✘ 직업 선택 권고 없음', '✘ 인용문 단어(human potential)만 빌린 함정'],
 'Our modern world has designed such activity out of our lives. … A lack of physical activity has now been connected to at least 17 unhealthy conditions', '원래 순서 지문 → 요지(우리말 선지 · 10/1 1번 모양)', en=False))
I.append(mug(src('e7', '무관한 문장'), 'e7', 2, 'Today, many nutritionists warn that eating at restaurants too often can lead to serious health problems.',
 '음식이 생존 필수품 → 문화(레스토랑·미식가)로 바뀐 흐름에 외식의 건강 문제는 무관', '원래 제목 → 무관한 문장(10/1 2번)'))
t2b_sl = [("Although the city of Kassel", 'Although', 'Despite', 'Although + 주어 + 동사(절)', 'Despite는 전치사 → 절 앞에 못 씀 → Although'),
          ("against spending taxpayers'", 'spending', 'spend', '전치사 against + 동명사', 'against 뒤 동사원형 ✘ → spending'),
          ("in a city was pointless", 'pointless', 'pointlessly', 'be동사의 보어 = 형용사', '보어 자리에 부사 ✘ → pointless'),
          ("could actually be planted", 'be planted', 'plant', '나무가 심어지는 것(수동)', '7,000 trees는 심는 주체가 아님 → be planted'),
          ("encouraged them to join", 'to join', 'joining', 'encourage + 목적어 + to부정사', 'encourage O to-v → to join')]
def slots_b(s, k, sl, extra, core, point):
    it = slots(s, STEM['g34'], k, sl, core, point, cl=True)
    b0 = it['build']
    def b(pos):
        subs = []
        for i, (frag, ok, bad, nok, nbad) in enumerate(sl):
            w = bad if i == pos else ok
            subs.append((frag, frag.replace(ok, '%s %s' % (CL[i], U(w)), 1)))
        _, o, n, c, p = b0(pos)
        return P(T(k, *(subs + extra))), o, n, c, p
    it['build'] = b; return it
q3 = slots_b(src('t2b', '어법·빈칸'), 't2b', t2b_sl, [('everyone had the ability to make a difference', BL)], '어법상 틀린 것: %s', '교과서(바꿔 쓴 본문) 어법 ⓐ~ⓔ — 10/1 3번')
q3['grp'] = GRP[3]; I.append(q3)
q4 = free(src('t2b', '빈칸'), STEM['b34'], '', [
 'every single person was capable of bringing about real change', 'only experts should be allowed to plant trees in the city', 'spending public money on art was always a mistake',
 'the project could succeed without the help of citizens', 'trees should be planted only outside the city'],
 ['✔ reach as many people as possible · how they could help · encouraged them to join → 누구나 변화를 만들 수 있다', '✘ 모든 사람의 참여를 독려한 것과 반대', '✘ 반대한 사람들의 주장', '✘ 시민 참여가 핵심', '✘ 도시 안에 심는 프로젝트'],
 'everyone had the ability to make a difference', '교과서(바꿔 쓴 본문) 빈칸 — 10/1 4번'); q4['shared'] = True; I.append(q4)
I.append(free(src('t4', '불일치'), 'Taean 기름 유출 사고에 관한 다음 글의 내용과 일치하지 <u>않는</u> 것은?', P(T('t4')), [
 'The oil spill covered about 12,000 km of coastline.', 'An oil tanker accident near Taean caused the spill in 2007.', 'The government declared Taean a special disaster area.',
 'Volunteers formed a human chain to carry polluted sand away from the shore.', 'The Korean government called it one of the largest volunteer efforts ever in Asia.'],
 ['✔ 불일치 — 해안선은 1,200 km (12,000은 유출량 kl)', '✘ 일치 — In 2007, an oil tanker had an accident', '✘ 일치 — declared Taean a special disaster area', '✘ 일치 — formed a human chain', '✘ 일치 — According to the Korean government ~ largest volunteer efforts'],
 '12,000 kl(유출량) ↔ 1,200 km(해안선) 숫자 바꿔치기', '교과서 Read More(바꿔 씀) — 10/1 5번(도표 불일치)처럼 숫자 확인'))
I.append(free(src('t3a', '요지'), STEM['yoji'], P(T('t3a')), [
 'Beyond planting trees, the project brought Kassel residents together as a community.', 'Trees in a city should be cared for only by professional gardeners.', 'Planting trees is the fastest way to reduce pollution in cities.',
 'Beuys completed the project alone without help from residents.', 'Local schools refused to provide sites for planting trees.'],
 ['✔ involvement did not stop · brought the community together · sense of community and belonging', '✘ 주민들이 물 주고 가지치기함', '✘ 오염 감소 언급 없음', '✘ more and more residents joined', '✘ schools offered planting sites'],
 'The project gave Kassel residents a sense of community and belonging.', '교과서 요지(영어 선지) — 10/1 6번'))
I.append(ins(src('q34', '삽입'), 'q34', 6, 1, '편리함(freed the family cooks) → However 놓친 장기적 결과 → Over time, fewer families had dinner together', '원래 빈칸 → 삽입: However + convenience가 앞 문장과, long-term result가 뒤 문장과 연결'))
I.append(slots(src('e2', '어휘'), STEM['voc'], 'e2', [
 ("seem strange to us", 'strange', 'familiar', '오늘날 우리에게 낯선 생각(노예제 정당화 등)', 'familiar → 뒤의 노예제·특권 예시와 모순 → strange'),
 ("thought to deserve", 'deserve', 'reject', '좋은 것을 다 누릴 자격이 있다고 여겨짐 → self-serving', 'reject → 자기 잇속 챙기는(self-serving) 주장과 모순 → deserve'),
 ("oddly self-serving", 'self-serving', 'selfless', '철학자가 좋은 것을 다 가져야 한다는 주장 = 자기 잇속', 'selfless(이타적) → 정반대 → self-serving'),
 ("far less inclusive", 'inclusive', 'exclusive', 'less inclusive = 오늘날 기대만큼 포용적이지 않음', '“far less exclusive” → 특권 엘리트 관점이라는 흐름과 모순 → inclusive'),
 ("serious flaws", 'flaws', 'merits', 'despite strengths, also flaws(양보)', 'despite all its strengths 뒤 merits → 양보 흐름이 깨짐 → flaws')],
 '문맥상 틀린 낱말: %s', '원래 제목 → 어휘(10/1 8번: 원래 함축 → 어휘)'))
I.append(free(src('ax5', '불일치'), STEM['not'], P(T('ax5')), [
 'Fleming은 페니실린을 발견한 해에 노벨상을 받았다.', 'Jenner는 1796년경 우두 바이러스에 노출된 사람이 천연두로부터 보호된다는 것을 발견했다.', '우두 바이러스는 인간에게 해롭지 않다.',
 '실험실에서 개발된 백신은 천연두 바이러스의 박멸로까지 이어졌다.', '콜레라와 말라리아는 관리·위생 조치로 그 부담이 줄었다.'],
 ['✔ 불일치 — 1928년 발견, 노벨상은 later(나중에)', '✘ 일치 — Around 1796 ~ cowpox ~ protected against smallpox', '✘ 일치 — harmless to humans', '✘ 일치 — led to the elimination of the smallpox virus', '✘ 일치 — control and hygiene measures have lowered their burden'],
 'which later earned him the Nobel Prize', '원래 무관 → 불일치(우리말 선지 · 10/1 9번)', en=False))
q = free(src('e1', '제목'), STEM['title'], P(T('e1')), [
 'Arms That Think and Taste for Themselves', 'Why Octopuses Have the Largest Brains in the Sea', 'How the Central Brain Commands Every Arm Movement', 'Suckers: Tools for Gripping, Not for Sensing', 'More Neurons, More Intelligence: The Octopus Rule'],
 ['✔ 뉴런 절반 이상이 팔에 → 팔이 스스로 제어 + 빨판으로 맛봄', '✘ 뇌 크기 비교 없음', '✘ 정반대 — do not need detailed commands from the brain', '✘ 빨판은 화학 신호도 감지', '✘ 뉴런 수 = 지능 언급 없음'],
 'Over half of them are spread out through the arms … an octopus can actually taste whatever it touches.', '원래 주제 → 제목'); q['grp'] = GRP[10]; I.append(q)
I.append(free(src('e9', '제목'), STEM['title'], P(T('e9')), [
 'Losing a Job, Losing More: The Double Threat of Technological Unemployment', 'Technology: The Fairest Way to Share the Fruits of Growth', 'How Automation Creates Meaningful Jobs for Everyone',
 'Income Inequality: An Old Problem Solved by Technology', 'Why Work Is No Longer a Source of Meaning'],
 ['✔ 소득(경제) + 의미·성취감(삶의 목적) 두 겹의 위협', '✘ 일이 분배의 주된 방식 — 기술 실업은 이를 약화', '✘ 일자리가 사라질 위협', '✘ 불평등이 더 극단적으로', '✘ 일은 의미의 원천 — 그것마저 사라질 위협'],
 'Nor would the damage be only economic. For many people, work provides both income and meaning.', '원래 요약 → 제목 [상]: Nor ~ only economic이 두 번째 위협의 신호', hard=True))
I.append(free(src('q38', '제목'), STEM['title'], P(T('q38')), [
 'Crowding: An Amplifier of Whatever We Already Feel', 'Why High Density Always Leads to Violence', 'Density and Crowding: Two Words for the Same Thing', 'Concerts: The Best Cure for Stress and Anxiety', 'Parks Make Cities More Crowded'],
 ['✔ moods and behaviors simply become stronger as density rises', '✘ always ✘ — 공격적 집단의 경우만', '✘ 둘을 구분(distinguish)함', '✘ 예시 일부를 과장', '✘ 공원은 분위기 개선'],
 'some psychologists regard crowding as neutral … moods and behaviors simply become stronger', '원래 삽입 → 제목'))
q = free(src('ax6', '빈칸'), STEM['blank'], blank('ax6', 'set different "safety limits" for water'), [
 'set different safety standards for water', 'apply the same benchmarks to all water', 'make all water as clean as tap water', 'stop using water in industrial boilers', 'measure only the chemical material in water'],
 ['✔ one size fits all 불가 → 용도별로 다른 기준', '✘ 정반대', '✘ 발전소 냉각수는 그만큼 깨끗할 필요 없음', '✘ 언급 없음', '✘ physical, chemical, or biological 모두'],
 'we cannot apply a single "one size fits all" rule to everyone', '원래 삽입 → 빈칸'); q['grp'] = GRP[13]; I.append(q)
I.append(free(src('e5', '빈칸'), STEM['blank'], blank('e5', 'it changes emotions at their source'), [
 'it alters how we feel at the very root of our emotions', 'it helps people hide their emotions from others', 'it removes every negative emotion completely', 'it keeps people away from painful events', 'it makes short-term emotions last longer'],
 ['✔ 해석을 바꾸면 감정 자체가 달라짐(근원에서 변화)', '✘ 숨기기 ✘', '✘ 두 번째 해석도 슬픔·분노는 남음', '✘ 사건은 그대로, 해석만 바뀜', '✘ 짧은 감정 반응이 쌓여 회복력이 됨'],
 '다른 해석(interpretation) → 다른 감정 = 감정의 뿌리에서 변화', '원래 순서 → 빈칸(바꿔 말한 선지)'))
I.append(free(src('q24', '빈칸'), STEM['blank'], blank('q24', 'they become more critical users instead of passive consumers', 'they ' + BL), [
 'learn to question technology rather than simply absorb what it offers', 'design more attractive apps for their friends', 'stop using social media and news websites altogether', 'get better at switching quickly between tasks', 'trust algorithms to pick reliable content for them'],
 ['✔ critical users instead of passive consumers', '✘ 앱 디자인을 분석할 뿐 만들지 않음', '✘ 사용 중단 ✘ — 비판적 사용', '✘ 과제 전환 횟수 세기 = 자각용', '✘ 알고리즘의 역할을 이해하고 경계'],
 'treat these features as intentional choices → 비판적 사용자', '원래 제목 → 빈칸 [상]', hard=True))
I.append(free(src('e10', '어법 모두'), STEM['gall'], P(T('e10', ("experience of technology blend", "experience of technology ⓐ <u>blend</u>"), ('experiences in which people', 'experiences ⓑ <u>which</u> people'),
 ('pressing them flat', 'ⓒ <u>pressing</u> them flat'), ('experience flows smoothly', 'experience ⓓ <u>flows</u> smoothly'), ('apps that make things', 'apps that ⓔ <u>makes</u> things'), ('impossible to tell apart', 'ⓕ <u>impossible</u> to tell apart'))),
 ['ⓑ, ⓔ', 'ⓐ, ⓑ', 'ⓒ, ⓔ', 'ⓑ, ⓓ, ⓔ', 'ⓐ, ⓓ, ⓕ'],
 ['✔ ⓑ which → in which(뒤 절이 완전) · ⓔ makes → make(선행사 interfaces or apps 복수)', '✘ ⓐ make + O + 동사원형 blend 맞음', '✘ ⓒ stitching, pressing, hiding 병렬 맞음', '✘ ⓓ ensures (that) 절의 동사 flows 맞음', '✘ ⓕ make + O + 형용사 impossible 맞음'],
 'ⓑ 완전한 절 앞 → in which / ⓔ 관계절 수일치(복수 선행사)', '원래 장문 → 어법 모두 고르기 [상](10/1 16번 · 5.0점)', hard=True))
I.append(free(src('e3', '함축'), '밑줄 친 frees the captain to come up on deck이 다음 글에서 의미하는 바로 가장 적절한 것은?', P(T('e3', ('frees the captain to come up on deck', U('frees the captain to come up on deck')))), [
 'lets the conscious mind focus only on the few matters that truly need it', 'makes people stop thinking deliberately about anything', 'forces the deliberate mind to inspect old habits regularly',
 'helps people break free from settings made long ago', 'allows people to make every small decision more carefully'],
 ['✔ captain = 의식적인 마음 · 자동화가 사소한 일 처리 → 정말 필요한 문제에만', '✘ few problems that truly need him — 생각을 멈추는 게 아님', '✘ rarely been checked — 점검 강요 ✘', '✘ 자동 설정은 결함이 아니라 핵심 기능', '✘ 모든 걸 의식적으로 정하면 침대에서 못 나옴'],
 'captain(선장) = deliberate mind / deck = 의식의 무대', '원래 빈칸 → 함축 [상](10/1 17번)', hard=True))
q = free(src('ax3', '주제'), STEM['topic'], P(T('ax3')), [
 'the influence of seating position on participation and learning', 'ways to make shy students ask more questions', 'the importance of name cards at large meetings', 'why enthusiastic people prefer to sit in the back', 'how speakers choose audience members to call on'],
 ['✔ 앞줄 → 더 배우고 기억 / 자리를 바꾸자 참여·기억이 바뀜', '✘ 질문은 가운데 자리의 특징 일부', '✘ 이름표는 실험 도구', '✘ 열정적인 사람을 일부러 뒤로 보냄', '✘ called on 언급만'],
 'this not only raised … but also lowered the participation and recall', '원래 요지 → 주제'); q['grp'] = GRP[18]; I.append(q)
I.append(free(src('q30', '주제'), STEM['topic'], P(T('q30')), [
 'how the desire to keep a moral balance shapes environmental behavior', 'why eco-friendly products are more expensive than others', 'the role of petitions in preventing environmental damage', 'the long-term success of quick fixes for pollution', 'the link between cheating and knowledge about the environment'],
 ['✔ licensing(선행 → 나쁜 행동 허용) · eco-guilt(죄책감 → 보상 행동) = 도덕적 균형', '✘ 가격 언급 없음', '✘ 청원은 예시', '✘ quick fixes를 믿는 경향 — 효과 ✘', '✘ cheat는 licensing 예시'],
 'they wish to restore their moral balance and get rid of their guilt', '원래 어휘 → 주제'))
q = order(src('q41', '순서'), 'q41', 1, [(1, 4), (4, 6), (6, 8)], 'choice architecture → 알고리즘 = 설계자(조작 가능성) → So the question(행위 주체성 지키기) → It means / It also means', '원래 장문 → 순서 [상]', hard=True); q['grp'] = GRP[20]; I.append(q)
I.append(order(src('ax1', '순서'), 'ax1', 2, [(2, 4), (4, 6), (6, 8)], '샌드위치 + 통화 → Some people both / Others 대충 쓴 문자 → The result 오해·소화불량 → So eat', '원래 요지 → 순서'))
I.append(free(src('e4', '요약'), STEM['sum3'], P(T('e4')) + SUMB('While earlier views considered development (A) ________ mainly to childhood, the idea of plasticity suggests that people can (B) ________ throughout their lives as (C) ________ agents of their own growth.'), [
 'limited …… adapt …… active', 'limited …… decline …… passive', 'extended …… adapt …… passive', 'extended …… stabilize …… active', 'limited …… stabilize …… active'],
 ['✔ mostly in childhood(한정) / change, adapt, reorganize / active agents', '✘ (B) decline은 옛 관점의 노년 (C) passive ✘', '✘ (A) 옛 관점은 아동기에 한정 (C) passive ✘', '✘ (A) (B) stability는 옛 관점의 성인기', '✘ (B) stabilize ✘'],
 'not just passive receivers of development but active agents who can grow throughout their lives', '원래 빈칸 → 요약 (A)(B)(C) [상](10/1 22번)', hard=True))
H[1] = I
WR = {}
WR[1] = [
 dict(n='논술형 1', pts=6.0, src=src('e6', '요약 영작'), stem='다음 글을 읽고, &lt;보기&gt;의 단어(구)를 이용하여 요약문을 &lt;조건&gt;에 맞게 완성하시오. [총 6.0점]',
      body=P(T('e6')) + SUMB('Boredom should be seen (A) ____________________, since it is (B) ____________________.') + BOX(['a luxury', 'as', 'self-improvement', 'not', 'available', 'wasted time', 'in', 'but', 'safe situations', 'a chance', 'only', 'as', 'for']) + CONDW,
      blanks=[('(A) [4.0점]', ['not as wasted time but as a chance for self-improvement'], False, 4.0), ('(B) [2.0점]', ['a luxury available only in safe situations', 'a luxury only available in safe situations', 'a luxury available in safe situations only'], False, 2.0)],
      model='(A) not as wasted time but as a chance for self-improvement (B) a luxury available only in safe situations',
      ex=('not A but B + 지루함은 안전할 때만 누리는 사치', ['(A) see this time not as idle, wasted … but as a perfect chance for self-improvement', '(B) a luxury that usually appears in safe … situations / In dangerous situations, no one can enjoy the luxury', '(B) available only / only available / available in safe situations only 모두 정답'], '원래 장문 → 보기 배열 요약 영작(10/1 논술 1 · (A)4 + (B)2)')),
 dict(n='논술형 2', pts=4.0, src=src('ax4', '요약 빈칸'), stem='다음 글을 읽고, 요약문의 빈칸 (A)~(D)에 들어갈 말을 &lt;조건&gt;에 맞게 쓰시오. [총 4.0점, 각 1.0점]',
      body=P(T('ax4')) + SUMB('A manager who says that (A) ________ care matters most but pays employees by the number of calls answered leaves them (B) ________ about her values. Since pay is usually tied to the aspect of performance that is easiest to (C) ________, workers learn to (D) ________ everything else.') + CONDF,
      blanks=[('(A)', ['customer'], False, 1.0), ('(B)', ['confused'], False, 1.0), ('(C)', ['measure'], False, 1.0), ('(D)', ['ignore'], False, 1.0)],
      model='(A) customer (B) confused (C) measure (D) ignore',
      ex=('말(가치)과 보상(인센티브)이 다르면 혼란 → 보상받는 것만 하고 나머지는 무시', ['(A) customer care', '(B) leave employees confused', '(C) the one that is easiest to measure', '(D) ignore everything else'], '원래 순서 → 요약문 빈칸 본문 단어(10/1 논술 2)')),
]
# ═════════ 2회 ═════════
I = []
I.append(free(src('e8', '요지'), STEM['yoji'], P(T('e8')), [
 '기후 온난화로 세계의 빙하가 점점 더 빠른 속도로 녹고 있다.', '진짜 빙하는 해마다 크기가 전혀 변하지 않아야 한다.', '알프스의 빙하 기록은 위성 사진보다 정확하다.', '빙하가 녹는 속도는 지역 기후와 무관하게 일정하다.', '작은 산악 빙하는 곧 다시 커질 것으로 예상된다.'],
 ["✔ most of the world's glaciers are melting … the speed of melting seems to be increasing", '✘ 해마다 커지거나 줄어들 수 있음', '✘ 비교 언급 없음', '✘ 속도가 빨라지고 있음', '✘ 10~20년 안에 완전히 사라질 것'],
 "Today, most of the world's glaciers are melting because of global warming", '원래 무관 → 요지(우리말 선지)', en=False))
I.append(mug(src('ax3', '무관한 문장'), 'ax3', 1, 'Comfortable chairs with good back support can also help people stay focused for longer periods.', '앉는 위치 → 학습·참여 흐름에 의자의 편안함은 무관', '원래 요지 → 무관한 문장'))
t1b_sl = [("urbanization, which made", 'which', 'what', '콤마 뒤 앞 절을 받는 계속적 용법 관계대명사', '콤마 뒤 what ✘ → which'),
          ("Beuys was invited", 'was invited', 'invited', 'Beuys가 초대받은 것(수동)', 'Beuys가 초대한 게 아님 → was invited'),
          ("about what he could do", 'what', 'that', '전치사 about의 목적어 + do의 목적어가 빠진 절 → what', 'that은 전치사 뒤·불완전한 절 앞 ✘ → what'),
          ("Beuys, who was", 'who', 'which', '사람 선행사 계속적 용법 → who', '사람(Beuys) → which ✘ → who'),
          ("each paired with", 'paired', 'pairing', '나무가 짝지어지는 것(수동 분사)', '나무가 짝짓는 게 아님 → paired')]
q3 = slots_b(src('t1b', '어법·빈칸'), 't1b', t1b_sl, [('into a constructive one that could build a better society', 'into ' + BL)], '어법상 틀린 것: %s', '교과서(바꿔 쓴 본문) 어법 ⓐ~ⓔ — 10/1 3번')
q3['grp'] = GRP[3]; I.append(q3)
q4 = free(src('t1b', '빈칸'), STEM['b34'], '', [
 'a positive force that could help create a better society', 'a new kind of military production', 'a driving force for rapid urbanization', 'a lasting reminder of the terrible war', 'a reason for citizens to leave the city'],
 ['✔ destructive(파괴적) → constructive(건설적) 에너지로', '✘ 전쟁 에너지를 되살리는 것 ✘', '✘ 도시화는 환경 파괴의 원인', '✘ 기억이 아니라 전환', '✘ 언급 없음'],
 'turn the destructive energy used to wage wars into a constructive one that could build a better society', '교과서(바꿔 쓴 본문) 빈칸 — 10/1 4번'); q4['shared'] = True; I.append(q4)
I.append(free(src('t3b', '불일치'), '7000 Oaks 프로젝트에 관한 다음 글의 내용과 일치하지 <u>않는</u> 것은?', P(T('t3b')), [
 'Beuys planted the last tree himself in 1987.', 'About 5,500 trees had been planted by 1986.', 'Beuys died before his final project was finished.', 'It took five years to complete the project.', "The residents' active participation made the project possible."],
 ['✔ 불일치 — 마지막 나무는 아들 Wenzel Beuys가 심음(Beuys는 이미 사망)', '✘ 일치 — By 1986, about 5,500', '✘ 일치 — died at sixty-four before ~ finished', '✘ 일치 — took five years', '✘ 일치 — could not have been achieved without'],
 'his son, Wenzel Beuys, planted the final tree in 1987', '교과서 불일치(영어 선지 · 숫자·인물 바꿔치기) — 10/1 5번'))
I.append(free(src('t2a', '요지'), STEM['yoji'], P(T('t2a')), [
 'Beuys wanted citizens to help show that nature and buildings can coexist.', 'Beuys planned to plant all 7,000 trees by himself to prove his talent.', 'The basalt columns were chosen to show that nature keeps changing.',
 'Art museums in Germany should be surrounded by oak trees rather than buildings.', 'The project mainly aimed to decorate the public square in front of the museum with stones.'],
 ['✔ live together in harmony + community participation was the key', '✘ did not plan to plant all the trees himself', '✘ 변하는 것 = 참나무 / 현무암 = 변하지 않는 인공 구조물', '✘ 언급 없음', '✘ 돌은 하나씩 나무 옆으로 옮겨짐'],
 "he tried to show that human-made buildings and nature could live together in harmony … community participation was the key", '교과서 요지(영어 선지) — 10/1 6번'))
I.append(ins(src('e9', '삽입'), 'e9', 4, 0, '불평등(경제적 피해) → Nor ~ only economic → 일은 소득 + 의미', '원래 요약 → 삽입: Nor(~도 아니다)는 앞의 경제 이야기, 뒤의 meaning과 연결'))
I.append(slots(src('q38', '어휘'), STEM['voc'], 'q38', [
 ("sensory overload", 'overload', 'relief', 'crowding → 감각 과부하·통제 상실·스트레스', 'relief(안도) → 뒤의 stress·anxiety와 모순 → overload'),
 ("crowding as neutral", 'neutral', 'harmful', 'neutral rather than always negative', 'harmful rather than always negative → 대조가 성립 안 함 → neutral'),
 ("crowding increases their", 'increases', 'reduces', '기대하던 공연 → 즐거움이 더 커짐(감정 증폭)', 'reduces → 기분이 더 강해진다는 주장과 모순 → increases'),
 ("crowding may intensify", 'intensify', 'soften', '지배적 행동을 강화 → 공격적 집단이 폭력적으로', 'soften → 뒤의 become violent와 모순 → intensify'),
 ("and ease tension", 'ease', 'heighten', '공원·보행로 → 긴장 완화', 'heighten → improve the general mood와 모순 → ease')],
 '문맥상 틀린 낱말: %s', '원래 삽입 → 어휘'))
I.append(free(src('e1', '불일치'), STEM['not'], P(T('e1')), [
 '문어의 뉴런은 대부분 중추 뇌에 모여 있다.', '문어는 약 5억 개의 뉴런을 가지고 있다.', '각 팔에는 복잡한 움직임을 제어하는 신경 세포망이 있다.', '빨판은 강하게 붙잡을 뿐 아니라 화학 신호를 감지한다.', '문어는 만지는 것을 맛볼 수 있다.'],
 ['✔ 불일치 — Over half of them are spread out through the arms', '✘ 일치 — five hundred million', '✘ 일치 — networks of nerve cells that can control complicated movements', '✘ 일치 — not only grip ~ but also sense', '✘ 일치 — taste whatever it touches'],
 'instead of being gathered in the central brain', '원래 주제 → 불일치(우리말 선지)', en=False))
q = free(src('ax5', '제목'), STEM['title'], P(T('ax5')), [
 'How Science Has Turned the Tide Against Infectious Diseases', 'Penicillin: A Discovery That Happened by Accident', 'Why Smallpox Still Threatens Humanity Today', 'The Hidden Dangers of Laboratory-Made Vaccines', 'Cholera and Malaria: Diseases with No Solution'],
 ['✔ 과학·기술 → 감염병 치료·예방의 큰 진전(페니실린·백신·위생·치료법)', '✘ 우연 언급 없음 · 사례 하나', '✘ 천연두 바이러스는 박멸됨', '✘ 백신은 부담을 크게 줄임', '✘ 관리·위생으로 부담 감소'],
 'Scientific progress and new technologies in medicine have brought huge advances', '원래 무관 → 제목'); q['grp'] = GRP[10]; I.append(q)
I.append(free(src('e3', '제목'), STEM['title'], P(T('e3')), [
 'Running on Autopilot: A Feature, Not a Flaw', 'Why We Must Inspect Every Habit We Have', 'The Deliberate Mind: Our Best Tool for Daily Life', 'Break Your Old Settings to Live Longer', 'How Habits Make Us Lose to Other Creatures'],
 ['✔ 자동 설정(default) = 결함이 아니라 핵심 기능', '✘ 점검하지 않은 습관이 문제라는 글 아님', '✘ 의식적 사고는 너무 느리고 비쌈', '✘ 언급 없음', '✘ 반대 — 모든 걸 의식적으로 하는 생물이 짐'],
 'The default is not a flaw in human design. It is arguably the central feature', '원래 빈칸 → 제목 [상]', hard=True))
I.append(free(src('q34', '제목'), STEM['title'], P(T('q34')), [
 'The Hidden Cost of Convenience We Failed to See', "The Microwave Oven: Every Family's Favorite Tool", 'How Women Changed Cooking in the 1980s', 'Why Family Dinners Are Becoming More Common', 'Predicting the Effects of New Media Is Easy'],
 ['✔ 눈에 보이는 편리함 뒤의 장기적 변화(가족 식사 감소)', '✘ 글의 초점 아님', '✘ 여성은 혜택받은 요리 담당자로 언급', '✘ 정반대 — fewer and fewer', '✘ hard to predict'],
 'the immediate and obvious benefit of convenience made it easy to miss the long-term result', '원래 빈칸 → 제목'))
q = free(src('ax1', '빈칸'), STEM['blank'], blank('ax1', 'our multitasking overloads us'), [
 'we are taking in more than we can properly handle', 'we enjoy our food more than usual', 'our messages become clearer and shorter', 'we can save a great deal of time', 'our digestion naturally speeds up'],
 ['✔ multitasking overloads us = 감당 못할 만큼 받아들임', '✘ 음식에서 에너지가 빠져나감', '✘ 오해받는 메시지', '✘ 결국 문자를 더 보내 해명', '✘ 소화불량의 시작'],
 'its energy is pulled away from the physical content, our food', '원래 요지 → 빈칸'); q['grp'] = GRP[13]; I.append(q)
I.append(free(src('e2', '빈칸'), STEM['blank'], blank('e2', 'every great thinker belongs to her own time and speaks to a particular audience'), [
 'even the greatest thinkers are shaped by the age and audience they belong to', 'great philosophers always rise above the values of their time', 'ancient ideas should be accepted without question', 'philosophy has nothing to do with social privilege', "great thinkers' ideas apply equally to all people"],
 ['✔ 시대·청중에 묶인 사상가 → Aristotle도 예외 아님', '✘ 정반대', '✘ 결함이 있다고 함', '✘ 특권층의 관점을 반영', '✘ 덜 포용적'],
 'and Aristotle is certainly no exception', '원래 제목 → 빈칸'))
I.append(free(src('q30', '빈칸'), STEM['blank'], blank('q30', 'perhaps because they count the eco-friendly purchase as a good deed and feel it gives them permission to behave badly', 'perhaps because ' + BL), [
 'they believe their earlier good choice has earned them the right to act badly', 'eco-friendly products are too expensive for them to afford', 'they have learned that the environment is not important', 'they want others to notice their eco-friendly choices', 'they feel guilty about having damaged the environment'],
 ['✔ moral licensing = 선행이 나쁜 행동의 면허(허가)가 됨', '✘ 가격 언급 없음', '✘ 언급 없음', '✘ 언급 없음', '✘ eco-guilt는 다음 이야기(죄책감 → 친환경 행동)'],
 'This kind of moral licensing', '원래 어휘 → 빈칸 [상]: 다음 문장의 moral licensing이 단서', hard=True))
I.append(free(src('e5', '어법 모두'), STEM['gall'], P(T('e5', ('which means changing', 'which means ⓐ <u>changing</u>'), ('because it changes', 'because it ⓑ <u>changes</u>'), ('Consider someone going through', 'Consider someone ⓒ <u>going</u> through'),
 ('it can be interpreted', 'it ⓓ <u>can interpret</u>'), ('painful that could still lead', 'painful ⓔ <u>that</u> could still lead'), ('shows how reappraisal can powerfully change', 'shows ⓕ <u>what</u> reappraisal can powerfully change'))),
 ['ⓓ, ⓕ', 'ⓐ, ⓓ', 'ⓒ, ⓕ', 'ⓑ, ⓓ, ⓕ', 'ⓒ, ⓔ'],
 ['✔ ⓓ can interpret → can be interpreted(이혼은 해석되는 대상) · ⓕ what → how(뒤 절이 완전)', '✘ ⓐ means + 동명사 changing 맞음', '✘ ⓒ someone을 꾸미는 현재분사 going 맞음', '✘ ⓑ 주어 it 단수 → changes 맞음', '✘ ⓔ something painful을 꾸미는 관계대명사 that 맞음'],
 'ⓓ 능동/수동 / ⓕ 완전한 절 앞 what ✘', '원래 순서 → 어법 모두 고르기 [상](10/1 16번 · 5.0점)', hard=True))
I.append(free(src('q41', '함축'), '밑줄 친 go against the predicted grain이 다음 글에서 의미하는 바로 가장 적절한 것은?', P(T('q41', ('go against the predicted grain', U('go against the predicted grain')))), [
 'make choices different from what algorithms expect us to make', 'refuse to use any digital technology at all', 'follow recommendations based on our past behavior', 'predict which choices will benefit us the most', 'design algorithms that respect individual well-being'],
 ['✔ predicted(알고리즘이 예측한) 결 = 추천 방향 → 거슬러 선택', '✘ 비판적 참여이지 거부 ✘', '✘ 정반대', '✘ 예측하는 쪽은 알고리즘', '✘ 설계자 얘기 아님'],
 'questioning the recommendations algorithms make, and making conscious choices', '원래 장문 → 함축 [상]', hard=True))
q = free(src('q29', '주제'), STEM['topic'], P(T('q29')), [
 "capitalism's dependence on frontiers where cheap nature and labor can be taken", 'the way cash replaces all forms of exchange in modern society', "the reasons workers' wages keep rising without limits",
 'climate change as the main cause of populist protests', 'efforts to make energy production cheaper through technology'],
 ['✔ 현금 경제 안의 삶은 점점 비싸짐 → 값싼 것을 빼앗을 새 프런티어가 필요', '✘ 정반대 — money is not involved in everything', '✘ 임금 동결·삭감도 가능', '✘ 시위는 불평등이 낳은 위기', '✘ 에너지가 비싸지는 과정'],
 'This is why frontiers matter so much', '원래 어법 → 주제 [상]', hard=True); q['grp'] = GRP[18]; I.append(q)
I.append(free(src('e10', '주제'), STEM['topic'], P(T('e10')), [
 'the goal of making technology blend invisibly into human experience', 'the history of clothing design and its effects on technology', 'the dangers of humanoid robots replacing humans', 'why poorly designed interfaces are still common in workplaces', 'the importance of visible screens in virtual reality'],
 ['✔ seamlessness = 기술이 일상에 녹아 의식되지 않게', '✘ 옷 솔기는 비유', '✘ 위험 언급 없음', '✘ 예시 일부', '✘ less visible screens'],
 'the goal of seamlessness is to make people\'s experience of technology blend smoothly into everyday life', '원래 장문 → 주제'))
q = order(src('e6', '순서'), 'e6', 3, [(3, 4), (4, 8), (8, 11)], "devil's workshop(문제) → The key is(해결: 자기 계발의 기회) → If we think about it(지루함 = 안전할 때만의 사치) → Therefore(성찰에 활용)", '원래 장문 → 순서'); q['grp'] = GRP[20]; I.append(q)
I.append(order(src('e7', '순서'), 'e7', 2, [(2, 4), (4, 6), (6, 9)], '수천 년간 실용적 관심 → this started to change → Food became more → Restaurants → The growth of restaurants → 미식가', '원래 제목 → 순서'))
I.append(free(src('q24', '요약'), STEM['sum3'], P(T('q24')) + SUMB('Attention literacy lessons teach students that digital platforms are (A) ________ designed to capture their focus, helping them become (B) ________ of their own distraction habits and, in the end, more (C) ________ users of technology.'), [
 'intentionally …… conscious …… questioning', 'accidentally …… conscious …… questioning', 'intentionally …… ignorant …… passive', 'intentionally …… conscious …… loyal', 'randomly …… proud …… passive'],
 ['✔ intentionally built / become aware / critical users', '✘ (A) accidentally ✘', '✘ (B) ignorant (C) passive ✘', '✘ (C) loyal ≠ critical', '✘ (A)(B)(C) 모두 ✘'],
 'intentionally built … become aware of how scattered their attention is … more critical users', '원래 제목 → 요약 (A)(B)(C) [상](10/1 22번)', hard=True))
H[2] = I
WR[2] = [
 dict(n='논술형 1', pts=6.0, src=src('e4', '요약 영작'), stem='다음 글을 읽고, &lt;보기&gt;의 단어(구)를 이용하여 요약문을 &lt;조건&gt;에 맞게 완성하시오. [총 6.0점]',
      body=P(T('e4')) + SUMB('Plasticity shows that development is (A) ____________________, and that people are (B) ____________________.') + BOX(['across', 'capable of', 'not', 'childhood', 'active agents', 'limited to', 'growth', 'but', 'the entire lifespan', 'continues']) + '<div class="cond">&lt;조건&gt; ◦ &lt;보기&gt;의 단어(구)만을 모두 한 번씩 사용할 것 ◦ 단어의 형태를 바꾸지 말 것 ◦ (A)는 10단어, (B)는 5단어로 쓸 것</div>',
      blanks=[('(A) [4.0점]', ['not limited to childhood but continues across the entire lifespan'], False, 4.0), ('(B) [2.0점]', ['active agents capable of growth'], False, 2.0)],
      model='(A) not limited to childhood but continues across the entire lifespan (B) active agents capable of growth',
      ex=('not A but B · 발달은 평생 계속 + 사람 = 능동적 주체', ['(A) Earlier views: mostly in childhood ↔ development goes on across the whole lifespan', '(B) not just passive receivers … but active agents who can grow'], '원래 빈칸 → 보기 배열 요약 영작(10/1 논술 1 · (A)4 + (B)2)')),
 dict(n='논술형 2', pts=4.0, src=src('ax6', '요약 빈칸'), stem='다음 글을 읽고, 요약문의 빈칸 (A)~(D)에 들어갈 말을 &lt;조건&gt;에 맞게 쓰시오. [총 4.0점, 각 1.0점]',
      body=P(T('ax6')) + SUMB('Clean water is not just water that (A) ________ fine; it must meet benchmarks. Because water is used for so many (B) ________ purposes, one rule cannot fit everyone: water cooling a power plant does not (C) ________ to be as clean as tap water. So safety limits are set (D) ________ on how the water will be used.') + CONDF,
      blanks=[('(A)', ['looks'], False, 1.0), ('(B)', ['different'], False, 1.0), ('(C)', ['need'], False, 1.0), ('(D)', ['depending'], False, 1.0)],
      model='(A) looks (B) different (C) need (D) depending',
      ex=('깨끗한 물 = 보기만이 아니라 기준 충족 · 용도마다 다른 안전 기준', ['(A) it looks like an ordinary glass of water', '(B) so many different purposes', '(C) does not need to be as clean', '(D) depending on how it will be used'], '원래 삽입 → 요약문 빈칸 본문 단어(10/1 논술 2)')),
]
EX = {}
for k, seed in ((1, 11), (2, 23)):
    pos = assign(H[k], seed); assert pos, k
    out = []
    for i, (it, p) in enumerate(zip(H[k], pos)):
        body, o, n, core, point = it['build'](p)
        assert len(o) == 5 and len(set(o)) == 5 and len(n) == 5 and n[p].startswith('✔'), (k, i + 1)
        d = dict(src=it['src'], stem=it['stem'], body=body, en=it['en'], ans=p, opts=o, ex=(('[상] ' if it['hard'] else '') + core, n, point))
        for x in ('grp', 'shared'):
            if it.get(x): d[x] = it[x]
        out.append(d)
    EX[k] = out
    a = [x['ans'] for x in out]
    assert len(a) == 22 and all(4 <= a.count(j) <= 5 for j in range(5)) and not any(a[i] == a[i + 1] for i in range(21))
    assert round(sum(w['pts'] for w in WR[k]), 1) == 10.0
    print(k, '회', ''.join(C[x] for x in a), [a.count(j) for j in range(5)], '상', sum(1 for x in H[k] if x['hard']))

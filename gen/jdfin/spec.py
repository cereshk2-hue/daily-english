# 12/4 저동고1 2학기 2차(기말) 적중예상 1·2회 — 1학기 1차 정기시험(선생님 사진) 모양: 선택형 20(80점) + 논술형 4(20점), 번호별 유형·배점 동일
# 범위: 능률(민병천) 3·4과 본문 + 2026 고1 10월 학평 20~24·28~40. 지문은 앱 원문 줄 그대로, 바꾼 곳만 S()(원문 조각 1회 assert)
import json, subprocess, re
def load(u):
    return {d['id']: d['passage'] for d in json.loads(subprocess.check_output(['node', '-e', "global.window={};require('/home/claude/proj/data/%s.js');process.stdout.write(JSON.stringify(window.PKG.days))" % u]))}
D = load('h1-mock-2610-jeodong'); D.update({k: v for k, v in load('h1-ne-min-L3').items() if k in ('d1', 'd2', 'd3', 'l4a', 'l4b', 'l4c')})
def L(did, *ks): return [D[did][k][1] for k in ks]
def J(did, a, b): return ' '.join(r[1] for r in D[did][a:b + 1] if r[0] != '#' and not re.match(r'^[❶-❿]$', r[1]))
def S(text, *subs):
    for old, new in subs:
        assert text.count(old) == 1, (old, text.count(old)); text = text.replace(old, new)
    return text
C = '①②③④⑤'; CL = 'ⓐⓑⓒⓓⓔ'
N = lambda i, w: '%s <u>%s</u>' % (C[i], w)
M = lambda i, w: '%s <u>%s</u>' % (CL[i], w)
P = lambda *ps: ''.join('<p>%s</p>' % p for p in ps)
BL = '_' * 18   # 12/5 CSS에 기대지 않는 글자 밑줄(보관함·뷰어 어디서나 보이게)
ORD = ['(A) - (C) - (B)', '(B) - (A) - (C)', '(B) - (C) - (A)', '(C) - (A) - (B)', '(C) - (B) - (A)']
def ordbody(given, A, B, Cc): return '<div class="given">%s</div><div class="ord"><p>(A) %s</p><p>(B) %s</p><p>(C) %s</p></div>' % (given, A, B, Cc)
def insbody(sent, parts):   # parts: [문장, ①, 문장, ② …] → ( ① )
    return '<div class="given">%s</div>' % sent + P(' '.join(('( %s )' % x) if x in C else x for x in parts))
def stud(passage, talk): return '<div class="given">%s</div><div class="given">%s</div>' % (passage, ''.join('<p class="dl"><b>%s:</b> %s</p>' % t for t in talk))
def X(core, notes, point): return (core, notes, point)
PTS = [4.5, 4.2, 4.3, 4.3, 4.4, 3.5, 3.5, 4.5, 3.9, 3.9, 4.0, 4.1, 4.1, 4.4, 3.6, 3.6, 3.7, 3.7, 4.0, 3.8]
STEM = ['다음 글의 요지로 가장 적절한 것은?', '다음 글의 주제로 가장 적절한 것은?', '다음 글의 제목으로 가장 적절한 것은?', '다음 글의 제목으로 가장 적절한 것은?', '다음 글의 제목으로 가장 적절한 것은?',
        '다음 글의 내용과 일치하는 것은?', 'Calendar Design Contest에 관한 다음 안내문의 내용과 일치하지 <u>않는</u> 것은?',
        '다음 글을 읽고 다섯 학생이 나눈 대화이다. 주어진 글의 내용을 <u>잘못</u> 이해한 학생만을 고른 것은?', '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?', '다음 글의 밑줄 친 부분 중, 어법상 <u>틀린</u> 것은?',
        '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?', '다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?', '다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?', '다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?',
        '다음 글에서 전체 흐름과 관계 <u>없는</u> 문장은?', '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?', '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?',
        '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?', '윗글의 제목으로 가장 적절한 것은?', '밑줄 친 ⓐ~ⓔ 중에서 어법상 <u>틀린</u> 것은?']
GRP = {3: '[3~5] 다음 글의 제목으로 가장 적절한 것을 고르시오.', 9: '[9~10] 다음 글의 밑줄 친 부분 중, 어법상 틀린 것을 고르시오.', 12: '[12~14] 다음 글의 빈칸에 들어갈 말로 가장 적절한 것을 고르시오.',
       16: '[16~17] 주어진 글 다음에 이어질 글의 순서로 가장 적절한 것을 고르시오.', 19: '[19~20] 다음 글을 읽고 물음에 답하시오.'}
COND1 = '<div class="cond">&lt;조건&gt; ◦ &lt;보기&gt;에 주어진 표현만을 모두 한 번씩 사용할 것. ◦ 단어의 형태 변형하지 말 것.</div>'
COND2 = '<div class="cond">&lt;조건&gt; ◦ &lt;보기&gt;에 주어진 표현을 모두 한 번씩 사용할 것. ◦ 필요시 단어의 형태 변형할 것. ◦ 본문에서 1개의 단어를 찾아 반드시 추가할 것.</div>'
COND4 = '<div class="cond">&lt;조건&gt; ◦ &lt;보기&gt;에 주어진 단어만을 모두 한 번씩 사용할 것. ◦ 필요시 단어의 형태 변형할 것. ◦ 빈칸 하나에 단어 하나씩 적을 것.</div>'
BOX = lambda ws: '<div class="given" style="text-align:center">&lt;보 기&gt;<br>%s</div>' % ' / '.join(ws)
EX, WR = {}, {}
# ═════════════════ 1회 ═════════════════
A = []
A.append(dict(src='10월 22번', body=P(J('q22', 1, 8)), en=True, ans=0, opts=[
 'How we understand and use time is largely shaped by society and culture.', 'Time is a natural property that all cultures measure in the same way.',
 'Individual psychological experience determines how we perceive time.', 'The seven-day week originated from natural cycles observed in the sky.', 'Modern work schedules are designed to match human biological rhythms.'],
 ex=X("how we perceive and understand time is to a large degree shaped by tradition and cultural norms", ["✔ 시간 인식·사용 = 사회·문화가 만든 것", "✘ 자연의 성질 ✘ (not just basic properties of nature)", "✘ 개인 심리 현상만도 아님 (nor ~ psychological phenomena)", "✘ 주 = social invention", "✘ 9시~5시 = 사회적 창조물"], "Instead 뒤 문장 + 마지막 문장(social creations)이 요지")))
A.append(dict(src='10월 23번', body=P(J('q23', 1, 7)), en=True, ans=4, opts=[
 'reasons why illegal corporate actions have decreased', 'legal punishments for employees who report their companies', 'negative effects of whistleblowing on company reputation',
 'ways for companies to hide misconduct from the public', 'the importance and functions of protecting whistleblowers'],
 ex=X("whistleblower protection has come into focus → 두 가지 기능(개인 행동 + 공익 보호)", ["✘ 불법 행위는 늘었음(has grown)", "✘ 제보자 처벌 ✘ — 보호", "✘ 제보의 부정적 효과 ✘ — 침묵의 부정적 효과", "✘ 은폐 방법 ✘", "✔ 제보자 보호의 중요성과 기능"], "Hence ~ come into focus + two main functions")))
A.append(dict(src='10월 24번', grp=GRP[3], body=P(J('q24', 1, 6)), en=True, ans=3, opts=[
 'Fantasize More, Achieve More', 'The Science of Setting Realistic Deadlines', 'Positive Thinking: The Key to Every Success', 'Why Loving the Idea of a Goal Can Hold You Back', 'How to Turn Daily Routines into Fantasies'],
 ex=X("positive fantasies → put less effort / a necessity to act is not induced", ["✘ 정반대", "✘ 마감 기한 ✘", "✘ 긍정적 공상은 오히려 방해", "✔ 목표라는 '생각'에 빠지면 실행이 멀어짐", "✘"], "romanticize a goal = 목표를 낭만화 → 노력 ↓")))
A.append(dict(src='10월 31번', body=P(J('q31', 1, 8)), en=True, ans=2, opts=[
 'Star Trek: A Story of Endless Scarcity', 'Why Markets Will Always Be Necessary', 'Beyond Scarcity: What Star Trek Reveals About an AI-Powered Future',
 'The Dangers of Technology in Science Fiction', 'How Classical Economics Predicted Generative AI'],
 ex=X("In Star Trek, there isn't much scarcity → Generative AI could make our society similarly abundant", ["✘ 희소성 거의 없음", "✘ 시장·가격은 희소성 때문 — 그 전제가 사라짐", "✔ 희소성 너머 = AI가 가져올 풍요", "✘ 위험 ✘", "✘ 고전 경제학이 AI를 예측 ✘"], "a window into a world that might soon be upon us")))
A.append(dict(src='10월 29번', body=P(J('q29', 1, 10)), en=True, ans=4, opts=[
 'Hydra and Jellyfish: The Key to Human Immortality', 'Why Trees Live Longer Than Animals', 'Rats and Mice: Perfect Models for Human Aging',
 'Aging Faster: The Hidden Cost of Regeneration', 'Biologically Immortal, but No Quick Answer to Human Aging'],
 ex=X("not at all clear how relevant those findings will be to human aging / a very long time before ~ useful to us", ["✘ 인간 불멸의 열쇠 ✘ — 관련성 불확실", "✘ 나무와 비슷하다는 비교만", "✘ 쥐·생쥐도 인간 적용 어려움", "✘ 재생 → 빨리 늙음 ✘", "✔ 생물학적 불멸이지만 인간 노화의 답은 아직"], "But / Although 뒤가 필자의 결론")))
A.append(dict(src='10월 39번', body=P(J('q39', 1, 8)), en=False, ans=0, opts=[
 '지표면에서 인체는 1제곱미터당 16~18톤의 기압을 받는다.', '이 압력이 느껴지지 않는 것은 폐 속 압력이 더 낮기 때문이다.', '잠수 중에는 대기압 대신 물의 압력만 인체에 작용한다.',
 '수압은 수심이 깊어져도 일정하게 유지된다.', '수심 10미터에 있는 잠수부는 1바의 압력을 받는다.'],
 ex=X("16-18 tons per square meter of its body surface", ["✔", "✘ balanced(균형) — 낮아서 ✘", "✘ in addition to atmospheric pressure(대기압에 더해)", "✘ increases proportionally with depth(깊이에 비례해 증가)", "✘ 10미터 = 2 bar"], "숫자(16~18톤·1바·2바)·변화 방향 바꿔치기")))
A.append(dict(src='10월 28번', body='<div class="given"><p style="text-align:center"><b>Calendar Design Contest</b></p>' + ''.join('<p class="dl">%s</p>' % x for x in L('q28', 1, 2, 3, 4, 5, 6, 7, 8, 9)) + '</div>', en=False, ans=2, opts=[
 '학교생활의 기억에 남는 순간을 그려야 한다.', '학생 한 명당 한 작품만 제출할 수 있다.', '디지털로 제작한 작품도 제출할 수 있다.', '수상자 12명에게 전문가용 미술 키트를 준다.', '11월 20일까지 미술 선생님에게 제출한다.'],
 ex=X("No digitally produced artworks will be allowed.", ["✔ Illustrate a memorable moment in your school life", "✔ limited to one per student", "✘ 디지털 작품 불가", "✔ 12 winners · professional-grade art kit", "✔ to any art teacher by November 20"], "No ~ allowed = 금지")))
A.append(dict(src='10월 32번', body=stud(J('q32', 1, 11), [
 ('Aria', 'The text says people want to feel heard, whether they are customers or not.'),
 ('Leo', 'Right. And for that, the listener only needs to pay attention to what they said.'),
 ('Luna', 'Actually, three things have to happen: paying attention, understanding, and showing that you listened.'),
 ('Noah', 'The writer says the first condition is the most important of the three.'),
 ('Chloe', "So even if someone understood us completely, we can't know they listened without some outward signal.")]),
 en=True, ans=4, opts=['Aria, Leo', 'Aria, Luna', 'Luna, Chloe', 'Aria, Noah', 'Leo, Noah'],
 ex=X("three things have to happen · This last part(보여 주기) is key", ["Aria ✔ whether customers or otherwise", "Leo ✘ 주의만으로 ✘ — 세 가지", "Luna ✔", "Noah ✘ 가장 중요한 건 마지막(demonstrate)", "Chloe ✔ outward signal"], "first / last 순서 단어 바꿔치기")))
A.append(dict(src='10월 20번', grp=GRP[9], body=P(S(J('q20', 1, 8), ('to do so', N(0, 'to do so')), ('think of themselves', 'think of ' + N(1, 'themselves')), ('has led people', N(2, 'have led') + ' people'),
 ('Given the connections', N(3, 'Given') + ' the connections'), ('citizenship replaces', 'citizenship ' + N(4, 'replaces')))), en=True, ans=2, opts=['①', '②', '③', '④', '⑤'],
 ex=X("주어 The rise (of nation-states) = 단수 → has led", ["✔ to do so(그렇게 하는 것) 진주어", "✔ 주어 people = 목적어 → 재귀대명사", "✘ have → has (주어 rise 단수)", "✔ Given ~ = ~을 고려하면", "✔ global citizenship 단수 → replaces"], "of 뒤 복수명사에 속지 말기")))
A.append(dict(src='10월 34번', body=P(S(J('q34', 1, 8), ('needs to take', 'needs ' + N(0, 'to take')), ('inheritance worked', 'inheritance ' + N(1, 'worked')), ('things happened somehow', 'things ' + N(2, 'happened') + ' somehow'),
 ('explain why electrons have', 'explain ' + N(3, 'why do electrons have')), ('accounting of what', 'accounting of ' + N(4, 'what')))), en=True, ans=3, opts=['①', '②', '③', '④', '⑤'],
 ex=X("간접의문문 = 의문사 + 주어 + 동사 → why electrons have", ["✔ need + to부정사", "✔ how ~ worked(과거)", "✔ that절 동사", "✘ why do electrons have → why electrons have", "✔ what's happening = 일어나고 있는 것"], "explain / know 뒤 의문사절은 평서문 어순")))
A.append(dict(src='10월 30번', body=P(S(J('q30', 1, 9), ('pollute less', 'pollute ' + N(0, 'less')), ('reason is obvious', 'reason is ' + N(1, 'obvious')), ('at the expense of', 'at the ' + N(2, 'expense') + ' of'),
 ('the subsidy distorts', 'the subsidy ' + N(3, 'distorts')), ('end up lower than', 'end up ' + N(4, 'higher') + ' than'))), en=True, ans=4, opts=['①', '②', '③', '④', '⑤'],
 ex=X("보조금 → 전기 회사가 전체 비용을 안 짐 → 전기 가격이 원래보다 '낮아지고' 소비는 늘어 온난화 악화", ["✔ 석탄을 덜 써서 오염 ↓", "✔ 이유는 뻔하다(돈을 받는 게 좋으니까)", "✔ 일반인을 희생하여", "✔ 경제를 왜곡", "✘ higher → lower (소비 higher와 짝)"], "가격 ↓ → 소비 ↑ → 온난화 악화")))
A.append(dict(src='10월 21번', grp=GRP[12], body=P(S(J('q21', 1, 8), ('completely switch up your approach', BL))), en=True, ans=0, opts=[
 'completely switch up your approach', 'keep refreshing the job boards', 'wait patiently for the perfect day', 'apply for roles with similar job titles', 'stay in your current department'],
 ex=X("같은 게임을 하면 같은 상품 → 방식을 완전히 바꿔야", ["✔", "✘ 비판 대상(hit the refresh button)", "✘ someday 믿음이 문제", "✘ similar job title 검색 = 비판 대상", "✘"], "타이타닉 갑판 의자 정리 = 소용없는 노력")))
A.append(dict(src='10월 40번', body=P(S(J('q40', 1, 6), ('easily understood by all the goldenrod in the area', BL))), en=True, ans=3, opts=[
 'comprehensible only to their close kin', 'hidden from every possible predator', 'that are coded to deceive their neighbors', 'easily understood by all the goldenrod in the area', 'that attract more pollinators than usual'],
 ex=X("적대적 지역 → 모두가 알아듣는 신호(loudspeaker), not just their biological kin", ["✘ 평화로운 지역의 신호", "✘", "✘ coded whisper 대신 방송", "✔", "✘"], "But ↔ 앞 문장(가까운 친족만)과 대조")))
A.append(dict(src='10월 33번', body=P(S(J('q33', 1, 5), ('the medium of all experiences', BL))), en=True, ans=1, opts=[
 'merely a passive backdrop to our experiences', 'the medium of all experiences', 'a disguise that hides our true character', 'an abstraction separate from real events', 'a fixed context outside of experience'],
 ex=X("공간은 경험과 떼어 놓을 수 없음 → 모든 경험의 매개체, not merely a background", ["✘ passive backdrop은 반박 대상", "✔", "✘ disguise는 비유 일부", "✘ 장소가 없으면 추상일 뿐", "✘ exterior to experience ✘"], "not merely A → 빈칸은 A의 반대")))
A.append(dict(src='10월 37번', body=P(' '.join([L('q37', 1)[0], C[0] + ' ' + L('q37', 2)[0], C[1] + ' ' + L('q37', 3)[0],
 C[2] + ' Video conferencing software has become cheaper and easier to install in recent years.', C[3] + ' ' + L('q37', 4)[0], C[4] + ' ' + L('q37', 5)[0], L('q37', 6)[0], L('q37', 7)[0]])), en=True, ans=2, opts=['①', '②', '③', '④', '⑤'],
 ex=X("흐름 = 과제 공간과 소통 공간의 분리. ③ 화상회의 프로그램 가격·설치 = 무관", ["✔ seamless communication", "✔ However 원격은 분리", "✘ 가격·설치 이야기", "✔ For example 화상회의", "✔ 상대 신호를 못 봄"], "같은 소재(화상회의)라도 주제(공간 분리)와 다르면 무관")))
A.append(dict(src='10월 36번', grp=GRP[16], body=ordbody(J('q36', 1, 3), J('q36', 6, 7), J('q36', 8, 8), J('q36', 4, 5)), en=True, ans=3, opts=ORD,
 ex=X("소리도 뇌에서 인식 → (C) Thus 고막에서 인식 시작, 뇌 전엔 소리 아님 → (A) 숲속 나무 수수께끼 → No → (B) That tree", ["✘", "✘", "✘", "✔ (C)-(A)-(B)", "✘"], "Thus · the old riddle → That tree")))
A.append(dict(src='4과 본문 ❷', body=ordbody(J('l4a', 14, 16), J('l4a', 19, 21), J('l4a', 17, 18), J('l4a', 22, 29)), en=True, ans=1, opts=ORD,
 ex=X("버리면 어디로? → (B) 재활용이 도움, However 10% 미만 → (A) Often 매립·소각, 바다로 → (C) With this in mind 밀웜", ["✘", "✔ (B)-(A)-(C)", "✘", "✘", "✘"], "With this in mind = 앞의 문제 상황 정리 후 해결책")))
A.append(dict(src='10월 38번', body=insbody(L('q38', 3)[0], [L('q38', 1)[0], '①', L('q38', 2)[0], '②', L('q38', 4)[0], '③', L('q38', 5)[0], '④', L('q38', 6)[0], '⑤', L('q38', 7)[0], L('q38', 8)[0]]),
 en=True, ans=1, opts=['①', '②', '③', '④', '⑤'],
 ex=X("each time = 세 번 평가 뒤 / repeated versus non-repeated의 근거", ["✘ 세 번 평가 전", "✔ 2주 간격 세 번 → 매번 20개만 반복 → 반복 vs 비반복 비교", "✘", "✘", "✘"], "뒤 문장의 the repeated ~가 가리킬 대상이 먼저 나와야")))
d1p = S(P(J('d1', 2, 8), J('d1', 10, 19)), ('who meets', M(0, 'who meets')), ('used to tell her', M(1, 'used to telling') + ' her'), ('so abundant', M(2, 'so abundant')),
        ('It is estimated that', M(3, 'It is estimated that')), ('featuring tigers', M(4, 'featuring') + ' tigers'))
A.append(dict(src='3과 본문 ❶❷', grp=GRP[19], body=d1p, en=True, ans=0, opts=[
 'The Tiger: A Long-standing Symbol in Korean Culture', 'How Tigers Became Extinct in Korea', "A Children's Book That Changed Korean Folktales", 'Why Koreans Were Always Afraid of Tigers', 'The Rock Art of the Bronze Age'],
 ex=X("How is the tiger related to Korean culture? → 10만 년 · 청동기 암각화 · 민담 40%", ["✔", "✘ 멸종은 ❸ 내용", "✘ 책은 도입부", "✘ 긍정적이기도 함", "✘ 세부 하나"], "질문(How is ~ related)에 대한 답 전체")))
A.append(dict(src='3과 본문 ❶❷', body='', en=True, ans=1, opts=['ⓐ', 'ⓑ', 'ⓒ', 'ⓓ', 'ⓔ'],
 ex=X("used to + 동사원형 = ~하곤 했다 → used to tell", ["✔ 선행사 a girl + who + 단수", "✘ used to telling → used to tell", "✔ so + 형용사 + that", "✔ It is estimated that ~", "✔ folktales가 호랑이를 등장시키는(능동) → featuring"], "used to V(과거 습관) / be used to -ing(익숙하다)")))
EX[1] = A
WR[1] = [
 dict(n='논술형 1', pts=5.0, src='4과 본문 ❸', stem='다음 글의 빈칸을 &lt;보기&gt;에 주어진 표현만을 사용하여 &lt;조건&gt;에 맞게 완성하시오. [5.0점]',
      body=P(S(J('l4b', 2, 12), ('some species of willow trees are able to absorb harmful materials better than others', BL))) + BOX(['others', 'are able to', 'harmful materials', 'of', 'better', 'absorb', 'some species', 'than', 'willow trees']) + COND1,
      blanks=[('', ['some species of willow trees are able to absorb harmful materials better than others'], False, 5.0)], model='some species of willow trees are able to absorb harmful materials better than others',
      ex=X("Scientists have found that + 주어(some species of willow trees) + 동사(are able to absorb) + 목적어 + better than others", ["Scientists have found that some species of willow trees are able to absorb harmful materials better than others."], "that절 = 주어 + 동사 / better than 비교")),
 dict(n='논술형 2', pts=4.0, src='3과 본문 ❹❺', stem='다음 글의 빈칸을 &lt;보기&gt;에 주어진 표현을 이용하여 &lt;조건&gt;에 맞게 완성하시오. [4.0점]',
      body=P(S(J('d3', 1, 9), ('only a few wild tigers have been reported to be living', BL))) + BOX(['live', 'a few', 'report', 'to be', 'wild tigers', 'be', 'only']) + COND2,
      blanks=[('', ['only a few wild tigers have been reported to be living'], False, 4.0)], model='only a few wild tigers have been reported to be living',
      ex=X("현재완료 수동(have been reported) + to be -ing", ["These days, only a few wild tigers have been reported to be living in North Korea.", "추가 단어: have (본문 still have a place) · 변형: be → been, report → reported, live → living"], "have been p.p. + to be -ing")),
 dict(n='논술형 3', pts=5.0, src='4과 본문 ❹', stem='다음 글의 내용을 한 문장으로 요약하고자 한다. 요약문의 빈칸을 &lt;보기&gt;에 주어진 단어를 이용하여 &lt;조건&gt;에 맞게 완성하시오. [5.0점]',
      body='<div class="given">' + P(J('l4c', 2, 10)) + '</div><div class="given">Used coffee grounds, which can create a harmful gas in landfills, can be ' + BL + '.</div>' + BOX(['a', 'on', 'grow', 'them', 'into', 'by', 'turn', 'algae', 'biofuel']) +
           '<div class="cond">&lt;조건&gt; ◦ &lt;보기&gt;에 주어진 단어들을 모두 한 번씩 사용할 것. ◦ 필요시 단어의 형태 변형할 것. ◦ 본문에서 \'재생 가능한\'의 뜻을 가진 1개의 단어를 찾아 반드시 추가할 것.</div>',
      blanks=[('', ['turned into a renewable biofuel by growing algae on them'], False, 5.0)], model='turned into a renewable biofuel by growing algae on them',
      ex=X("can be turned into A by -ing = -해서 A로 바뀔 수 있다", ["Used coffee grounds ~ can be turned into a renewable biofuel by growing algae on them.", "추가 단어: renewable · 변형: turn → turned(수동), grow → growing(by + 동명사)"], "조동사 + be p.p. / by -ing")),
 dict(n='논술형 4', pts=6.0, src='3과 본문 ❸', stem='다음 글의 내용을 한 문장으로 요약하고자 한다. 요약문의 빈칸 (A), (B), (C), (D)를 &lt;보기&gt;에 주어진 단어를 이용하여 &lt;조건&gt;에 맞게 완성하시오. [6.0점]',
      body='<div class="given">' + P(J('d2', 1, 13)) + '</div><p style="text-align:center">⬇</p><div class="given">People in the past had (A) ______ ______ about tigers, respecting their power but (B) ______ ______ them, and after tigers nearly (C) ______ ______, their symbolism was revived through the (D) ______ ______.</div>' +
           BOX(['Olympic', 'conflict', 'go', 'fear', 'mascot', 'also', 'extinct', 'feelings']) + COND4,
      blanks=[('(A)', ['conflicting feelings'], False, 1.5), ('(B)', ['also fearing'], False, 1.5), ('(C)', ['went extinct'], False, 1.5), ('(D)', ['Olympic mascots'], False, 1.5)],
      model='(A) conflicting feelings (B) also fearing (C) went extinct (D) Olympic mascots',
      ex=X("엇갈린 감정(존경 + 두려움) → 멸종 위기 → 올림픽 마스코트로 부활", ["(A) conflict → conflicting", "(B) respecting ~ but also fearing (분사구문 병렬) — fear → fearing", "(C) go → went (과거)", "(D) mascot → mascots (호돌이·수호랑 두 마스코트)"], "병렬(respecting / fearing) · 복수형")),
]
# ═════════════════ 2회 ═════════════════
B = []
B.append(dict(src='10월 20번', body=P(J('q20', 1, 8)), en=True, ans=2, opts=[
 'Nation-states have always been the main source of human identity.', 'Global citizenship should replace our family and religious identities.', 'We need to add global citizenship to our existing identities.',
 'It is impossible to be a citizen of both a nation and the world.', 'People are naturally skeptical about anything new.'],
 ex=X("we need to layer global citizenship on to these other identities", ["✘ 국민국가는 최근 몇 세기", "✘ replaces ✘ (doesn't mean ~ replaces)", "✔", "✘ both necessary and possible", "✘"], "need to / should 문장 = 필자의 주장")))
B.append(dict(src='10월 37번', body=P(J('q37', 1, 7)), en=True, ans=4, opts=[
 'advantages of video conferencing over face-to-face meetings', 'ways to share documents efficiently with remote coworkers', 'the history of communication technology at MIT',
 'the importance of eye contact in classroom teaching', 'the separation of task and communication space in remote collaboration'],
 ex=X("원격 협업 → task space가 communication space와 분리 → artificial seam", ["✘ 오히려 단점", "✘ 문서 공유는 예시 일부", "✘ Ishii 소개만", "✘", "✔"], "However 뒤가 핵심")))
B.append(dict(src='10월 22번', grp=GRP[3], body=P(J('q22', 1, 8)), en=True, ans=2, opts=[
 "Nature's Clock: How Our Bodies Keep Time", 'The Week: A Natural Unit of Time', 'Time as a Social Creation, Not a Law of Nature', 'Why Retirement at Sixty-Five Makes Sense', 'Individual Psychology and Our Sense of Time'],
 ex=X("not dictated by nature ~ but are rather social creations", ["✘ 몸의 시계 ✘", "✘ 주 = social invention", "✔", "✘ 예시 질문 하나", "✘ 심리 현상만도 아님"], "not A but B → B가 제목")))
B.append(dict(src='10월 40번', body=P(J('q40', 1, 6)), en=True, ans=0, opts=[
 'When Danger Rises, Goldenrods Speak to Everyone', 'Plants Never Talk to Strangers', 'How Predators Read Plant Signals', 'The Secret Language of Pollinators', 'Living Alone: A Survival Strategy for Plants'],
 ex=X("hostile territory → 모두가 알아듣는 신호 → 보내는 쪽에도 이익", ["✔", "✘ 위험하면 모두에게 말함", "✘ 포식자 ✘", "✘ 수분 매개자는 세부", "✘ 혼자 남으면 안 됨"], "평화 ↔ 적대 대조 → 위험할 때의 변화")))
B.append(dict(src='10월 36번', body=P(J('q36', 1, 8)), en=True, ans=4, opts=[
 "Newton's Discovery of Colorless Light", 'How to Measure Sound with Instruments', 'Why Trees Make Noise When They Fall', 'The Speed of Sound in Different Media', 'No Brain, No Sound: Sound as a Product of Perception'],
 ex=X("sound is a psychological concept, a product of brains", ["✘ 비유로 든 예", "✘ 측정해도 뇌에 닿기 전엔 소리 아님", "✘ 들을 존재 없으면 소리 아님", "✘", "✔"], "No, because ~ = 결론")))
B.append(dict(src='10월 29번', body=P(J('q29', 1, 10)), en=False, ans=2, opts=[
 '히드라와 불사 해파리는 결코 죽지 않는다.', '이들은 나이가 들수록 죽을 가능성이 높아진다.', '이들은 몸의 일부를 재생할 수 있어 인간보다 나무와 더 비슷하다.', '쥐 연구의 결과는 인간에게 쉽게 적용된다.', '이들에게서 얻은 발견은 곧바로 인간에게 유용할 것이다.'],
 ex=X("being able to regenerate entire body parts ~ makes them more similar to trees than to us", ["✘ This doesn't mean they don't die", "✘ does not increase with age", "✔", "✘ difficult to translate into humans", "✘ a very long time before ~ useful"], "doesn't mean / not ~ 부정 표현 확인")))
B.append(dict(src='10월 28번', body='<div class="given"><p style="text-align:center"><b>Calendar Design Contest</b></p>' + ''.join('<p class="dl">%s</p>' % x for x in L('q28', 1, 2, 3, 4, 5, 6, 7, 8, 9)) + '</div>', en=False, ans=4, opts=[
 '우수작은 2027년 학교 달력에 실린다.', '물감과 파스텔 같은 미술 재료를 사용할 수 있다.', '심사 기준은 미술 기술, 창의성, 콘셉트이다.', '작품은 11월 20일까지 미술 선생님에게 제출한다.', '수상작은 학교 강당에 전시된다.'],
 ex=X("Winning artworks will be displayed on the school website.", ["✔ featured in our 2027 school calendar", "✔ paint and pastels are accepted", "✔ artistic skill, creativity, and concept", "✔ any art teacher by November 20", "✘ 강당 ✘ — 학교 웹사이트"], "전시 장소 바꿔치기")))
B.append(dict(src='10월 24번', body=stud(J('q24', 1, 6), [
 ('Aria', 'The writer says we often fall in love with the idea of a goal itself.'),
 ('Leo', 'And research shows that positive fantasies make us work harder toward our goals.'),
 ('Luna', 'Actually, fantasies can make us put in less effort, because they give us a false sense of accomplishment.'),
 ('Noah', 'We also tend to ignore the challenges of building a complex new behavior into our lives.'),
 ('Chloe', "So I'll keep picturing my dream future every night, because that feeling itself pushes me to act.")]),
 en=True, ans=0, opts=['Leo, Chloe', 'Aria, Luna', 'Luna, Noah', 'Aria, Chloe', 'Leo, Noah'],
 ex=X("positive fantasies → less effort / a necessity to act is not induced", ["Aria ✔ fall in love with the idea of a goal", "Leo ✘ 더 열심히 ✘ — 덜 노력", "Luna ✔ false and premature sense of accomplishment", "Noah ✔ gloss over the intricacies and challenges", "Chloe ✘ 공상은 행동하게 만들지 않음"], "공상 = 실행 ↓")))
B.append(dict(src='10월 31번', grp=GRP[9], body=P(S(J('q31', 1, 8), ('doing so provides', 'doing so ' + N(0, 'provides')), ('enough of anything', N(1, 'enough') + ' of anything'), ('to where they', 'to ' + N(2, 'where') + ' they'),
 ('that society to reproduce', 'that society ' + N(3, 'reproducing')), ('so that they can', N(4, 'so that') + ' they can'))), en=True, ans=3, opts=['①', '②', '③', '④', '⑤'],
 ex=X("allow + 목적어 + to부정사 → to reproduce", ["✔ 동명사 주어(doing so) + 단수 동사", "✔ enough of + 명사", "✔ to where = ~한 곳으로", "✘ reproducing → to reproduce", "✔ so that + 주어 + can(목적)"], "allow / enable / cause + O + to V")))
B.append(dict(src='10월 38번', body=P(S(J('q38', 1, 8), ('how certain', N(0, 'how certain')), ('were asked to evaluate', 'were asked ' + N(1, 'evaluating')), ('statements were repeated each time', 'statements ' + N(2, 'were repeated') + ' each time'),
 ('What they found', N(3, 'What') + ' they found'), ('it sounds', 'it ' + N(4, 'sounds')))), en=True, ans=1, opts=['①', '②', '③', '④', '⑤'],
 ex=X("ask O to V의 수동 → be asked to V", ["✔ how + 형용사 + 주어 + 동사", "✘ evaluating → to evaluate", "✔ 진술이 반복'된' → 수동", "✔ What they found(그들이 발견한 것) = 주어", "✔ the 비교급 ~, the 비교급 …"], "be asked / told / allowed + to V")))
B.append(dict(src='10월 32번', body=P(S(J('q32', 1, 11), ('want to feel heard', 'want to feel ' + N(0, 'heard')), ('address them', N(1, 'address') + ' them'), ('has to demonstrate', 'has to ' + N(2, 'demonstrate')),
 ('This last part is key', 'This last part is ' + N(3, 'minor')), ('outward signal', N(4, 'outward') + ' signal'))), en=True, ans=3, opts=['①', '②', '③', '④', '⑤'],
 ex=X("마지막 조건(들었다는 걸 보여 주기)이 핵심 → 뒤에서 반응 없는 사람 예로 강조", ["✔ 들어 주길 원함", "✔ 우려를 다뤄 주다", "✔ 보여 주다", "✘ minor → key", "✔ 겉으로 드러나는 신호"], "Imagine ~ 예시가 무엇을 강조하는지")))
B.append(dict(src='10월 30번', grp=GRP[12], body=P(S(J('q30', 1, 9), ('at the expense of the ordinary individual', BL))), en=True, ans=0, opts=[
 'at the expense of the ordinary individual', 'with the support of environmental groups', 'in exchange for stricter regulations', 'without affecting anyone else', 'at the cost of their own profits'],
 ex=X("보조금의 '확장'은 다른 사람의 '축소'와 짝 → 세금을 더 내는 일반인의 희생", ["✔", "✘", "✘ 규제보다 보조금 선호", "✘ 정반대", "✘ 이익은 오히려 증가"], "빈칸 뒤 who must suffer from increased taxation")))
B.append(dict(src='10월 23번', body=P(S(J('q23', 1, 7), ('Protecting the individual’s actions as well as protecting the public good', BL))), en=True, ans=0, opts=[
 "protecting the individual's actions as well as protecting the public good", 'punishing companies as well as rewarding investors', "hiding the informant's identity and the company's name",
 'reducing taxes and increasing company profits', 'preventing lawsuits as well as protecting managers'],
 ex=X("제보 침묵 → 회사·제3자·공공·법치 피해 → 보호 = 개인 + 공익", ["✔", "✘", "✘", "✘", "✘"], "마지막 문장 both of these = 두 기능")))
B.append(dict(src='10월 34번', body=P(S(J('q34', 1, 8), ('without a complete accounting of what’s happening at all other levels', BL))), en=True, ans=4, opts=[
 'only after explaining every level in full detail', 'by rejecting all simplifying assumptions', 'as long as we measure every particle directly', 'unless we know exactly how inheritance works',
 "without a complete accounting of what's happening at all other levels"],
 ex=X("모든 모델은 단순화 가정 → 다윈도, 물리학자도 일부는 '주어진 것'으로 받아들임", ["✘ 정반대", "✘ 가정이 꼭 필요", "✘ 질량·전하는 그냥 받아들임", "✘ 다윈은 몰라도 모델을 만듦", "✔"], "The key point = 예시들의 공통점")))
B.append(dict(src='10월 39번', body=P(' '.join([L('q39', 1)[0], C[0] + ' ' + L('q39', 2)[0], C[1] + ' Many divers also enjoy taking underwater photos of colorful fish and coral reefs.', C[2] + ' ' + L('q39', 3)[0],
 C[3] + ' ' + L('q39', 4)[0], C[4] + ' ' + L('q39', 5)[0], L('q39', 6)[0], L('q39', 7)[0], L('q39', 8)[0]])), en=True, ans=1, opts=['①', '②', '③', '④', '⑤'],
 ex=X("흐름 = 압력(대기압·수압)과 내외부 압력 균형. ② 수중 사진 취미 = 무관", ["✔ 압력이 느껴지지 않는 이유", "✘ 사진 이야기", "✔ 잠수 중 수압 추가", "✔ 내외부 압력 같게", "✔ 같은 압력의 공기 공급"], "같은 소재(잠수)라도 주제(압력)와 다르면 무관")))
B.append(dict(src='10월 21번', grp=GRP[16], body=ordbody(J('q21', 1, 2), J('q21', 5, 6), J('q21', 7, 8), J('q21', 3, 4)), en=True, ans=3, opts=ORD,
 ex=X("거의 바꾸지 않음 → (C) 그래서 뭘 하냐? 구인 게시판 → (A) Efforts like this · 타이타닉 → (B) 방식을 바꿔라", ["✘", "✘", "✘", "✔ (C)-(A)-(B)", "✘"], "Efforts like this = (C)의 행동")))
B.append(dict(src='10월 33번', body=ordbody(J('q33', 1, 1), J('q33', 5, 5), J('q33', 2, 3), J('q33', 4, 4)), en=True, ans=2, opts=ORD,
 ex=X("공간 = 사건과 분리 불가 → (B) 나무와 땅 · This intertwining → (C) If ~ medium of all experiences → (A) Poulet made the point", ["✘", "✘", "✔ (B)-(C)-(A)", "✘", "✘"], "This intertwining · made the point(앞 주장을 정리)")))
B.append(dict(src='3과 본문 ❹❺', body=insbody(L('d3', 3)[0], [L('d3', 1)[0], '①', L('d3', 2)[0], '②', L('d3', 5)[0], '③', L('d3', 6)[0], '④', L('d3', 7)[0], '⑤', L('d3', 8)[0], L('d3', 9)[0]]),
 en=True, ans=1, opts=['①', '②', '③', '④', '⑤'],
 ex=X("The song = 앞의 K-pop 노래 「Tiger is Coming」", ["✘ 아직 노래 설명 전", "✔ 노래 소개 → 화제 → 야생 호랑이 이야기", "✘ 북한 야생 호랑이 뒤 ✘", "✘", "✘"], "The song이 가리킬 대상 바로 뒤")))
l4p = S(P(J('l4a', 2, 11), J('l4a', 14, 29)), ('planet becoming warmer', 'planet ' + M(0, 'becoming') + ' warmer'), ('is also being produced', M(1, 'is also being produced')), ('It is clear that', M(2, 'It is clear that')),
        ('Achieving these goals seems', 'Achieving these goals ' + M(3, 'seem')), ('by which the bacteria', M(4, 'by which') + ' the bacteria'))
B.append(dict(src='4과 본문 ❶❷', grp=GRP[19], body=l4p, en=True, ans=1, opts=[
 'Recycling: A Perfect Cure for Plastic Pollution', 'Looking to Nature for Solutions to Plastic Waste', 'Mealworms: A Delicious Food of the Future', 'Climate Change Is Out of Our Control', 'How Plastic Products Are Made'],
 ex=X("Nature may have provided us with solutions → 플라스틱 문제 → 밀웜 속 박테리아", ["✘ 재활용 10% 미만 — 완벽한 해결책 ✘", "✔", "✘ 밀웜은 먹이가 아니라 플라스틱 분해자", "✘ 자연이 해결책 제시", "✘"], "however 뒤 = 글의 방향")))
B.append(dict(src='4과 본문 ❶❷', body='', en=True, ans=3, opts=['ⓐ', 'ⓑ', 'ⓒ', 'ⓓ', 'ⓔ'],
 ex=X("동명사 주어(Achieving these goals) = 단수 → seems", ["✔ with + 명사 + -ing(행성이 더워지면서)", "✔ 진행 수동 is being p.p.", "✔ 가주어 It ~ that", "✘ seem → seems", "✔ 전치사 + 관계대명사(by which)"], "동명사 주어 뒤 복수명사(goals)에 속지 말기")))
EX[2] = B
WR[2] = [
 dict(n='논술형 1', pts=5.0, src='3과 본문 ❶', stem='다음 글의 빈칸을 &lt;보기&gt;에 주어진 표현만을 사용하여 &lt;조건&gt;에 맞게 완성하시오. [5.0점]',
      body=P(S(J('d1', 2, 8), ('wanted to revive the public\'s interest in tigers by writing her own book', BL))) + BOX(['by', 'her own book', 'to', 'in tigers', 'wanted', "the public's interest", 'writing', 'revive']) + COND1,
      blanks=[('', ["wanted to revive the public's interest in tigers by writing her own book"], False, 5.0)], model="wanted to revive the public's interest in tigers by writing her own book",
      ex=X("want to V + 목적어 + by -ing(~함으로써)", ["Keller wanted to revive the public's interest in tigers by writing her own book."], "interest in · by -ing")),
 dict(n='논술형 2', pts=4.0, src='3과 본문 ❸', stem='다음 글의 빈칸을 &lt;보기&gt;에 주어진 표현을 이용하여 &lt;조건&gt;에 맞게 완성하시오. [4.0점]',
      body=P(S(J('d2', 1, 13), ('may have made tigers into foolish characters', BL))) + BOX(['into', 'make', 'foolish', 'may', 'characters', 'have']) + COND2,
      blanks=[('', ['may have made tigers into foolish characters'], False, 4.0)], model='may have made tigers into foolish characters',
      ex=X("may have p.p. = ~했을지도 모른다(과거 추측) · make A into B", ["They may have made tigers into foolish characters in order to be less scared of them.", "추가 단어: tigers · 변형: make → made"], "may have p.p. / make A into B")),
 dict(n='논술형 3', pts=5.0, src='4과 본문 ❸', stem='다음 글의 내용을 한 문장으로 요약하고자 한다. 요약문의 빈칸을 &lt;보기&gt;에 주어진 단어를 이용하여 &lt;조건&gt;에 맞게 완성하시오. [5.0점]',
      body='<div class="given">' + P(J('l4b', 2, 12)) + '</div><div class="given">Willow trees, with their extensive roots, can clean polluted soil ' + BL + '.</div>' + BOX(['way', 'it', 'than', 'in', 'up', 'eco-friendly', 'dig', 'and', 'a', 'rather']) +
           '<div class="cond">&lt;조건&gt; ◦ &lt;보기&gt;에 주어진 단어들을 모두 한 번씩 사용할 것. ◦ 필요시 단어의 형태 변형할 것. ◦ 본문에서 \'비용 효율이 높은\'의 뜻을 가진 1개의 단어를 찾아 반드시 추가할 것.</div>',
      blanks=[('', ['in an eco-friendly and cost-effective way rather than digging it up', 'in a cost-effective and eco-friendly way rather than digging it up'], False, 5.0)],
      model='in an eco-friendly and cost-effective way rather than digging it up',
      ex=X("in a(n) ~ way = ~한 방식으로 · rather than -ing = ~하기보다는", ["Willow trees ~ can clean polluted soil in an eco-friendly and cost-effective way rather than digging it up.", "추가 단어: cost-effective · 변형: a → an, dig → digging · (a cost-effective and eco-friendly way도 정답)"], "a → an(모음 소리 앞) · rather than + -ing")),
 dict(n='논술형 4', pts=6.0, src='4과 본문 ❹', stem='다음 글의 내용을 한 문장으로 요약하고자 한다. 요약문의 빈칸 (A), (B), (C), (D)를 &lt;보기&gt;에 주어진 단어를 이용하여 &lt;조건&gt;에 맞게 완성하시오. [6.0점]',
      body='<div class="given">' + P(J('l4c', 2, 10)) + '</div><p style="text-align:center">⬇</p><div class="given">Used coffee grounds can (A) ______ ______ into biofuel by (B) ______ ______ on them, and this renewable fuel helps (C) ______ ______ ______ emissions that would come from (D) ______ ______.</div>' +
           BOX(['landfill', 'reduce', 'algae', 'be', 'gas', 'turn', 'the', 'grow', 'greenhouse']) + COND4,
      blanks=[('(A)', ['be turned'], False, 1.5), ('(B)', ['growing algae'], False, 1.5), ('(C)', ['reduce greenhouse gas'], False, 1.5), ('(D)', ['the landfills'], False, 1.5)],
      model='(A) be turned (B) growing algae (C) reduce greenhouse gas (D) the landfills',
      ex=X("커피 찌꺼기 → 조류 재배 → 바이오 연료 → 매립지 온실가스 감소", ["(A) can be turned into (조동사 + 수동) — turn → turned", "(B) by + 동명사 — grow → growing", "(C) help + 동사원형", "(D) landfill → landfills (본문 sent to landfills)"], "수동 · by -ing · help + V")),
]
from collections import Counter
for k in (1, 2):
    assert len(EX[k]) == 20 and round(sum(PTS), 1) == 80.0 and sum(w['pts'] for w in WR[k]) == 20, k
    for it in EX[k]: assert len(it['opts']) == 5 and len(it['ex'][1]) == 5, it['src']
    for w in WR[k]: assert abs(sum(b[3] for b in w['blanks']) - w['pts']) < 1e-9, w['n']
    print(k, '회', ''.join(C[i['ans']] for i in EX[k]), dict(sorted(Counter(C[i['ans']] for i in EX[k]).items())))
for k in (1, 2):
    for i, it in enumerate(EX[k]): it['stem'] = STEM[i]

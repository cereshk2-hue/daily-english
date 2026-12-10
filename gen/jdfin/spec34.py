# 12/10 저동고1 기말 적중예상 3·4회 — 2학기 1차(10/15) 실제 시험지 ↔ 범위(6월 학평 + 능률 1·2과) 대조로 찾은 '저동고 출제 공식' 그대로
# ① 모의 지문은 원래 유형과 다른 유형(원래 빈칸·순서·삽입은 정답 채운 원문) ② 영어 선지·바꿔 말하기 ③ 교과서 장문 3문항(제목·지칭/답할 수 없는 질문·바꿔 쓴 글 일치만 고르기) + 어법 ⓐ~ⓖ 옳은 것만 + 우리말→영작
# ④ 논술: 마지막 문장 영작(보기+본문 1단어) · 빈칸 영작(보기, 변형 X) · 지문 재작성 + (A)(B) 영작. 배점 = 10/15 시험과 번호별 동일. [상] = 난이도 상
from spec import D, L, J, S, C, P, BL, X, BOX, ordbody, insbody
import random as _rnd
from spec import BOX as _BOX
def BOX(ws):   # 12/10 선생님: 보기가 이미 정답 순서로 놓이면 안 됨 → 정답 순서의 이웃 두 덩이가 붙어 나오지 않게 섞기(고정 시드)
    r = _rnd.Random('|'.join(ws))
    nxt = {(ws[i], ws[i + 1]) for i in range(len(ws) - 1)}
    for _ in range(5000):
        o = ws[:]; r.shuffle(o)
        if o[0] != ws[0] and not any((o[i], o[i + 1]) in nxt for i in range(len(o) - 1)): return _BOX(o)
    raise ValueError(ws)
ORD = ['(A) - (C) - (B)', '(B) - (A) - (C)', '(B) - (C) - (A)', '(C) - (A) - (B)', '(C) - (B) - (A)']
CL7 = 'ⓐⓑⓒⓓⓔⓕⓖ'
N = lambda i, w: '%s <u>%s</u>' % (C[i], w)
M7 = lambda i, w: '%s <u>%s</u>' % (CL7[i], w)
U = lambda w: '<u>%s</u>' % w
PTS = [3.5, 3.5, 3.8, 3.7, 4.3, 4.0, 4.4, 4.2, 4.1, 4.1, 4.3, 3.9, 3.7, 3.6, 4.5, 4.5, 3.9, 3.6, 4.4, 4.0]
assert round(sum(PTS), 1) == 80.0
BLK = '<span class="blank"></span>'
G34 = '[3~4] 다음 글의 내용과 일치하지 <u>않는</u> 것을 고르시오.'; G78 = '[7~8] 다음 글의 요지로 가장 적절한 것을 고르시오.'
G910 = '[9~10] 다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것을 고르시오.'; G1516 = '[15~16] 다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B)에 들어갈 말로 가장 적절한 것을 고르시오.'
G1719 = '[17~19] 다음 글을 읽고, 물음에 답하시오.'; G20 = '[20, 논술형 1] 다음 글을 읽고 물음에 답하시오.'
NOT = '다음 글의 내용과 일치하지 <u>않는</u> 것은?'
COND_A = '<div class="cond">&lt;조건&gt; ◦ &lt;보기&gt;에 주어진 표현만을 모두 한 번씩 사용할 것 ◦ 필요한 경우 단어의 어형을 변화시킬 것</div>'
COND_B = '<div class="cond">&lt;조건&gt; ◦ &lt;보기&gt;에 주어진 표현을 모두 한 번씩 사용할 것 ◦ 단어의 어형 변화시키지 말 것 ◦ 본문에서 1개의 단어만을 찾아 반드시 추가할 것</div>'
COND_C = '<div class="cond">&lt;조건&gt; ◦ &lt;보기&gt;에 주어진 표현만을 모두 한 번씩 사용할 것 ◦ 단어의 어형 변화시키지 말 것</div>'
def mk(A):
    out = []
    def Q(src, stem, body, opts, notes, core, point, en=True, grp=None, fixed=None, hard=False):
        k = len(out); pos = A[k]
        o, n = list(opts), list(notes)
        if fixed is None:
            a, an = o.pop(0), n.pop(0); o.insert(pos, a); n.insert(pos, an)
        else:
            assert fixed == pos, (k + 1, fixed, pos)
        assert len(o) == 5 and len(set(o)) == 5 and len(n) == 5, k + 1
        d = dict(src=src, stem=stem, body=body, en=en, ans=pos, opts=o, ex=X(('[상] ' if hard else '') + core, n, point))
        if grp: d['grp'] = grp
        out.append(d)
    return out, Q
EX, WR = {}, {}
# ═════════════════ 3회 ═════════════════
A3 = [3, 1, 4, 0, 2, 4, 1, 3, 0, 2, 0, 3, 2, 4, 1, 4, 2, 0, 3, 1]
T, Q = mk(A3)
Q('10월 39번 (원래 삽입)', NOT, P(J('q39', 1, 8)), [
  '수심 10미터의 잠수부에게는 1기압의 호흡 혼합 기체가 공급된다.', '지표면의 인체는 몸 표면 1제곱미터당 16~18톤의 기압을 받는다.', '체내 압력이 외부 압력과 균형을 이루어 기압이 느껴지지 않는다.',
  '잠수부에게는 주변 물의 압력과 같은 압력으로 공기가 공급된다.', '수심이 10미터 깊어질 때마다 수압은 1바씩 증가한다.'],
  ['✔ 불일치 — 10미터 = 2 bar → 2기압(2 atmospheres) 공급', '✘ 일치 — 16-18 tons per square meter', '✘ 일치 — balanced by internal pressure', '✘ 일치 — under pressure equal to the pressure applied by the surrounding water', '✘ 일치 — increases by 1 bar for every 10 meters'],
  '10미터에서는 대기압 1 + 수압 1 = 2 bar', '원래 삽입 문제 → 숫자 바꿔치기 불일치(10/15 시험 1번 안내문 불일치처럼 우리말 선지)', en=False)
q28 = '<div class="given"><p style="text-align:center"><b>Calendar Design Contest</b></p>' + ''.join('<p class="dl">%s</p>' % x for x in L('q28', 1, 2, 3, 4, 5, 6, 7, 8, 9)) + '</div>'
Q('10월 28번 (원래 안내문 일치)', '다음 안내문에 대한 방송 내용의 빈칸 (A), (B)에 들어갈 말로 가장 알맞은 것은?', q28 + '<div class="given"><p class="dl">Hello, students! Do you have a memorable moment in your school life?</p><p class="dl">Draw it and enter the annual Calendar Design Contest.</p><p class="dl">Your work could be featured in our 2027 school calendar.</p><p class="dl">Each student can submit (A) ' + BLK + '.</p><p class="dl">You may use paint or pastels, but (B) ' + BLK + ' are not allowed.</p><p class="dl">Twelve winners will receive a professional-grade art kit.</p><p class="dl">Please hand in your entry to any art teacher by November 20.</p></div>',
  ['only one entry …… digital artworks', 'two entries …… digital artworks', 'only one entry …… hand-drawn pictures', 'unlimited entries …… pastel drawings', 'one entry per month …… colored pencils'],
  ['✔ limited to one per student / No digitally produced artworks', '✘ (A) 1인 1작품', '✘ (B) 손 그림은 허용(paint, pastels)', '✘ (A)(B) 모두 ✘', '✘ one for each month는 수상자 수'],
  'Entries are limited to one per student. / No digitally produced artworks will be allowed.', '10/15 시험 2번(안내문 → 방송문 빈칸)과 같은 모양')
Q('4과 본문 ❶❷', NOT, P(J('l4a', 2, 10), J('l4a', 14, 29)), [
  "More than half of the world's plastic waste has been recycled so far.", 'About half of plastic is made for products that are used only once.', 'Between 8 and 14 million metric tons of plastic enter the ocean each year.',
  'Bacteria living inside mealworms are able to break down plastic.', 'Scientists want to make the bacteria break down plastic faster.'],
  ['✔ 불일치 — less than ten percent', '✘ 일치 — About fifty percent ~ single-use products', '✘ 일치 — between 8 and 14 million metric tons', '✘ 일치 — These bacteria can break down plastic', '✘ 일치 — speed up the process'],
  '재활용률 10% 미만', '교과서 지문 + 영어 선지 바꿔 말하기(10/15 시험 3번)', grp=G34)
Q('10월 29번 (원래 어법)', NOT, P(J('q29', 1, 10)), [
  'Hydra and the immortal jellyfish cannot die from any cause at all.', 'The chance that hydra die does not rise as they get older.', 'Their ability to regenerate body parts makes them more like trees than humans.',
  'It is unclear whether findings from hydra will apply to human aging.', 'Even findings from rats and mice can be hard to apply to humans.'],
  ["✔ 불일치 — This doesn’t mean they don’t die. Nor ~ cannot die of biological causes", '✘ 일치 — likelihood of dying does not increase with age', '✘ 일치 — more similar to trees than to us', '✘ 일치 — not at all clear how relevant', '✘ 일치 — difficult to translate into humans'],
  "biologically immortal ≠ 절대 죽지 않음", '원래 어법 문제 → 내용 불일치(10/15 시험 4번: 원래 어휘 → 불일치)')
Q('10월 34번 (원래 빈칸)', '밑줄 친 take as a given이 다음 글에서 의미하는 바로 가장 적절한 것은?', P(S(J('q34', 1, 8), ('needs to take as a given', 'needs to ' + U('take as a given')))), [
  'accept something as true without explaining it', 'prove something through careful experiments', 'ignore something that does not fit the model', 'measure something at the finest level of detail', 'treat something as a gift from nature'],
  ['✔ 설명 없이 사실로 받아들이다 — just took as a given that these things happened somehow / just accept the measured values and move on', '✘ 실험으로 증명 ✘', '✘ 무시 ✘ — 받아들임', '✘ 가장 세밀한 수준에서도 가정이 필요', '✘ given(주어진 것)을 gift로 비튼 함정'],
  'simplifying assumptions = take as a given', '원래 빈칸(정답 채운 원문) → 함축 의미(10/15 시험 5번과 같은 변형)', hard=True)
Q('10월 20번 (원래 주장)', '다음 글의 주제로 가장 적절한 것은?', P(J('q20', 1, 7)), [
  'the need to add global citizenship to our existing identities', 'the replacement of national identity with global citizenship', 'the historical decline of nation-states', 'reasons people distrust the idea of global citizenship', 'conflicts between family duties and national duties'],
  ['✔ layer global citizenship on to these other identities', '✘ This doesn’t mean that global citizenship replaces ~ (본문 단어 replace 함정)', '✘ 국민국가는 최근 몇 세기 동안 생김', '✘ skeptical은 도입의 반론일 뿐', '✘ 언급 없음'],
  'need to layer global citizenship on to other identities', '원래 주장(우리말) → 주제(영어) — 10/15 시험 6번과 같음')
Q('10월 31번 (원래 빈칸)', '다음 글의 요지로 가장 적절한 것은?', P(J('q31', 1, 8)), [
  'Generative AI could create a society of abundance like the one in Star Trek.', 'Classical economics will remain fully valid in the age of AI.', 'Star Trek shows the dangers of advanced technology.',
  'Markets are the best way to share goods in a world of plenty.', 'Education matters more than technology for creating prosperity.'],
  ['✔ Generative AI ~ similarly highly abundant', '✘ 희소성 전제가 무너짐', '✘ 위험 ✘', '✘ 시장은 희소성 때문 — 풍요 사회와 반대', '✘ 번영은 기술 덕분, 교육은 참여 수단'],
  'a window into a world that might soon be upon us', '원래 빈칸(원문 복원) → 요지(10/15 시험 7번 = 원래 31번 빈칸 → 요지)', grp=G78)
Q('10월 23번 (원래 주제)', '다음 글의 요지로 가장 적절한 것은?', P(J('q23', 1, 7)), [
  'Protecting whistleblowers benefits both individuals and the public good.', 'Companies should punish employees who leak internal information.', 'Illegal corporate actions have decreased thanks to strict laws.',
  'Whistleblowing mainly damages the reputation of companies.', 'Only the government can detect corporate misconduct.'],
  ['✔ two main functions: Protecting the individual’s actions as well as protecting the public good', '✘ 처벌 ✘ — 보호', '✘ has grown(증가)', '✘ 침묵이 회사·사회에 해', '✘ brave informants가 폭로'],
  'whistleblower protection has come into focus', '원래 주제 → 요지(10/15 시험 8번 = 원래 23번 주제 → 요지)')
Q('10월 36번 (원래 순서)', '', P(S(J('q36', 1, 8), ('make it sound?', 'make a sound?'), ('some kind of motion', 'some kind of ' + N(0, 'stillness')), ('light waves are colorless', 'light waves are ' + N(1, 'colorless')), ('nothing more than the disturbance', 'nothing more than the ' + N(2, 'disturbance')),
  ('sound is a psychological concept', 'sound is a ' + N(3, 'psychological') + ' concept'), ('make a mess', 'make a ' + N(4, 'mess')))), ['①', '②', '③', '④', '⑤'],
  ['✔ stillness ✘ → motion: 소리는 분자를 흔드는 움직임에서 시작', '✘ 빛은 색이 없고 색 지각은 뇌에서', '✘ 고막에 닿기 전엔 분자의 교란일 뿐', '✘ 소리 = 뇌의 산물 = 심리적 개념', '✘ 분자를 흔들고 어지럽힐 뿐 소리는 아님'],
  'something that disturbs molecules = motion', '원래 순서 → 순서대로 이어 붙여 문맥 어휘(10/15 시험 9번 = 원래 36번 순서 → 어휘)', grp=G910, fixed=0)
Q('10월 24번 (원래 제목)', '', P(S(J('q24', 1, 6), ('is disconnected from', 'is ' + N(0, 'disconnected') + ' from'), ('to put less effort', 'to put ' + N(1, 'less') + ' effort'), ('false and premature sense', 'false and ' + N(2, 'well-earned') + ' sense'),
  ('we gloss over', 'we ' + N(3, 'gloss over')), ('is not induced', 'is not ' + N(4, 'induced')))), ['①', '②', '③', '④', '⑤'],
  ['✘ 목표라는 생각이 현실과 단절', '✘ 공상 → 노력 덜 함', '✔ well-earned ✘ → premature: 공상은 거짓되고 너무 이른 성취감', '✘ 복잡한 어려움을 대충 넘김', '✘ 행동할 필요가 생기지 않음'],
  'a false and premature sense of accomplishment', '원래 제목 → 문맥 어휘(10/15 시험 10번 = 원래 24번 제목 → 어휘)', fixed=2)
Q('10월 38번 (원래 삽입)', '다음 빈칸에 들어갈 말로 가장 적절한 것은?', P(J('q38', 1, 6) + ' In other words, ' + BLK + '. ' + L('q38', 8)[0]), [
  'repeated exposure makes a claim seem more believable', 'people remember false statements better than true ones', 'new statements are judged more accurately than old ones',
  'repetition helps people separate facts from opinions', 'students become more doubtful as they evaluate more claims'],
  ['✔ the more often you hear a statement, the more ‘true’ it sounds', '✘ 참·거짓과 상관없이 반복이 핵심', '✘ 비교 내용 아님', '✘ 반복은 구별을 돕지 않고 믿게 만듦', '✘ 반대 — 믿음 증가'],
  'belief ~ went up as a function of repetition', '원래 삽입 → 마지막 문장 빈칸, 정답은 바꿔 말하기(10/15 시험 11번 = 원래 38번 삽입 → 빈칸)', hard=True)
Q('10월 40번 (원래 요약)', '다음 글에서 전체 흐름과 관계 <u>없는</u> 문장은?', P(L('q40', 1)[0] + ' ① ' + L('q40', 2)[0] + ' ② ' + L('q40', 3)[0] + ' ③ ' + L('q40', 4)[0] + ' ④ Goldenrods are also widely used in herbal teas because of their pleasant smell. ⑤ ' + L('q40', 5)[0] + ' ' + L('q40', 6)[0]),
  ['①', '②', '③', '④', '⑤'], ['✘ 위험한 곳 → 모두에게 알림', '✘ 확성기처럼 방송', '✘ 보내는 쪽에도 이로움', '✔ 허브차·향기 = 경보 신호 이야기와 무관', '✘ 힘들 때 혼자 남으면 안 됨(이유)'],
  '포식자 위협에 따른 화학 경보 방식', '원래 요약 → 무관한 문장 끼워 넣기(10/15 시험 12번 = 원래 40번 요약 → 무관)', fixed=3)
Q('10월 21번 (원래 함축)', '주어진 글 다음에 이어질 순서로 가장 적절한 것은?', ordbody(L('q21', 1)[0], J('q21', 7, 8), J('q21', 2, 4), J('q21', 5, 6)), ORD,
  ['✘', '✘', '✔ (B) 그러면서 하는 일(구직 사이트) → (C) Efforts like this = 갑판 의자 재배치 → (A) 접근 자체를 바꿔라', '✘', '✘'],
  'Efforts like this가 (B)의 구직 행동을 받음', '원래 함축 → 순서(10/15 시험 13번 = 원래 21번 함축 → 순서)', fixed=2)
Q('10월 37번 (원래 순서)', '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?', insbody(L('q37', 7)[0], [L('q37', 1)[0], L('q37', 2)[0], '①', L('q37', 3)[0], '②', L('q37', 4)[0], '③', L('q37', 5)[0], '④', L('q37', 6)[0], '⑤']),
  ['①', '②', '③', '④', '⑤'], ['✘ 아직 원격 이야기 전', '✘ For example 앞', '✘ 예시 중간', '✘ So(결론) 앞', '✔ an artificial seam(인위적 이음매) → This is the type of impact ~ (그 영향을 예측해야)'],
  'This is the type of impact ← an artificial seam between the communication space and task space', '원래 순서 → 삽입(10/15 시험 14번 = 원래 37번 순서 → 삽입)', fixed=4, hard=True)
Q('10월 22번 (원래 요지)', '', '<div class="given">' + P(J('q22', 1, 8)) + '</div><p style="text-align:center">⬇</p><div class="given">Our perception and use of time are largely (A) ' + BLK + ' rather than natural, as shown by patterns like the seven-day week that we come to accept as (B) ' + BLK + '.</div>',
  ['socially shaped …… normal', 'biologically fixed …… normal', 'socially shaped …… unnatural', 'personally chosen …… temporary', 'scientifically measured …… universal'],
  ['✔ shaped by tradition and cultural norms / come to accept as “normal”', '✘ (A) 자연·생물 ✘', '✘ (B) 정상으로 받아들임', '✘ 개인 선택 ✘', '✘ 문화마다 다름'],
  'social creations that we internalize', '원래 요지 → 요약(10/15 시험 15번 = 원래 22번 요지 → 요약)', grp=G1516)
Q('10월 30번 (원래 어휘)', '', '<div class="given">' + P(J('q30', 1, 9)) + '</div><p style="text-align:center">⬇</p><div class="given">Although power plants (A) ' + BLK + ' subsidies because they do not have to pay the costs themselves, subsidies can (B) ' + BLK + ' the economy and even increase electricity consumption.</div>',
  ['prefer …… distort', 'reject …… distort', 'prefer …… stabilize', 'fear …… improve', 'ignore …… protect'],
  ['✔ prefer subsidies / the subsidy distorts the economy', '✘ (A) 선호함', '✘ (B) 왜곡', '✘', '✘'],
  'not facing the full costs → 가격↓ 소비↑', '원래 어휘(정답 단어 복원) → 요약(10/15 시험 16번 = 원래 29번 어법 → 요약)', hard=True)
tig = P(J('d1', 2, 8), J('d1', 10, 19)) + P(S(J('d2', 1, 13), ('They had respect for', '(a) ' + U('They') + ' had respect for'), ('less scared of them', 'less scared of (b) ' + U('them')), ('their use as a symbol', '(c) ' + U('their') + ' use as a symbol'),
  ('their symbolism was revived', '(d) ' + U('their') + ' symbolism was revived'), ('through their selection', 'through (e) ' + U('their') + ' selection')))
Q('3과 본문 ❶~❸', '윗글의 제목으로 가장 적절한 것은?', tig, [
  'How the Tiger Has Remained a Symbol of Korea', 'Why Tigers Disappeared from the Korean Peninsula', 'Tae Keller: A Writer Who Changed Korean Folktales', 'The Dangers of Tigers in Ancient Korea', 'Gotgam: The Scariest Creature in Korean Stories'],
  ['✔ 책 → 역사·민담 → 멸종 위기 → 올림픽 마스코트로 상징 부활', '✘ 사라진 건 일부', '✘ 도입부 소재', '✘ 세부', '✘ 민담 하나의 소재'], 'their symbolism was revived', '교과서 장문 제목(10/15 시험 17번)', grp=G1719)
Q('3과 본문 ❶~❸', '밑줄 친 (a)~(e) 중에서 가리키는 대상이 나머지 넷과 <u>다른</u> 것은?', '', ['(a)', '(b)', '(c)', '(d)', '(e)'],
  ['✔ (a) They = people at the time(옛사람들)', '✘ (b) them = tigers', '✘ (c) their = tigers', '✘ (d) their = tigers', '✘ (e) their = tigers'], '사람 vs 호랑이', '지칭(10/15 시험 18번)', fixed=0)
Q('3과 본문 ❶~❸', '다음은 윗글을 읽고 한 학생이 쓴 독서 기록이다. 밑줄 친 Ⓐ~Ⓕ 중 윗글의 내용과 일치하는 것만을 고른 것은?',
  '<div class="given"><p>I read an article about tigers in Korean culture. ' + U("Ⓐ Tae Keller wrote her book to revive the public's interest in tigers.") + ' ' + U('Ⓑ Tigers are thought to have lived in Korea for about 10,000 years.') + ' ' +
  U('Ⓒ In folktales, tigers always appear as wise and kind animals.') + ' ' + U('Ⓓ In one story, a tiger runs away because it thinks a gotgam is a scary creature.') + ' ' + U('Ⓔ People in the past made tigers foolish because they had no respect for them.') + ' ' +
  U('Ⓕ Hodori, a Siberian tiger, was the mascot for the 1988 Seoul Olympics.') + ' Now I want to look for tigers around me!</p></div>',
  ['Ⓐ, Ⓓ, Ⓕ', 'Ⓐ, Ⓑ, Ⓓ', 'Ⓑ, Ⓒ, Ⓕ', 'Ⓐ, Ⓔ, Ⓕ', 'Ⓒ, Ⓓ, Ⓔ'],
  ['✔ Ⓐ revive the public’s interest · Ⓓ gotgam · Ⓕ Hodori 1988 Siberian tiger', '✘ Ⓑ 100,000 years', '✘ Ⓒ 긍정적이기도 어리석기도', '✘ Ⓔ had respect for tigers’ power', '✘'],
  '숫자(10만)·빈도(always)·감정(respect) 비틀기', '바꿔 쓴 글 일치만 고르기(10/15 시험 19번 일기형)', hard=True)
wl = P(S(J('l4b', 2, 12), ('this process is expensive', 'this process is ' + M7(0, 'expensive')), ('does not really solve it', 'does not really ' + M7(1, 'solving') + ' it'), ('extensive and well-developed root', 'extensive and ' + M7(2, 'well-developed') + ' root'),
  ('They can also grow quickly', 'They can also grow ' + M7(3, 'quick')), ('better than others', 'better than ' + M7(4, 'others')))) + P(S(J('l4c', 2, 10), ('used coffee grounds, which are normally', 'used coffee grounds, ' + M7(5, 'that') + ' are normally'),
  ('Researchers have found that they can grow algae on old coffee grounds without adding any other nutrients.', U('연구자들은 다른 어떤 영양분도 더하지 않고 오래된 커피 찌꺼기 위에서 조류를 기를 수 있다는 것을 발견했다.')), ('If these algae are exposed', 'If these algae ' + M7(6, 'are exposed'))))
Q('4과 본문 ❸❹', '윗글의 밑줄 친 ⓐ~ⓖ 중, 어법상 옳은 것만을 고른 것은?', wl, ['ⓐ, ⓒ, ⓔ, ⓖ', 'ⓐ, ⓑ, ⓔ, ⓖ', 'ⓒ, ⓓ, ⓔ, ⓕ', 'ⓐ, ⓒ, ⓕ, ⓖ', 'ⓑ, ⓓ, ⓔ, ⓖ'],
  ['✔ ⓐ 보어 형용사 · ⓒ 복합형용사 · ⓔ better than others · ⓖ 수동 are exposed', '✘ ⓑ does not solve(동사원형)', '✘ ⓓ grow quickly(부사)', '✘ ⓕ 콤마 뒤 계속적 → which', '✘'],
  'does not + 동사원형 / 동사 수식 = 부사 / , which', '교과서 어법 옳은 것만(10/15 시험 20번: 밑줄 7개)', grp=G20, hard=True)
EX[3] = T
WR[3] = [
 dict(n='논술형 1', pts=5.0, src='4과 본문 ❹', stem='윗글의 밑줄 친 한국어 해석을 영어 문장으로 쓰고자 한다. 영어 문장을 &lt;보기&gt;에 주어진 표현을 활용하여 &lt;조건&gt;에 맞게 완성하시오. [5.0점]',
      body=BOX(['researchers', 'have', 'find', 'that', 'they', 'can', 'grow', 'algae', 'on old coffee grounds', 'without', 'add', 'any other nutrients']) + COND_A,
      blanks=[('영어 문장 :', ['Researchers have found that they can grow algae on old coffee grounds without adding any other nutrients'], False, 5.0)],
      model='Researchers have found that they can grow algae on old coffee grounds without adding any other nutrients.',
      ex=X("have found(현재완료) + that절 + without -ing", ['변형: find → found, add → adding(전치사 without + 동명사)'], '10/15 논술형 1(우리말 → 영작, 형태 변형)과 같은 모양')),
 dict(n='논술형 2', pts=4.0, src='3과 본문 ❹❺', stem='다음 글의 빈칸을 &lt;보기&gt;에 주어진 표현을 이용하여 &lt;조건&gt;에 맞게 완성하시오. [4.0점]',
      body=P(S(J('d3', 1, 9), ('However, the history, stories, and cultural meaning of tigers still have a place among modern Korean people.', 'However, ' + BL + '.'))) + BOX(['still have', 'a place', 'among modern Korean people', 'the history, stories, and cultural meaning', 'of']) + COND_B,
      blanks=[('However,', ['the history, stories, and cultural meaning of tigers still have a place among modern Korean people', 'the history stories and cultural meaning of tigers still have a place among modern Korean people'], False, 4.0)],
      model='the history, stories, and cultural meaning of tigers still have a place among modern Korean people',
      ex=X("추가 단어: tigers (본문) · have a place among ~: ~ 사이에 자리하다", ['However, the history, stories, and cultural meaning of tigers still have a place among modern Korean people.'], '10/15 논술형 2(보기 + 본문 1단어)와 같은 조건')),
 dict(n='논술형 3', pts=5.0, src='10월 33번 (원래 빈칸)', stem='다음 글의 빈칸을 &lt;보기&gt;에 주어진 표현만을 사용하여 &lt;조건&gt;에 맞게 완성하시오. [5.0점]',
      body=P(S(J('q33', 1, 5), ('the possibility that the spatial framework is the medium of all experiences', 'the possibility that ' + BL))) + BOX(['is', 'the medium', 'of', 'all experiences', 'the spatial framework']) + COND_C,
      blanks=[('the possibility that', ['the spatial framework is the medium of all experiences'], False, 5.0)],
      model='the spatial framework is the medium of all experiences',
      ex=X("공간적 틀 = 모든 경험의 매개체(배경 ✘)", ['we must accept the possibility that the spatial framework is the medium of all experiences — actions, thoughts, memories, and feelings of every place — not merely a background'], '원래 빈칸 지문 → 핵심 문장 영작(10/15 논술형 3 = 원래 33번 빈칸)')),
 dict(n='논술형 4', pts=6.0, src='10월 32번 (원래 빈칸)', stem='다음 글에서 상대가 ‘들어 주었다’고 느끼게 하는 조건을 (A)와 (B)에 &lt;보기&gt;에 주어진 표현을 이용하여 &lt;조건&gt;에 맞게 완성하시오. [총 6.0점, 각 3.0점]',
      body='<div class="given"><p>Everyone wants to feel heard. For this to happen, a listener has to pay attention to what the speaker says. The listener also has to understand it. But that is not enough. If the listener gives no response at all, the speaker cannot know whether he or she really listened. So the listener must give some kind of outward signal.</p></div>' +
           BOX(['pays attention to', 'and', 'understands', 'what was said', 'he or she', 'shows', 'an outward signal', 'of listening']) + COND_C +
           '<p class="dl">A listener who (A) ________________ may still fail to make the speaker feel heard unless (B) ________________.</p>',
      blanks=[('(A)', ['pays attention to and understands what was said', 'understands and pays attention to what was said'], False, 3.0), ('(B)', ['he or she shows an outward signal of listening'], False, 3.0)],
      model='(A) pays attention to and understands what was said (B) he or she shows an outward signal of listening',
      ex=X("주의 + 이해만으로는 부족 → 겉으로 드러나는 신호", ['(A) 관계절 who + 단수 동사 병렬(pays ~ and understands)', '(B) unless + 주어 + 동사'], '지문 재작성 + (A)(B) 영작(10/15 논술형 4 = 원래 34번 빈칸)')),
]
# ═════════════════ 4회 ═════════════════
A4 = [1, 4, 2, 0, 3, 1, 0, 4, 2, 3, 4, 1, 3, 0, 2, 3, 4, 0, 1, 2]
T, Q = mk(A4)
Q('10월 28번', '다음 안내문의 내용과 일치하지 <u>않는</u> 것은?', q28, [
  '수상작은 학교 홈페이지가 아닌 교내 게시판에 전시된다.', '학교생활의 기억에 남는 순간을 표현해야 한다.', '물감이나 파스텔 같은 미술 재료를 사용할 수 있다.', '예술적 기술, 창의성, 콘셉트로 심사한다.', '매달 한 명씩 총 12명이 수상한다.'],
  ['✔ 불일치 — displayed on the school website', '✘ 일치 — Illustrate a memorable moment', '✘ 일치 — paint and pastels are accepted', '✘ 일치 — artistic skill, creativity, and concept', '✘ 일치 — 12 winners, one for each month'],
  '전시 장소 바꿔치기', '10/15 시험 1번과 같은 안내문 불일치(우리말)', en=False)
Q('10월 32번 (원래 빈칸)', '다음 글을 바탕으로 한 직원 교육 방송의 빈칸 (A), (B)에 들어갈 말로 가장 알맞은 것은?', P(J('q32', 1, 11)) + '<div class="given"><p class="dl">Good morning, staff! Today’s tip is about listening.</p><p class="dl">Customers want to feel heard.</p><p class="dl">First, pay attention to what they say.</p><p class="dl">Second, make sure you (A) ' + BLK + ' it.</p><p class="dl">Most importantly, (B) ' + BLK + ' that you listened.</p><p class="dl">Without some outward signal, customers can’t know whether you did.</p></div>',
  ['understand …… show them', 'repeat …… show them', 'understand …… hide from them', 'ignore …… tell your manager', 'write down …… promise them'],
  ['✔ understood what they said / demonstrate that they listened', '✘ (A) 반복 ✘', '✘ (B) 보여 줘야 함', '✘', '✘'], 'three things have to happen · This last part is key', '10/15 시험 2번처럼 바꿔 쓴 방송문 빈칸')
Q('3과 본문 ❸~❺', NOT, P(J('d2', 1, 13)) + P(J('d3', 1, 3), J('d3', 5, 9)), [
  'Hodori, the mascot of the 2018 Winter Olympics, was a white tiger.', 'In one folktale, a tiger mistakes a gotgam for a frightening creature.', 'Hunting during the Joseon period reduced the number of tigers in Korea.',
  'A verse of "Tiger is Coming" reinterprets a traditional Korean song.', 'In 2021, a museum published a book of all the tiger stories in Korea.'],
  ['✔ 불일치 — 호돌이 = 1988 서울 하계·시베리아 호랑이 / 백호 = 2018 수호랑', '✘ 일치 — thinks the gotgam is a very scary creature', '✘ 일치 — decline ~ due to hunting during the Joseon period', '✘ 일치 — reinterpreted version of "Sugungga"', '✘ 일치 — National Folk Museum of Korea published a book'],
  '두 마스코트 정보 섞기', '교과서 영어 선지 불일치(10/15 시험 3번)', grp=G34)
Q('10월 39번 (원래 삽입)', NOT, P(J('q39', 1, 8)), [
  'Water pressure stays the same no matter how deep a diver goes.', 'We do not feel air pressure because it is balanced by pressure inside our bodies.', 'Divers experience water pressure in addition to air pressure.',
  'Divers are supplied with air at a pressure equal to that of the surrounding water.', 'At a depth of 10 meters, a diver needs a breathing mixture at 2 atmospheres.'],
  ['✔ 불일치 — increases proportionally with depth', '✘ 일치', '✘ 일치 — in addition to atmospheric pressure', '✘ 일치', '✘ 일치'], '수압은 깊이에 비례', '원래 삽입 → 불일치(영어 선지)')
Q('10월 33번 (원래 빈칸)', '밑줄 친 Without places, beings would be only abstractions가 다음 글에서 의미하는 바로 가장 적절한 것은?', P(S(J('q33', 1, 5), ('Without places, beings would be only abstractions.', U('Without places, beings would be only abstractions.')))), [
  'We cannot fully understand people apart from the places they experience.', 'People should travel to many places to find their true selves.', 'Abstract thinking is more important than physical experience.',
  'Novels describe places better than they describe characters.', 'Places stay the same while people keep changing.'],
  ['✔ 공간 = 모든 경험의 매개 → 장소 없이는 존재가 추상에 불과', '✘ 여행 ✘', '✘ 반대', '✘ 비교 ✘', '✘ 언급 없음'],
  'the spatial framework is the medium of all experiences', '원래 빈칸 → 함축(10/15 시험 5번)', hard=True)
Q('10월 22번 (원래 요지)', '다음 글의 주제로 가장 적절한 것은?', P(J('q22', 1, 8)), [
  'the social and cultural nature of how we perceive time', 'biological rhythms that control our daily schedules', 'the history of measuring time with clocks', 'individual differences in feeling the passage of time', 'the benefits of a nine-to-five work routine'],
  ['✔ shaped by tradition and cultural norms', '✘ not dictated by nature', '✘ 시계 = 도입 비유', '✘ nor ~ psychological phenomena of individual experience', '✘ 9시~5시 = 사회적 창조물의 예'], 'social creations', '원래 요지 → 주제')
Q('10월 34번 (원래 빈칸)', '다음 글의 요지로 가장 적절한 것은?', P(J('q34', 1, 8)), [
  'Useful models can be built without explaining everything at every level.', 'Scientific models must explain all the details to be useful.', "Darwin's model failed because it ignored inheritance.",
  'Physicists should explain why electrons have their particular mass and charge.', 'Models of technology are less reliable than models of nature.'],
  ['✔ The key point is that we can build useful models at one level of analysis without a complete accounting', '✘ 반대', '✘ 실패 ✘ — 그냥 주어진 것으로 받아들임', '✘ 설명하지 않고 받아들임', '✘ 언급 없음'],
  'all models must make simplifying assumptions', '원래 빈칸 → 요지(10/15 시험 7번 = 원래 31번 빈칸 → 요지)', grp=G78, hard=True)
Q('10월 20번 (원래 주장)', '다음 글의 요지로 가장 적절한 것은?', P(J('q20', 1, 7)), [
  'We need to add a global identity to the other identities we already have.', 'Global citizenship should replace our national identities.', 'Nation-states have existed throughout human history.',
  'Duties to our families come before duties to people around the world.', 'People are naturally skeptical of any new identity.'],
  ['✔ layer global citizenship on to these other identities', '✘ doesn’t mean that global citizenship replaces', '✘ for most of human history, nation-states didn’t exist', '✘ 우선순위 언급 없음', '✘ 일부 사람들의 회의'], 'layer ~ on to', '원래 주장 → 요지')
Q('10월 37번 (원래 순서)', '', P(S(J('q37', 1, 7), ('is a subset of', 'is a ' + N(0, 'subset') + ' of'), ('this as seamless communication', 'this as ' + N(1, 'seamless') + ' communication'), ('is often separated from', 'is often ' + N(2, 'combined') + ' with'),
  ('it is impossible to see', 'it is ' + N(3, 'impossible') + ' to see'), ('is an artificial seam', 'is an ' + N(4, 'artificial') + ' seam'))), ['①', '②', '③', '④', '⑤'],
  ['✘ 대면: 과제 공간 ⊂ 소통 공간', '✘ 분리 없음 = 이음매 없는', '✔ combined ✘ → separated: However(대면과 반대) + 화면이 따로', '✘ 동시에 볼 수 없음', '✘ 인위적 이음매'],
  'However, when people are working remotely ~ separated', '원래 순서 → 어휘(10/15 시험 9번)', grp=G910, fixed=2, hard=True)
Q('10월 21번 (원래 함축)', '', P(S(J('q21', 1, 8), ('will miraculously change', 'will ' + N(0, 'miraculously') + ' change'), ('do little to meaningfully', 'do ' + N(1, 'little') + ' to meaningfully'), ('a similar job title', 'a ' + N(2, 'similar') + ' job title'),
  ('just as disenchanted as', 'just as ' + N(3, 'satisfied') + ' as'), ('completely switch up', 'completely ' + N(4, 'switch up')))), ['①', '②', '③', '④', '⑤'],
  ['✘ 기적처럼 바뀔 거라는 믿음', '✘ 현실을 바꾸려는 노력은 거의 없음', '✘ 비슷한 직함만 검색', '✔ satisfied ✘ → disenchanted: 새 일도 금방 똑같이 실망', '✘ 접근을 완전히 바꿔라'],
  'rearranging deck chairs on the Titanic = 소용없는 변화', '원래 함축 → 어휘(10/15 시험 10번)', fixed=3)
Q('10월 24번 (원래 제목)', '다음 빈칸에 들어갈 말로 가장 적절한 것은?', P(S(J('q24', 1, 6), ('can lead us to put less effort into our goals', 'can ' + BLK))), [
  'make us work less hard toward our goals', 'help us achieve our goals faster', 'make our goals more realistic', 'reduce the stress of our daily lives', 'push us to set even bigger goals'],
  ['✔ put less effort into our goals의 바꿔 말하기 — false and premature sense of accomplishment', '✘ 반대', '✘ 현실과 단절', '✘ 언급 없음', '✘ 언급 없음'], 'a necessity to act is not induced', '원래 제목 → 빈칸, 정답 = 바꿔 말하기(10/15 시험 11번)')
Q('10월 23번 (원래 주제)', '다음 글에서 전체 흐름과 관계 <u>없는</u> 문장은?', P(L('q23', 1)[0] + ' ① ' + L('q23', 2)[0] + ' ② Some companies have become famous for their creative advertising campaigns. ③ ' + L('q23', 3)[0] + ' ④ ' + L('q23', 4)[0] + ' ⑤ ' + L('q23', 5)[0] + ' ' + J('q23', 6, 7)),
  ['①', '②', '③', '④', '⑤'], ['✘ 용감한 제보자가 폭로', '✔ 광고 캠페인 = 내부 고발자 보호와 무관', '✘ 그래서 보호가 주목받음', '✘ 신고 못 하면 부정적 효과', '✘ 회사·제3자·공공에 피해'],
  '내부 고발자 보호의 필요성', '원래 주제 → 무관한 문장(10/15 시험 12번)', fixed=1)
Q('10월 30번 (원래 어휘)', '주어진 글 다음에 이어질 순서로 가장 적절한 것은?', ordbody(J('q30', 1, 2), J('q30', 6, 7), J('q30', 8, 9), J('q30', 3, 5)), ORD,
  ['✘', '✘', '✘', '✔ (C) 발전소는 보조금을 선호(이유) → (A) But 그 확대는 다른 이들의 축소, 개인이 세금 부담 → (B) Moreover 효율 면에서도 경제 왜곡', '✘'],
  'But(대조) → Moreover(추가)', '원래 어휘 → 순서(10/15 시험 13번)', fixed=3)
Q('10월 36번 (원래 순서)', '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?', insbody(L('q36', 2)[0], [L('q36', 1)[0], '①', L('q36', 3)[0], '②', L('q36', 4)[0], '③', L('q36', 5)[0], '④', S(L('q36', 6)[0], ('make it sound?', 'make a sound?')), '⑤', J('q36', 7, 8)]),
  ['①', '②', '③', '④', '⑤'], ['✔ 빛(색) 이야기 → The same is true of sound(소리도 마찬가지)', '✘', '✘', '✘', '✘'], 'The same is true of sound의 the same = 뉴턴의 빛·색 이야기', '원래 순서 → 삽입(10/15 시험 14번)', fixed=0, hard=True)
Q('10월 38번 (원래 삽입)', '', '<div class="given">' + P(J('q38', 1, 8)) + '</div><p style="text-align:center">⬇</p><div class="given">When a statement is (A) ' + BLK + ', people tend to (B) ' + BLK + ' it, whether it is actually true or false.</div>',
  ['repeated …… believe', 'repeated …… doubt', 'new …… believe', 'complex …… forget', 'short …… question'],
  ['✔ the more often you hear a statement, the more ‘true’ it sounds', '✘ (B) 반대', '✘ (A) 반복', '✘', '✘'], 'illusory truth effect', '원래 삽입 → 요약(10/15 시험 15번)', grp=G1516)
Q('10월 29번 (원래 어법)', '', '<div class="given">' + P(J('q29', 1, 10)) + '</div><p style="text-align:center">⬇</p><div class="given">Although hydra and the immortal jellyfish show no clear signs of (A) ' + BLK + ', what we learn from them may not be easily (B) ' + BLK + ' to humans.</div>',
  ['aging …… applied', 'aging …… denied', 'growth …… applied', 'illness …… hidden', 'death …… compared'],
  ['✔ don’t exhibit obvious signs of aging / not at all clear how relevant ~ to human aging', '✘ (B)', '✘ (A)', '✘', '✘ 죽기는 함'], 'difficult to translate into humans', '원래 어법 → 요약(10/15 시험 16번 = 원래 29번 어법 → 요약)', hard=True)
nat = P(J('l4a', 2, 10), J('l4a', 14, 29)) + P(J('l4b', 2, 12))
Q('4과 본문 ❶~❸', '윗글의 제목으로 가장 적절한 것은?', nat, [
  'Turning to Nature to Solve Our Environmental Problems', 'Why Recycling Is the Only Answer to Plastic Waste', 'The Life Cycle of Beetles and Mealworms', 'How Mining Creates Jobs Around the World', 'Climate Change: A Problem Without Solutions'],
  ['✔ Nature may have provided us with solutions → 밀웜 · 버드나무', '✘ 재활용률 10% 미만 — 유일한 답 ✘', '✘ 세부', '✘ 광업 = 토양 오염 원인', '✘ 해결책이 있음'], 'Looking to Nature for Help', '교과서 장문 제목', grp=G1719)
Q('4과 본문 ❶~❸', '윗글을 읽고 답할 수 <u>없는</u> 질문은?', '', [
  'How long does it take mealworms to break down a plastic bottle?', 'What percentage of plastic is produced for single-use products?', 'Why is moving polluted soil to a landfill not a real solution?', 'What allows willow trees to extract harmful materials from soil?', 'What are mealworms?'],
  ['✔ 걸리는 시간은 언급 없음', '✘ about fifty percent', '✘ only moves the problem to another area', '✘ extensive and well-developed root systems', '✘ the larvae of a certain species of beetle'], '숫자·이유·정의는 본문에 있음', '답할 수 없는 질문(교과서 장문)')
Q('4과 본문 ❶~❸', '다음은 윗글을 읽고 한 학생이 쓴 환경 동아리 보고서이다. 밑줄 친 Ⓐ~Ⓕ 중 윗글의 내용과 일치하는 것만을 고른 것은?',
  '<div class="given"><p>Today I learned how nature can help us. ' + U("Ⓐ Less than ten percent of the world's plastic waste has been recycled.") + ' ' + U('Ⓑ Mealworms break down plastic with chemicals made in their own stomachs.') + ' ' +
  U('Ⓒ Scientists want to grow the bacteria outside of mealworms.') + ' ' + U('Ⓓ Digging up polluted soil is a cheap way to solve the problem.') + ' ' + U('Ⓔ Willow trees can grow quickly even in soil with a lot of heavy metals.') + ' ' +
  U('Ⓕ All species of willow trees absorb harmful materials equally well.') + ' I hope our club can plant willow trees someday.</p></div>',
  ['Ⓐ, Ⓒ, Ⓔ', 'Ⓐ, Ⓑ, Ⓔ', 'Ⓑ, Ⓓ, Ⓕ', 'Ⓒ, Ⓓ, Ⓔ', 'Ⓐ, Ⓒ, Ⓕ'],
  ['✔ Ⓐ less than ten percent · Ⓒ cultivate the bacteria outside of mealworms · Ⓔ grow quickly, even in soil with ~ heavy metals', '✘ Ⓑ 몸속 박테리아가 분해', '✘ Ⓓ expensive', '✘ Ⓓ', '✘ Ⓕ some species ~ better than others'],
  '주체(박테리아)·비용·정도 비틀기', '바꿔 쓴 글 일치만 고르기(10/15 시험 19번)', hard=True)
tg = P(S(J('d1', 2, 8), ('a girl who meets a tiger', 'a girl who ' + M7(0, 'meet') + ' a tiger'), ('knows the tiger as well', 'knows the tiger ' + M7(1, 'as well')), ('that her halmoni (grandmother) used to tell her', 'that her halmoni (grandmother) ' + M7(2, 'used to tell') + ' her')),
       S(J('d1', 10, 19), ('so abundant in Korea', M7(3, 'so abundant') + ' in Korea'), ('It is estimated that', 'It ' + M7(4, 'estimates') + ' that'), ('people hunting various', 'people ' + M7(5, 'hunted') + ' various'),
         ('Since then, tigers have appeared in many aspects of Korean culture, from legends to art and musical instruments.', U('그때 이후로, 호랑이는 전설에서부터 미술과 악기에 이르기까지 한국 문화의 많은 측면에 등장해 왔다.')), ('animals include a tiger', 'animals ' + M7(6, 'include') + ' a tiger')))
Q('3과 본문 ❶❷', '윗글의 밑줄 친 ⓐ~ⓖ 중, 어법상 옳은 것만을 고른 것은?', tg, ['ⓑ, ⓒ, ⓓ, ⓖ', 'ⓐ, ⓒ, ⓓ, ⓖ', 'ⓑ, ⓒ, ⓔ, ⓕ', 'ⓑ, ⓓ, ⓕ, ⓖ', 'ⓐ, ⓑ, ⓔ, ⓖ'],
  ['✔ ⓑ as well · ⓒ used to + 동사원형 · ⓓ so ~ that · ⓖ forty percent of folktales(복수) → include', '✘ ⓐ a girl(단수) → meets', '✘ ⓔ It is estimated that', '✘ ⓕ people이 사냥하는(능동) → hunting', '✘'],
  '관계절 수일치 / It is p.p. that / 지각·묘사 + 목적어 + -ing', '교과서 어법 옳은 것만(밑줄 7개)', grp=G20, hard=True)
EX[4] = T
WR[4] = [
 dict(n='논술형 1', pts=5.0, src='3과 본문 ❷', stem='윗글의 밑줄 친 한국어 해석을 영어 문장으로 쓰고자 한다. 영어 문장을 &lt;보기&gt;에 주어진 표현을 활용하여 &lt;조건&gt;에 맞게 완성하시오. [5.0점]',
      body=BOX(['since then', 'tigers', 'have', 'appear', 'in many aspects of', 'Korean culture', 'from legends', 'to', 'art and musical instruments']) + COND_A,
      blanks=[('영어 문장 :', ['Since then, tigers have appeared in many aspects of Korean culture, from legends to art and musical instruments', 'Since then tigers have appeared in many aspects of Korean culture from legends to art and musical instruments'], False, 5.0)],
      model='Since then, tigers have appeared in many aspects of Korean culture, from legends to art and musical instruments.',
      ex=X("현재완료 have appeared + from A to B", ['변형: appear → appeared'], '10/15 논술형 1과 같은 모양')),
 dict(n='논술형 2', pts=4.0, src='10월 40번 (원래 요약)', stem='다음 글의 빈칸을 &lt;보기&gt;에 주어진 표현을 이용하여 &lt;조건&gt;에 맞게 완성하시오. [4.0점]',
      body=P(J('q40', 1, 6) + ' In short, ' + BL + '.') + BOX(['as well as', 'benefits', 'sharing', 'warnings', 'with all neighbors', 'the sender', 'the receivers']) + '<div class="cond">&lt;조건&gt; ◦ &lt;보기&gt;에 주어진 표현을 모두 한 번씩 사용할 것 ◦ 단어의 어형 변화시키지 말 것 ◦ 본문에서 ‘화학적인’의 뜻을 가진 1개의 단어를 찾아 반드시 추가할 것</div>',
      blanks=[('In short,', ['sharing chemical warnings with all neighbors benefits the sender as well as the receivers', 'sharing chemical warnings with all neighbors benefits the receivers as well as the sender'], False, 4.0)],
      model='sharing chemical warnings with all neighbors benefits the sender as well as the receivers',
      ex=X("추가 단어: chemical (본문 chemical alarm calls) · 동명사 주어 sharing ~ + 단수 동사 benefits", ['beneficial not only to the plant receiving them but also to the sender → B as well as A'], '원래 요약 지문 → 마지막 문장 영작(10/15 논술형 2 = 원래 39번 마지막 문장)')),
 dict(n='논술형 3', pts=5.0, src='10월 31번 (원래 빈칸)', stem='다음 글의 빈칸을 &lt;보기&gt;에 주어진 표현만을 사용하여 &lt;조건&gt;에 맞게 완성하시오. [5.0점]',
      body=P(S(J('q31', 1, 8), ('based on the notion that there isn’t usually enough of anything to give everyone everything they want or need.', 'based on the notion that ' + BL + '.'))) + BOX(['there isn’t', 'usually', 'enough', 'of anything', 'to give', 'everyone', 'everything', 'they want or need']) + COND_C,
      blanks=[('the notion that', ["there isn’t usually enough of anything to give everyone everything they want or need", "there isn't usually enough of anything to give everyone everything they want or need", "usually there isn’t enough of anything to give everyone everything they want or need", "usually there isn't enough of anything to give everyone everything they want or need"], False, 5.0)],
      model='there isn’t usually enough of anything to give everyone everything they want or need',
      ex=X("희소성 = 원하는 것을 모두에게 줄 만큼 충분하지 않음", ['enough of anything + to give(형용사적 to부정사) + 4형식 give 사람 사물'], '원래 빈칸 지문 → 빈칸 영작(10/15 논술형 3)')),
 dict(n='논술형 4', pts=6.0, src='4과 본문 ❹', stem='다음 글에서 used coffee grounds가 매립지로 보내질 때와 바이오 연료로 바뀔 때의 결과 (A)와 (B)를 &lt;보기&gt;에 주어진 표현을 이용하여 &lt;조건&gt;에 맞게 완성하시오. [총 6.0점, 각 3.0점]',
      body='<div class="given"><p>Many people drink coffee every day, and making coffee leaves used coffee grounds. These grounds are usually sent to landfills, where they create a harmful greenhouse gas. However, researchers found a way to grow algae on old coffee grounds. When the algae get enough light, they produce high-quality biofuel. This biofuel is renewable, and it produces only a small amount of emissions.</p></div>' +
           BOX(['create', 'a harmful greenhouse gas', 'is', 'renewable', 'and', 'produces', 'only a small amount of', 'emissions']) + COND_C +
           '<p class="dl">When used coffee grounds are sent to landfills, they (A) ________________, while the biofuel made from them (B) ________________.</p>',
      blanks=[('(A)', ['create a harmful greenhouse gas'], False, 3.0), ('(B)', ['is renewable and produces only a small amount of emissions'], False, 3.0)],
      model='(A) create a harmful greenhouse gas (B) is renewable and produces only a small amount of emissions',
      ex=X("매립 → 온실가스 / 바이오 연료 → 재생 가능 + 배출 적음", ['(A) 주어 they(복수) → create', '(B) 주어 the biofuel(단수) → is ~ and produces'], '지문 재작성 + (A)(B) 영작(10/15 논술형 4)')),
]
for k in (3, 4):
    a = [x['ans'] for x in EX[k]]
    assert len(a) == 20 and all(a.count(j) == 4 for j in range(5)) and not any(a[i] == a[i + 1] for i in range(19)), (k, a)
    assert round(sum(w['pts'] for w in WR[k]), 1) == 20.0
    print(k, '회', ''.join(C[x] for x in a))

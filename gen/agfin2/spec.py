# 12/10 안곡고2 2학기 2차(기말) 영어Ⅱ 적중예상 1·2회 (변형 지문)
# 10/1 2학기 1차 시험지 ↔ 6월 고2 학평 대조 공식: 모의 지문은 원래와 다른 유형 · 영어 선지 바꿔 말하기 · 교과서 3~6번 · 선택형 22(90) + 논술형 2(10), 번호별 배점 동일
# 선생님 정보: 이번 시험은 지문 변형이 많음 → 지문은 전부 variants.py의 바꿔 쓴 글
from variants import V, SRC, ORIG
import random
C = '①②③④⑤'; CL = 'ⓐⓑⓒⓓⓔⓕ'
BL = '_' * 18
P = lambda *ps: ''.join('<p>%s</p>' % p for p in ps)
U = lambda w: '<u>%s</u>' % w
PTS = [3.3, 3.5, 4.3, 3.5, 3.5, 4.0, 3.7, 3.7, 3.3, 3.3, 4.7, 4.3, 3.7, 4.5, 4.7, 5.0, 4.0, 4.3, 4.5, 4.8, 4.7, 4.7]
assert round(sum(PTS), 1) == 90.0
ORD = ['(A) - (C) - (B)', '(B) - (A) - (C)', '(B) - (C) - (A)', '(C) - (A) - (B)', '(C) - (B) - (A)']
def S(text, *subs):
    for old, new in subs:
        assert text.count(old) == 1, (old, text.count(old)); text = text.replace(old, new)
    return text
def T(k, *subs): return S(' '.join(V[k]), *subs)
def src(k, new): return '%s (원래 %s → %s · 변형 지문)' % (SRC[k], ORIG[k], new) if k in ORIG else '%s (변형 지문)' % SRC[k]
STEM = {'yoji': '다음 글의 요지로 가장 적절한 것은?', 'mugwan': '다음 글에서 전체 흐름과 관계 <u>없는</u> 문장은?', 'not': '다음 글의 내용과 일치하지 <u>않는</u> 것은?',
        'ins': '글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은?', 'voc': '다음 글의 밑줄 친 부분 중, 문맥상 낱말의 쓰임이 적절하지 <u>않은</u> 것은?',
        'title': '다음 글의 제목으로 가장 적절한 것은?', 'blank': '다음 글의 빈칸에 들어갈 말로 가장 적절한 것은?', 'gall': '밑줄 친 ⓐ~ⓕ 중에서 어법상 <u>틀린</u> 것을 모두 고른 것은?',
        'topic': '다음 글의 주제로 가장 적절한 것은?', 'ord': '주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은?',
        'sum3': '다음 글의 내용을 한 문장으로 요약하고자 한다. 빈칸 (A), (B), (C)에 들어갈 말로 가장 적절한 것은?',
        'g34': '윗글의 밑줄 친 ⓐ~ⓔ 중, 어법상 <u>틀린</u> 것은?', 'b34': '윗글의 빈칸에 들어갈 말로 가장 적절한 것은?'}
GRP = {3: '[3~4] 다음 글을 읽고, 물음에 답하시오.', 10: '[10~12] 다음 글의 제목으로 가장 적절한 것을 고르시오.', 13: '[13~15] 다음 글의 빈칸에 들어갈 말로 가장 적절한 것을 고르시오.',
       18: '[18~19] 다음 글의 주제로 가장 적절한 것을 고르시오.', 20: '[20~21] 주어진 글 다음에 이어질 글의 순서로 가장 적절한 것을 고르시오.'}
ALL = set(range(5))
def free(s, stem, body, opts, notes, core, point, en=True, hard=False):
    def b(pos):
        o, n = list(opts), list(notes); a, an = o.pop(0), n.pop(0); o.insert(pos, a); n.insert(pos, an)
        return body, o, n, core, point
    return dict(src=s, stem=stem, en=en, hard=hard, allowed=ALL, build=b)
def slots(s, stem, k, sl, core, point, hard=False, cl=False, shared=False):
    # sl: [(원문 조각, 밑줄 낱말(맞음), 틀린 낱말, 맞을 때 설명, 틀릴 때 설명)] — pos 자리만 틀린 낱말
    def b(pos):
        subs = []
        for i, (frag, ok, bad, nok, nbad) in enumerate(sl):
            w = bad if i == pos else ok; mk = (CL if cl else C)[i]
            subs.append((frag, frag.replace(ok, '%s %s' % (mk, U(w)), 1)))
        notes = [('✔ 정답 — ' + sl[i][4]) if i == pos else ('✘ 맞음 — ' + sl[i][3]) for i in range(5)]
        opts = [CL[i] for i in range(5)] if cl else list(C)
        body = P(T(k, *subs))
        return body, opts, notes, core % sl[pos][2] if '%s' in core else core, point
    return dict(src=s, stem=stem, en=True, hard=hard, allowed=ALL, build=b, cl=cl)
def ins(s, k, gi, start_min, core, point, hard=False):
    ss = V[k]; given = ss[gi]; rest = ss[:gi] + ss[gi + 1:]; g = gi - 1   # 주어진 문장은 rest[g] 뒤
    al = {g - st for st in range(start_min, len(rest) - 4) if 0 <= g - st <= 4}
    def b(pos):
        st = g - pos; parts = []
        for i, x in enumerate(rest):
            parts.append(x)
            if st <= i <= st + 4: parts.append('( %s )' % C[i - st])
        body = '<div class="given">%s</div>' % given + P(' '.join(parts))
        notes = [('✔ 정답 — 앞뒤 연결' if i == pos else '✘ 여기에 넣으면 흐름이 끊기지 않음 → 넣을 이유 없음') for i in range(5)]
        return body, list(C), notes, core, point
    return dict(src=s, stem=STEM['ins'], en=True, hard=hard, allowed=al, build=b)
def mug(s, k, intro, X, core, point):
    ss = V[k]
    def b(pos):
        num = ss[intro:]; num = num[:pos] + [X] + num[pos:]
        body = P(' '.join(ss[:intro] + ['%s %s' % (C[i], x) if i < 5 else x for i, x in enumerate(num)]))
        notes = [('✔ 정답 — ' + core) if i == pos else '✘ 흐름에 맞음' for i in range(5)]
        return body, list(C), notes, '무관한 문장: ' + X, point
    return dict(src=s, stem=STEM['mugwan'], en=True, hard=False, allowed=ALL, build=b)
def order(s, k, ng, segs, core, point, hard=False):
    ss = V[k]; given = ' '.join(ss[:ng]); parts = [' '.join(ss[a:b]) for a, b in segs]
    def b(pos):
        lab = [x for x in ORD[pos].replace(' ', '').split('-')]   # 정답 순서의 1·2·3번째에 붙일 이름
        lab = [l.strip('()') for l in lab]
        byl = sorted(zip(lab, parts))
        body = '<div class="given">%s</div><div class="ord">%s</div>' % (given, ''.join('<p>(%s) %s</p>' % (l, t) for l, t in byl))
        notes = [('✔ 정답 — ' + ORD[pos]) if i == pos else '✘' for i in range(5)]
        return body, list(ORD), notes, core, point
    return dict(src=s, stem=STEM['ord'], en=True, hard=hard, allowed=ALL, build=b)
def assign(items, seed):
    n = len(items); rnd = random.Random(seed)
    order_ = list(range(5))
    def bt(i, cur, cnt):
        if i == n: return cur if all(4 <= c <= 5 for c in cnt) else None
        cand = sorted(items[i]['allowed']); rnd.shuffle(cand)
        for p in cand:
            if cur and cur[-1] == p: continue
            if cnt[p] >= 5: continue
            if sum(cnt) - cnt[p] < 0: continue
            cnt[p] += 1; r = bt(i + 1, cur + [p], cnt); cnt[p] -= 1
            if r: return r
        return None
    return bt(0, [], [0] * 5)

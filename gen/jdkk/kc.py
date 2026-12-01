# 12/01 저동고1 '내용 꿰뚫기' 공통 — 헷갈리는 어휘·숨은 뜻(이런 뜻도 있었어?)으로 맥락을 비튼 내용 문제
#  V: DAY '숨은 뜻 어휘'(mc, 첫 선택지 정답·앱이 섞음)  F: DAY '비튼 T/F'  T: 시험 객관식(첫 선택지 정답 → build에서 번호 고르게 돌림)
def V(sent, opts, ex):
    assert len(opts) == 4 and len(set(opts)) == 4, sent
    assert sent.count('<u>') == 1, sent
    return {'q': '<span class="en">%s</span><br>밑줄 친 낱말(어구)이 <b>이 글에서</b> 쓰인 뜻은?' % sent, 'opts': list(opts), 'ex': ex}
def F(s, tf, ex):
    return [s, bool(tf), ('정답 ▶ %s\n' % ('T' if tf else 'F')) + ex, None, '']
def T(stem, opts, core, notes, point, body=''):
    assert len(opts) == 5 and len(set(opts)) == 5, stem
    assert len(notes) == 5, stem
    return {'stem': stem, 'body': body, 'opts': list(opts), 'ans': 0, 'core': core, 'notes': list(notes), 'point': point}

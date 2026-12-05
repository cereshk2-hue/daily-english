# 12/5 중산고1 최종 요약문 어휘 킬러 → h1-mock-2509 DAY 80~82 (/* JS1SUM-DAYS */ 맨 끝)
# 지문마다 요약문 1개: (A)(B)에 본문 말을 '고급 어휘로 바꿔 말한' 정답 + 반대말·비슷한 함정 / 단계 ② 그 킬러 어휘 뜻 고르기
import json, subprocess, re, sys, random
SRC = '/home/claude/proj/data/h1-mock-2509.js'
PK = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('%s');process.stdout.write(JSON.stringify(window.PKG.days.filter(d=>/^(d[1-5]|q3[2-9]|q4[01]|y[123])$/.test(d.id))))" % SRC]))
DAY = {d['id']: d for d in PK}
NUM = {'18': ('d1', 1, 11), '19': ('d1', 13, 22), '20': ('d1', 24, 30), '21': ('d2', 1, 11), '22': ('d2', 13, 24), '23': ('d3', 1, 5), '24': ('d3', 7, 14), '26': ('d4', 1, 8),
       '29': ('d4', 10, 18), '30': ('d5', 1, 7), '31': ('d5', 9, 16), '32': ('q32', 1, 8), '33': ('q33', 1, 7), '34': ('q34', 1, 8), '35': ('q35', 1, 6), '36': ('q36', 1, 10),
       '37': ('q37', 1, 12), '38': ('q38', 1, 8), '39': ('q39', 1, 8), '40': ('q40', 1, 9), '41~42': ('q41', 1, 14), 'YBM ❶❷': ('y1', 1, 17), 'YBM ❸': ('y2', 0, 14), 'YBM ❹❺': ('y3', 0, 14)}
# 뜻 사전(킬러 어휘)
KO = {'advocate': '지지하다, 옹호하다', 'oppose': '반대하다', 'postpone': '미루다', 'announce': '발표하다', 'facilitate': '쉽게 하다, 촉진하다', 'hinder': '방해하다', 'undermine': '약화시키다', 'restrict': '제한하다',
      'apprehension': '불안, 염려', 'indifference': '무관심', 'boredom': '지루함', 'elation': '크게 기뻐함, 의기양양', 'resentment': '분개, 원망', 'relief': '안도',
      'capitalize on': '~을 활용하다', 'neglect': '소홀히 하다', 'squander': '낭비하다', 'shorten': '줄이다', 'dictate': '좌우하다, 결정하다', 'obscure': '흐리게 하다', 'determine': '결정하다', 'disrupt': '방해하다, 흐트러뜨리다',
      'permanent': '영구적인', 'temporary': '일시적인', 'private': '개인의', 'borrowed': '빌린', 'shared': '공유되는', 'exclusive': '독점적인', 'scarce': '부족한',
      'accessible': '접근하기 쉬운, 누구나 할 수 있는', 'strenuous': '몹시 힘든', 'outdated': '구식의', 'psychological': '심리적인', 'financial': '재정적인',
      'extend': '확장하다', 'limit': '제한하다', 'distort': '왜곡하다', 'replace': '대체하다', 'imperceptible': '감지할 수 없는', 'obvious': '분명한', 'familiar': '익숙한', 'audible': '들리는',
      'generated': '만들어진', 'weakened': '약해진', 'exaggerated': '과장된', 'prevented': '막힌', 'prove': '증명하다', 'deny': '부인하다', 'question': '의문을 제기하다', 'support': '뒷받침하다',
      'pioneering': '선구적인', 'controversial': '논란이 많은', 'commercial': '상업적인', 'ignite': '불붙이다, 촉발하다', 'suppress': '억누르다', 'delay': '지연시키다', 'end': '끝내다',
      'skittish': '잘 놀라는, 겁 많은', 'docile': '온순한', 'aggressive': '공격적인', 'calm': '차분한', 'resistant': '저항하는, ~에 잘 안 되는', 'suited': '알맞은', 'indifferent': '무관심한', 'vulnerable': '취약한',
      'diminish': '줄이다', 'enhance': '높이다', 'restore': '회복시키다', 'stabilize': '안정시키다', 'obliviousness': '못 알아챔, 무감각', 'sensitivity': '민감함', 'attachment': '애착',
      'fluctuations': '오르내림, 변동', 'stability': '안정', 'setbacks': '좌절', 'gains': '이득', 'revert': '되돌아가다', 'object': '반대하다', 'surrender': '굴복하다',
      'accumulates': '쌓이다', 'dissipates': '흩어져 없어지다', 'disperses': '흩어지다', 'evaporates': '증발하다', 'adapt': '적응하다', 'succumb': '굴복하다', 'respond': '반응하다',
      'contingent': '~에 따라 달라지는, 조건부의', 'absolute': '절대적인', 'fixed': '고정된', 'arbitrary': '임의의', 'purpose': '목적', 'origin': '기원', 'source': '출처', 'length': '길이',
      'paradoxically': '역설적으로', 'barely': '거의 ~않게', 'rarely': '드물게', 'never': '결코 ~않게', 'overlook': '간과하다', 'exaggerate': '과장하다', 'emphasize': '강조하다', 'calculate': '계산하다',
      'longstanding': '오래된', 'recent': '최근의', 'fleeting': '잠깐의, 덧없는', 'modern': '현대의', 'evolved': '발전했다', 'collapsed': '무너졌다', 'vanished': '사라졌다', 'declined': '쇠퇴했다',
      'evades': '피하다', 'confronts': '맞서다', 'endures': '견디다', 'seeks': '찾다', 'conserve': '아껴 보존하다', 'expel': '내보내다', 'waste': '낭비하다', 'release': '방출하다',
      'impedes': '방해하다, 늦추다', 'accelerates': '가속하다', 'triggers': '일으키다', 'sustains': '유지하다', 'opposite': '반대의', 'identical': '동일한', 'parallel': '평행한', 'similar': '비슷한',
      'flexible': '유연한', 'rigid': '경직된', 'costly': '비용이 드는', 'tedious': '지루한, 번거로운', 'eliminates': '없애다', 'reinforces': '강화하다', 'creates': '만들다', 'increases': '늘리다',
      'motives': '동기', 'talents': '재능', 'luck': '운', 'rules': '규칙', 'consequences': '결과', 'excuses': '변명', 'apologies': '사과', 'preferences': '선호',
      'filtered': '걸러진', 'unaffected': '영향받지 않는', 'sharpened': '날카로워진', 'limited': '제한된', 'neutrally': '중립적으로', 'selectively': '선택적으로', 'creatively': '창의적으로', 'emotionally': '감정적으로',
      'clichéd': '진부한, 판에 박힌', 'sincere': '진심 어린', 'creative': '창의적인', 'formal': '격식 있는', 'relaxed': '편안한', 'urgent': '급박한', 'competitive': '경쟁적인', 'tense': '긴장된',
      'systemic': '제도적인, 구조적인', 'minor': '사소한', 'imaginary': '상상의', 'exceptional': '뛰어난', 'ordinary': '평범한', 'average': '보통의',
      'challenging': '이의를 제기함, 맞섬', 'accepting': '받아들임', 'ignoring': '무시함', 'supporting': '지지함', 'secured': '확보했다', 'forfeited': '잃었다, 박탈당했다', 'lost': '잃었다', 'refused': '거절했다',
      'intensifies': '강해지다, 심해지다', 'subsides': '가라앉다, 약해지다', 'fluctuates': '오르내리다', 'inescapable': '피할 수 없는', 'reversible': '되돌릴 수 있는', 'negligible': '무시해도 될 정도의', 'beneficial': '이로운',
      'benevolent': '선한, 자비로운', 'malicious': '악의적인', 'selfish': '이기적인', 'neutral': '중립적인', 'tangible': '실재하는, 눈에 보이는', 'hypothetical': '가설의, 가정의', 'accidental': '우연한', 'reliable': '믿을 만한', 'flawed': '결함 있는', 'approximate': '대략의', 'careless': '부주의한', 'inspire': '영감을 주다', 'discourage': '낙담시키다', 'confuse': '혼란스럽게 하다'}
# (지문, 요약문, [(A,B) × 5 — 첫째가 정답], 바꿔 말하기 근거)
S = [
 ('18', 'The student council president writes to ___(A)___ a change in library hours, arguing that a later closing time would ___(B)___ students\' academic pursuits.',
  [('advocate', 'facilitate'), ('oppose', 'facilitate'), ('advocate', 'hinder'), ('postpone', 'undermine'), ('announce', 'restrict')], "I'd like to ask you to extend → advocate / greatly benefit students → facilitate"),
 ('19', "As she awaited the call, the narrator's ___(A)___ gave way to ___(B)___ once she learned she had been cast.",
  [('apprehension', 'elation'), ('indifference', 'elation'), ('apprehension', 'resentment'), ('elation', 'apprehension'), ('boredom', 'relief')], 'shaky all over, chewing my thumbnail → apprehension / a little rush of excitement → elation'),
 ('20', 'Effective teachers ___(A)___ the opening minutes of class by establishing a routine, since those minutes ___(B)___ the tone for the whole lesson.',
  [('capitalize on', 'dictate'), ('neglect', 'dictate'), ('capitalize on', 'obscure'), ('squander', 'determine'), ('shorten', 'disrupt')], 'use the first ten minutes to get your class off to a great start → capitalize on / set the tone → dictate'),
 ('21', 'The atoms in our bodies are not ___(A)___ possessions but ___(B)___ resources that circulate endlessly among all things.',
  [('permanent', 'shared'), ('temporary', 'shared'), ('permanent', 'exclusive'), ('private', 'scarce'), ('borrowed', 'exclusive')], 'You don\'t "own" the atoms; you borrow them → not permanent / We all share from the same atom pool → shared'),
 ('22', 'Gardening is an ___(A)___ form of exercise that also provides ___(B)___ relief.',
  [('accessible', 'psychological'), ('strenuous', 'psychological'), ('accessible', 'financial'), ('outdated', 'financial'), ('exclusive', 'temporary')], 'accessible for people of all ages → accessible / mental health benefits, reducing stress → psychological'),
 ('23', 'Instruments can ___(A)___ our perception by converting signals that are ___(B)___ to our senses into forms we can observe.',
  [('extend', 'imperceptible'), ('limit', 'imperceptible'), ('extend', 'obvious'), ('distort', 'familiar'), ('replace', 'audible')], "expanding the reach of our current senses → extend / signals that we cannot perceive → imperceptible"),
 ('24', 'Opponents claim that the link between animal experiments and medical progress is ___(A)___ by legal requirements and thus does not ___(B)___ a causal relationship.',
  [('generated', 'prove'), ('weakened', 'prove'), ('generated', 'deny'), ('exaggerated', 'question'), ('prevented', 'support')], 'the result of legal necessity → generated by legal requirements / not evidence that animal experimentation led to medical advances → does not prove'),
 ('26', "Roger Payne's ___(A)___ discoveries about whale songs helped ___(B)___ a worldwide movement to protect marine life.",
  [('pioneering', 'ignite'), ('controversial', 'ignite'), ('pioneering', 'suppress'), ('commercial', 'delay'), ('outdated', 'end')], 'In 1967, he discovered that humpback whales make long and complex sounds(최초 발견) → pioneering / helped start the global "Save the Whales" movement → helped ignite'),
 ('29', "Gazelles' ___(A)___ temperament made them ___(B)___ to domestication despite being heavily hunted.",
  [('skittish', 'resistant'), ('docile', 'resistant'), ('skittish', 'suited'), ('aggressive', 'indifferent'), ('calm', 'vulnerable')], 'nervous, fast, programmed for instant flight → skittish / no gazelle species has ever been domesticated → resistant'),
 ('30', 'Abundance tends to ___(A)___ our willingness to share, producing an ___(B)___ to the realities of ordinary people.',
  [('diminish', 'obliviousness'), ('enhance', 'obliviousness'), ('diminish', 'sensitivity'), ('restore', 'sensitivity'), ('stabilize', 'attachment')], 'the more we have, the less we want to share → diminish / disconnection or blindness to reality → obliviousness'),
 ('31', 'Despite temporary emotional ___(A)___, people tend to ___(B)___ to their personal baseline of well-being.',
  [('fluctuations', 'revert'), ('stability', 'revert'), ('fluctuations', 'object'), ('setbacks', 'surrender'), ('gains', 'surrender')], 'There will be highs and lows → fluctuations / return to our personal default level → revert'),
 ('32', 'Because the drive for sleep ___(A)___ the longer we stay awake, the effects of insufficient sleep are ultimately ___(B)___.',
  [('intensifies', 'inescapable'), ('subsides', 'inescapable'), ('intensifies', 'reversible'), ('fluctuates', 'negligible'), ('subsides', 'beneficial')], 'builds up in your blood as time awake increases, your need for sleep becomes overwhelming → intensifies / you can\'t become accustomed, Eventually, a lack of sleep catches up with you → inescapable'),
 ('33', 'Whether a number counts as precise is ___(A)___, depending on the ___(B)___ for which it is used.',
  [('contingent', 'purpose'), ('absolute', 'purpose'), ('contingent', 'origin'), ('fixed', 'source'), ('arbitrary', 'length')], "the significance of uncertainty is relative → contingent / depends on what I'm intending to do with it → purpose"),
 ('34', 'The shift to renewable energy is ___(A)___ dependent on fossil fuels, a cost that transition plans often ___(B)___.',
  [('paradoxically', 'overlook'), ('barely', 'overlook'), ('paradoxically', 'exaggerate'), ('rarely', 'emphasize'), ('never', 'calculate')], 'renewable → 그런데 화석 연료가 필요(역설) → paradoxically / seldom counted in transition proposals → overlook'),
 ('35', 'The ___(A)___ human dream of thinking machines eventually ___(B)___ into a formal field of study.',
  [('longstanding', 'evolved'), ('recent', 'evolved'), ('longstanding', 'collapsed'), ('fleeting', 'vanished'), ('modern', 'declined')], 'for centuries, since ancient Greece → longstanding / has become the study and practice → evolved'),
 ('36', 'The desert tortoise ___(A)___ extreme heat by staying inactive and relies on its bladder to ___(B)___ water.',
  [('evades', 'conserve'), ('confronts', 'conserve'), ('evades', 'expel'), ('endures', 'waste'), ('seeks', 'release')], 'It avoids it → evades / holding tank, reabsorb water → conserve'),
 ('37', 'Friction is a force that ___(A)___ motion by acting in the direction ___(B)___ to movement.',
  [('impedes', 'opposite'), ('accelerates', 'opposite'), ('impedes', 'identical'), ('triggers', 'parallel'), ('sustains', 'similar')], 'tends to slow down moving things → impedes / acting in the direction opposite to movement'),
 ('38', 'Compared with linear editing, nonlinear editing makes changes far more ___(A)___, much as word processing ___(B)___ the need to retype a whole piece.',
  [('flexible', 'eliminates'), ('rigid', 'eliminates'), ('flexible', 'reinforces'), ('costly', 'creates'), ('tedious', 'increases')], 'easily added or removed, easily deleted and fixed → flexible / 타자기처럼 전부 다시 칠 필요 없음 → eliminates'),
 ('39', 'Moral goodness involves both ___(A)___ intentions and ___(B)___ results.',
  [('benevolent', 'tangible'), ('malicious', 'tangible'), ('benevolent', 'hypothetical'), ('selfish', 'accidental'), ('neutral', 'imaginary')], 'must intend to do morally good actions → benevolent intentions / some results are necessary, actual consequences are important → tangible results'),
 ('40', 'Our vision is ___(A)___ by our functional expectations, whereas a camera records the world ___(B)___.',
  [('filtered', 'neutrally'), ('unaffected', 'neutrally'), ('filtered', 'selectively'), ('sharpened', 'creatively'), ('limited', 'emotionally')], 'influenced by our preconceptions, visual expectations that interfere → filtered / impartially, mechanical indifference → neutrally'),
 ('41~42', "Instead of a ___(A)___ greeting like \"May I help you?\", salespeople should create a ___(B)___ atmosphere where customers feel no pressure.",
  [('clichéd', 'relaxed'), ('sincere', 'relaxed'), ('clichéd', 'urgent'), ('creative', 'competitive'), ('formal', 'tense')], 'a rote approach, so overused → clichéd / a comfortable environment, no rush → relaxed'),
 ('YBM ❶❷', "Despite ___(A)___ barriers in education, Katherine's ___(B)___ talent for math led her to graduate with highest honors.",
  [('systemic', 'exceptional'), ('minor', 'exceptional'), ('systemic', 'ordinary'), ('imaginary', 'average'), ('financial', 'limited')], 'segregated education system → systemic / a math prodigy, had taken all the math courses the college could offer → exceptional'),
 ('YBM ❸', 'By ___(A)___ a discriminatory custom, Katherine ___(B)___ the right to attend important research meetings.',
  [('challenging', 'secured'), ('accepting', 'secured'), ('challenging', 'forfeited'), ('ignoring', 'lost'), ('supporting', 'refused')], '"Is there a law that says I can\'t go?" → challenging / had no choice but to let her in → secured'),
 ('YBM ❹❺', "Katherine's calculations were so ___(A)___ that astronauts trusted them over computers, and her legacy continues to ___(B)___ future generations.",
  [('reliable', 'inspire'), ('flawed', 'inspire'), ('reliable', 'discourage'), ('approximate', 'confuse'), ('careless', 'limit')], '"If she says the numbers are good, I\'m good to go." → reliable / pioneering legacy will never be forgotten, dedicated to championing access to STEM education → inspire'),
]
for n, s, pairs, why in S:
    assert len(pairs) == 5 and len(set(pairs)) == 5, n
    for a, b in pairs: assert a in KO and b in KO, (n, a, b)
    assert s.count('___(A)___') == 1 and s.count('___(B)___') == 1
GROUPS = [S[0:8], S[8:16], S[16:24]]
rnd = random.Random(1205)
days = []
for gi, grp in enumerate(GROUPS, 1):
    pas, mc, vm = [], [], []
    for n, s, pairs, why in grp:
        d, a, b = NUM[n]; rows = DAY[d]['passage']
        hd = [r for r in rows[:a + 1] if r[0] == '#']
        pas += [hd[-1] if hd else ['#', n + ' 지문', '']] + [r for r in rows[a:b + 1] if r[0] != '#']
        A, B = pairs[0]
        lines = ['· %s ····· %s ← 정답 · %s(%s) / %s(%s)' % (A, B, A, KO[A], B, KO[B])]
        for x, y in pairs[1:]:
            bad = []
            if x != A: bad.append('(A) %s = %s ✕' % (x, KO[x]))
            if y != B: bad.append('(B) %s = %s ✕' % (y, KO[y]))
            lines.append('· %s ····· %s → %s' % (x, y, ' / '.join(bad)))
        mc.append({'q': '[%s] 요약문의 빈칸 (A), (B)에 들어갈 말로 가장 알맞은 것은?<br><span class="en">%s</span>' % (n, s), 'opts': ['%s ····· %s' % p for p in pairs], 'n': n,
                   'ex': '핵심 ▶ [바꿔 말하기] %s\n선지별 ▶\n%s\n포인트 ▶ 요약문 정답은 본문 단어가 아니라 같은 뜻의 다른(어려운) 단어예요. 뜻을 모르면 함정에 걸려요.' % (why, '\n'.join(lines))})
        for w in dict.fromkeys(x for p in pairs for x in p):
            vm.append((n, w))
    # 단계 ② 이 DAY 킬러 어휘 뜻 고르기 (정답 + 같은 DAY 다른 어휘 뜻 3개)
    words = list(dict.fromkeys(w for _, w in vm)); voc = []
    keep = set()
    for n, s_, pairs, why in grp: keep |= {pairs[0][0], pairs[0][1], pairs[1][0], pairs[2][1]}
    vm = [x for x in vm if x[1] in keep]
    for n, w in vm:
        if any(v['w'] == w for v in voc): continue
        tk = lambda m: set(re.split(r',\s*', m))
        others = list(dict.fromkeys(KO[x] for x in words if x != w and not (tk(KO[x]) & tk(KO[w])))); rnd.shuffle(others)
        voc.append({'w': w, 'q': '<span class="en"><b>%s</b></span>의 뜻은? <small>(%s번 요약문)</small>' % (w, n), 'opts': [KO[w]] + others[:3], 'n': n, 'ex': '%s = %s' % (w, KO[w])})
    for v in voc: v.pop('w')
    rng = '·'.join(x[0] for x in grp)
    days.append({'id': 'sk%d' % gi, 'name': '', 'range': '요약문 어휘 킬러 %d · %s' % (gi, rng), 'story': '최종 요약문 어휘 킬러 %d · %s · 요약문 %d + 킬러 어휘 뜻 %d' % (gi, rng, len(mc), len(voc)), 'passage': pas,
                 'steps': [{'type': 'mc', 'title': '① 요약문 어휘 킬러', 'guide': '본문을 읽고 요약문의 (A)(B)를 골라요. 정답은 본문 단어를 그대로 쓰지 않고 어려운 동의어로 바꿔 놓았어요. 해설의 단어 뜻까지 꼭 읽기!', 'items': mc},
                           {'type': 'mc', 'title': '② 킬러 어휘 뜻', 'guide': '방금 요약문 선지에 나온 어려운 단어들이에요. 정답·오답 단어 모두 뜻을 확실히!', 'items': voc}]})
for d in days: print(d['id'], d['range'], len(d['steps'][0]['items']), len(d['steps'][1]['items']), len(d['passage']))
if 'emit' in sys.argv:
    src = open(SRC, encoding='utf-8').read()
    src = re.sub(r'\n?/\* JS1SUM-DAYS.*?/\* /JS1SUM-DAYS \*/\n?', '\n', src, flags=re.S).rstrip('\n') + '\n'
    ids = json.dumps([d['id'] for d in days])
    assert not set(json.loads(ids)) & set(json.loads(subprocess.check_output(['node', '-e', "global.window={};require('%s');process.stdout.write(JSON.stringify(window.PKG.days.map(d=>d.id)))" % SRC]))), 'id 충돌'
    src += ('/* JS1SUM-DAYS: 12/5 최종 요약문 어휘 킬러 DAY sk1 sk2 sk3 맨 끝 (gen/js1sum/build.py · 손으로 고치지 말 것) */\n'
            '(function(){var P=window.PKG,N=%s;P.days=P.days.filter(function(d){return %s.indexOf(d.id)<0;}).concat(N);P.days.forEach(function(d,i){d.name="DAY "+(i+1);});})();\n/* /JS1SUM-DAYS */\n') % (json.dumps(days, ensure_ascii=False), ids)
    open(SRC, 'w', encoding='utf-8').write(src)
    print(subprocess.check_output(['node', '-e', "global.window={};require('%s');console.log(window.PKG.days.slice(-4).map(d=>d.name+' '+d.id).join(' | '))" % SRC]).decode())

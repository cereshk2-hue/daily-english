# 12/3 중1 시험 세계관 원문판 — 중산중1 동아(윤정미) 6과·7과 (5과 l5b.py와 같은 형식)
# 앞: 대화문 원문 전체 + 작은 해석 + 노란 표현 + 콕 / 뒤: 본문 원문 전체 + 작은 해석 + 노란 문법·빨간 밑줄 핵심 내용 + 인물별 콕 + 한눈에 표 + ★ 꼭 외워야 하는 문장
# 영어·해석은 앱 데이터 그대로. 칠할 말이 그 줄에 없거나, 외울 문장이 본문에 없으면 assert. 사용: python3 l67.py 6 | 7
import json, subprocess, re, html, os, sys
P = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('/home/claude/proj/data/m1-donga-yoon-L6.js');process.stdout.write(JSON.stringify(window.PKG))"]))
D = {d['id']: d['passage'] for d in P['days']}
E = lambda s: html.escape(s, quote=False)
def mark(en, hl):
    h = E(en)
    for w, cls in hl:
        x = E(w); assert x in h, (w, en); h = h.replace(x, '<b class="%s">%s</b>' % (cls, x), 1)
    return h
L = {}
L['6'] = dict(
 title='6과 Zero-Waste Challenge', dlg=('c6a', 'c6b'), body=('d1', 'd2'),
 HL_C={
  "Excuse me, but can you please close": [("can you please", 'k')], "Oh, I didn't know that.": [("right away", 'v')],
  "For here or to go?": [("For here or to go?", 'v')], "For here, please. And can you please put": [("can you please", 'k'), ("not in a glass", 'v')],
  "I'm sorry, but we don't use": [("I'm sorry, but", 'k'), ("single-use", 'v')], "Look. Somebody forgot": [("forgot to turn off", 'g')],
  "I know. Can you run over": [("Can you", 'k')], "Sure. No problem.": [("Sure. No problem.", 'k')], "Can you please carry": [("Can you please", 'k')],
  "I'm really sorry, Dad, but": [("I'm really sorry, Dad, but", 'k')], "Oh, I see. I'll ask": [("I see", 'v')],
  "Plogging. It means": [("It means", 'v'), ("at the same time", 'v')], "Yes. We plog together": [("Interested?", 'k')],
  "Well, I'll think about it.": [("I'll think about it", 'k')], "OK. By the way, can you please help": [("By the way", 'v'), ("can you please help me with", 'k')]},
 KOK={
  '6과 대화 1': "부탁 <b>Can you please ~?</b> → 수락 I'll close it <b>right away</b>(즉시) · 이유: 에어컨이 켜져 있음",
  '6과 대화 2': "<b>For here or to go?</b> 여기서 / 가져가서 · 거절 <b>I'm sorry, but</b> + 이유(카페 안에선 일회용 컵 안 씀)",
  '6과 대화 3': "<b>Can you ~?</b> → 수락 <b>Sure. No problem.</b> · <b>forget to ~</b> ~할 것을 잊다",
  '6과 대화 4': "거절 <b>I'm (really) sorry, but</b> + 이유(수업에 늦음) → <b>I see.</b>는 '알겠어'(거절 ✘)",
  '6과 대화 5': "plogging = jogging + picking up trash · <b>Interested?</b> = Are you interested? · <b>By the way</b> 화제 바꾸고 부탁 → Sure. No problem.",
 },
 SUMC=('<tr><th>부탁하기</th><td><b>Can you (please)</b> ~? = Could you ~?</td></tr><tr><th>수락</th><td>Sure. / No problem. / Of course. / I\'ll ~ right away.</td></tr>'
       '<tr><th>거절</th><td><b>I\'m sorry, but</b> + 이유</td></tr><tr><th>관심</th><td>Interested? = Are you interested?</td></tr>',
       "<b>I see.</b>는 거절이 아니라 '알겠어요' · 거절할 땐 미안함 + <b>이유</b>"),
 HL_R={
  "Every day, we produce": [("sicker and sicker", 'g')], "Do you want to save": [("want to save", 'g')], "Then, join the zero-waste": [("join", 'g')],
  "My birthday was last Saturday": [("ate out", 'v')], "There were lots of leftovers": [("There were", 'g'), ("brought them home", 'c')],
  "The next day, I made": [("made a nice lunch out of them", 'c')], "FYI, you can find": [("FYI", 'v')],
  "My dog tore my bag.": [("tore", 'g')], "I wanted to buy a new one": [("wanted to buy", 'g')], "I learned that reusing": [("learned that", 'g'), ("reusing is", 'g')],
  "So, I decided to fix": [("decided to fix", 'g'), ("reuse it", 'c')], "I'm not very good at sewing": [("good at sewing", 'g'), ("think that", 'g')],
  "I often use food delivery services": [("didn't", 'g')], "Instead, I walked": [("with a reusable container", 'c')], "I heard that plastic": [("heard that", 'g'), ("goes", 'g')],
  "I didn't use any single-use": [("any", 'g')], "Yesterday, I took some": [("took", 'g'), ("a recycling machine", 'c')],
  "I put them into the machine": [("one by one", 'v'), ("some points", 'c')], "Well, I can use them like money.": [("like money", 'c')], "Don't you think that's cool?": [("Don't you think", 'g')]},
 SIDE={'Olivia': '실천: 남은 음식을 집에 가져와 다음 날 점심으로', 'Domingo': '실천: 찢어진 가방을 새로 사지 않고 고쳐서 재사용',
       'Emma': '실천: 배달 대신 다회용 용기로 직접 포장', 'Minsu': '실천: 병을 재활용 기계에 → 포인트(돈처럼 사용)'},
 LEG='<b class="c">빨간 밑줄</b> = 챌린지 실천 내용',
 SUMR=('챌린지 한눈에', '<tr><th>01 Reduce Food Waste</th><td>Olivia · 남은 음식 → 다음 날 점심</td></tr><tr><th>02 Reuse</th><td>Domingo · 가방 고쳐 쓰기</td></tr>'
       '<tr><th>03 Say No to Single-Use Plastic</th><td>Emma · 다회용 용기로 포장</td></tr><tr><th>04 Recycle</th><td>Minsu · 재활용 기계 → 포인트</td></tr>'),
 MUST=[
  ("Every day, we produce lots of waste, and the Earth is getting sicker and sicker.", [("sicker and sicker", 'g')], "비교급 and 비교급 = 점점 더 ~한"),
  ("Then, join the zero-waste challenge, and share your stories.", [("join", 'g'), ("share", 'g')], "명령문 = 동사원형으로 시작"),
  ("There were lots of leftovers, but we brought them home.", [("There were", 'g'), ("brought", 'g')], "There were + 복수 · bring-brought"),
  ("I wanted to buy a new one, but I thought again.", [("wanted to buy", 'g')], "want + to부정사(~하는 것)"),
  ("I learned that reusing is important for zero-waste living.", [("learned that", 'g'), ("reusing is", 'g')], "접속사 that · 동명사 주어 + is"),
  ("So, I decided to fix it and reuse it.", [("decided to fix", 'g'), ("reuse", 'g')], "decide + to부정사 · to fix and (to) reuse"),
  ("I'm not very good at sewing, and I don't think that the bag looks perfect.", [("good at sewing", 'g'), ("think that", 'g'), ("looks perfect", 'g')], "be good at -ing · think that · look + 형용사"),
  ("I heard that plastic never goes away completely.", [("heard that", 'g'), ("goes", 'g')], "heard that · 단수 주어 → goes"),
  ("I put them into the machine one by one, and I got some points in return.", [("one by one", 'g'), ("in return", 'g')], "one by one 하나씩 · in return 대가로"),
 ])
L['7'] = dict(
 title='7과 Let\'s Make a Movie!', dlg=('c7a', 'c7b'), body=('d3', 'd4'),
 HL_C={
  "What do you want to be in the future": [("What do you want to be", 'k')], "I want to be a sports reporter.": [("I want to be", 'k')],
  "Yes, I do. I'm interested in all kinds": [("I'm interested in", 'k')], "They look delicious. Are you interested in": [("look delicious", 'g'), ("Are you interested in", 'k')],
  "Yes, I am. I want to be a world-famous": [("Yes, I am.", 'k'), ("I want to be", 'k')], "You're very good. Do you want to be": [("Do you want to be", 'k')],
  "Yes, I'm really interested in writing": [("interested in writing", 'k')], "Are you interested in fashion": [("Are you interested in", 'k')],
  "Yes, I love to make clothes.": [("love to make", 'g')], "Thanks. I want to be a fashion designer.": [("I want to be", 'k'), ("clothes", 'v')],
  "Jiho, why don't we try this?": [("why don't we", 'k')], "Do you want to be a pilot": [("Do you want to be", 'k')],
  "Yes, I'm interested in flying airplanes. How about you": [("interested in flying", 'k'), ("How about you", 'v')],
  "I'm interested in making airplanes, not flying.": [("interested in making airplanes, not flying", 'k')], "Let's fly this airplane": [("Let's", 'k'), ("try making", 'g')]},
 KOK={
  '7과 대화 1': "장래 희망 <b>What do you want to be (in the future)?</b> → <b>I want to be</b> ~. · 관심 <b>I'm interested in</b> ~",
  '7과 대화 2': "<b>Are you interested in ~?</b> → <b>Yes, I am.</b> · look + 형용사(delicious) · They = pizza and pasta",
  '7과 대화 3': "<b>Do you want to be ~?</b> · interested in + <b>-ing</b>(writing songs)",
  '7과 대화 4': "<b>love to make</b> · <b>clothes</b>(옷) ≠ cloth(천) · 패션 디자이너가 꿈",
  '7과 대화 5': "<b>Why don't we ~?</b> = Let's ~ (제안) · 지호 = 조종(pilot) / Lucy = 만들기(airplane engineer)",
 },
 SUMC=('<tr><th>장래 희망 묻기</th><td><b>What do you want to be</b> (in the future)?</td></tr><tr><th>답하기</th><td><b>I want to be</b> a ~.</td></tr>'
       '<tr><th>관심 묻기·답</th><td><b>Are you interested in</b> ~? → Yes, I am. / I\'m interested in ~.</td></tr><tr><th>제안</th><td><b>Why don\'t we</b> ~? = Let\'s ~</td></tr>',
       "interested in 뒤엔 명사 / -ing (in fly ✘) · want <b>to</b> be (to 빠뜨리기 ✘)"),
 HL_R={
  "Hi, I'm Jim Brown, the director": [("the director of Happy Days", 'c')], "It's a movie about the friendship": [("the friendship between Tom and his dog Max", 'c')],
  "A lot of people are working hard to create": [("to create", 'g')], "Do you want to meet some": [("want to meet", 'g')],
  "I'm Anna, and I found": [("found", 'g')], "I'm a location manager, and my job is to find": [("location manager", 'c'), ("is to find", 'g')],
  "I like to travel and enjoy challenges.": [("like to travel", 'g')], "I'm Peter, the director of photography": [("the director of photography", 'c')],
  "I'm in charge of all the cameras.": [("in charge of", 'v')], "To capture their happy moments": [("To capture", 'g'), ("drones", 'c')],
  "I trained and took care of Max": [("took care of", 'v')], "Max is a great actor, but he sometimes": [("when a lot of people are around", 'g')],
  "So, I use hand signals to calm him.": [("hand signals", 'c'), ("to calm", 'g')], "I'm an animal wrangler.": [("animal wrangler", 'c')],
  "My name is Emma, and I'm a film editor.": [("film editor", 'c')], "My work begins after the shooting": [("after the shooting is over", 'g')],
  "To create a better story, I can change": [("To create", 'g')], "Storytelling skills are important": [("so I", 'g')],
  "I'm Chris, and I'm a Foley artist.": [("Foley artist", 'c')], "I create sound effects in my studio when": [("when recording on location is not easy", 'g')],
  "I made that sound with rice": [("with rice and a plastic container", 'c')], "Doesn't it sound real?": [("sound real", 'g')]},
 SIDE={'Jim Brown': '감독 · 영화 Happy Days = Tom과 개 Max의 우정', 'Anna': '로케이션 매니저 → 촬영 장소 찾기', 'Peter': '촬영감독 → 카메라 담당 · 드론 사용',
       'Jennifer': '동물 조련사 → Max 훈련 · 수신호로 진정', 'Emma': '영화 편집자 → 장면 순서 바꾸기·삭제 · 책을 많이 읽음', 'Chris': '폴리 아티스트 → 음향 효과 (쌀 + 플라스틱 통 = 파도 소리)'},
 LEG='<b class="c">빨간 밑줄</b> = 직업과 하는 일',
 SUMR=None,   # 7과: 사람마다 빨간 콕 줄에 직업이 있어 표는 뺌(자리)
 MUST=[
  ("A lot of people are working hard to create this movie.", [("to create", 'g')], "to부정사 = ~하기 위해(목적)"),
  ("I'm a location manager, and my job is to find perfect places for shooting.", [("is to find", 'g')], "be동사 + to부정사 = ~하는 것(보어)"),
  ("To capture their happy moments, I'm going to use drones.", [("To capture", 'g')], "To ~, = ~하기 위해 · be going to 미래"),
  ("Max is a great actor, but he sometimes gets too excited when a lot of people are around.", [("gets too excited", 'g'), ("when a lot of people are around", 'g')], "when + 주어 + 동사(~할 때) · get excited"),
  ("So, I use hand signals to calm him.", [("to calm", 'g')], "to부정사 목적 (진정시키기 위해)"),
  ("My work begins after the shooting is over.", [("after the shooting is over", 'g')], "after + 주어 + 동사(~한 후에)"),
  ("To create a better story, I can change the order of scenes or delete some of them.", [("To create", 'g')], "To ~, = ~하기 위해 · can + 동사원형"),
  ("I create sound effects in my studio when recording on location is not easy.", [("when recording on location is not easy", 'g')], "when + 동명사 주어 + is"),
  ("Doesn't it sound real?", [("sound real", 'g')], "sound + 형용사 (~하게 들리다)"),
 ])
cfg = L[sys.argv[1] if len(sys.argv) > 1 else '6']
LOOSE = (sys.argv[1] if len(sys.argv) > 1 else '6') == '7'   # 7과는 사람 묶음이 길어서 단 사이에서 나뉘어도 되게(머리글은 다음 줄과 붙임)
def dlg(pid):
    out, cur = [], None
    for sp, en, ko in D[pid]:
        if sp == '#':
            if cur: out.append(cur)
            cur = {'t': en, 'rows': []}; continue
        hl = next((v for k, v in cfg['HL_C'].items() if en.startswith(k)), [])
        cur['rows'].append('<div class="ln"><span class="sp">%s</span><div><div class="en">%s</div><div class="ko">%s</div></div></div>' % (sp, mark(en, hl), E(ko)))
    out.append(cur); return out
F, used, nC = '', set(), 0
for b in dlg(cfg['dlg'][0]) + dlg(cfg['dlg'][1]):
    key = b['t'].split(' · ')[0]; used.add(key)
    F += '<div class="box"><div class="bt">%s</div>%s<div class="kok"><span>콕</span><div>%s</div></div></div>' % (E(b['t']), ''.join(b['rows']), cfg['KOK'][key])
assert used == set(cfg['KOK']), used
for pid in cfg['dlg']:
    for sp, en, ko in D[pid]:
        if sp != '#' and any(en.startswith(k) for k in cfg['HL_C']): nC += 1
F += ('<div class="box sum"><div class="bt">대화문 주요 표현 한눈에</div><table>' + cfg['SUMC'][0] + '</table><div class="kok"><span>함정</span><div>' + cfg['SUMC'][1] + '</div></div></div>')
R, prev, hit, last = '<div>', None, set(), ''
for pid in cfg['body']:
    for sp, en, ko in D[pid]:
        if en in ('❶', '❷', '❸', '❹', '❺', '❻'): R += '</div><div class="grp"><div class="sec">%s</div>' % en; last = 'sec'; continue
        if en.startswith('Challenge 0'): R += ('' if last == 'sec' else '</div><div class="grp">') + '<div class="ch">%s <span class="wk">%s</span></div>' % (E(en), E(ko)); last = 'ch'; continue
        if sp and sp != prev:
            R += ('' if last in ('sec', 'ch') else '</div><div class="grp">') + '<div class="who">%s<span class="clue">%s</span></div>' % (E(sp), cfg['SIDE'][sp]); prev = sp
        last = 'ln'
        hl = next(((k, v) for k, v in cfg['HL_R'].items() if en.startswith(k)), None)
        if hl: hit.add(hl[0])
        R += '<div class="ln"><div><div class="en">%s</div><div class="ko">%s</div></div></div>' % (mark(en, hl[1] if hl else []), E(ko))
R += '</div>'
assert hit == set(cfg['HL_R']), set(cfg['HL_R']) - hit
KOR = {r[1]: r[2] for pid in cfg['body'] for r in D[pid]}
if cfg.get('SUMR'): R += '<div class="box sum"><div class="bt">%s</div><table>%s</table></div>' % cfg['SUMR']
mu = ''
for en, hl, tag in cfg['MUST']:
    assert en in KOR, en
    mu += '<li><div class="en">%s</div><div class="ko">%s <span class="tg">%s</span></div></li>' % (mark(en, hl), E(KOR[en]), tag)
R += '<div class="box must"><div class="bt">★ 꼭 외워야 하는 문장 (주요 문법)</div><ol>' + mu + '</ol></div>'
FS = {'6': (11.2, 10.4), '7': (11.0, 10.0)}[sys.argv[1] if len(sys.argv) > 1 else '6']
if len(sys.argv) > 2: FS = (float(sys.argv[2]), float(sys.argv[3]))
CSS = '''<style>
@page { size: A4 portrait; margin: 8mm 9mm }
* { box-sizing: border-box; margin: 0; padding: 0 }
body { font-family: 'Noto Sans KR', sans-serif; color: #111 }
.page { width: 192mm; height: 280mm; overflow: hidden; page-break-after: always; display: flex; flex-direction: column }
.page:last-child { page-break-after: auto }
.top { display: flex; justify-content: space-between; align-items: baseline; border-bottom: 2px solid #111; padding-bottom: 1mm; margin-bottom: 1.6mm } .top b { font-size: 13pt } .top span { font-size: 7.5pt; color: #555 }
.guide { font-size: 8pt; background: #fff7ed; border: 0.8px solid #f59e0b; border-radius: 1mm; padding: 0.8mm 2mm; margin-bottom: 2mm }
.cols { column-count: 2; column-gap: 4mm; height: 252mm; column-fill: auto }
.box { break-inside: avoid; border: 1.1px solid #333; border-radius: 1.4mm; padding: 1.6mm 2mm; margin-bottom: 2.4mm }
.bt { font-weight: 800; font-size: 9.5pt; border-bottom: 0.6px dashed #999; padding-bottom: 0.6mm; margin-bottom: 1mm; color: #1d4ed8 }
.ln { display: flex; gap: 1.4mm; margin: 0.8mm 0 } .sp { flex: none; min-width: 4mm; font-weight: 800; font-size: 8.6pt; white-space: nowrap }
.en { font-family: 'Noto Serif', serif; font-size: FS1pt; line-height: 1.3 } .ko { font-size: 7.6pt; color: #6b7280; line-height: 1.28 }
.p2 .en { font-size: FS2pt } .p2 .ko { font-size: 7.3pt } .p2 .ln { margin: 0.5mm 0 }
b.k, b.g { background: #fde68a; font-weight: 700 } b.v { background: #d1fae5; font-weight: 700 } b.c { text-decoration: underline 1.6px #dc2626; text-underline-offset: 2px; font-weight: 700 }
.kok { font-size: 8.4pt; line-height: 1.4; margin-top: 1.2mm; display: flex; gap: 1.2mm } .kok span { flex: none; background: #be123c; color: #fff; font-weight: 800; border-radius: 0.6mm; padding: 0 1mm; height: 4mm; line-height: 4mm; font-size: 7.6pt; margin-top: 0.3mm }
.sum table { border-collapse: collapse; width: 100%; font-size: 8.4pt } .sum th, .sum td { border: 0.6px solid #aaa; padding: 0.5mm 1.2mm; text-align: left } .sum th { background: #f1f5f9; white-space: nowrap }
.sec { font-weight: 800; font-size: 11pt; color: #0f766e; margin: 1mm 0 0.2mm; border-bottom: 1px solid #0f766e }
.who, .ch { font-weight: 800; font-size: 9.4pt; margin: 1mm 0 0.4mm; background: #f1f5f9; border-radius: 1mm; padding: 0.4mm 1.4mm } .ch { background: #ecfdf5; color: #065f46 } .wk { font-weight: 400; font-size: 7.4pt; color: #6b7280; margin-left: 1mm }
.clue { display: block; font-weight: 700; font-size: 8.2pt; color: #be123c }
.grp { break-inside: avoid } .must { border: 1.8px solid #be123c; background: #fff7f7 } .must .bt { color: #be123c } .must ol { margin: 0 0 0 4.4mm; columns: 2; column-gap: 5mm } .must li { margin: 0.5mm 0; break-inside: avoid }
.must .en { font-size: 9.4pt; line-height: 1.22 } .must .ko { font-size: 6.9pt; line-height: 1.25 } .box.must { column-span: all; padding: 1.2mm 2mm; margin-top: 1mm } .tg { color: #b45309; font-weight: 700 }
LOOSECSS</style>'''.replace('LOOSECSS', '.p2 .grp { break-inside: auto } .who, .sec { break-after: avoid } .p2 .cols { column-fill: balance }' if LOOSE else '').replace('FS1', str(FS[0])).replace('FS2', str(FS[1]))
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;800&family=Noto+Serif:wght@400;700&display=swap" rel="stylesheet">'
SUB = '중산중1 · 동아(윤정미) ' + cfg['title']
no = cfg['title'][:2]
doc = ('<!doctype html><html><head><meta charset="utf-8">' + FONTS + CSS + '</head><body>'
  '<div class="page"><div class="top"><b>' + no + ' 대화문 — 원문으로 읽고, 표현 콕!</b><span>' + SUB + '</span></div>'
  '<div class="guide"><b>이렇게 공부해요</b> ① 대화를 소리 내어 끝까지 읽기 ② 작은 해석은 막힐 때만 보기 ③ <b class="k">노란 표현</b>을 가리고 말해 보기 ④ <b>콕</b>에서 시험 포인트 확인</div>'
  '<div class="cols">' + F + '</div></div>'
  '<div class="page p2"><div class="top"><b>' + no + ' 본문 — 원문으로 읽고, 핵심·문법 콕!</b><span>' + SUB + '</span></div>'
  '<div class="guide"><b>이렇게 공부해요</b> ① 본문을 처음부터 끝까지 소리 내어 읽기 ② <b class="g">노란 칠</b> = 문법, ' + cfg['LEG'] + ' ③ 사람마다 빨간 콕 한 줄 말해 보기 ④ 맨 아래 ★ 문장은 꼭 외우기</div>'
  '<div class="cols">' + R + '</div></div></body></html>')
OUT = '/home/claude/out/m1wv/'; os.makedirs(OUT, exist_ok=True)
name = '중산중1_시험세계관_동아%s과_원문판.pdf' % no[0]
open(OUT + 'l%s.html' % no[0], 'w', encoding='utf-8').write(doc)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 794, 'height': 1123})
    pg.goto('file://' + OUT + 'l%s.html' % no[0]); pg.wait_for_timeout(1500)
    print(no, 'overflow', pg.evaluate("[...document.querySelectorAll('.cols')].map(c=>{var r=c.getBoundingClientRect();return [...c.querySelectorAll('*')].some(e=>{var q=e.getBoundingClientRect();return q.right>r.right+2||q.bottom>r.bottom+2})})"),
          'free', pg.evaluate("[...document.querySelectorAll('.cols')].map(c=>{var r=c.getBoundingClientRect(),m=0;[...c.children].forEach(e=>{var q=e.getBoundingClientRect();if(q.left>r.left+r.width/2-5)m=Math.max(m,q.bottom)});return Math.round(r.bottom-m)})"))
    pg.pdf(path=OUT + name, prefer_css_page_size=True, print_background=True); b.close()

# 12/4 발산중2 시험 세계관 원문판 — 비상(황종배) 7과(대화문 + 본문)·8과(본문). m1shwv/wv.py 복사
# 영어·해석은 앱 데이터(m2-visang-hwang-L7.js) 그대로. 칠할 말이 그 줄에 없거나, 외울 문장이 원문에 없으면 assert. 사용: python3 wv.py 7 | 8
import json, subprocess, html, os, sys
P = json.loads(subprocess.check_output(['node', '-e', "global.window={};require('/home/claude/proj/data/m2-visang-hwang-L7.js');process.stdout.write(JSON.stringify(window.PKG))"]))
D = {d['id']: d['passage'] for d in P['days']}
E = lambda s: html.escape(s, quote=False)
def mark(en, hl):
    h = E(en)
    for w, cls in hl:
        x = E(w); assert x in h, (w, en); h = h.replace(x, '<b class="%s">%s</b>' % (cls, x), 1)
    return h
MK = ('❶', '❷', '❸', '❹', '❺', '❻')
L = {}
L['7'] = dict(
 title='7과 Food Brings Us Together', dlg=('v7a', 'v7b'), body=('d1', 'd2'), dsplit='7과 Listen & Number 1',
 HL_C={
  "Have you climbed Hallasan?": [("Have you climbed", 'k')], "No, I haven't. Have you?": [("No, I haven't.", 'k')], "No, but I'm going to go there": [("I'm going to go", 'g')],
  "That's cool. I hope you have": [("I hope you have a great time", 'v')], "What are you going to do this winter?": [("What are you going to do", 'g')],
  "I'm going to travel to Sydney.": [("Have you been there?", 'k')], "No, I haven't. What are your plans": [("No, I haven't.", 'k')],
  "I'm going to visit the Sydney Opera House": [("the Sydney Opera House", 'c')], "Sounds exciting!": [("Sounds exciting!", 'v')],
  "I'm watching Steve Kim's magic show.": [("Have you watched his show before?", 'k')], "Yes, I have. I really like his show.": [("Yes, I have.", 'k')],
  "Look at this card magic.": [("amazing", 'v')], "Yeah, he moves his hands really fast!": [("moves his hands really fast", 'c')],
  "Excuse me, I'd like to sign up": [("I'd like to sign up for", 'v')], "Have you taken a one-day class here before?": [("Have you taken", 'k')],
  "No, this is my first time.": [("this is my first time", 'k')], "I'm interested in experiencing foreign cultures.": [("interested in experiencing", 'g')],
  "Then, we have two Vietnamese culture classes.": [("One is", 'g'), ("the other is", 'g')], "Oh, I'd love to make a Vietnamese hat.": [("I'd love to make", 'v'), ("a Vietnamese hat", 'c')],
  "That's a great choice!": [("a lot of fun", 'v')], "Hi, Susan. I've made some hot dogs": [("I've made", 'g'), ("Would you like some?", 'k')],
  "Actually, I just had gimbap": [("Can I have them later?", 'k')], "Sure. I'll put them in the refrigerator.": [("in the refrigerator", 'c')],
  "Are you making spaghetti, Uncle David?": [("smells really good", 'g')], "Is it really tteokbokki? The sauce is white.": [("The sauce is white.", 'c')],
  "Yes. I've made a creamy one.": [("I've made", 'g'), ("Would you like some?", 'k')], "Okay, I'll try it.": [("I'll try it.", 'k')],
  "I'm so hungry, but it's only 10 a.m.": [("only 10 a.m.", 'c')], "Didn't you eat anything in the morning?": [("Didn't you eat anything", 'g')],
  "No. I woke up late, so I couldn't.": [("so I couldn't", 'g')], "I brought some sandwiches. Would you like some?": [("Would you like some?", 'k')],
  "Oh, that would be great.": [("that would be great", 'k')], "I'm making paella. I'm going to share": [("I'm going to share", 'g')],
  "It's a traditional Spanish rice dish": [("a traditional Spanish rice dish with seafood and vegetables", 'c')], "It smells nice.": [("smells nice", 'g')],
  "Would you like some?": [("Would you like some?", 'k')], "Yes, I'd like some. Wow, it tastes": [("Yes, I'd like some.", 'k'), ("tastes really good", 'g'), ("I'm sure", 'v')],
  "Thanks. I hope so.": [("I hope so.", 'v')]},
 KOK={
  '7과 Listen & Choose 1': "경험 묻기 <b>Have you + p.p. ~?</b> → <b>No, I haven't.</b> · 여자: 이번 주말 삼촌과 한라산에 갈 예정(be going to)",
  '7과 Listen & Choose 2': "겨울 계획: 남자 시드니 여행 → 가족과 오페라하우스 · <b>Have you been there?</b> 가 본 적 있니? → No, I haven't.",
  '7과 Listen & Choose 3': "Steve Kim 마술쇼 · <b>Have you watched ~ before?</b> → <b>Yes, I have.</b> · 카드 마술, 손이 아주 빠름",
  '7과 Watch & Guess': "원데이 클래스 처음(<b>this is my first time</b>) · 외국 문화 체험에 관심 → 베트남 수업 2개(<b>One is ~, the other is ~</b>) → 모자 만들기",
  '7과 Listen & Number 1': "음식 권하기 <b>Would you like some?</b> → 방금 김밥 먹음 → <b>Can I have them later?</b> · 냉장고에 넣어 둠",
  '7과 Listen & Number 2': "스파게티 ✘ → 크림 떡볶이(소스가 하얀색) · <b>I've made</b>(현재완료) · Would you like some? → <b>I'll try it.</b>",
  '7과 Listen & Number 3': "오전 10시인데 배고픔(늦잠 → 아침 못 먹음) · 샌드위치 권함 → <b>That would be great.</b>",
  '7과 Watch & Present': "Lucy: 파에야(해산물·채소 넣은 스페인 전통 쌀 요리) → 내일 학교 친구들과 나눠 먹을 예정 · <b>Yes, I'd like some.</b> · smell / taste + 형용사",
 },
 SUMC=('<tr><th>경험 묻기</th><td><b>Have you (ever) + p.p. ~?</b> → Yes, I have. / No, I haven\'t.</td></tr><tr><th>음식 권하기</th><td><b>Would you like some (~)?</b></td></tr>'
       '<tr><th>수락 / 거절</th><td>Yes, I\'d like some. / That would be great. / I\'ll try it. — No, thanks. / Can I have them later?</td></tr>',
       "Have you <b>been</b> to ~? 가 본 적 있니 (gone ✘) · smell / taste + <b>형용사</b>(good, nice)"),
 SIDE={'Minchan': '한국 · 김장 = 겨울 전 모여 김치 만들기 · 가족과 시간 보내기', 'Emil': '아제르바이잔 · 결혼식 플랫브레드(어깨 위 → 행운) · 공동체가 함께 구움',
       'Vivian': '싱가포르 · 호커 센터 = 거대한 음식 공동체 · 낯선 사람과 친구 되기'},
 HL_R={
  "Today, my family and I are at my grandmother's": [("to do gimjang", 'g')], "It is a Korean cultural tradition to get together": [("It is", 'g'), ("to get together", 'g'), ("before winter comes", 'c')],
  "Gimjang is more than making kimchi.": [("more than making", 'g')], "It's also about spending time with family.": [("spending time with family", 'c')],
  "It is always good to get together.": [("It is always good to get together.", 'g')], "Do you also have any special food traditions?": [("special food traditions", 'v')],
  "We also have this kind of cultural tradition": [("this kind of", 'v')], "Here's a picture from my aunt's wedding.": [("my aunt's wedding", 'c')],
  "Do you see the thing on her shoulder?": [("on her shoulder", 'c')], "It's a flatbread.": [("a flatbread", 'c')], "It is so big that it covers her shoulder.": [("so big that", 'g')],
  "We believe that putting the bread over": [("putting the bread over the shoulder brings", 'g'), ("good luck", 'c')], "A flatbread is made only from": [("is made", 'g'), ("flour, salt, and water", 'c')],
  "We eat this bread at every meal, but we make it bigger": [("make it bigger", 'g'), ("on special days", 'c')], "So, everyone in the community gets together": [("everyone in the community gets", 'g'), ("helps out", 'v')],
  "Baking the bread together makes our community stronger.": [("Baking the bread together makes", 'g'), ("our community stronger", 'g')],
  "Have you heard of hawker centers": [("Have you heard of", 'g')], "Hawkers are people who sell food": [("people who sell food on the street", 'g')],
  "They formed the hawker centers": [("have become", 'g'), ("a huge food community", 'c')], "These centers are so popular that": [("so popular that", 'g'), ("always full of people", 'c')],
  "There are all kinds of food": [("from Chinese noodles to Malaysian curry to Indonesian satay", 'v')], "My friends and I are from different countries.": [("from different countries", 'c')],
  "We all have different food tastes.": [("different food tastes", 'c')], "But at the hawker centers, we can always find": [("something we like", 'g')],
  "Sometimes, we share the tables with strangers": [("share the tables with strangers", 'c'), ("end up becoming", 'g')], "It is fun to enjoy the food with good people.": [("It is fun to enjoy", 'g')],
  "That's why I love this hawker culture.": [("That's why", 'v')]},
 LEG='<b class="c">빨간 밑줄</b> = 나라별 음식 문화 정보, <b class="v">초록</b> = 표현',
 MUST=[
  ("It is a Korean cultural tradition to get together and make a lot of kimchi before winter comes.", [("It is", 'g'), ("to get together", 'g')], "가주어 it ~ 진주어 to부정사"),
  ("It is always good to get together.", [("It is always good to get together", 'g')], "가주어 it"),
  ("It is so big that it covers her shoulder.", [("so big that", 'g')], "so ~ that … 너무 ~해서 …하다"),
  ("We believe that putting the bread over the shoulder brings good luck.", [("putting the bread over the shoulder brings", 'g')], "동명사 주어 + 단수 동사"),
  ("A flatbread is made only from flour, salt, and water.", [("is made", 'g')], "수동태 be made from"),
  ("Baking the bread together makes our community stronger.", [("Baking the bread together makes", 'g'), ("stronger", 'g')], "동명사 주어 · make + 목적어 + 형용사"),
  ("Hawkers are people who sell food on the street.", [("who sell", 'g')], "주격 관계대명사 who"),
  ("They formed the hawker centers and these centers have become a huge food community.", [("have become", 'g')], "현재완료"),
  ("These centers are so popular that they are always full of people.", [("so popular that", 'g')], "so ~ that"),
  ("Sometimes, we share the tables with strangers and end up becoming friends.", [("end up becoming", 'g')], "end up -ing 결국 ~하게 되다"),
  ("It is fun to enjoy the food with good people.", [("It is fun to enjoy", 'g')], "가주어 it"),
 ])
L['8'] = dict(
 title='8과 The Last Wild Race', dlg=(), body=('d3', 'd4'),
 SEC={'❶': '칠레 남부 파타고니아 · 지구의 마지막 야생 지역 · 전 세계 팀 · 힘 + 팀워크'},
 HEAD={'What Is the Race Like?': '코스 500km 이상 · 매년 바뀜 · 하루 전에 공개 · 걷기·자전거·보트 · 자연 보호(불·쓰레기 ✘)',
       'What Are the Rules of the Race?': '4인 팀 = 남녀 최소 1명씩 · 건강 증명 · 로프·지도·응급 처치 테스트 · 모든 체크포인트 · 먼저 끝낸 팀 승리',
       'Join Us!': '흥미진진 + 의미 있는 여정 · 오늘 등록'},
 HL_R={
  "Do you know what the most challenging race": [("what the most challenging race in the world is", 'g')], "You should join us in Southern Patagonia": [("Southern Patagonia, Chile", 'c')],
  "It is one of the last wild areas on Earth!": [("one of the last wild areas", 'g')], "Every year, many teams from all over the world": [("from all over the world", 'v')],
  "For this race, you need not only strength but also teamwork.": [("not only strength but also teamwork", 'g')],
  "The race course is more than 500 kilometers": [("more than 500 kilometers", 'c'), ("changes every year", 'c')], "Do you know when the teams find out": [("when the teams find out", 'g')],
  "Just a day before the race!": [("Just a day before the race!", 'c')], "During the race, each team goes through": [("each team goes", 'g'), ("by doing", 'g')],
  "They walk on rough ground": [("walk on rough ground", 'c'), ("ride bikes on tough roads", 'c'), ("row boats on rapid water", 'c')], "The race is not just about sports.": [("not just about sports", 'v')],
  "The teams also need to take care of nature.": [("take care of nature", 'c')], "They must not make fires or leave trash": [("must not", 'g'), ("make fires or leave trash behind", 'c')],
  "Everyone should protect the natural": [("Everyone should", 'g')], "To join the event, all teams must follow": [("To join", 'g')],
  "For example, a team of four must have": [("at least one man and one woman", 'c')], "Every member must show that they are healthy.": [("Every member must show", 'g'), ("healthy", 'c')],
  "Also, each team must pass some tests": [("tests that check", 'g'), ("using ropes, reading maps, and giving first aid", 'g')],
  "This is important because the race is very tough": [("because", 'g'), ("be ready for", 'v')], "To finish the race, each team must reach": [("To finish", 'g'), ("reach every checkpoint", 'c')],
  "The first team to finish the race wins.": [("The first team to finish the race wins", 'g')], "Are you ready to experience": [("ready to experience", 'g')],
  "Don't miss out on this amazing adventure!": [("miss out on", 'v')], "This wild journey is not only exciting but also meaningful.": [("not only exciting but also meaningful", 'g')],
  "Sign up today and enjoy moments that will last": [("Sign up", 'v'), ("moments that will last a lifetime", 'g')]},
 LEG='<b class="c">빨간 밑줄</b> = 경주 정보(코스·규칙), <b class="v">초록</b> = 표현',
 MUST=[
  ("Do you know what the most challenging race in the world is?", [("what the most challenging race in the world is", 'g')], "간접의문문 의문사 + 주어 + 동사"),
  ("For this race, you need not only strength but also teamwork.", [("not only strength but also teamwork", 'g')], "not only A but also B"),
  ("It is one of the last wild areas on Earth!", [("one of the last wild areas", 'g')], "one of the + 복수명사"),
  ("Do you know when the teams find out the course for the year?", [("when the teams find out", 'g')], "간접의문문 when + 주어 + 동사"),
  ("During the race, each team goes through the wild by doing different activities.", [("each team goes", 'g'), ("by doing", 'g')], "each + 단수 동사 · by -ing"),
  ("They must not make fires or leave trash behind during the race.", [("must not", 'g')], "must not = 금지"),
  ("To join the event, all teams must follow a few rules.", [("To join", 'g')], "to부정사(목적)"),
  ("Every member must show that they are healthy.", [("Every member must show", 'g')], "every + 단수 · 접속사 that"),
  ("Also, each team must pass some tests that check their skills in using ropes, reading maps, and giving first aid.", [("tests that check", 'g')], "주격 관계대명사 that · 전치사 + 동명사"),
  ("The first team to finish the race wins.", [("to finish", 'g'), ("wins", 'g')], "to부정사(형용사적) · 주어 team → wins"),
  ("This wild journey is not only exciting but also meaningful.", [("not only exciting but also meaningful", 'g')], "not only A but also B"),
 ])
LN = sys.argv[1] if len(sys.argv) > 1 else '7'
cfg = L[LN]
def dlg(pid):
    out, cur = [], None
    for sp, en, ko in D[pid]:
        if sp == '#':
            if cur: out.append(cur)
            cur = {'t': en, 'rows': []}; continue
        hl = next((v for k, v in cfg['HL_C'].items() if en.startswith(k)), [])
        cur['rows'].append('<div class="ln"><span class="sp">%s</span><div><div class="en">%s</div><div class="ko">%s</div></div></div>' % (sp, mark(en, hl), E(ko)))
    out.append(cur); return out
KOR = {r[1]: r[2] for pid in cfg['dlg'] + cfg['body'] for r in D[pid]}
def must():
    mu = ''
    for en, hl, tag in cfg['MUST']:
        assert en in KOR, en
        mu += '<li><div class="en">%s</div><div class="ko">%s <span class="tg">%s</span></div></li>' % (mark(en, hl), E(KOR[en]), tag)
    return '<div class="box must%s">' % (' inl' if not cfg['body'] else '') + '<div class="bt">★ 꼭 외워야 하는 %s</div><ol>%s</ol></div>' % ('표현·문장' if not cfg['body'] else '문장 (주요 문법)', mu)
F = ''
if cfg['dlg']:
    used, hitc = set(), set()
    for b in sum((dlg(p) for p in cfg['dlg']), []):
        key = b['t'].rsplit(' · ', 1)[0]; used.add(key)
        if key == cfg.get('dsplit'): F += '\x00'
        F += '<div class="box"><div class="bt">%s</div>%s<div class="kok"><span>콕</span><div>%s</div></div></div>' % (E(b['t']), ''.join(b['rows']), cfg['KOK'][key])
    assert used == set(cfg['KOK']), used ^ set(cfg['KOK'])
    for pid in cfg['dlg']:
        for sp, en, ko in D[pid]:
            for k in cfg['HL_C']:
                if sp != '#' and en.startswith(k): hitc.add(k)
    assert hitc == set(cfg['HL_C']), set(cfg['HL_C']) - hitc
    F += ('<div class="box sum"><div class="bt">대화문 주요 표현 한눈에</div><table>' + cfg['SUMC'][0] + '</table><div class="kok"><span>함정</span><div>' + cfg['SUMC'][1] + '</div></div></div>')
    if not cfg['body']: F += must()
R = ''
if cfg['body']:
    R, hit, last = '<div>', set(), ''
    for pid in cfg['body']:
        if pid == cfg.get('dextra'):
            R += '\x01'
        for sp, en, ko in D[pid]:
            if sp == '#': R += '</div><div class="grp"><div class="sec">%s</div>' % E(en); last = 'sec'; continue
            if en in MK:
                if en == cfg.get('split'): R += '</div>' + '\x00' + '<div>'; last = ''
                R += '</div><div class="grp"><div class="sec">%s</div>' % en; last = 'sec'
                if en in cfg.get('SEC', {}): R += '<div class="who"><span class="clue">%s</span></div>' % cfg['SEC'][en]
                continue
            if sp and sp in cfg.get('SIDE', {}):
                R += ('' if last in ('sec', 'h') else '</div><div class="grp">') + '<div class="who">%s<span class="clue">%s</span></div>' % (E(sp), cfg['SIDE'][sp]); last = 'h'
            if en in cfg.get('HEAD', {}):
                R += ('' if last == 'sec' else '</div><div class="grp">') + '<div class="who">%s <span class="wk">%s</span><span class="clue">%s</span></div>' % (E(en), E(ko), cfg['HEAD'][en]); last = 'h'; continue
            last = 'ln'
            hl = next(((k, v) for k, v in cfg['HL_R'].items() if en.startswith(k)), None)
            if hl: hit.add(hl[0])
            R += '<div class="ln"><div><div class="en">%s</div><div class="ko">%s</div></div></div>' % (mark(en, hl[1] if hl else []), E(ko))
    R += '</div>'
    if '\x01' in R:
        R, X = R.split('\x01'); R += '</div>'
        X = '<div class="box">' + X[len('</div>'):] + '</div>'
        F += X
    assert hit == set(cfg['HL_R']), set(cfg['HL_R']) - hit
    R += must()
FS = {'7': (11.2, 10.1), '8': (11.0, 10.8)}[LN]
if len(sys.argv) > 3: FS = (float(sys.argv[2]), float(sys.argv[3]))
CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wv.css')).read().replace('FS1', str(FS[0])).replace('FS2', str(FS[1]))
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;800&family=Noto+Serif:wght@400;700&display=swap" rel="stylesheet">'
SUB = '발산중2 · 비상(황종배) ' + cfg['title']
no = cfg['title'][:2]
pages = ''
if cfg['dlg']:
    pages += ('<div class="page"><div class="top"><b>' + no + ' 대화문 — 원문으로 읽고, 표현 콕!</b><span>' + SUB + '</span></div>'
      '<div class="guide"><b>이렇게 공부해요</b> ① 대화를 소리 내어 끝까지 읽기 ② 작은 해석은 막힐 때만 보기 ③ <b class="k">노란 표현</b>을 가리고 말해 보기 ④ <b>콕</b>에서 시험 포인트 확인</div>'
      '<div class="cols">' + F.split('\x00')[0] + '</div></div>')
    for part in F.split('\x00')[1:]:
        pages += ('<div class="page"><div class="top"><b>' + no + ' 대화문 (이어서)</b><span>' + SUB + '</span></div><div class="cols">' + part + '</div></div>')
if cfg['body']:
    pages += ('<div class="page p2"><div class="top"><b>' + no + ' 본문 — 원문으로 읽고, 핵심·문법 콕!</b><span>' + SUB + '</span></div>'
      '<div class="guide"><b>이렇게 공부해요</b> ① 본문을 처음부터 끝까지 소리 내어 읽기 ② <b class="g">노란 칠</b> = 문법, ' + cfg['LEG'] + ' ③ 빨간 콕 한 줄 말해 보기 ④ 맨 아래 ★ 문장은 꼭 외우기</div>'
      '<div class="cols">' + R.split('\x00')[0] + '</div></div>')
    for part in R.split('\x00')[1:]:
        pages += ('<div class="page p2"><div class="top"><b>' + no + ' 본문 (이어서)</b><span>' + SUB + '</span></div><div class="cols">' + part + '</div></div>')
doc = '<!doctype html><html><head><meta charset="utf-8">' + FONTS + CSS + '</head><body>' + pages + '</body></html>'
OUT = '/home/claude/out/bswv/'; os.makedirs(OUT, exist_ok=True)
name = '발산중2_시험세계관_비상%s과_원문판.pdf' % LN
open(OUT + 'l%s.html' % LN, 'w', encoding='utf-8').write(doc)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 794, 'height': 1123})
    pg.goto('file://' + OUT + 'l%s.html' % LN); pg.wait_for_timeout(1500)
    print(no, 'overflow', pg.evaluate("[...document.querySelectorAll('.cols')].map(c=>{var r=c.getBoundingClientRect();var m=0;[...c.querySelectorAll('*')].forEach(e=>{var q=e.getBoundingClientRect();m=Math.max(m,q.right-r.right,q.bottom-r.bottom)});return Math.round(m)})"),
          'free', pg.evaluate("[...document.querySelectorAll('.cols')].map(c=>{var r=c.getBoundingClientRect(),m=0;[...c.children].forEach(e=>{var q=e.getBoundingClientRect();if(q.left>r.left+r.width/2-5)m=Math.max(m,q.bottom)});return Math.round(r.bottom-m)})"))
    pg.pdf(path=OUT + name, prefer_css_page_size=True, print_background=True); b.close()

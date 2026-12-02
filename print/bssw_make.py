# 12/2 발산중2 기말 서술형 대비 프린트 (비상 황종배 7·8과 본문·대화·문법 + 외부지문 1·2·3) — 문제지 + 답지(채점 기준·해설)
# 선생님: 앱에 넣기 어려우니 프린트로 풀고 답지로 맞춤. 본문 인용은 check()로 앱 원문(work/bs_pass.txt)과 대조, 어법 고치기 지문만 일부러 틀리게 바꿈
import re, html, sys, os
from playwright.sync_api import sync_playwright
OUT = '/home/claude/out/bssw/'; os.makedirs(OUT, exist_ok=True)
PASS = re.sub(r'\s+', ' ', open('/home/claude/work/bs_pass.txt').read())
def BOX(*ps): return '<div class="box">' + ''.join('<p>%s</p>' % p for p in ps) + '</div>'
def LN(n=1): return '<div class="ln"></div>' * n
SEC = []   # (제목, [item]) / item = dict(src, stem, body, lines, ans, ex, orig)
def sec(t): SEC.append((t, []))
def it(src, stem, body, lines, ans, ex, orig=()):
    SEC[-1][1].append(dict(src=src, stem=stem, body=body, lines=lines, ans=ans, ex=ex, orig=orig))

sec('Ⅰ. 문법 서술형 (7과 so ~ that · too ~ to · enough to · 가주어 it / 8과 not only ~ but also · 수 일치 · 간접의문문)')
it('7과 문법', '다음 우리말과 뜻이 같도록 &lt;조건&gt;에 맞게 영어로 쓰시오.', BOX('그 빵은 너무 커서 그녀의 어깨를 덮는다.', '&lt;조건&gt; • so ~ that 구문을 쓸 것 • bread, cover, shoulder를 쓸 것 • 10단어로 쓸 것'), 1,
   'The bread is so big that it covers her shoulder.', 'so + 형용사 + that + 주어 + 동사(현재 3인칭 단수 covers). 단어 수 10개.', ['It is so big that it covers her shoulder.'])
it('7과 문법', '다음 문장을 too ~ to를 사용하여 같은 뜻이 되도록 바꿔 쓰시오.', BOX('He was so tired that he couldn\'t walk to the checkpoint.'), 1,
   'He was too tired to walk to the checkpoint.', 'so ~ that + 주어 + can\'t(couldn\'t) = too + 형용사 + to + 동사원형. 주어가 같으니 for him은 쓰지 않음.')
it('7과 문법', '다음 문장을 enough to를 사용하여 같은 뜻이 되도록 바꿔 쓰시오.', BOX('The boat was so strong that it could go across the rapid water.'), 1,
   'The boat was strong enough to go across the rapid water.', 'so ~ that + can(could) = 형용사 + enough + to. enough는 형용사 뒤(strong enough). enough strong ✘')
it('7과 문법', '다음 문장을 &lt;조건&gt;에 맞게 바꿔 쓰시오.', BOX('The road was so rough that we couldn\'t ride bikes on it.', '&lt;조건&gt; • too ~ to를 쓸 것 • 의미상 주어를 넣을 것'), 1,
   'The road was too rough for us to ride bikes on.', '주어가 다르면 for + 목적격(for us). 문장 주어(The road)와 같은 목적어 it은 빼고 전치사 on은 남김.\n채점: it을 남기면(on it) 감점, on을 빼면 감점')
it('7과 문법', '다음 문장을 가주어 It을 사용하여 바꿔 쓰시오.', BOX('To get together with family is always good.'), 1,
   'It is always good to get together with family.', 'To부정사 주어를 뒤로 보내고 그 자리에 가주어 It. 빈도부사 always는 be동사 뒤.')
it('7과 문법', '주어진 단어를 바르게 배열하여 문장을 완성하시오. (필요하면 어형을 바꿀 것)', BOX('( fun / it / be / enjoy / the food / with good people / to )', '→ ________________________________________ .'), 0,
   'It is fun to enjoy the food with good people.', '가주어 It + is(be → is) + 형용사 fun + 진주어 to enjoy ~.', ['It is fun to enjoy the food with good people.'])
it('7과 문법', '다음 우리말과 뜻이 같도록 &lt;조건&gt;에 맞게 영어로 쓰시오.', BOX('모든 팀이 몇 가지 규칙을 따르는 것은 중요하다.', '&lt;조건&gt; • 가주어 It으로 시작할 것 • important, for, all teams, follow, a few rules를 쓸 것'), 1,
   'It is important for all teams to follow a few rules.', 'It is + 형용사 + for + 의미상 주어 + to부정사. (본문: all teams must follow a few rules)')
it('8과 문법', '다음 우리말과 뜻이 같도록 영어로 쓰시오. (not only ~ but also를 쓸 것)', BOX('이 거친 여행은 신날 뿐만 아니라 의미 있다.'), 1,
   'This wild journey is not only exciting but also meaningful.', 'not only A but also B: A·B 같은 품사(형용사 exciting / meaningful).', ['This wild journey is not only exciting but also meaningful.'])
it('8과 문법', '다음 문장을 B as well as A를 사용하여 같은 뜻이 되도록 바꿔 쓰시오.', BOX('For this race, you need not only strength but also teamwork.'), 1,
   'For this race, you need teamwork as well as strength.', 'not only A but also B = B as well as A → 순서가 바뀜(teamwork가 앞).\n채점: strength as well as teamwork는 오답', ['For this race, you need not only strength but also teamwork.'])
it('8과 문법', '다음 문장 중 어법상 <u>틀린</u> 것을 모두 찾아 기호를 쓰고 바르게 고쳐 쓰시오.',
   BOX('ⓐ Not only the leader but also the members has to read maps.', 'ⓑ Both Minchan and Emil likes cultural traditions.', 'ⓒ Either you or Vivian is going to visit the hawker center.', 'ⓓ Neither the students nor the teacher was tired after the race.'), 2,
   'ⓐ has → have\nⓑ likes → like', 'ⓐ not only A but also B → B(the members, 복수)에 맞춤\nⓑ Both A and B → 복수\nⓒ Either A or B → B(Vivian)에 맞춤 is ✔ / ⓓ Neither A nor B → B(the teacher)에 맞춤 was ✔')
it('8과 문법', '두 문장을 &lt;예시&gt;처럼 한 문장으로 연결하시오.', BOX('&lt;예시&gt; I don\'t know. + Why did she leave? → I don\'t know why she left.',
   '(1) Do you know? + When do the teams find out the course?', '(2) I wonder. + Is the race very tough?', '(3) Can you tell me? + What did Lucy make for her friends?'), 3,
   '(1) Do you know when the teams find out the course?\n(2) I wonder if[whether] the race is very tough.\n(3) Can you tell me what Lucy made for her friends?',
   '간접의문문 = 의문사 + 주어 + 동사(do/does/did는 없애고 동사에 시제 반영: did make → made). 의문사가 없으면 if / whether + 주어 + 동사.')
it('8과 문법', '주어진 단어를 바르게 배열하여 대화를 완성하시오.', BOX('A: ( do / think / who / win / you / will / the race )?', 'B: I think Team Blue will win.'), 1,
   'Who do you think will win the race?', 'think·believe·guess가 있으면 의문사를 맨 앞으로. 의문사(who)가 주어라 바로 will win.\n채점: Do you think who ~ 는 오답')

sec('Ⅱ. 교과서 본문·대화 서술형 (7과 A Taste of the World · 8과 The Last Wild Race)')
it('7과 대화', '대화의 흐름에 맞게 빈칸에 알맞은 말을 &lt;조건&gt;에 맞게 쓰시오.', BOX('A: ______________________________ (한라산에 올라가 본 적 있니?)', 'B: No, I haven\'t. Have you?', 'A: No, but I\'m going to go there with my uncle this weekend.', '&lt;조건&gt; • 현재완료를 쓸 것 • climb, Hallasan을 쓸 것'), 1,
   'Have you climbed Hallasan?', '경험 묻기: Have you + 과거분사 ~? → 대답 No, I haven\'t.', ['Have you climbed Hallasan?', 'No, but I\'m going to go there with my uncle this weekend.'])
it('7과 대화', '빈칸에 들어갈 음식을 권하는 말을 4단어로 쓰시오.', BOX('A: I\'m so hungry, but it\'s only 10 a.m.', 'B: Didn\'t you eat anything in the morning?', 'A: No. I woke up late, so I couldn\'t.', 'B: I brought some sandwiches. ____________________?', 'A: Oh, that would be great. Thank you.'), 0,
   'Would you like some?', '음식 권하기 Would you like some (~)? → 수락 That would be great.', ['I brought some sandwiches.', 'Oh, that would be great.'])
it('7과 본문', '다음 질문에 본문의 표현을 이용하여 완전한 영어 문장으로 답하시오.', BOX('Q: According to Minchan, what else is gimjang about besides making kimchi?'), 1,
   'It\'s[It is] also about spending time with family.', '본문: Gimjang is more than making kimchi. It\'s also about spending time with family.\n채점: Gimjang is also about ~ 도 정답', ['It\'s also about spending time with family.'])
it('7과 본문', '다음 글의 내용과 일치하도록 요약문의 빈칸에 알맞은 말을 주어진 첫 글자로 시작하여 쓰시오.',
   BOX('In Azerbaijan, people put a big flatbread on the bride\'s shoulder because they believe it brings (A) g________ l________. On special days, the bread is made bigger, so everyone in the community gets together to (B) b________ it. This makes the community (C) s________.'), 1,
   '(A) good luck (B) bake (C) stronger', '본문: putting the bread over the shoulder brings good luck / Baking the bread together makes our community stronger.',
   ['We believe that putting the bread over the shoulder brings good luck.', 'Baking the bread together makes our community stronger.'])
it('7과 본문 · 어법', '다음 글에서 어법상 <u>틀린</u> 곳 3개를 찾아 바르게 고쳐 쓰시오.',
   BOX('Hawkers are people who sells food on the street. They formed the hawker centers and these centers have become a huge food community. These centers are so popular that they are always full of people. My friends and I are from different countries. Sometimes, we share the tables with strangers and end up become friends. It is fun enjoy the food with good people.'), 3,
   'sells → sell\nbecome → becoming\nenjoy → to enjoy', '주격 관계대명사 who의 선행사 people(복수) → sell / end up + 동명사(결국 ~하게 되다) / 가주어 It ~ 진주어 to부정사')
it('7과 본문', '다음 글을 읽고, 빈칸에 알맞은 말을 본문에서 찾아 쓰시오.', BOX('Vivian loves the hawker culture because it is ________ to enjoy the food with ________ ________.'), 1,
   'fun / good people', '본문: It is fun to enjoy the food with good people. That\'s why I love this hawker culture.', ['It is fun to enjoy the food with good people.'])
it('8과 본문', '다음 질문에 완전한 영어 문장으로 답하시오.', BOX('Q: When do the teams find out the course for the year?'), 1,
   'They find out the course (for the year) just a day before the race.', '본문: Do you know when the teams find out the course for the year? Just a day before the race!\n채점: just는 없어도 정답, a day before the race가 꼭 들어가야 함',
   ['Do you know when the teams find out the course for the year?', 'Just a day before the race!'])
it('8과 본문', '다음 표의 빈칸 (A)~(D)에 알맞은 말을 본문에서 찾아 한 단어로 쓰시오.',
   BOX('<table class="tb"><tr><th>팀 구성</th><td>A team of four must have at least (A) ________ man and one woman.</td></tr><tr><th>건강</th><td>Every member must show that they are (B) ________.</td></tr><tr><th>테스트</th><td>using ropes, reading (C) ________, and giving first aid</td></tr><tr><th>완주</th><td>Each team must reach every (D) ________.</td></tr></table>'), 1,
   '(A) one (B) healthy (C) maps (D) checkpoint', '본문 ❸ 규칙 부분', ['a team of four must have at least one man and one woman.', 'Every member must show that they are healthy.', 'To finish the race, each team must reach every checkpoint.'])
it('8과 본문 · 어법', '다음 글의 밑줄 친 ⓐ~ⓔ 중 어법상 <u>틀린</u> 것 2개를 찾아 기호를 쓰고 바르게 고쳐 쓰시오.',
   BOX('Do you know ⓐ<u>what is the most challenging race</u> in the world? It is "The Last Wild Race"! For this race, you need not only strength but also ⓑ<u>teamwork</u>. During the race, each team goes through the wild by doing different activities. They walk on rough ground, ride bikes on tough roads, and ⓒ<u>rowing</u> boats on rapid water. They must not ⓓ<u>make</u> fires or leave trash behind during the race. Everyone ⓔ<u>should protect</u> the natural environment of Southern Patagonia.'), 2,
   'ⓐ what the most challenging race is\nⓒ rowing → row', 'ⓐ 간접의문문 = 의문사 + 주어 + 동사(what the most challenging race in the world is)\nⓒ walk, ride와 나란히(병렬) → row')

sec('Ⅲ. 외부지문 서술형 (Reading Material 1 · 2 · 3)')
it('외부지문 1', '다음 글을 읽고, 표의 빈칸 (A)~(D)에 알맞은 말을 본문에서 찾아 한 단어로 쓰시오.',
   BOX('<table class="tb"><tr><th>나라</th><th>비유</th><th>대화 방식</th></tr><tr><td>Japan</td><td>(A) ________</td><td>Each person waits for their (B) ________.</td></tr><tr><td>America</td><td>basketball</td><td>When someone hesitates, another person (C) ________.</td></tr><tr><td>Italy</td><td>(D) ________</td><td>People use a lot of hand gestures.</td></tr></table>'), 1,
   '(A) bowling (B) turn (C) interrupts (D) rugby', '본문: Japanese conversations are like bowling. Each person waits for their turn ~ / When someone hesitates, another person interrupts. / Italian conversations are like rugby.\n채점: (C) interrupt(s 빠짐)는 감점',
   ['Japanese conversations are like bowling.', 'Each person waits for their turn, just like bowlers.', 'When someone hesitates, another person interrupts.', 'Italian conversations are like rugby.'])
it('외부지문 1', '다음 우리말과 뜻이 같도록 &lt;조건&gt;에 맞게 영어로 쓰시오.', BOX('이탈리아 사람들은 끼어드는 것을 대화에 대한 관심의 표시로 받아들이는 경향이 있다.', '&lt;조건&gt; • tend to, take A as B를 쓸 것 • interruptions, a sign of interest, in the conversation을 쓸 것'), 1,
   'Italians tend to take interruptions as a sign of interest in the conversation.', 'tend to + 동사원형(~하는 경향이 있다) / take A as B(A를 B로 받아들이다).', ['Italians tend to take interruptions as a sign of interest in the conversation'])
it('외부지문 2', '다음 질문에 본문의 표현을 이용하여 Because로 시작하는 영어 문장으로 답하시오.', BOX('Q: Why didn\'t insurance companies want to give life insurance policies to the astronauts?'), 1,
   'Because it was (simply) too risky.', '본문: However, insurance companies did not want to give life insurance policies to these astronauts. It was simply too risky.\n채점: Because going to space was (incredibly) dangerous[too risky]. 도 정답', ['It was simply too risky.'])
it('외부지문 2', '다음 글의 내용과 일치하도록 빈칸에 알맞은 말을 주어진 첫 글자로 시작하여 쓰시오.',
   BOX('The astronauts signed thousands of (A) a____________. On the day of the launch, their friends had the envelopes (B) s__________ with the date. If the astronauts did not return from the moon, their families could (C) s________ them.'), 1,
   '(A) autographs (B) stamped (C) sell', 'have + 목적어 + 과거분사(봉투가 도장 \'찍히게\' 하다) → stamped.',
   ['They signed thousands of autographs for eager fans.', 'to have the envelopes stamped with the date.', 'If the astronauts did not return from the moon, their families could sell them.'])
it('외부지문 2 · 어법', '다음 문장에서 어법상 <u>틀린</u> 부분을 찾아 바르게 고쳐 쓰고, 그 이유를 우리말로 쓰시오.', BOX('They wanted to make sure if they died, their families would take care of.'), 2,
   'would take care of → would be taken care of\n이유: 가족이 \'돌봄을 받는\' 것이므로 수동태(be + 과거분사)', '본문: their families would be taken care of. 동사구 take care of의 수동태 = be taken care of (of를 빼지 않음).',
   ['They wanted to make sure if they died, their families would be taken care of.'])
it('외부지문 3', '다음 우리말과 뜻이 같도록 &lt;조건&gt;에 맞게 영어로 쓰시오.', BOX('칼리스토는 너무 아름다워서 신들의 왕인 제우스가 그녀와 사랑에 빠졌다.', '&lt;조건&gt; • so ~ that을 쓸 것 • Zeus, the king of the gods, fall in love with를 쓸 것 (필요하면 어형을 바꿀 것)'), 1,
   'Callisto was so beautiful that Zeus, the king of the gods, fell in love with her.', 'so + 형용사 + that + 주어 + 동사(과거 fell). 끝의 her 꼭 넣기.\n채점: fall(현재) 감점, her 빠지면 감점', ['Callisto was so beautiful that Zeus, the king of the gods, fell in love with her'])
it('외부지문 3 · 어법', '다음 글의 밑줄 친 ⓐ~ⓔ 중 어법상 <u>틀린</u> 것 3개를 찾아 기호를 쓰고 바르게 고쳐 쓰시오.',
   BOX('One day, she happened ⓐ<u>seeing</u> Callisto in the forest. She thought this was the perfect moment to get back at Callisto for ⓑ<u>steal</u> her husband. So she turned Callisto ⓒ<u>into</u> an ugly bear. ... Arcas grew up ⓓ<u>to be</u> a strong hunter. One day while hunting in the forest, he ran into a huge bear. How ⓔ<u>happily</u> she was to see her son!'), 3,
   'ⓐ seeing → to see\nⓑ steal → stealing\nⓔ happily → happy', 'ⓐ happen to + 동사원형(우연히 ~하다) / ⓑ 전치사 for 뒤 동명사 / ⓔ be동사(was)의 보어 → 형용사 happy (How happy she was ~!)\nⓒ turn A into B ✔ / ⓓ grow up to be ✔')
it('외부지문 3', '다음 질문에 완전한 영어 문장으로 답하시오.', BOX('Q: Why did Zeus turn Arcas into a bear?'), 1,
   'He turned Arcas into a bear to save the woman he loved[Callisto].', '본문: To save the woman he loved, Zeus turned Arcas into a bear, too. → 목적의 to부정사.\n채점: To save the woman he loved[Callisto]. 처럼 짧게 써도 정답', ['To save the woman he loved, Zeus turned Arcas into a bear, too.'])

bad = 0
for t, its in SEC:
    for x in its:
        for s in x['orig']:
            if re.sub(r'\s+', ' ', s) not in PASS: print('NOT IN TEXT:', s); bad += 1
if bad: sys.exit('원문 대조 실패')
N = sum(len(i) for _, i in SEC)
CSS = """@page{size:A4;margin:12mm 12mm 14mm} body{font-family:'Noto Sans KR',sans-serif;font-size:12px;color:#111;line-height:1.5}
.hd{border:2px solid #222;border-radius:8px;padding:8px 12px;margin-bottom:10px;display:flex;justify-content:space-between;align-items:center}
.hd b{font-size:18px} .hd span{font-size:12px;color:#444}
h2{font-size:13px;background:#eef2f7;border-left:5px solid #1b3a6b;padding:4px 8px;margin:14px 0 8px}
.q{break-inside:avoid;margin:0 0 12px} .q .st{font-weight:700} .q .src{font-weight:400;color:#888;font-size:10.5px;margin-left:4px}
.box{border:1px solid #888;border-radius:5px;padding:5px 10px;margin:5px 0;font-family:'Noto Serif','Noto Sans KR',serif;font-size:12.5px} .box p{margin:2px 0}
.ln{border-bottom:1px solid #999;height:24px;margin:2px 4px} .tb{border-collapse:collapse;width:100%;font-family:'Noto Sans KR';font-size:11.5px} .tb td,.tb th{border:1px solid #aaa;padding:3px 6px} .tb th{background:#f4f4f4;white-space:nowrap}
.a{break-inside:avoid;margin:0 0 9px;border-bottom:1px dashed #ccc;padding-bottom:6px} .a .an{font-family:'Noto Serif',serif;font-size:13px;color:#b91c1c;font-weight:700;white-space:pre-line;margin:2px 0 2px 14px}
.a .ex{white-space:pre-line;color:#333;font-size:11.5px;margin-left:14px}"""
def qhtml():
    out, n = [], 0
    for t, its in SEC:
        out.append('<h2>%s</h2>' % t)
        for x in its:
            n += 1
            out.append('<div class="q"><div class="st">%d. %s<span class="src">[%s]</span></div>%s%s</div>' % (n, x['stem'], x['src'], x['body'], LN(x['lines'])))
    return ''.join(out)
def ahtml():
    out, n = [], 0
    for t, its in SEC:
        out.append('<h2>%s</h2>' % t)
        for x in its:
            n += 1
            out.append('<div class="a"><b>%d.</b> <span class="src" style="color:#888;font-size:10.5px">[%s]</span><div class="an">%s</div><div class="ex">%s</div></div>' % (n, x['src'], html.escape(x['ans']), html.escape(x['ex'])))
    return ''.join(out)
HD = '<div class="hd"><div><b>발산중2 기말 서술형 대비 %s</b><br><span>비상(황종배) 7·8과 본문·대화·문법 + 외부지문 1·2·3 · %d문항</span></div><span>이름 ______________ &nbsp; 점수 ______</span></div>'
docs = {'문제': HD % ('', N) + qhtml(), '답지': HD.replace('이름 ______________ &nbsp; 점수 ______', '정답 · 채점 기준 · 해설') % ('— 답지', N) + ahtml()}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    for k, body in docs.items():
        f = OUT + 'bssw_%s.html' % k
        open(f, 'w', encoding='utf-8').write('<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body>%s</body></html>' % (CSS, body))
        pg.goto('file://' + f); pg.wait_for_timeout(600)
        pg.pdf(path=OUT + '발산중2_기말_서술형대비_%s.pdf' % k, format='A4', print_background=True,
               display_header_footer=True, header_template='<span></span>', footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#888">발산중2 기말 서술형 대비 · <span class="pageNumber"></span> / <span class="totalPages"></span></div>')
    b.close()
print('ok', N)

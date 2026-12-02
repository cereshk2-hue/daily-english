# 12/2 발산중2 외부지문 4 (Reading Material 4 · 9일 만의 여왕, 레이디 제인 그레이 · 24문장)
# 원본: 선생님이 보낸 구문 분석지 PDF(13쪽) → /home/claude/work/bsrm4/src.pdf · 원문은 orig.txt(pdftotext)와 assert로 대조
TITLE = '9일 만의 여왕, 레이디 제인 그레이'
S = [
 ("Wouldn't it be great to be a queen or king?", "여왕이나 왕이 되는 것은 멋지지 않을까?"),
 ("Although many people wish for this, it is not always great.", "비록 많은 사람들이 이것을 바라지만, 그것이 항상 멋진 것은 아니다."),
 ("Take the example of Lady Jane Grey, a queen of England for only nine days.", "겨우 9일 동안 영국의 여왕이었던 레이디 제인 그레이의 예를 들어 보자."),
 ("During Jane's lifetime, England was not stable.", "제인이 살던 시대에 영국은 안정적이지 않았다."),
 ("Powerful families fought one another over religion.", "권력 있는 가문들이 종교를 두고 서로 싸웠다."),
 ("Jane's great uncle was King Henry VIII.", "제인의 종조부는 헨리 8세였다."),
 ("Henry wanted to divorce his first wife.", "헨리는 첫 번째 아내와 이혼하고 싶었다."),
 ("The Catholic religion did not allow this.", "가톨릭은 이것을 허락하지 않았다."),
 ("So Henry rejected the Catholic religion.", "그래서 헨리는 가톨릭을 거부했다."),
 ("He made England a Protestant nation.", "그는 영국을 개신교 국가로 만들었다."),
 ("Henry's only son, Edward VI, was raised Protestant.", "헨리의 외아들인 에드워드 6세는 개신교도로 길러졌다."),
 ("When Henry died, Edward became king.", "헨리가 죽자 에드워드가 왕이 되었다."),
 ("Edward was often sick, and he died at the age of fifteen.", "에드워드는 자주 아팠고 15살에 죽었다."),
 ("In his will, he nominated Jane as his successor.", "그의 유언장에서 그는 제인을 후계자로 지명했다."),
 ("One reason for this was that Mary, his half-sister, was Catholic, while Jane was a Protestant.", "이것의 한 가지 이유는 그의 이복 누나인 메리가 가톨릭 신자였던 반면, 제인은 개신교도였다는 것이다."),
 ("Jane was named queen instead of Mary.", "제인이 메리 대신 여왕으로 지명되었다."),
 ("However, Mary had a lot of support from powerful Catholic families.", "하지만 메리는 권력 있는 가톨릭 가문들로부터 많은 지지를 받았다."),
 ("She was able to raise a large army.", "그녀는 대규모 군대를 일으킬 수 있었다."),
 ("Jane's supporters left her out of fear.", "제인의 지지자들은 두려움 때문에 그녀를 떠났다."),
 ("Jane was quickly abandoned in nine days, and Mary was proclaimed queen.", "제인은 9일 만에 빠르게 버림받았고, 메리가 여왕으로 선포되었다."),
 ("At first, Mary did not want to harm Jane.", "처음에 메리는 제인을 해치고 싶어 하지 않았다."),
 ("But Jane's father fought against Queen Mary's army.", "하지만 제인의 아버지가 메리 여왕의 군대에 맞서 싸웠다."),
 ("Mary had no choice but to execute Jane and her father.", "메리는 제인과 그녀의 아버지를 처형할 수밖에 없었다."),
 ("Jane was only seventeen years old.", "제인은 겨우 17살이었다."),
]
E = [s for s, _ in S]
K = [k for _, k in S]
assert len(S) == 24
import re
_o = open('/home/claude/srcrepo/gen/bsrm4/orig.txt', encoding='utf-8').read().replace('’', "'").replace('\x0c', '')
_o = [x.strip() for x in re.split(r'\s\d{1,2}\s', ' ' + _o.strip() + ' ') if x.strip()]
assert _o == E, [(a, b) for a, b in zip(_o, E) if a != b]
VOC = [("stable", "안정된 (↔ unstable)"), ("religion", "종교"), ("great uncle", "종조부 (할아버지·할머니의 형제)"), ("divorce", "이혼하다 (divorce with ✘)"),
       ("allow", "허락하다"), ("reject", "거부하다"), ("Protestant", "개신교(도)(의)"), ("Catholic", "가톨릭(교도)(의)"), ("nation", "국가, 나라"),
       ("raise", "기르다; (군대를) 일으키다"), ("at the age of", "~살에"), ("will", "유언(장) (명사)"), ("nominate", "지명하다 (= appoint)"),
       ("successor", "후계자 (succeed 뒤를 잇다)"), ("half-sister", "이복 자매(누나·여동생)"), ("while", "반면에 (대조) / ~하는 동안"), ("instead of", "~ 대신에"),
       ("support", "지지; 지지하다"), ("supporter", "지지자"), ("be able to", "~할 수 있다 (= can)"), ("army", "군대"), ("out of fear", "두려움 때문에"),
       ("abandon", "버리다"), ("proclaim", "선포하다 (= announce)"), ("at first", "처음에는"), ("harm", "해치다"), ("fight against", "~에 맞서 싸우다"),
       ("have no choice but to", "~할 수밖에 없다"), ("execute", "처형하다"), ("wish for", "~을 바라다"), ("lifetime", "일생, 생애"),
       ("one another", "서로 (= each other)"), ("fight over", "~을 두고 싸우다"), ("take the example of", "~의 예를 들다")]

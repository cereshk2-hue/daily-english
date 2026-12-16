import sys
from playwright.sync_api import sync_playwright
D = '/home/claude/work/djvx/'
ns = [int(a) for a in sys.argv[1:]] or [1, 2, 3, 4, 5, 6, 7]
FT = '<div style="width:100%;text-align:center;font-size:8pt;font-family:sans-serif">2학년 &nbsp; 영어Ⅱ &nbsp; 어휘변형 모의고사 {n}회 &nbsp; <span class="pageNumber"></span>/<span class="totalPages"></span></div>'
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    for n in ns:
        pg.goto('file://%sset%d.html' % (D, n)); pg.wait_for_timeout(1200)
        pg.pdf(path=('%s대진고2_실전기출_어휘변형모의고사_%d회.pdf' % (D, n)) if n <= 3 else ('%s대진고2_기말_최종예상_%d회.pdf' % (D, n - 3)) if n <= 5 else D + ('대진고2_기말_약점보완.pdf' if n == 6 else '대진고2_기말_최종예상_3회.pdf'), format='A4', print_background=True, prefer_css_page_size=True,
               display_header_footer=True, header_template='<div></div>', footer_template=(FT.replace('{n}', str(n)) if n <= 3 else FT.replace('어휘변형 모의고사 {n}회', '기말 최종 예상 %d회' % (n - 3)) if n <= 5 else FT.replace('어휘변형 모의고사 {n}회', '기말 약점 보완' if n == 6 else '기말 최종 예상 3회')), margin={'top': '11mm', 'bottom': '13mm', 'left': '11mm', 'right': '11mm'})
    pg.goto('file://%skey.html' % D); pg.wait_for_timeout(800); pg.pdf(path=D + '대진고2_실전기출_어휘변형모의고사_정답표.pdf', format='A4', print_background=True)
    b.close()

import sys
from playwright.sync_api import sync_playwright
D = '/home/claude/work/djfin/'
ns = [int(a) for a in sys.argv[1:]] or [1, 2, 3, 4, 5]
FT = '<div style="width:100%;text-align:center;font-size:8pt;font-family:sans-serif">2학년 &nbsp; 영어Ⅱ &nbsp; 실전 모의고사 {n}회 &nbsp; <span class="pageNumber"></span>/<span class="totalPages"></span></div>'
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    for n in ns:
        pg.goto('file://%sset%d.html' % (D, n)); pg.wait_for_timeout(1200)
        pg.pdf(path='%s대진고2_기말대비_실전모의고사_%d회.pdf' % (D, n), format='A4', print_background=True, prefer_css_page_size=True,
               display_header_footer=True, header_template='<div></div>', footer_template=FT.replace('{n}', str(n)), margin={'top': '11mm', 'bottom': '13mm', 'left': '11mm', 'right': '11mm'})
    pg.goto('file://%skey.html' % D); pg.wait_for_timeout(800); pg.pdf(path=D + '대진고2_기말대비_실전모의고사_정답표.pdf', format='A4', print_background=True)
    b.close()

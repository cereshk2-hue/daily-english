import sys
from playwright.sync_api import sync_playwright
D = '/home/claude/work/jdgx/'
FT = '<div style="width:100%;text-align:center;font-size:8pt;font-family:sans-serif">저동고1 공통영어2 · 3·4과 기출 믹스 {n}회 &nbsp; <span class="pageNumber"></span>/<span class="totalPages"></span></div>'
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    for n in (1, 2, 3):
        pg.goto('file://%sset%d.html' % (D, n)); pg.wait_for_timeout(1500)
        pg.pdf(path='%s저동고1_3·4과_기출믹스_%d회.pdf' % (D, n), format='A4', print_background=True, prefer_css_page_size=True,
               display_header_footer=True, header_template='<div></div>', footer_template=FT.replace('{n}', str(n)), margin={'top': '11mm', 'bottom': '13mm', 'left': '11mm', 'right': '11mm'})
    pg.goto('file://%skey.html' % D); pg.wait_for_timeout(800); pg.pdf(path=D + '저동고1_3·4과_기출믹스_정답표.pdf', format='A4', print_background=True)
    b.close()

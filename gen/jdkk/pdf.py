from playwright.sync_api import sync_playwright
D = '/home/claude/work/jdkk/'
NAMES = {'jd-kk3': '교과서3과', 'jd-kk4': '교과서4과', 'jd-kkm1': '10월모고_20-29번', 'jd-kkm2': '10월모고_30-35번', 'jd-kkm3': '10월모고_36-40번'}
FT = '<div style="width:100%;text-align:center;font-size:8pt;font-family:sans-serif">저동고1 내용 꿰뚫기 · {n} &nbsp; <span class="pageNumber"></span>/<span class="totalPages"></span></div>'
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    for tid, nm in NAMES.items():
        pg.goto('file://%s%s.html' % (D, tid)); pg.wait_for_timeout(1500)
        pg.pdf(path='%s저동고1_내용꿰뚫기_%s.pdf' % (D, nm), format='A4', print_background=True, prefer_css_page_size=True, display_header_footer=True,
               header_template='<div></div>', footer_template=FT.replace('{n}', nm.replace('_', ' ')), margin={'top': '11mm', 'bottom': '13mm', 'left': '11mm', 'right': '11mm'})
    pg.goto('file://%skey.html' % D); pg.wait_for_timeout(800); pg.pdf(path=D + '저동고1_내용꿰뚫기_정답표.pdf', format='A4', print_background=True)
    b.close()

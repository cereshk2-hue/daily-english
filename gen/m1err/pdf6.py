# 6과 본문 오류 고치기 정답·해설 PDF
import sys, html, importlib.util
spec = importlib.util.spec_from_file_location('g', '/home/claude/srcrepo/gen/m1err/gen6.py')
src = open('/home/claude/srcrepo/gen/m1err/gen6.py').read(); Q = eval(src[src.index('Q = [') + 4:src.index('\n]\n') + 2])
from playwright.sync_api import sync_playwright
e = html.escape
rows = ''.join('<div class="q"><b>%02d</b><p class="s">%s</p><p class="a">→ %s</p><p class="x">%s</p></div>' % (i + 1, e(s), e(a), e(x)) for i, (s, a, x) in enumerate(Q))
doc = '''<!doctype html><html><head><meta charset="utf-8"><style>@page{size:A4;margin:13mm 12mm}body{font-family:"Noto Sans KR",sans-serif;font-size:9.8pt;line-height:1.5}h1{font-size:15pt;margin:0}.sub{color:#666;font-size:9pt;margin:2px 0 10px}
.cols{columns:2;column-gap:7mm}.q{break-inside:avoid;border:1px solid #c9cfe0;border-radius:8px;padding:6px 9px;margin:0 0 8px}.q b{color:#2b4bb8;font-size:11pt}.s{margin:2px 0;color:#777;text-decoration:line-through}.a{margin:2px 0;font-weight:700;color:#1d6b3a}.x{margin:2px 0 0;font-size:9pt;background:#fffbe8;border-radius:5px;padding:2px 6px}</style></head><body>
<h1>6과 본문 오류 고치기 · 정답과 해설</h1><div class="sub">중산중1 동아(윤정미) 6. Good for the Earth, Good for Us · Reading 연습 문제 2 (23문장, 모두 틀린 곳 있음)</div><div class="cols">%s</div></body></html>''' % rows
open('/home/claude/out/m1err/fx6.html', 'w').write(doc)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto('file:///home/claude/out/m1err/fx6.html'); pg.wait_for_timeout(700)
    pg.pdf(path='/home/claude/out/m1err/Jungsan_M1_L6_fix_answers.pdf', format='A4', print_background=True); b.close()
print(len(Q))

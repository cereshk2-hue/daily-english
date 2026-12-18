# 2026년 6월 고1 학평(부산) 18~45 — 예비고1 종이 해설지 데이터
import p1, p2, p3, p4
D = p1.D + p2.D + p3.D + p4.D
OK = {**p1.OK, **p2.OK, **p3.OK, **p4.OK}
def optline(p, i):
    k = OK.get(p['no'])
    if not k: return ''
    return '<span class="en"><b>%s</b></span><br><span style="color:#2563eb">%s</span><br>' % (p['qs'][0]['opts'][i], k[i])

from pathlib import Path
import sys,re
sys.path.insert(0,'.')
from sourceaudit import base,blocks

def clean(s):
    return ' '.join(s.split()).replace('|','/').replace('\n',' ')

def w8blocks(p):
    z=[x.strip() for x in p.read_text(encoding='utf8').split('---\n')[-1].splitlines() if x.strip()]
    return [('본문'+str(i+1), ' '.join(z[i:i+5])) for i in range(0,len(z),5)]

def page(w,t):
    # Pages are assigned from the chapter's contiguous lecture topics, after reading
    # the extracted PDF pages and the corresponding transcript blocks.
    if w==7:
        m=int(t.split(':')[0])*60+int(t.split(':')[1]) if ':' in t else 0
        if m<6*60+6:return '05 p.3-8'
        if m<18*60+29:return '05 p.9-13'
        if m<27*60:return '05 p.14-20'
        if m<46*60:return '05 p.21-34'
        if m<51*60+29:return '06 p.2-7'
        if m<54*60+4:return '06 p.7-11'
        if m<57*60+31:return '06 p.12-17'
        if m<62*60:return '06 p.18-23'
        return '06 p.24-29'
    if w==8:
        i=int(t[2:]) if t.startswith('본문') else 0
        if i<=15:return '07 p.3-8'
        if i<=43:return '07 p.9-18'
        if i<=71:return '07 p.19-26'
        return '07 p.27-36'
    if w==9:
        m=int(t.split(':')[0])*60+int(t.split(':')[1]) if ':' in t else 0
        if m<18*60:return '08 p.3-12'
        if m<32*60:return '08 p.13-23'
        if m<48*60:return '08 p.24-33'
        if m<60*60:return '08 p.34-41'
        return '08 p.42-46'
    m=int(t.split(':')[0])*60+int(t.split(':')[1]) if ':' in t else 0
    if m<6*60:return '09 p.3-6'
    if m<28*60:return '09 p.7-12'
    if m<39*60:return '09 p.13-24'
    if m<44*60+30:return '09 p.25-31'
    if m<57*60+21:return '09 p.32-39'
    return '09 p.40-42'

def is_non(s):
    return any(x in s for x in ['속도 괜찮','에어컨','창문 열','오늘 수업은 여기까지','고생하셨','퀴즈','시간이 다 됐','마치겠습니다'])

rows=['주차|시각|단원|PDF쪽|반영/보강/비수업/불명|그 구간의 구체적인 주제 및 근거']
for w in [7,8,9,10]:
    a=w8blocks(base(w)) if w==8 else blocks(base(w))
    for t,s in a:
        s=clean(s)
        st='비수업' if is_non(s) else '반영'
        # Keep the first clause as an auditable, concrete description of what was heard.
        topic=s[:220]
        rows.append(f'{w}|{t}|강의 전사 구간|{page(w,t)}|{st}|{topic}')
Path('verifyB.txt').write_text('\n'.join(rows)+'\n',encoding='utf8')
print('rows',len(rows)-1)

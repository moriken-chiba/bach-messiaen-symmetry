import json, math
th=json.load(open('theory.json')); st=json.load(open('stats.json'))
B='#3b5bdb'; O='#d9480f'; G='#0ca678'; GR='#9aa3b5'; LG='#e3e6ec'; INK='#1b2333'
NAMES=['C','C♯','D','E♭','E','F','F♯','G','A♭','A','B♭','B']
def clock(cx,cy,r,pcs,col=B,label=None,sub=None,small=False):
    o=[f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{LG}" stroke-width="1.2"/>']
    pts=[]
    for k in range(12):
        a=math.radians(-90+30*k); x=cx+r*math.cos(a); y=cy+r*math.sin(a)
        if k in pcs: pts.append((x,y))
    if len(pts)>1:
        o.append('<polygon points="'+' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)+f'" fill="{col}" fill-opacity="0.10" stroke="{col}" stroke-width="1.4" stroke-linejoin="round"/>')
    for k in range(12):
        a=math.radians(-90+30*k); x=cx+r*math.cos(a); y=cy+r*math.sin(a)
        if k in pcs: o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{4.2 if not small else 3.6}" fill="{col}" stroke="#fff" stroke-width="1.5"/>')
        else: o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.2" fill="{GR}"/>')
        if not small:
            tx=cx+(r+12)*math.cos(a); ty=cy+(r+12)*math.sin(a)+3.5
            o.append(f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="middle" class="tk">{NAMES[k]}</text>')
    if label: o.append(f'<text x="{cx}" y="{cy+r+(32 if not small else 22)}" text-anchor="middle" class="lab">{label}</text>')
    if sub: o.append(f'<text x="{cx}" y="{cy+r+(46 if not small else 35)}" text-anchor="middle" class="val">{sub}</text>')
    return ''.join(o)
STY='<style>svg.bm .tk{font:11px Inter,sans-serif!important;fill:#6b7385}svg.bm .lab{font:600 14px "Noto Sans CJK JP",sans-serif!important;fill:#1b2333}svg.bm .val{font:12.5px "Noto Sans CJK JP",sans-serif!important;fill:#59627a}svg.bm .ax{font:12.5px "Noto Sans CJK JP",sans-serif!important;fill:#59627a}svg.bm .axl{font:13px "Noto Sans CJK JP",sans-serif!important;fill:#3a4256}</style>'

out={}
# 図 3.1 メシアンの 7 旋法
modes=th['modes']; svg=[f'<svg class="chart bm" viewBox="0 0 640 400" xmlns="http://www.w3.org/2000/svg">{STY}']
pos=[(80,80),(240,80),(400,80),(560,80),(160,270),(320,270),(480,270)]
for i,(k,m) in enumerate(modes.items()):
    x,y=pos[i]; col=O if k in ('3','7') else B
    svg.append(clock(x,y,48,m['pcs'],col,f'第 {k} 旋法',f'{m["card"]} 音 · 移調 {m["transpositions"]} 通り'))
svg.append('</svg>'); out['modes']=''.join(svg)
# 図 3.2 減七の和音の 3 つの移調と八音音階
svg=[f'<svg class="chart bm" viewBox="0 0 640 200" xmlns="http://www.w3.org/2000/svg">{STY}']
for i,t in enumerate([0,1,2]):
    svg.append(clock(90+150*i,80,46,[(t+3*j)%12 for j in range(4)],B,f'減七の和音 (移調 {i+1})',None))
svg.append(clock(560,80,46,[0,1,3,4,6,7,9,10],O,'第 2 旋法 (八音音階)','移調 1 と 2 の和'))
svg.append('</svg>'); out['dim7']=''.join(svg)
# 図 5.1 コーパスごとの対称な響きの割合
C=[('palestrina','パレストリーナ','16 世紀後半'),('monteverdi','モンテヴェルディ','1590–1640 頃'),('bach','バッハ','1720 年代前後'),('haydn','ハイドン','18 世紀後半'),('mozart','モーツァルト','18 世紀後半'),('beethoven','ベートーヴェン','1800–1826')]
W=640; x0=170; x1=560; mx=5.0
svg=[f'<svg class="chart bm" viewBox="0 0 {W} 300" xmlns="http://www.w3.org/2000/svg">{STY}']
for v in range(0,6):
    x=x0+(x1-x0)*v/mx
    svg.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="14" y2="262" stroke="{LG}"/><text x="{x:.1f}" y="278" text-anchor="middle" class="ax">{v}%</text>')
for i,(k,n,era) in enumerate(C):
    y=26+i*40; s=st[k]; v=s['lt_share']*100; lo,hi=[c*100 for c in s['ci']]
    col=O if k=='bach' else B
    svg.append(f'<text x="{x0-10}" y="{y+4}" text-anchor="end" class="lab">{n}</text><text x="{x0-10}" y="{y+17}" text-anchor="end" class="val">{era} · {s["pieces"]} 曲</text>')
    svg.append(f'<rect x="{x0}" y="{y-8}" width="{(x1-x0)*v/mx:.1f}" height="16" rx="3" fill="{col}"/>')
    svg.append(f'<line x1="{x0+(x1-x0)*lo/mx:.1f}" x2="{x0+(x1-x0)*hi/mx:.1f}" y1="{y}" y2="{y}" stroke="{INK}" stroke-width="1.3"/>')
    for e in (lo,hi): svg.append(f'<line x1="{x0+(x1-x0)*e/mx:.1f}" x2="{x0+(x1-x0)*e/mx:.1f}" y1="{y-5}" y2="{y+5}" stroke="{INK}" stroke-width="1.3"/>')
    svg.append(f'<text x="{x0+(x1-x0)*hi/mx+8:.1f}" y="{y+4}" class="val">{v:.2f}%</text>')
svg.append(f'<text x="{(x0+x1)/2}" y="296" text-anchor="middle" class="axl">対称な響きが鳴っている時間の割合 (横線は曲単位のブートストラップによる 95% 区間)</text></svg>')
out['corpus']=''.join(svg)
# 図 5.2 句の終わりまでの拍数と対称な響き
bins=[('終止の和音',1,2233),('1 拍前',66,2233),('2 拍前',63,2233),('3 拍前',77,2233),('4–5 拍前',142,4257),('6–9 拍前',55,4956),('10 拍以上前',16,1279)]
W=640; y0=230; y1=20; mx=4.0; bw=56; gap=22; xs=80
svg=[f'<svg class="chart bm" viewBox="0 0 {W} 290" xmlns="http://www.w3.org/2000/svg">{STY}']
for v in range(0,5):
    y=y0-(y0-y1)*v/mx
    svg.append(f'<line x1="{xs-10}" x2="{xs+len(bins)*(bw+gap)}" y1="{y:.1f}" y2="{y:.1f}" stroke="{LG}"/><text x="{xs-16}" y="{y+3.5:.1f}" text-anchor="end" class="ax">{v}%</text>')
for i,(n,k,t) in enumerate(bins):
    v=k/t*100; x=xs+i*(bw+gap); h=(y0-y1)*v/mx
    col=O if 1<=i<=4 else B
    svg.append(f'<rect x="{x}" y="{y0-h:.1f}" width="{bw}" height="{h:.1f}" rx="3" fill="{col}"/>')
    svg.append(f'<text x="{x+bw/2}" y="{y0-h-6:.1f}" text-anchor="middle" class="val">{v:.2f}%</text>')
    svg.append(f'<text x="{x+bw/2}" y="{y0+16}" text-anchor="middle" class="ax">{n}</text>')
    svg.append(f'<text x="{x+bw/2}" y="{y0+30}" text-anchor="middle" class="ax">{t:,} 拍</text>')
svg.append(f'<text x="14" y="{(y0+y1)/2}" text-anchor="middle" class="axl" transform="rotate(-90 14 {(y0+y1)/2})">対称な響きを含む拍の割合</text>')
svg.append(f'<text x="{xs+len(bins)*(bw+gap)/2-10}" y="282" text-anchor="middle" class="axl">句の終わり (フェルマータ) までの距離</text></svg>')
out['phrase']=''.join(svg)
json.dump(out,open('charts.json','w'),ensure_ascii=False)
print({k:len(v) for k,v in out.items()})

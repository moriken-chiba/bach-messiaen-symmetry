"""図 3.3: 綴りの空間 (完全五度の列) から鍵盤の空間への写像 φ(n) = 7n mod 12 → charts.json に 'fifths' を追加"""
import json
names={-4:'A♭',-3:'E♭',-2:'B♭',-1:'F',0:'C',1:'G',2:'D',3:'A',4:'E',5:'B',6:'F♯',7:'C♯',8:'G♯'}
PC=['C','C♯/D♭','D','E♭','E','F','F♯','G','G♯/A♭','A','B♭','B']
W=640; x0=40; dx=(W-80)/12
def top(n): return x0+(n+4)*dx
def bot(i): return x0+dx/2+i*( (W-80-dx)/11 )
# 下の段は完全五度の順 (A♭ から): i = (n+4) mod 12
order=[(7*n)%12 for n in range(-4,8)]   # 鍵盤の音高類
NAV='#1f2a44'; OR='#c9772b'; GR='#9aa1b0'
s=[f'<svg class="chart bm" viewBox="0 0 {W} 236" xmlns="http://www.w3.org/2000/svg"><style>svg.bm .lab{{font:600 13px "Noto Sans CJK JP",sans-serif!important;fill:#1b2333}}svg.bm .tk{{font:11px Inter,sans-serif!important;fill:#6b7385}}svg.bm .ax{{font:12px "Noto Sans CJK JP",sans-serif!important;fill:#59627a}}</style>']
s.append(f'<text x="{x0-6}" y="16" class="ax">綴りの空間 ℤ (完全五度の列、C = 0)</text>')
s.append(f'<text x="{x0-6}" y="226" class="ax">鍵盤の空間 ℤ₁₂ (12 の鍵。完全五度の順に並べた)</text>')
# 線
for n in range(-4,9):
    i=(n+4)%12; hot=n in (-4,8)
    xa=top(n); xb=bot(i)
    if n==8:
        s.append(f'<path d="M{xa:.1f},66 C{xa:.1f},130 {xb:.1f},120 {xb:.1f},166" fill="none" stroke="{OR}" stroke-width="2"/>')
    else:
        s.append(f'<line x1="{xa:.1f}" y1="66" x2="{xb:.1f}" y2="166" stroke="{OR if hot else GR}" stroke-width="{2 if hot else 1}"/>')
# 上の段
for n in range(-4,9):
    hot=n in (-4,8); x=top(n)
    s.append(f'<rect x="{x-18:.1f}" y="28" width="36" height="38" rx="4" fill="{"#fbe9da" if hot else "#fff"}" stroke="{OR if hot else "#c9ced8"}" stroke-width="{1.6 if hot else 1}"/>')
    s.append(f'<text x="{x:.1f}" y="46" text-anchor="middle" class="lab">{names[n]}</text>')
    s.append(f'<text x="{x:.1f}" y="60" text-anchor="middle" class="tk">{n}</text>')
# 下の段
for i,pc in enumerate(order):
    hot=(pc==8); x=bot(i)
    s.append(f'<rect x="{x-21:.1f}" y="166" width="42" height="36" rx="4" fill="{"#fbe9da" if hot else "#f3f4f7"}" stroke="{OR if hot else "#c9ced8"}" stroke-width="{1.6 if hot else 1}"/>')
    s.append(f'<text x="{x:.1f}" y="183" text-anchor="middle" class="lab" style="font-size:{11 if "/" in PC[pc] else 13}px!important">{PC[pc]}</text>')
    s.append(f'<text x="{x:.1f}" y="197" text-anchor="middle" class="tk">{pc}</text>')
s.append('</svg>')
c=json.load(open('charts.json')); c['fifths']=''.join(s); json.dump(c,open('charts.json','w'),ensure_ascii=False)

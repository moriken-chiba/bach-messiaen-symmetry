"""論文 (alphaXiv 版) の図: 綴りの空間の写像 / 句末までの距離ごとの出現 (日英)"""
import json
NAV='#1f2a44'; OR='#c9772b'; GR='#9aa1b0'
STY=('<style>svg.pf .lab{font:600 13px "Noto Sans CJK JP",sans-serif}svg.pf .tk{font:11px "Noto Sans CJK JP",sans-serif;fill:#6b7385}'
     'svg.pf .ax{font:12px "Noto Sans CJK JP",sans-serif;fill:#59627a}svg.pf .ttl{font:600 12.5px "Noto Sans CJK JP",sans-serif;fill:#1b2333}</style>')
def fifths(lang):
    names={-4:'A♭',-3:'E♭',-2:'B♭',-1:'F',0:'C',1:'G',2:'D',3:'A',4:'E',5:'B',6:'F♯',7:'C♯',8:'G♯'}
    PC=['C','C♯/D♭','D','E♭','E','F','F♯','G','G♯/A♭','A','B♭','B']
    W=640; x0=40; dx=(W-80)/12
    top=lambda n:x0+(n+4)*dx; bot=lambda i:x0+dx/2+i*((W-80-dx)/11)
    order=[(7*n)%12 for n in range(-4,8)]
    t1={'ja':'綴りの空間 ℤ (完全五度の列、C = 0)','en':'Spelled space ℤ (line of fifths, C = 0)'}[lang]
    t2={'ja':'鍵盤の空間 ℤ₁₂ (12 の鍵。完全五度の順に並べた)','en':'Keyboard space ℤ₁₂ (twelve keys, in order of fifths)'}[lang]
    s=[f'<svg class="pf" viewBox="0 0 {W} 236" xmlns="http://www.w3.org/2000/svg">'+STY,
       f'<text x="{x0-6}" y="16" class="ax">{t1}</text>',f'<text x="{x0-6}" y="226" class="ax">{t2}</text>']
    for n in range(-4,9):
        i=(n+4)%12; hot=n in (-4,8); xa=top(n); xb=bot(i)
        if n==8: s.append(f'<path d="M{xa:.1f},66 C{xa:.1f},130 {xb:.1f},120 {xb:.1f},166" fill="none" stroke="{OR}" stroke-width="2"/>')
        else: s.append(f'<line x1="{xa:.1f}" y1="66" x2="{xb:.1f}" y2="166" stroke="{OR if hot else GR}" stroke-width="{2 if hot else 1}"/>')
    for n in range(-4,9):
        hot=n in (-4,8); x=top(n)
        s.append(f'<rect x="{x-18:.1f}" y="28" width="36" height="38" rx="4" fill="{"#fbe9da" if hot else "#fff"}" stroke="{OR if hot else "#c9ced8"}" stroke-width="{1.6 if hot else 1}"/>')
        s.append(f'<text x="{x:.1f}" y="46" text-anchor="middle" class="lab">{names[n]}</text><text x="{x:.1f}" y="60" text-anchor="middle" class="tk">{n}</text>')
    for i,pc in enumerate(order):
        hot=(pc==8); x=bot(i)
        s.append(f'<rect x="{x-21:.1f}" y="166" width="42" height="36" rx="4" fill="{"#fbe9da" if hot else "#f3f4f7"}" stroke="{OR if hot else "#c9ced8"}" stroke-width="{1.6 if hot else 1}"/>')
        s.append(f'<text x="{x:.1f}" y="183" text-anchor="middle" class="lab" style="font-size:{11 if "/" in PC[pc] else 13}px">{PC[pc]}</text><text x="{x:.1f}" y="197" text-anchor="middle" class="tk">{pc}</text>')
    s.append('</svg>'); return ''.join(s)

def timing(lang):
    bins={'ja':['句末','1','2','3','4–5','6–9','10+'],'en':['end','1','2','3','4–5','6–9','10+']}[lang]
    dim7=[0.04,2.19,1.75,3.05,2.7,0.75,0.82]; dom7=[0.9,39.9,9.27,12.67,17.2,9.48,9.51]
    W=640; H=250; panels=[(dim7,NAV,{'ja':'減七の和音 (対称)','en':'Diminished seventh (symmetric)'}[lang],4),
                          (dom7,OR,{'ja':'属七の和音 (対称でない、対照)','en':'Dominant seventh (asymmetric control)'}[lang],40)]
    s=[f'<svg class="pf" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">'+STY]
    pw=270; gap=60; x0=46; y0=34; ph=160
    for k,(vals,col,title,ymax) in enumerate(panels):
        px=x0+k*(pw+gap)
        s.append(f'<text x="{px}" y="{y0-14}" class="ttl">{title}</text>')
        ticks=[0,1,2,3,4] if ymax==4 else [0,10,20,30,40]
        for t in ticks:
            y=y0+ph-ph*t/ymax
            s.append(f'<line x1="{px}" y1="{y:.1f}" x2="{px+pw}" y2="{y:.1f}" stroke="#e3e6ec" stroke-width="1"/>')
            s.append(f'<text x="{px-6}" y="{y+4:.1f}" text-anchor="end" class="tk">{t}%</text>')
        bw=pw/len(vals)
        for i,v in enumerate(vals):
            h=ph*v/ymax; x=px+i*bw+bw*0.2
            s.append(f'<path d="M{x:.1f},{y0+ph} V{y0+ph-h+ (3 if h>3 else 0):.1f} q0,-3 3,-3 h{bw*0.6-6:.1f} q3,0 3,3 V{y0+ph} Z" fill="{col}"/>' if h>3 else f'<rect x="{x:.1f}" y="{y0+ph-h:.1f}" width="{bw*0.6:.1f}" height="{h:.1f}" fill="{col}"/>')
            s.append(f'<text x="{px+i*bw+bw/2:.1f}" y="{y0+ph+16}" text-anchor="middle" class="tk">{bins[i]}</text>')
        s.append(f'<line x1="{px}" y1="{y0+ph}" x2="{px+pw}" y2="{y0+ph}" stroke="#8a91a1" stroke-width="1"/>')
    xl={'ja':'句の終わり (ソプラノのフェルマータ) までの拍数','en':'Beats before the phrase ending (soprano fermata)'}[lang]
    s.append(f'<text x="{W/2}" y="{H-12}" text-anchor="middle" class="ax">{xl}</text></svg>')
    return ''.join(s)
json.dump({f'{f}_{l}':g(l) for f,g in (('fifths',fifths),('timing',timing)) for l in ('ja','en')},open('figs.json','w'),ensure_ascii=False)

import sys
W,H=950,750
out=[]
A=out.append
A(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Helvetica, Arial, sans-serif">')
A('''<defs>
<marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#555"/></marker>
<marker id="arb" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#2f6fd0"/></marker>
</defs>''')
A(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
A('<text x="30" y="44" font-size="22" font-weight="bold" fill="#222">Le graphe : des lectures typées, ancrées dans les mêmes paragraphes</text>')
A('<text x="30" y="70" font-size="14" fill="#555">Chaque grille produit sa couche ; les couches ne partagent que leurs ancrages (§n) et un vocabulaire pivot.</text>')
# geometry
x0,step=335,48
def sx(i): return x0+(i-1)*step+21
bands=[('Carte argumentative',110,'noyau'),('Carte rhétorique Perelman',245,'noyau'),('Régime de preuve',380,'local')]
bh=110
# shared-anchor columns
for i in (5,9):
    A(f'<rect x="{sx(i)-30}" y="100" width="60" height="{560-100+10}" rx="10" fill="#eef3fb"/>')
for name,y,kind in bands:
    A(f'<line x1="30" y1="{y+bh+12}" x2="925" y2="{y+bh+12}" stroke="#e3e3e3"/>')
    A(f'<text x="30" y="{y+50}" font-size="15" font-weight="bold" fill="#222">{name}</text>')
    sub = 'noyau : tout texte argumentatif' if kind=='noyau' else 'ontologie locale : histoire'
    A(f'<text x="30" y="{y+70}" font-size="12" fill="#777">{sub}</text>')
# segments
A('<text x="30" y="548" font-size="15" font-weight="bold" fill="#222">Paragraphes du texte</text>')
A('<text x="30" y="568" font-size="12" fill="#777">substrat commun, découpage déterministe</text>')
for i in range(1,13):
    hl = i in (5,9)
    A(f'<rect x="{sx(i)-21}" y="530" width="42" height="34" rx="6" fill="{"#d6e4f7" if hl else "#fafafa"}" stroke="{"#2f6fd0" if hl else "#c8c8c8"}" stroke-width="{2 if hl else 1}"/>')
    A(f'<text x="{sx(i)}" y="552" font-size="12" text-anchor="middle" fill="#333">§{i}</text>')
# nodes: id,label,seg,band_index,style(noyau/stable/fragile),shape
nodes={
 'E1':('prémisse',2,0,'noyau','r'),'E2':('appui',5,0,'stable','r'),'E3':('thèse',9,0,'noyau','r'),'E4':('objection',12,0,'fragile','r'),
 'A1':('accord préalable',1,1,'noyau','r'),'L1':('liaison',5,1,'stable','r'),'D1':('dissociation',8,1,'noyau','r'),'T1':('thèse',9,1,'noyau','r'),
 'F1':('affirmation',5,2,'stable','r'),'S1':('archive',4,2,'noyau','t'),'S2':('ouvrage cité',6,2,'fragile','t'),'F2':('affirmation',8,2,'stable','r'),
}
pos={}
yoff={'E1':30,'E2':70,'E3':30,'E4':70,'A1':30,'L1':70,'D1':70,'T1':30,'F1':30,'S1':75,'S2':75,'F2':30}
for k,(lab,seg,b,st,sh) in nodes.items():
    y=bands[b][1]+yoff[k]; x=sx(seg); pos[k]=(x,y)
for k,(lab,seg,b,st,sh) in nodes.items():
    x,y=pos[k]
    # anchor line
    A(f'<line x1="{x}" y1="{y+14}" x2="{x}" y2="530" stroke="#2f6fd0" stroke-opacity="0.35" stroke-dasharray="2 4"/>')
for k,(lab,seg,b,st,sh) in nodes.items():
    x,y=pos[k]
    w=max(64,len(lab)*7.2+20)
    sw=1.4; da=''
    fill='#fff8ec' if sh=='t' else '#ffffff'
    stroke='#b07a1e' if sh=='t' else '#444'
    A(f'<rect x="{x-w/2}" y="{y-14}" width="{w}" height="28" rx="{4 if sh=="t" else 14}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>')
    A(f'<text x="{x}" y="{y+5}" font-size="12" text-anchor="middle" fill="#222">{lab}</text>')
def edge(a,b,label=None,dash=False,curve=0,col='#555',mk='ar',lx=0,ly=0):
    (x1,y1),(x2,y2)=pos[a],pos[b]
    # shorten to box edges horizontally/vertically
    import math
    dx,dy=x2-x1,y2-y1; d=math.hypot(dx,dy)
    def shrink(x,y,ux,uy,r): return x+ux*r,y+uy*r
    ux,uy=dx/d,dy/d
    hw=lambda k: max(64,len(nodes[k][0])*7.2+20)/2
    rx1=min(abs((hw(a)+2)/ux) if ux else 1e9, abs(15/uy) if uy else 1e9)
    rx2=min(abs((hw(b)+6)/ux) if ux else 1e9, abs(18/uy) if uy else 1e9)
    x1,y1=shrink(x1,y1,ux,uy,rx1); x2,y2=shrink(x2,y2,-ux,-uy,rx2)
    mx,my=(x1+x2)/2-uy*curve,(y1+y2)/2+ux*curve
    da=' stroke-dasharray="5 4"' if dash else ''
    A(f'<path d="M{x1:.1f},{y1:.1f} Q{mx:.1f},{my:.1f} {x2:.1f},{y2:.1f}" fill="none" stroke="{col}" stroke-width="1.4"{da} marker-end="url(#{mk})"/>')
    if label: A(f'<text x="{mx+lx:.1f}" y="{my+ly:.1f}" font-size="11" fill="#666" text-anchor="middle">{label}</text>')
edge('E1','E3','appuie',curve=-18,ly=-4)
edge('E2','E3','appuie',ly=14)
edge('E4','E3','conteste',dash=True,ly=16)
edge('A1','T1','fonde',curve=0,lx=-60,ly=-6)
edge('L1','T1','',curve=0)
edge('D1','T1','',curve=0)
edge('S1','F1','atteste',lx=-26,ly=6)
edge('S2','F1','atteste',lx=26,ly=6)
edge('F2','F1','dépend de',ly=-8)
# alignment bridges (pivot vocabulary) between layers, on shared anchors
def bridge(a,b,side=1):
    (x1,y1),(x2,y2)=pos[a],pos[b]
    o=34 if side>0 else -34; c=70 if side>0 else -70
    A(f'<path d="M{x1+o},{y1} C{x1+c},{y1} {x2+c},{y2} {x2+o},{y2}" fill="none" stroke="#2f6fd0" stroke-width="1.6" stroke-dasharray="1 4" stroke-linecap="round"/>')
bridge('E2','L1',-1); bridge('L1','F1',-1); bridge('E3','T1')
A(f'<text x="{sx(9)+50}" y="262" font-size="11" fill="#2f6fd0">alignement</text>')
A(f'<text x="{sx(9)+50}" y="276" font-size="11" fill="#2f6fd0">(même §, type pivot)</text>')
# legend
ly=610
A(f'<text x="30" y="{ly}" font-size="13" font-weight="bold" fill="#222">Légende</text>')
x=30
A(f'<rect x="{x}" y="{ly+14}" width="40" height="22" rx="4" fill="#fff8ec" stroke="#b07a1e" stroke-width="1.3"/>')
A(f'<text x="{x+48}" y="{ly+30}" font-size="12" fill="#333">trace citée (source)</text>')
A(f'<line x1="30" y1="{ly+60}" x2="70" y2="{ly+60}" stroke="#2f6fd0" stroke-opacity="0.6" stroke-dasharray="2 4"/><text x="78" y="{ly+64}" font-size="12" fill="#333">ancrage d’un objet dans un paragraphe (citation littérale vérifiable)</text>')
A(f'<text x="30" y="{ly+118}" font-size="12" fill="#555">pour l’histoire) s’ajoutent au noyau sans le modifier.</text>')
A(f'<text x="30" y="{ly+100}" font-size="12" fill="#555">Arêtes orientées de ce qui appuie (ou atteste) vers ce qui est visé. Les grilles d’un domaine (régime de preuve</text>')
A('</svg>')
open(sys.argv[1],'w').write('\n'.join(out))

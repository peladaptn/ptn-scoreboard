import numpy as np, itertools, math
N='#0a1230';W='#fff';S='#c3cbe6';B='#2a35ff';G='#ffc72e';GS='#d18f0c';GL='#fff0b0'
# --- bola: icosaedro truncado de verdade, projetado
f=(1+5**.5)/2
V=np.array([p for a in(1,-1) for b in(f,-f) for p in((0,a,b),(a,b,0),(b,0,a))],float)
E=[(i,j) for i,j in itertools.combinations(range(12),2) if abs(np.linalg.norm(V[i]-V[j])-2)<1e-6]
def rot(ax,t):
    c,s=math.cos(t),math.sin(t);return np.array({'x':[[1,0,0],[0,c,-s],[0,s,c]],'y':[[c,0,s],[0,1,0],[-s,0,c]],'z':[[c,-s,0],[s,c,0],[0,0,1]]}[ax])
v0=V[0]/np.linalg.norm(V[0])
# leva um vértice para a frente, um pouco deslocado
z=np.array([0,0,1.]);k=np.cross(v0,z);sn=np.linalg.norm(k);cs=v0@z;k=k/sn if sn>1e-9 else np.array([1,0,0.])
K=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]]);R=np.eye(3)+sn*K+(1-cs)*K@K
R=rot('z',-.2)@rot('x',.3)@rot('y',-.28)@R
def arc(a,b,n=5):
    return [(lambda q:q/np.linalg.norm(q))(a+(b-a)*t/n) for t in range(n+1)]
def bola(id,r,lw,c=24):
    P=lambda q:f'{c+q[0]*r:.1f} {c-q[1]*r:.1f}'
    pent='';lin=''
    for i in range(12):
        nb=[j for e in E if i in e for j in e if j!=i];n=V[i]/np.linalg.norm(V[i])
        u=V[nb[0]]-n*(V[nb[0]]@n);u/=np.linalg.norm(u);w=np.cross(n,u)
        nb.sort(key=lambda j:math.atan2(V[j]@w,V[j]@u));q=[R@(V[i]*.655+V[j]*.345) for j in nb]
        pts=[p for a,b in zip(q,q[1:]+q[:1]) for p in arc(a,b)[:-1]]
        if (R@n)[2]<-.35: continue
        cl=[]
        for p in pts:
            if p[2]<0: p=np.array([p[0],p[1],0])/max(1e-6,math.hypot(p[0],p[1]))
            cl.append(P(p))
        if max(p[2] for p in pts)>.02: pent+='M'+'L'.join(cl)+'Z'
    for i,j in E:
        a=arc(R@(V[i]*.655+V[j]*.345),R@(V[i]*.345+V[j]*.655))
        a=[p for p in a if p[2]>0]
        if len(a)>1: lin+='M'+'L'.join(P(p) for p in a)
    return f'''<symbol id="{id}" viewBox="0 0 48 48"><circle cx="24" cy="24" r="{r+.3}" fill="{W}"/><path d="M{c+r*.62:.1f} {c-r*.78:.1f}A{r} {r} 0 1 1 {c-r*.9:.1f} {c+r*.44:.1f}A{r*1.12:.1f} {r*1.12:.1f} 0 0 0 {c+r*.62:.1f} {c-r*.78:.1f}Z" fill="{S}"/><path d="{lin}" fill="none" stroke="{N}" stroke-width="{lw}" stroke-linecap="round"/><path d="{pent}" fill="{N}" stroke="{N}" stroke-width="{lw*.6}" stroke-linejoin="round"/><circle cx="24" cy="24" r="{r+.4}" fill="none" stroke="{N}" stroke-width="{lw+1}"/></symbol>'''
def tenis(c,s,sola,det):
    return f'''<path d="M5 6.500C8.500 10 14.500 9.500 18 4.500L25.500 7C28 13.500 34 17.500 42 19.800 50 22 55 25 55.500 32.500L54.800 38.500H7C3.800 38.500 3 36.500 3.200 33.500 3.600 25 6 17 3.500 8Z" fill="{N}" stroke="{N}" stroke-width="5" stroke-linejoin="round"/>
<path d="M5 6.500C8.500 10 14.500 9.500 18 4.500L25.500 7C28 13.500 34 17.500 42 19.800 50 22 55 25 55.500 32H3.300C3.800 24 6 17 3.500 8Z" fill="{c}"/>
<path d="M3.300 32C3.700 26 5 21 4.800 14.500 9 23 20 28 34 27 42 26.500 50 26.300 54.500 28.500 55.200 29.600 55.500 30.800 55.500 32Z" fill="{s}"/>
<path d="M41 19.600C39 23 39.500 26 42.500 32H55.500C55 25 50 22 41 19.600Z" fill="{s}" opacity=".75"/>
<path d="M13 31.500C17 22 22 19 29 17.500 25 22 23 26 22.500 31.500Z" fill="{det}"/>
<path d="M22.500 13.500 28 9.800M26.500 17.500 32 13.500M31.500 20.500 36.500 16.400" stroke="{N}" stroke-width="2.400" stroke-linecap="round"/>
<path d="M3.200 32.500H55.600C55.800 36.500 54.500 38.500 51.500 38.500H7.500C4.300 38.500 3 36.500 3.200 32.500Z" fill="{sola}"/><path d="M10 38.500V35.500M18 38.500V35.500M26 38.500V35.500M34 38.500V35.500M42 38.500V35.500" stroke="{N}" stroke-width="1.600"/>'''
sy=[bola('bola',20.5,2.6),bola('bola-g',21.8,1.1)]
sy.append(f'''<symbol id="passe" viewBox="0 0 82 48"><g transform="rotate(-9 28 30) translate(1 3)">{tenis(W,S,B,B)}</g><g transform="translate(58.500 21.500) scale(.5)"><use href="#bola" width="48" height="48"/></g><path d="M66 6 70 1.500M74.500 12 80 9.500" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></symbol>''')
sy.append(f'''<symbol id="chuteira" viewBox="0 0 62 46"><g transform="translate(1.500 2)">{tenis(G,GS,GL,GL)}</g></symbol>''')
cb="M15 3.500C15.500 11 19 15.500 24 15.500S32.500 11 33 3.500L40.500 5.500C39.800 14 41 19.500 45 22.500V44.500H3V22.500C7 19.500 8.200 14 7.500 5.500Z"
sy.append(f'''<symbol id="colete" viewBox="0 0 48 48"><path d="{cb}" fill="{N}" stroke="{N}" stroke-width="5" stroke-linejoin="round"/><path d="{cb}" fill="currentColor"/><path d="M24 15.500C29 15.500 32.500 11 33 3.500L40.500 5.500C39.800 14 41 19.500 45 22.500V44.500H31C35 34 33 24 24 15.500Z" fill="{N}" opacity=".2"/><path d="M15 3.500C15.500 11 19 15.500 24 15.500S32.500 11 33 3.500" fill="none" stroke="#fff" stroke-width="3"/><path d="M3 38.500H45" stroke="#fff" stroke-width="3" opacity=".9"/><path d="{cb}" fill="none" stroke="var(--linha,#fff)" stroke-width="2.200" stroke-linejoin="round"/></symbol>''')
ap="M20 13H55.500V25H35.800A16 16 0 1 1 20 13Z"
sy.append(f'''<symbol id="apito" viewBox="0 0 60 48"><path d="{ap}" fill="{N}" stroke="{N}" stroke-width="5" stroke-linejoin="round"/><path d="{ap}" fill="{G}"/><path d="M35.800 25A16 16 0 0 1 5 34.500C14 40 28 37 30 25H55.500V20.500H20" fill="{GS}" opacity=".9"/><path d="{ap}" fill="none" stroke="{N}" stroke-width="2.400" stroke-linejoin="round"/><path d="M29 13V19.500H37.500L41 13Z" fill="{N}"/><circle cx="20" cy="29" r="6.200" fill="{N}"/><circle cx="21.500" cy="30.500" r="3" fill="{W}"/><path d="M13 7 11 2M21 6V1M29 7 31 2" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></symbol>''')
tc="M13 4H35V8H44C44 19 40 25 32.500 26.500 30.800 29 29 30.500 27 31.300V37H33V44H15V37H21V31.300C19 30.500 17.200 29 15.500 26.500 8 25 4 19 4 8H13Z"
sy.append(f'''<symbol id="taca" viewBox="0 0 48 48"><path d="{tc}" fill="{N}" stroke="{N}" stroke-width="5" stroke-linejoin="round"/><path d="M13 10.500H6.500C7 17.500 10 22 15.500 23.500M35 10.500H41.500C41 17.500 38 22 32.500 23.500" fill="none" stroke="{GS}" stroke-width="3.600"/><path d="M13 4H35V17C35 25 31 31.500 24 31.500S13 25 13 17Z" fill="{G}"/><path d="M27 4H35V17C35 25 31 31.500 24 31.500 28.500 27 29.500 16 27 4Z" fill="{GS}"/><path d="M16.500 7.500V17C16.500 20.500 17.500 23.500 19 25.500" fill="none" stroke="{GL}" stroke-width="2.600" stroke-linecap="round"/><path d="M21.500 31H26.500V38H21.500Z" fill="{GS}"/><path d="M15 37.500H33V44H15Z" fill="{G}"/><path d="M19 40.800H29" stroke="{N}" stroke-width="2.200"/><path d="M23.500 10.500 25.200 14.200 29.200 14.600 26.200 17.300 27.100 21.300 23.500 19.200 19.900 21.300 20.800 17.300 17.800 14.600 21.800 14.200Z" fill="{W}"/></symbol>''')
J='stroke-linejoin="round"'
sy.append(f'<symbol id="toca" viewBox="0 0 48 48"><circle cx="24" cy="24" r="22" fill="#12b05a"/><path d="M19 14.500 34 24 19 33.500Z" fill="#fff" stroke="#fff" stroke-width="4" {J}/></symbol>')
sy.append(f'<symbol id="para" viewBox="0 0 48 48"><circle cx="24" cy="24" r="22" fill="{G}"/><path d="M18.500 16V32M29.500 16V32" stroke="{N}" stroke-width="6.500" stroke-linecap="round"/></symbol>')
sy.append(f'<symbol id="prox-i" viewBox="0 0 66 48"><path d="M10 3H63L56 45H3Z" fill="{B}" stroke="{B}" stroke-width="4" {J}/><path d="M18 15 29 24 16 33ZM33 15 44 24 31 33Z" fill="#fff" stroke="#fff" stroke-width="3" {J}/><path d="M51.500 14.500 48.500 33.500" stroke="#fff" stroke-width="5" stroke-linecap="round"/></symbol>')
sy.append(f'<symbol id="sobe" viewBox="0 0 48 48"><circle cx="24" cy="24" r="21" fill="#12b05a" stroke="#fff" stroke-width="3"/><path d="M14 28 24 17 34 28" fill="none" stroke="#fff" stroke-width="6.500" stroke-linecap="round" {J}/></symbol>')
sy.append(f'<symbol id="desce" viewBox="0 0 48 48"><circle cx="24" cy="24" r="21" fill="#ff5a1f" stroke="#fff" stroke-width="3"/><path d="M14 20 24 31 34 20" fill="none" stroke="#fff" stroke-width="6.500" stroke-linecap="round" {J}/></symbol>')
sy.append(f'<symbol id="igual" viewBox="0 0 48 48"><path d="M14 24H34" stroke="currentColor" stroke-width="6.500" stroke-linecap="round" opacity=".7"/></symbol>')
import re
VB={re.search(r'id="([^"]+)"',x)[1]:re.search(r'viewBox="([^"]+)"',x)[1] for x in sy}
SIMB='\n'.join(sy)
if __name__=='__main__':
    from playwright.sync_api import sync_playwright
    row=lambda h:''.join(f'<svg viewBox="{v}" style="height:{h}px;margin:0 8px"><use href="#{k}"/></svg>' for k,v in VB.items())
    html=f'<body style="margin:0"><svg width=0 height=0 style="position:absolute">{SIMB}</svg>'+''.join(f'<div style="background:{b};color:{c};padding:12px">{row(110)}<br>{row(26)}</div>' for b,c in(('#62c6f3',N),('#1d3fa8','#fff'),('#ffd326',N),('#cf1f2b','#fff'),('#fff',N)))
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':2000,'height':900});g.set_content(html);g.screenshot(path='ic.png',full_page=True)

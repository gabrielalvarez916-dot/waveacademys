# Ilustraciones de los pasos de los proyectos musicales (Arte y Comunicación II).
P = {}
def pr(m,k,titulo,que,consigna,desafio,materiales,pasos,version,revisa,detalle): P[(m,k)]=(titulo,que,consigna,desafio,materiales,pasos,version,revisa,detalle)
def s(t,x,i,pie): return (t,x,i.split(),pie)
INK='#1d1d24'; V='#7C5CE0'; N='#e2682f'; AZ='#2f7fc4'; G='#3a9a5c'; PIEL='#f2c9a0'
def T(x,y,t,n=15,c=INK): return f'<text x="{x}" y="{y}" font-family="sans-serif" font-size="{n}" font-weight="bold" text-anchor="middle" fill="{c}">{t}</text>'
def S(d,c=INK,f='none',w=3): return f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def C(x,y,r,f,c=INK): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{c}" stroke-width="2"/>'
def R(x,y,a,b,f,c=INK,r=6): return f'<rect x="{x}" y="{y}" width="{a}" height="{b}" rx="{r}" fill="{f}" stroke="{c}" stroke-width="2"/>'
def ic(n,x,y):
    if n=='persona': return C(x,y-38,18,PIEL)+C(x-6,y-42,2,INK)+C(x+6,y-42,2,INK)+S(f'M{x-6} {y-32}q6 5 12 0',w=2)+S(f'M{x-28} {y+40}q0 -55 28 -55t28 55z',INK,V)
    if n=='canta': return ic('persona',x,y)+C(x,y-31,5,INK)+ic('nota',x+34,y-44)
    if n=='nota': return C(x,y+14,8,N,N)+C(x+22,y+8,8,N,N)+S(f'M{x+8} {y+14}v-32l22 -6v32',N)
    if n=='parlante': return S(f'M{x-30} {y-12}h16l20 -18v60l-20 -18h-16z',INK,AZ)+S(f'M{x+16} {y-14}q12 14 0 28M{x+28} {y-24}q22 24 0 48',AZ)
    if n=='oreja': return S(f'M{x-6} {y+30}c20 6 30 -12 34 -28c6 -26 -12 -42 -28 -38c-18 4 -24 20 -20 34M{x-4} {y-20}q18 -4 14 16q-10 6 -8 16',INK,PIEL)
    if n=='manos': return R(x-30,y-14,22,40,PIEL,INK,11)+R(x+8,y-14,22,40,PIEL,INK,11)+S(f'M{x} {y-24}v-16M{x-12} {y-20}l-9 -13M{x+12} {y-20}l9 -13',N)
    if n=='pie': return S(f'M{x-12} {y-30}h20v34q26 6 26 20h-46z',INK,AZ)+S(f'M{x-30} {y+32}h70',INK)
    if n=='hoja': return R(x-34,y-44,68,88,'#fffdf7')+''.join(S(f'M{x-22} {y-24+i*16}h44','#999',w=2) for i in range(4))
    if n=='lista': return R(x-34,y-44,68,88,'#fffdf7')+''.join(T(x-20,y-20+i*22,i+1,13,V)+S(f'M{x-8} {y-25+i*22}h32','#999',w=2) for i in range(3))
    if n=='lapiz': return S(f'M{x-28} {y+28}l8 -20l36 -36l12 12l-36 36z',INK,'#f0b429')
    if n=='charla': return S(f'M{x-36} {y-30}h72v44h-40l-18 18v-18h-14z',INK,'#fff')+T(x,y-2,'?',24,V)
    if n=='reloj': return C(x,y,30,'#fff')+S(f'M{x} {y-18}v18l14 8')
    if n=='telefono': return R(x-22,y-40,44,80,INK)+R(x-17,y-32,34,58,'#cfe5f5')+C(x,y-3,9,'#d2483f')
    if n=='frasco': return R(x-22,y-22,44,60,'#e8f1f4')+R(x-24,y-36,48,14,N)+''.join(C(x-12+i%3*12,y+14+i//3*11,4,'#b98a4a') for i in range(6))
    if n=='grupo': return ''.join(C(x+d,y-18,13,PIEL)+S(f'M{x+d-18} {y+30}q0 -34 18 -34t18 34z',INK,c) for d,c in ((-32,AZ),(32,G),(0,V)))
    if n=='flechas': return S(f'M{x-26} {y}a26 26 0 0 1 46 -16l2 -12v26h-26M{x+26} {y}a26 26 0 0 1 -46 16l-2 12v-26h26',G)
    if n=='tilde': return C(x,y,28,G)+S(f'M{x-14} {y}l10 11l18 -22','#fff',w=6)
    if n=='estrella': return S(f'M{x} {y-32}l9 21l23 2l-17 16l5 23l-20 -12l-20 12l5 -23l-17 -16l23 -2z',INK,'#f0b429')
    if n=='sol': return C(x,y,18,'#f0b429')+''.join(S(f'M{x} {y}m{a} {b}l{a//2} {b//2}','#f0b429') for a,b in ((0,-26),(0,26),(-26,0),(26,0),(-18,-18),(18,18),(-18,18),(18,-18)))
    if n=='nube': return S(f'M{x-30} {y+10}a16 16 0 0 1 6 -30a22 22 0 0 1 40 -2a17 17 0 0 1 8 32z',INK,'#b9c6d6')+S(f'M{x-14} {y+20}l-5 12M{x+4} {y+20}l-5 12M{x+22} {y+20}l-5 12',AZ)
    if n=='teclas': return ''.join(R(x-49+i*14,y-25,14,56,'#fffdf7',INK,1) for i in range(7))+''.join(R(x-40+i*14,y-25,9,32,INK,INK,1) for i in (0,1,3,4,5))
    if n=='sube': return S(f'M{x-32} {y+28}h20v-18h20v-18h20v-18h12',AZ,w=5)
    raise KeyError(n)
def dibujo(iconos,pie,i,color):
    xs={1:[200],2:[125,275],3:[80,200,320]}[len(iconos)]
    s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300">'+R(2,2,396,296,'#f6f3ec','none',0)+R(20,18,360,264,'#fffdf7',color,14)
    s+=C(48,46,16,color,color)+T(48,52,i,17,'#fff')+''.join(ic(n,x,150) for n,x in zip(iconos,xs))+T(200,250,pie,17,color)+'</svg>'
    return s

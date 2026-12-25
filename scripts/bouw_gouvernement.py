"""Het Gouvernement (Gouvernementshuis, 1771), Gouvernementsplein 1 / Wouwsestraat 1, Bergen op Zoom (rijksmonument 9246) - FreeCAD-model van de buitenkant in de staat van omstreeks 1962: met voortuin en gietijzeren hek, zonder de latere winkelingang en dakramen.
Draaien: scripts/bouw.sh. Document in mm; hieronder maten in meters. x = oost, y = noord, z = 0 = NAP + 5,8 m, ongeveer de vloer achter de voordeur (tuin -0,32, straat ca. -0,5).
[L] laserhoogte AHN + BAG-omtrek, [F] teruggerekende foto's (1962, 1998, 2010, 2024), [O] luchtfoto, [A] aangenomen."""
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); NAAM='Gouvernement'
for f_ in('gereedschap','bekleding','vlakken'): exec(compile(open(ROOT+'/scripts/%s.py'%f_).read(),f_+'.py','exec'))
globals().update({'v'+k:v for k,v in VLAKKEN.items()})
G1='1 Voorgevel (Gouvernementsplein)'; G2='2 Gevels Wouwsestraat'; G3='3 Gevels binnenplaats en achterzijde'; G4='4 Muren'; G5='5 Daken'; G6='6 Voortuin en straat'
TINT['bak']=['kerk0','kerk1','kerk2']; TINT['bk2']=TINT['kop']=TINT['bak']; TINT['bor']=TINT['bo2']=['borst0','borst1','borst2']
# kruisverband van fijne steen: lagenmaat 60 mm, koppen- en strekkenlagen om en om, strekken verspringen een halve steen
STEEN.update(bak=(208,208,9,9),bk2=(208,208,9,9),kop=(99.5,99.5,9,9),bor=(208,208,9,9),bo2=(99.5,99.5,9,9)); FASE.update(bak=0,bk2=108.5,kop=54.25,bor=0,bo2=54.25)
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
def tekst(t,x,z,h):
    P=Polygon()
    for p in TextPath((0,0),t,size=100,prop=FontProperties(family='DejaVu Sans',weight='bold')).to_polygons():
        if len(p)>3: P=P.symmetric_difference(Polygon(p).buffer(0))
    a=P.bounds; k=h/(a[3]-a[1]); P=shapely.affinity.scale(P,k,k,origin=(0,0)); a=P.bounds; return shapely.affinity.translate(P,x-(a[0]+a[2])/2,z-(a[1]+a[3])/2)
RB=lambda kl:[(-1200+i*60.,-1200+(i+1)*60.,(('kop','bak','kop','bk2') if kl=='bak' else ('bo2','bor'))[i%(4 if kl=='bak' else 2)]) for i in range(340)]
def sn(a,b,c): return tuple(np.linalg.solve(np.array([[p[0],p[1],-1] for p in(a,b,c)]),[-p[2] for p in(a,b,c)]))
zv=lambda p,q:p[0]*q[0]+p[1]*q[1]+p[2]
# ================================================================ plattegrond [L]
P0,P1,P3,P4,S1=(-14.48,14.48),(-10.43,7.06),(-2.92,-14.5),(-2.04,-22.97),(8.99,-22.38)
A2,SE,SJ=(8.99,-22.08),(21.40,-21.42),(20.62,-16.10); RZ,RN=(7.27,-12.29),(-1.05,11.11); NO,NK,XK,XE=(10.96,16.91),(.13,21.82),(-4.81,29.96),(.55,33.30)
OZ,ON,OK,OJ,OM=(14.31,-11.89),(11.26,5.42),(18.24,6.78),(21.67,-16.08),(19.82,-5.06)
VL={'west':[P0,P1,P3,P4,S1,RZ,RN],'noord':[P0,(-9.,5.),RN,NO,NK],'achter':[NK,(3.,13.),NO,XE,XK],'zuid':[(4.,-22.3),A2,SE,SJ,(19.5,-11.6),OZ,(6.,-12.36)],'oost':[OZ,(15.,-16.5),OJ,OM,OK,ON]}
WH=dict(west=8.6,noord=8.6,achter=8.6,zuid=7.3,oost=6.5)
for k,p in VL.items(): massa('Gouvernement',p,WH[k],G4,-.75)
# ================================================================ vensters [F]
DG=75.                                           # kozijn ligt 75 mm terug in de gevel [F]
def raam(w,h):
    """hardhouten kozijn met kraal, zwaar schuifraam 2 x 3 ruiten, wisseldorpel op 2/3, vensterbank en ijzeren blokjes; oorsprong midden onder"""
    a=105; q=[box(-w/2,w/2,DG,DG+140,0,h).cut(box(-w/2+a,w/2-a,0,400,30,h-a)),box(-w/2+a-22,w/2-a+22,DG-9,DG+40,12,h-a+22).cut(box(-w/2+a,w/2-a,0,400,30,h-a)),box(-w/2,w/2,DG-14,DG+30,h-26,h)]
    zk=30+(h-a-30)*.665; b0,b1_=-w/2+a,w/2-a
    on=box(b0,b1_,DG+72,DG+112,30,zk+26).cut([box(x0,x1,0,400,z0,z1) for x0,x1 in((b0+46,-14),(14,b1_-46)) for z0,z1 in((96,30+(zk-30)/2-11),(30+(zk-30)/2+11,zk-20))])
    bo=box(b0,b1_,DG+28,DG+70,zk-26,h-a).cut([box(x0,x1,0,400,zk+22,h-a-44) for x0,x1 in((b0+46,-14),(14,b1_-46))]); lat=[box(x0,x1,DG+18,DG+30,zk-20,zk-6) for x0,x1 in((b0,b1_),)]
    do=[profiel([(-85,-95),(-85,-22),(-70,-14),(DG+20,14),(DG+20,-95)],-w/2-85,w/2+85),profiel([(-85,-60),(-60,-95),(-85,-95)],-w/2-85,w/2+85)]
    dk=[box(min(e*w/2,e*(w/2+4)),max(e*w/2,e*(w/2+4)),0,DG+2,z+5,min(z+55,h)) for e in(-1,1) for z in np.arange(0,h-5,60)]
    return [('kozijn',comp(q),'creme'),('schuifraam',comp([on,bo]+lat),'raamgroen'),('glas',comp([box(b0+20,b1_-20,DG+90,DG+93,60,zk),box(b0+20,b1_-20,DG+48,DG+51,zk,h-a-20)]),'glas'),('dorpel',comp(do),'hardsteen'),('beslag',comp([box(e*(w/2-48)-20,e*(w/2-48)+20,DG-52,DG,10,88) for e in(-1,1)]),'ijzer'),('dagkant',comp(dk),'kerk1'),('kamer',box(-w/2+30,w/2-30,322,328,10,h-10),'nacht')]
def strek(w,h0=235):
    n=max(9,round(w/72)); r=[]
    for i in range(n): a,b=[-w/2+w*k/n for k in(i,i+1)]; f=1.13; r.append(Polygon([(a+3,6),(b-3,6),(b*f-3,h0),(a*f+3,h0)]))
    return comp([pp(p,-10-(i%3)*1.5,30) for i,p in enumerate(r)])
RM={}; ST={}
def wand(A,B,z0,z1,ops,groep,kl='bak',P=None,dy=0.,u0=None,u1=None,gatw=(),stk='strek'):
    """gevelvlak met vensters ops=[(u,z,b,h)] m; gatw = [(u,z,b,h)] alleen openingen"""
    M,L,_=vlak(A,B); M=M*schuif(0,-dy*1000,0); a,b=(0 if u0 is None else u0*1000),(L if u1 is None else u1*1000); P=P if P is not None else sbox(a,z0*1000,b,z1*1000); g=[]
    for i,(u,z,w,h) in enumerate(list(ops)+list(gatw)):
        q=sbox((u-w/2)*1000,z*1000,(u+w/2)*1000,(z+h)*1000); g.append(q); GAT.setdefault('Gouvernement',[]).append(_tr(pp(q,-300,330),M))
        if i<len(ops) and groep in(G1,G2) and kl=='bak':   # borstwering onder het venster met naden, iets andere steen [F]
            lo=z0 if z<3 else 3.93; bw=sbox((u-w/2)*1000,lo*1000,(u+w/2)*1000,z*1000-95); g.append(bw); bekleed(assen(M),bw.buffer(-6,join_style=2),RB('bor'),groep)
        if i<len(ops): m_=M*schuif(u*1000,0,z*1000); RM.setdefault((groep,round(w*1000),round(h*1000)),[]).append(m_)
        if stk: n_=(w*565+4)*1; g.append(Polygon([((u-w/2)*1000,(z+h)*1000),((u+w/2)*1000,(z+h)*1000),(u*1000+n_,(z+h)*1000+240),(u*1000-n_,(z+h)*1000+240)])); ST.setdefault((groep,round(w*1000),kl),[]).append(M*schuif(u*1000,0,(z+h)*1000))
    bekleed(assen(M),P.difference(shapely.union_all(g)) if g else P,RB(kl),groep); return M,L
def omloop(pr_,pts):
    """profiel [(uitsprong m, z m)] langs een open lijn, in verstek om de hoeken; buitenkant = rechts van de looprichting"""
    p=[np.array(q,float) for q in pts]; t=[(b-a)/np.linalg.norm(b-a) for a,b in zip(p,p[1:])]; n=[np.array([-q[1],q[0]])*-1 for q in t]; r=[]
    for d,z in pr_:
        l=[]
        for i,q in enumerate(p):
            m=n[0] if i==0 else n[-1] if i==len(p)-1 else (n[i-1]+n[i])/(1+n[i-1]@n[i]); l.append((*((q+m*d)*1000),z*1000))
        r.append(l)
    k=len(pr_); S=[]
    for i in range(len(p)-1): S.append(veelvlak([[r[j][i] for j in range(k)],[r[j][i+1] for j in range(k)][::-1]]+[[r[j][i],r[j][i+1],r[(j+1)%k][i+1],r[(j+1)%k][i]] for j in range(k)]))
    return comp(S)
# ================================================================ 1. voorgevel: 11 assen [F]
b1,b2=math.dist(P0,P1),math.dist(P1,P3); RL,RR=17.5,21.4; UO,UB=.67,4.72; HO,HB_=3.0,2.85; W_=1.78; KRB=7.84
f=lambda l,o:[(u-o,z,W_ if u!=9.42 else 1.74,h) for u in l for z,h in((UO,HO),(UB,HB_))]
M1,L1=wand(P0,P1,-.6,KRB,f([2.45,5.9],0),G1); X_=[9.42,12.8,16.35,22.66,26.27,29.9]; Pz=sbox(0,-600,b2*1000,KRB*1000).difference(sbox((RL-b1)*1000,-9e3,(RR-b1)*1000,9e4))
M2,L2=wand(P1,P3,-.6,KRB,f(X_,b1),G1,P=Pz); M3,L3=wand(P3,P4,-.6,KRB,f([33.5,37.1],b1+b2),G1,u1=7.22); ML_,_=wand(P3,P4,-.6,KRB,[],G1,dy=.07,u0=7.22); zet('Hoeklisene - kern',_tr(box(7220,L3+70,0,30,-600,7900),ML_),G1,'bakvoeg'); bekleed(assen(ML_*frame((-1,0,0),V(7220,70,0))),sbox(0,-600,70,7840),RB('bak'),G1); UD=19.45-b1
MR,_=wand(P1,P3,-.6,KRB,[(UD,UB,W_,HB_)],G1,dy=.07,P=sbox((RL-b1)*1000,-600,(RR-b1)*1000,KRB*1000).difference(sbox((UD-1.12)*1000,-600,(UD+1.12)*1000,4000)))
zet('Risaliet - kern',_tr(box((RL-b1)*1000,(RR-b1)*1000,0,30,-600,7900).cut([box((UD-.89)*1000,(UD+.89)*1000,-200,200,4720,7570),box((UD-1.0)*1000,(UD+1.0)*1000,-200,200,-700,3950)]),MR),G1,'bakvoeg')
for x in(RL-b1,RR-b1): bekleed(assen(MR*frame((-1,0,0) if x<UD else (1,0,0),V(x*1000,70 if x<UD else 0,0))),sbox(0,-600,70,7840),RB('bak'),G1)
MD=MR*schuif(UD*1000,0,0); GAT['Gouvernement'].append(_tr(box(-920,920,-300,420,-200,3780),MD))
q=[]
for e in(-1,1):
    X=lambda a,b:(min(e*a,e*b),max(e*a,e*b)); q.append(box(*X(930,1300),-95,60,300,3440).cut([box(*X(995,1235),-140,-70,a,b) for a,b in((420,1720),(1840,3330))]))
    for a,b in((420,1720),(1840,3330)): q.append(box(*X(1010,1220),-84,-60,a+15,b-15).cut(box(*X(1022,1208),-99,-78,a+27,b-27))); q.append(box(*X(1050,1180),-92,-60,a+65,b-65))
    q+=[box(*X(905,1325),-130,60,-250,240),profiel([(-130,240),(-118,262),(-110,300),(60,300),(60,240)],*X(908,1322)),profiel([(-95,3400),(-112,3412),(-112,3430),(-95,3442),(-95,3480),(-118,3500),(-134,3530),(-134,3550),(60,3550),(60,3400)],*X(905,1325)),profiel([(-95,1762),(-106,1770),(-106,1790),(-95,1798),(0,1798),(0,1762)],*X(930,1300))]
q+=[box(-930,930,-62,60,3300,3420),box(-930,930,-74,60,3420,3550),profiel([(-95,3550),(-95,3700),(-108,3712),(-108,3740),(-125,3760),(-165,3790),(-250,3830),(-262,3850),(-262,3885),(-285,3905),(-318,3960),(-330,4005),(-330,4030),(60,4075),(60,3550)],-1500,1500),profiel([(0,3280),(-40,3290),(-40,3300),(60,3300),(60,3280)],-930,930)]
q+=[box(-930,-850,20,170,0,3560),box(850,930,20,170,0,3560),box(-930,930,20,170,3240,3560),profiel([(170,2800),(20,2800),(0,2815),(0,2838),(20,2850),(-15,2872),(-15,2900),(40,2930),(170,2930)],-850,850)]
zet('Ingang - omlijsting',_tr(comp(q),MD),G1,'creme'); zet('Ingang - bovenlicht',_tr(box(-850,850,90,130,2920,3260).cut([box(-805,-18,0,200,2965,3215),box(18,805,0,200,2965,3215)]),MD),G1,'raamgroen'); zet('Ingang - glas',_tr(comp([box(-840,840,105,108,2930,3250)]),MD),G1,'glas')
pn=[(a,b,100+i*545,100+i*545+430) for i in range(5) for a,b in((-740,-130),(130,740))]; zet('Ingang - paneeldeuren',_tr(box(-850,850,110,165,0,2830).cut([box(a,b,100,128,c,d) for a,b,c,d in pn]+[box(-4,4,100,135,0,2830)]).fuse([box(a+50,b-50,118,140,c+50,d-50) for a,b,c,d in pn]),MD),G1,'deurgroen'); zet('Ingang - deurknop',_tr(comp([Part.makeSphere(38,V(95,85,1330)),buis((95,85,1330),(95,120,1330),14)]),MD),G1,'goud')
zet('Ingang - stoeptreden',_tr(comp([box(-1420,1420,-620,60,-340,-170),box(-1330,1330,-330,60,-170,-10)]),MD),G1,'hardsteen')
zet('Ingang - gang erachter',_tr(box(-900,900,410,416,0,3560),MD),G1,'nacht'); zet('Ingang - trekbel',_tr(comp([box(1385,1455,-14,5,1230,1420),buis((1420,-14,1350),(1420,-60,1350),7),Part.makeSphere(20,V(1420,-66,1350))]),MD),G1,'goud')
zet('Vlaggenstok',_tr(comp([buis((0,-140,4330),(0,-2050,9150),42),Part.makeSphere(75,V(0,-2080,9220)),box(-70,70,-190,5,4200,4420),buis((-520,0,6350),(0,-920,6350),14),buis((520,0,6350),(0,-920,6350),14)]),MD),G1,'wit')
# ================================================================ 2. gevels Wouwsestraat [F]
M4,L4=wand(P4,S1,-.75,KRB,[(3.96,.55,W_,3.12),(9.0,.55,W_,3.12),(3.96,UB,W_,HB_),(9.0,UB,W_,HB_)],G2); wand(S1,A2,6.4,KRB,[],G2,stk=None)
X5=(1.45,4.74,7.8,10.88); M5,L5=wand(A2,SE,-.75,6.92,[(u,z,W_,h) for u in X5 for z,h in((4.45,2.2),(.45,2.95))],G2)
wand(SE,SJ,-.75,6.92,[],G2)
zet('Plint Wouwsestraat',comp([_tr(box(0,l,-22,10,-750,-150),m) for m,l in((M4,L4),(M5,L5))]),G2,'plint')
Mp,Lp,_=vlak((21.55,-21.62),(23.3,-21.55)); pb=Polygon([(p.x,p.z) for p in boog(700,1900,180,-750,rond=True).discretize(40)]); pb=shapely.affinity.translate(pb,Lp/2,0); zet('Poort - muur',_tr(pp(sbox(0,-750,Lp,2600).difference(pb),12,280),Mp),G2,'bakvoeg'); bekleed(assen(Mp*schuif(0,12,0)),sbox(0,-750,Lp,2600).difference(pb),RB('bak'),G2)
zet('Poort - deuren',_tr(pp(pb,100,150).cut([box(Lp/2+i*140-5,Lp/2+i*140+5,90,112,-800,2000) for i in range(-4,5)]),Mp),G2,'poort'); zet('Poort - afdekking',_tr(profiel([(-90,2590),(140,2790),(370,2590)],-60,Lp+60),Mp),G2,'pan')
# ================================================================ 3. binnenplaats en achterzijde [O], indeling [A] naar foto's 1998
wk='bak'; RZW=1.35
def as_(L,n,z,w,h,m=1.6): return [(m+(L-2*m)*i/(n-1),z,w,h) for i in range(n)]
l=math.dist(RZ,RN); o=as_(l,7,4.55,RZW,2.1)+[q for i,q in enumerate(as_(l,7,.55,RZW,2.5)) if i!=3]; Mb,Lb=wand(RZ,RN,-.3,8.1,o,G3,wk,gatw=[(l/2,-.2,1.3,3.25)]); MB_=Mb*schuif(Lb/2,0,-200)
zet('Achterdeur - omlijsting',_tr(comp([box(min(e*650,e*860),max(e*650,e*860),-70,40,0,3350) for e in(-1,1)]+[box(-860,860,-70,40,3250,3600),profiel([(-70,3600),(-220,3680),(-220,3740),(40,3760),(40,3600)],-960,960)]),MB_),G3,'creme'); zet('Achterdeur',_tr(comp([box(-650,650,90,140,0,3250).cut([box(a,b,0,120,c,d) for a,b in((-560,-60),(60,560)) for c,d in((200,1000),(1150,2300))]+[box(-580,580,0,200,2480,3170)])]),MB_),G3,'deurgroen'); zet('Achterdeur - bovenlicht',_tr(box(-600,600,110,116,2450,3200),MB_),G3,'glas')
l=math.dist(RN,NO); wand(RN,NO,-.4,8.1,as_(l,4,4.55,RZW,2.1,2.)+as_(l,4,.55,RZW,2.5,2.),G3,wk); l=math.dist(NO,XE); wand(NO,XE,-.4,8.1,as_(l,6,4.55,RZW,2.1)+as_(l,6,.3,RZW,2.75),G3,wk); wand(XE,XK,-.4,8.1,[(3.1,4.55,1.1,1.9)],G3,wk)
l=math.dist(XK,NK); wand(XK,NK,-.4,9.8,as_(l,3,4.55,RZW,2.1)+as_(l,3,.55,RZW,2.5),G3); l=math.dist(NK,P0); wand(NK,P0,-.4,8.0,as_(l,5,4.55,RZW,2.1)+as_(l,5,.55,RZW,2.5),G3)
l=math.dist(OZ,RZ); wand(OZ,RZ,-.4,6.9,as_(l,2,4.1,1.7,2.0,1.9)+as_(l,2,.0,1.7,2.7,1.9),G3,wk); l=math.dist(ON,OZ); wand(ON,OZ,-.4,6.2,as_(l,5,3.95,1.15,1.75)+as_(l,5,.6,1.15,2.2),G3,wk)
Mg,Lg=vlak(OK,ON)[:2]; rt=vlak(OK,ON); ug=max(np.linspace(0,Lg/1000,400),key=lambda u:min(zv(vOw,(OK[0]+(ON[0]-OK[0])*u/(Lg/1000),OK[1]+(ON[1]-OK[1])*u/(Lg/1000))),zv(vOe,(OK[0]+(ON[0]-OK[0])*u/(Lg/1000),OK[1]+(ON[1]-OK[1])*u/(Lg/1000)))))
zg=lambda u:min(zv(vOw,(OK[0]+(ON[0]-OK[0])*u/(Lg/1000),OK[1]+(ON[1]-OK[1])*u/(Lg/1000))),zv(vOe,(OK[0]+(ON[0]-OK[0])*u/(Lg/1000),OK[1]+(ON[1]-OK[1])*u/(Lg/1000))))
KG=Polygon([(0,-400),(Lg,-400),(Lg,zg(Lg/1000)*1000),(ug*1000,zg(ug)*1000),(0,zg(0)*1000)]); wand(OK,ON,0,0,[(u,z,w,h) for u in(1.35,3.56,5.75) for z,w,h in((.5,1.2,2.3),(3.75,1.2,1.9))]+[(ug,6.9,1.0,1.45)],G3,wk,P=KG)
massa('Gouvernement',[(OK[0],OK[1]),(ON[0],ON[1]),(ON[0]+.055,ON[1]-.3),(OK[0]+.055,OK[1]-.3)],6.5,G4); Mk=pp(KG.intersection(sbox(0,6400,9e3,2e4)),2,300); Mk.transformShape(Mg); MAS['Gouvernement'][1].append(Mk)
q=[Polygon([(0,zg(0)*1000),(ug*1000,zg(ug)*1000),(Lg,zg(Lg/1000)*1000),(Lg,zg(Lg/1000)*1000-230),(ug*1000,zg(ug)*1000-300),(0,zg(0)*1000-230)])]; zet('Topgevel oostvleugel - windveren',_tr(pp(q[0],-70,-20),Mg),G3,'creme')
wand(OJ,OM,-.4,6.3,[],G3); wand(OM,OK,-.4,6.3,[],G3); wand(SJ,OJ,-.4,6.3,[],G3,stk=None)
# vensters plaatsen: per maat 1x getekend
for (g,w,h),mt in RM.items():
    for dn,s,kl in raam(w,h): reeks('Schuifraam %dx%d %s - %s'%(w/10,h/10,g[0],dn),s,mt,g+'/Vensters',kl)
for (g,w,k),mt in ST.items(): reeks('Strek %d %s %s'%(w/10,g[0],k),strek(w),mt,g+'/Vensters','strek' if k=='bak' else 'witb1')
for (g,w,h),mt in RM.items():
    if g in(G1,G2):
        n=40; t=np.linspace(0,1,n+1); q=[]
        for a,b in((-w/2+110,-60),(40,w/2-110)): xs=a+(b-a)*t; q.append(Part.Face(Part.makePolygon([V(x,205+15*math.sin(i*1.9),0) for i,x in enumerate(xs)]+[V(x,208+15*math.sin(i*1.9),0) for i,x in reversed(list(enumerate(xs)))]+[V(xs[0],205,0)])).extrude(V(0,0,h*.31))); q[-1].translate(V(0,0,60))
        reeks('Valletje %dx%d %s'%(w/10,h/10,g[0]),comp(q+[buis((-w/2+100,203,h*.31+55),(w/2-100,203,h*.31+55),9)]),mt,g+'/Vensters','gordijn')
log('gevels')
# ================================================================ kroonlijst met klossen en goot [F]
def kroonprofiel(zb,zt): return [(-.05,zb),(.05,zb),(.05,zb+.03),(.072,zb+.045),(.072,zb+.10),(.10,zb+.118),(.10,zb+.145),(.062,zb+.175),(.045,zb+.20),(.045,zt-.33),(.06,zt-.32),(.06,zt-.27),(.09,zt-.25),(.275,zt-.235),(.275,zt-.19),(.30,zt-.175),(.315,zt-.15),(.35,zt-.145),(.395,zt-.115),(.425,zt-.07),(.435,zt),(.415,zt+.008),(-.05,zt)]
HK=(KRB,8.66); LK_=(6.88,7.42)
zet('Kroonlijst en goot - hoofdgebouw',omloop(kroonprofiel(*HK),[P0,P1,P3,P4,S1,A2,(8.93,-21.7)]),G5+'/Kroonlijst en goten','creme'); zet('Kroonlijst - verkropping risaliet',_tr(profiel([(-d*1000-70,z*1000) for d,z in kroonprofiel(*HK)[:15]]+[(-370,8490),(20,8490)],(RL-b1)*1000-20,(RR-b1)*1000+20),vlak(P1,P3)[0]),G5+'/Kroonlijst en goten','creme')
zet('Kroonlijst en goot - lage vleugel',omloop(kroonprofiel(*LK_),[(9.05,-22.077),SE,SJ]),G5+'/Kroonlijst en goten','creme'); lp=[(-.05,0),(.05,0),(.05,.18),(.28,.24),(.32,.42),(-.05,.42)]
hg=lambda pts,z:omloop([(d,z+a) for d,a in lp],pts); zet('Goten achterzijde',comp([hg([RZ,RN,NO,XE,XK],8.2),hg([XK,NK],9.6),hg([NK,P0],8.2),hg([OZ,RZ],6.85),hg([ON,OZ],6.1),hg([OJ,OM,OK],6.1)]),G5+'/Kroonlijst en goten','creme')
kl_=comp([box(-78,78,-262,-40,-45,85),box(-60,60,-270,-255,-28,68),box(-88,88,-272,-40,66,86),profiel([(-40,-45),(-232,-45),(-226,-80),(-185,-112),(-150,-150),(-146,-205),(-128,-228),(-40,-228)],-56,56)]); mk=[]
for M_,L_,z in((M1,L1,8.34),(M2,L2,8.34),(M3,L3,8.34),(M4,L4,8.34),(M5,L5,7.1)):
    n=round(L_/1780); mk+=[M_*schuif(L_*(i+.5)/n,0,z*1000) for i in range(n) if not(M_ is M2 and RL-b1-.1<L_*(i+.5)/n/1000<RR-b1+.1)]
reeks('Klos onder de goot',kl_,mk,G5+'/Kroonlijst en goten','creme')
gb=[]
for M_,L_,z in((M1,L1,8.66),(M2,L2,8.66),(M3,L3,8.66),(M4,L4,8.66),(M5,L5,7.42)): n=round(L_/640); gb+=[M_*schuif(L_*(i+.5)/n,0,z*1000) for i in range(n)]
reeks('Gootbeugel',comp([profiel([(-441,12),(-432,-72),(-400,-122),(-352,-152),(-305,-158),(-305,-165),(-356,-160),(-406,-128),(-440,-75),(-449,12)],-13,13),box(-13,13,-449,-250,10,16)]),gb,G5+'/Kroonlijst en goten','ijzer')
rp=lambda M_,u,z0,z1:_tr(comp([buis((u*1000,-75,z0*1000),(u*1000,-75,z1*1000-500),45),buis((u*1000,-75,z1*1000-500),(u*1000,-330,z1*1000-60),45)]+[Part.makeCylinder(54,95,V(u*1000,-75,z*1000)) for z in np.arange(z0+.6,z1-.6,1.9)]+[box(u*1000-15,u*1000+15,-75,5,z*1000+20,z*1000+50) for z in np.arange(z0+.6,z1-.6,1.9)]),M_)
zet('Regenpijpen',comp([rp(M2,14.35-b1,-.3,8.5),rp(M2,24.45-b1,-.3,8.5),rp(M1,.35,-.3,8.5),rp(M4,.5,-.7,8.5),rp(M4,10.75,-.7,8.5),rp(M5,9.45,-.7,7.3),rp(Mb,.6,-.2,8.3),rp(Mb,Lb/1000-.6,-.2,8.3)]),G5+'/Kroonlijst en goten','creme')
ank=[M4*schuif(u*1000,0,z*1000) for u in(1.3,2.6,6.4,7.7,10.4) for z in(4.2,7.55)]+[M5*schuif(u*1000,0,4100) for u in(3.1,6.3,9.3)]; reeks('Muuranker',comp([veelvlak([[(-10,-26,-340),(10,-26,-340),(10,-14,-340),(-10,-14,-340)],[(-17,-34,0),(17,-34,0),(17,-14,0),(-17,-14,0)],[(-10,-26,-340),(10,-26,-340),(17,-34,0),(-17,-34,0)],[(10,-26,-340),(10,-14,-340),(17,-14,0),(17,-34,0)],[(10,-14,-340),(-10,-14,-340),(-17,-14,0),(17,-14,0)],[(-10,-14,-340),(-10,-26,-340),(-17,-34,0),(-17,-14,0)]]),box(-15,15,-32,-14,0,330),box(-24,24,-40,-10,-22,22),box(-12,12,-14,5,-20,20)]),ank,G2,'ijzer')
# ================================================================ 5. daken [L]: vereniging van schilddaken, golvende pannen
def golf(as_,P,groep):
    """golfpannen 220 x 300 zichtmaat op een vlak; 6 stroken per pan"""
    O_,U,V_,N=[np.array(tuple(a),float) for a in as_]; B_,R_,K=220.,300.,6; pf=np.array([10,34,46,34,10,0,10.]); x0,y0,x1,y1=P.bounds; shapely.prepare(P); nx,ny=int((x1-x0)/B_)+2,int((y1-y0)/R_)+2
    c,r=np.meshgrid(np.arange(nx),np.arange(ny)); t=rng.integers(0,3,c.shape)
    for k in range(K):
        a=x0-60+c*B_+k*B_/K; b=a+B_/K; v0=y0+r*R_; bx=shapely.box(a,v0,b,v0+R_); vol=shapely.covers(P,bx); half=shapely.intersects(P,bx)&~vol
        W=lambda u,v,h:O_+np.multiply.outer(u,U)+np.multiply.outer(v,V_)+np.multiply.outer(h,N)
        A_,B1,Y=a[vol],b[vol],v0[vol]; o=np.ones_like(A_); q=[W(A_,Y,o*(pf[k]+34)),W(B1,Y,o*(pf[k+1]+34)),W(B1,Y+R_,o*(pf[k+1]+4)),W(A_,Y+R_,o*(pf[k]+4))]; z=[W(A_,Y,o*0),W(B1,Y,o*0)]
        T=np.stack([np.stack(x,1) for x in((q[0],q[1],q[2]),(q[0],q[2],q[3]),(z[0],z[1],q[1]),(z[0],q[1],q[0]))],1)
        for s in range(3): naar_buf((groep,TINT['pan'][s]),T[t[vol]==s].reshape(-1,3,3))
        g,ix=shapely.intersection(bx[half],P),np.flatnonzero(half.ravel()); av,vv,tv=a.ravel(),v0.ravel(),t.ravel()
        for gg,i in zip(g,ix):
            for h in getattr(gg,'geoms',[gg]):
                if h.geom_type!='Polygon' or h.area<60: continue
                for d in shapely.constrained_delaunay_triangles(h).geoms:
                    co=np.array(shapely.geometry.polygon.orient(d).exterior.coords)[:3]; hh=pf[k]+(pf[k+1]-pf[k])*(co[:,0]-av[i])/(B_/K)+30*(1-(co[:,1]-vv[i])/R_)+4; naar_buf((groep,TINT['pan'][tv[i]]),(O_+np.outer(co[:,0],U)+np.outer(co[:,1],V_)+np.outer(hh,N))[None])
def hv(p,q,W=1e3):
    a,b,c=p[0]-q[0],p[1]-q[1],p[2]-q[2]; L=math.hypot(a,b)
    if L<1e-9: return sbox(-W,-W,W,W) if c<=1e-9 else Polygon()
    nx,ny=a/L,b/L; ox,oy=-c/L*nx,-c/L*ny; tx,ty=-ny,nx; return Polygon([(ox+tx*W,oy+ty*W),(ox-tx*W,oy-ty*W),(ox-tx*W-nx*W,oy-ty*W-ny*W),(ox+tx*W-nx*W,oy+ty*W-ny*W)])
muur=shapely.union_all([Polygon(p).buffer(0) for p in VL.values()]); bu=lambda k,d=.28:Polygon(VL[k]).buffer(0).buffer(d,join_style=2)
DL=[(bu('west'),(vW,vWr,vWZr,vSH,vNn),8.5),(bu('west'),(vWN,vWr,vNn,vSH),8.5),(bu('west'),(vWZ,vWr,vWZr,vSH),8.5),(bu('noord'),(vNn,vNs,vWN,vXe),8.45),(bu('achter'),(vXw,vXe,vXh,vNs),8.45),(bu('zuid'),(vZs,vZn,vZh),7.2),(shapely.affinity.translate(bu('oost',.0),0,0).union(bu('oost').difference(sbox(-50,5.2,50,50))),(vOw,vOe),6.35)]
DS=[]
for i,(g,v,zr) in enumerate(DL):
    for p in v:
        r=g
        for q in v:
            if q is not p: r=r.intersection(hv(p,q))
        z=r
        for j,(g2,v2,_) in enumerate(DL):
            if j==i: continue
            bo=g2
            for q in v2:
                same=q==p and j>i                # gelijk vlak in twee delen: het eerste deel houdt het
                bo=bo.intersection(hv(p,(q[0],q[1],q[2]-(1e-4 if not (q==p and j<i) else -1e-4)))) if q!=p or j<i else bo.intersection(Polygon())
                if bo.is_empty: break
            z=z.difference(bo)
        n=V(-p[0],-p[1],1); n.normalize(); u=V(0,0,1).cross(n); u.normalize(); w=n.cross(u)
        for k in getattr(z,'geoms',[z]):
            if k.geom_type!='Polygon' or k.area<.05: continue
            H3=lambda c:[V(x*1000,y*1000,zv(p,(x,y))*1000) for x,y in c]; Q=H3(k.exterior.coords); o=min(Q,key=lambda q:q.z); pl2=lambda c:[((q-o).dot(u),(q-o).dot(w)) for q in c]
            golf((o,u,w,n),Polygon(pl2(Q),[pl2(H3(h.coords)) for h in k.interiors]).buffer(0),G5+'/Pannen')
            for deel,zz in((k.intersection(muur.buffer(-.02)),{8.5:8.25,8.45:8.25,7.2:6.95,6.35:6.25}[zr]),(k.difference(muur.buffer(-.02)).buffer(-.012),zr)):
                for kk in getattr(deel,'geoms',[deel]):
                    if kk.geom_type!='Polygon' or kk.area<.004: continue
                    for d in shapely.constrained_delaunay_triangles(kk).geoms:
                        c=list(shapely.geometry.polygon.orient(d).exterior.coords)[:3]
                        if d.area<.002: continue
                        lo=[(x*1000,y*1000,zz*1000) for x,y in c]; hi=[(x*1000,y*1000,max(zz+.004,zv(p,(x,y))-.004)*1000) for x,y in c]; DS.append(veelvlak([lo,hi]+[[lo[m],lo[(m+1)%3],hi[(m+1)%3]] for m in range(3)]+[[lo[m],hi[(m+1)%3],hi[m]] for m in range(3)]))
zet('Dak - kap',comp(DS),G5,'pan'); log('daken')
# nok- en hoekkepers
def laag(p,q,top,zl):                             # punt op de snijlijn van twee vlakken op hoogte zl
    d=np.cross([p[0],p[1],-1],[q[0],q[1],-1]); d=d/d[2]; return tuple(np.array(top)+d*(zl-top[2]))
AZ,AN,AX,AE,AK=sn(vWZ,vWZr,vSH),sn(vWN,vNn,vWr),sn(vNs,vXe,vNn),sn(vZs,vZn,vZh),sn(vXe,vXw,vXh); q1,q2,q3=sn(vW,vWZ,vWZr),sn(vW,vWr,vWZr),sn(vWN,vW,vWr); ax2=sn(vNs,vXe,vXw)
zn=sn(vNn,vNs,vWr); zz_=sn(vZs,vZn,vWZr); oz=sn(vOw,vOe,vZn); g_=(ON[0]+(OK[0]-ON[0])*(1-ug*1000/Lg),ON[1]+(OK[1]-ON[1])*(1-ug*1000/Lg)); og=(*g_,zg(ug))
lij=[(AZ,q1),(q1,q2),(q2,q3),(q3,AN),(zn,AX),(AX,ax2),(ax2,AK),(zz_,AE),(oz,og),(AZ,laag(vWZ,vSH,AZ,8.75)),(AZ,laag(vWZr,vSH,AZ,8.75)),(AN,laag(vWN,vNn,AN,8.7)),(ax2,laag(vNs,vXe,ax2,8.7)),(AK,laag(vXe,vXh,AK,8.7)),(AK,laag(vXw,vXh,AK,9.9)),(AE,laag(vZs,vZh,AE,7.4))]
def vorst(a,b):
    a,b=V(*mm(a)),V(*mm(b)); L=(b-a).Length; n=max(1,round(L/330)); d=(b-a)*(1/n); s=[]
    for i in range(n): p=a+d*i+V(0,0,-18); s.append(Part.makeCone(112,96,d.Length*1.04,p,d))
    return s
zet('Vorsten',comp(sum([vorst(b,a) if a[2]>b[2] else vorst(a,b) for a,b in lij],[])),G5,'pan1')
lb=lambda a,b:buis(mm(a),mm(b),45); zet('Kilgoten',comp([lb(sn(vWr,vNs,vNn) ,laag(vWr,vNs,sn(vWr,vNs,vNn),8.7)),lb(zz_,laag(vWZr,vZn,zz_,8.6)) ,lb(oz,laag(vOw,vZn,oz,7.0))]),G5,'lood')
# dakkapellen: voorkant in het gevelvlak, op de assen 2, 4, 6, 8 en 10 [F]
w,h=1850,1430; fr=box(-w/2,w/2,0,110,0,h).cut([box(-w/2+130,-55,-50,200,130,h-130),box(55,w/2-130,-50,200,130,h-130)]); ka=[('voorkant',comp([fr]+[box(a-16,b+16,-10,20,114,h-114).cut(box(a,b,-50,90,130,h-130)) for a,b in((-w/2+130,-55),(55,w/2-130))]+[box(-34,34,-16,10,0,h),profiel([(-45,60),(-45,88),(20,112),(20,60)],-w/2-25,w/2+25),box(-w/2-75,w/2+75,-85,1500,h-10,h+18),profiel([(-70,h+18),(-70,h+120),(-84,h+130),(-105,h+168),(-122,h+190),(-122,h+210),(1500,h+225),(1500,h+18)],-w/2-100,w/2+100)]),'creme'),('lood',comp([profiel([(-128,h+206),(-128,h+216),(1500,h+234),(1500,h+224)],-w/2-106,w/2+106),profiel([(-150,-40),(-150,-28),(8,62),(8,0)],-w/2-60,w/2+60)]),'lood')]
rk=[]
for a,b in((-w/2+130,-55),(55,w/2-130)): rk+=[box(a,b,30,75,130,h-130).cut(box(a+45,b-45,0,100,175,h-175)),box((a+b)/2-11,(a+b)/2+11,38,70,130,h-130)]+[box(a,b,38,70,130+(h-260)*k/2-11,130+(h-260)*k/2+11) for k in(1,)]
ka+=[('ramen',comp(rk),'raamgroen'),('glas',box(-w/2+130,w/2-130,50,53,130,h-130),'glas'),('kamer',box(-w/2+100,w/2-100,112,118,100,h-100),'nacht'),('wangen',comp([box(-w/2+15,w/2-15,120,1500,-250,h)]+[box(e*(w/2-7)-9,e*(w/2-7)+9,110+k*165,110+k*165+155,-250,h-10) for e in(-1,1) for k in range(8)]),'creme')]
MDK=[M1*schuif(5900,0,0),M2*schuif((12.8-b1)*1000,0,0),M2*schuif((19.5-b1)*1000,0,0),M2*schuif((26.27-b1)*1000,0,0),M3*schuif((33.45-b1-b2)*1000,0,0),M4*schuif(5550,0,0)]; MDK=[m*schuif(0,45,8830) for m in MDK]
for nm,s,kl in ka: reeks('Dakkapel - %s'%nm,s,MDK,G5+'/Dakkapellen',kl)
# schoorsteen
Ms=vlak(P1,P3)[0]; Ms=App.Matrix(Ms.A11,Ms.A12,0,2200,Ms.A21,Ms.A22,0,-14300,0,0,1,0,0,0,0,1); zet('Schoorsteen - kern',_tr(box(-490,490,-610,610,11500,16150),Ms),G5+'/Schoorsteen','bakvoeg')
for i,(o,l_) in enumerate((((-490,-610),980),((490,-610),1220),((490,610),980),((-490,610),1220))): c,s=[(1,0),(0,1),(-1,0),(0,-1)][i]; bekleed(assen(Ms*App.Matrix(c,-s,0,o[0],s,c,0,o[1],0,0,1,0,0,0,0,1)),sbox(0,11500,l_,16150),RB('bak'),G5+'/Schoorsteen')
zet('Schoorsteen - band en dekplaat',_tr(comp([box(-540,540,-660,660,15850,15990),box(-420,-300,-540,540,16150,16330),box(300,420,-540,540,16150,16330),box(-560,560,-680,680,16330,16400)]),Ms),G5+'/Schoorsteen','hardsteen'); zet('Schoorsteen - uitgemetselde lagen',_tr(comp([box(-490-d,490+d,-610-d,610+d,z,z+60) for z,d in((15610,18),(15670,36),(15730,54),(15790,54),(12000,1))]),Ms),G5+'/Schoorsteen','kerk1'); zet('Schoorsteen - loodslab',_tr(box(-560,560,-680,680,12300,14050),Ms).common(comp(DS)).translated(V(0,0,70)) if False else _tr(comp([box(-520,520,-640,640,13500,14150)]),Ms),G5+'/Schoorsteen','lood')
# ================================================================ 6. voortuin met hek [F 1962], noordgrens en beplanting [A]
def vl(nm,P,z0,z1,kl):
    zet(nm,comp([Part.Face([Part.makePolygon([V(x*1000,y*1000,z0*1000) for x,y in q.coords]) for q in[g.exterior]+list(g.interiors)]).extrude(V(0,0,(z1-z0)*1000)) for g in getattr(P,'geoms',[P]) if g.geom_type=='Polygon' and g.area>.05]),G6,kl)
GA,GM,GB=(-40.5,-18.6),(-39.85,-19.5),(-39.15,-20.4); HL=[(-41.7,-11.0),(-42.2,-14.6),(-41.5,-17.1),GA]; HR=[GB,(-38.2,-21.35),(-36.6,-21.8),(-31.3,-22.25),(-22.0,-22.7),(-12.0,-22.85),(-2.10,-22.9)]
NG=[(-32.4,-2.3),(-16.6,12.4)]; TU=Polygon(HL+HR+[P4,P3,P1,P0]+NG[::-1]).buffer(0); DP=np.array([MD.A14,MD.A24])/1000; uit_=np.array([MD.A12,MD.A22])*-1; ln=np.array([MD.A11,MD.A21])
gm=np.array(GM); d1=DP+uit_*.4; w1=DP+uit_*9; pad=shapely.LineString([tuple(d1),tuple(DP+uit_*5),tuple(gm+(DP-gm)*.28),tuple(gm)]).buffer(1.35,join_style=1).union(shapely.LineString([P0,P1,P3,P4]).buffer(3.7,cap_style=2)); pad=pad.buffer(1.2).buffer(-1.2).intersection(TU)
ge=shapely.LineString([P0,P1,P3,P4]).buffer(1.15,cap_style=2).intersection(TU).difference(shapely.LineString([tuple(DP),tuple(DP+uit_*3)]).buffer(2.4,cap_style=2)); pad=pad.difference(ge); rb=shapely.LineString(HR[1:]).buffer(1.6,cap_style=2).union(shapely.LineString(HL[:-1]).buffer(1.5,cap_style=2)).intersection(TU).difference(pad.buffer(.3)).difference(ge); gz=TU.difference(pad).difference(ge).difference(rb)
vl('Tuinpad - grind',pad,-.9,-.32,'halfverharding'); vl('Gazon',gz.buffer(-.03).simplify(.01),-.9,-.30,'gras'); vl('Bloemborders',ge.union(rb),-.9,-.27,'aarde')
hof=Polygon([RZ,RN,NO,(18.5,20.5),(23.5,8),OK,ON,OZ]).buffer(0).difference(muur); vl('Binnenplaats - keien',hof,-.9,-.34,'keien')
BUI=sbox(-46,-31,42,-22.0).difference(TU).difference(muur).difference(sbox(21.3,-21.62,42,-10)); rij=sbox(-46,-31,42,-25.35); vl('Trottoir Wouwsestraat',BUI.difference(rij).difference(sbox(-46,-31,42,-25.23)),-1.0,-.43,'trottoir'); vl('Trottoirband',sbox(-46,-25.37,42,-25.23),-1.0,-.42,'hardsteen'); vl('Wouwsestraat - klinkers',rij,-1.1,-.55,'klinker'); vl('Trottoir Zuivelstraat',sbox(-46,-22,-36,-8).difference(TU).difference(Polygon([(-41.7,-11),(-32.4,-2.3),(-30,-8)])),-1.0,-.43,'trottoir')
# hek: stijlen, spijlen met punten, korte tussenspijlen en fries met krullen
def lijn(l,st):                                   # punten op afstand st langs een lijn, met richting
    L_=shapely.LineString(l); n=max(1,round(L_.length/st)); r=[]
    for i in range(n+1): a,b=L_.interpolate(i/n,normalized=True),L_.interpolate(min(1,i/n+1e-3),normalized=True); a0=a if i<n else L_.interpolate(1-1e-3,normalized=True); r.append((a.x,a.y,math.atan2(b.y-a0.y,b.x-a0.x)))
    return r
mz=lambda x,y,t,z=-.43:schuif(x*1000,y*1000,z*1000)*App.Placement(V(),App.Rotation(V(0,0,1),math.degrees(t))).toMatrix()
punt=lambda r,z,h:Part.makeCone(r*1.5,0,h,V(0,0,z)); PS=[];SP=[];KS=[];KR=[];lig=[]
for l in(HL,HR):
    v_=lijn(l,1.72); PS+=[mz(*q) for q in v_ if min(math.dist(q[:2],GA),math.dist(q[:2],GB))>.3]
    for a,b in zip(v_,v_[1:]):
        A_,B_=np.array(a[:2]),np.array(b[:2]); t=math.atan2(*(B_-A_)[::-1]); L_=np.linalg.norm(B_-A_); n=round(L_/.215)
        op_=max([0]+[.44*(1-min(1,max(0,min(math.dist(q,GA),math.dist(q,GB))/1.75)))**1.6 for q in()])
        zz=lambda q:.44*max(0,1-min(math.dist(q,GA),math.dist(q,GB))/1.72)**1.5
        for i in range(1,n): q=A_+(B_-A_)*i/n; SP.append((q[0],q[1],t,zz(q)))
        for i in range(n): q=A_+(B_-A_)*(i+.5)/n; KS.append(mz(*q,t)); KR.append(mz(*q,t,-.43+1.17+zz(q)))
        k=4
        for i in range(k):
            q,r=A_+(B_-A_)*i/k,A_+(B_-A_)*(i+1)/k; lig+=[staaf((*(q*1000),(z+(zz(q) if z>1 else 0)-.43)*1000),(*(r*1000),(z+(zz(r) if z>1 else 0)-.43)*1000),12,30) for z in(.10,.52,1.10,1.24)]
stijl=lambda h,b:comp([box(-b,b,-b,b,-300,h),Part.makeCylinder(b*1.45,30,V(0,0,h)),veelvlak([[(-b,-b,h+30),(b,-b,h+30),(b,b,h+30),(-b,b,h+30)],*[[(x*b,y*b,h+30),(p*b,q*b,h+30),(0,0,h+160)] for (x,y),(p,q) in zip([(-1,-1),(1,-1),(1,1),(-1,1)],[(1,-1),(1,1),(-1,1),(-1,-1)])]])])
HG=G6+'/Hek en poort'; reeks('Hek - stijl',stijl(1280,24),PS,HG,'ijzer'); reeks('Poort - stijl',stijl(1720,34),[mz(*GA,.9),mz(*GB,.9)]+[mz(GA[0]+.09,GA[1]-.12,.9),mz(GB[0]-.09,GB[1]+.12,.9)],HG,'ijzer')
hs={}
for x,y,t,dz in SP: hs.setdefault(round(dz/.08),[]).append(mz(x,y,t))
for k,mt in hs.items(): h=1310+k*80; reeks('Hek - spijl %d mm'%(h+90),comp([buis((0,0,40),(0,0,h),8),punt(8,h,95)]),mt,HG,'ijzer')
reeks('Hek - korte spijl',comp([buis((0,0,40),(0,0,640),7),punt(7,640,75)]),KS,HG,'ijzer'); zet('Hek - liggers',comp(lig),HG,'ijzer')
kr=lambda x,z,r,a0,a1,n=9:[buis((x+r*math.cos(a0+(a1-a0)*i/n),0,z+r*math.sin(a0+(a1-a0)*i/n)),(x+r*math.cos(a0+(a1-a0)*(i+1)/n),0,z+r*math.sin(a0+(a1-a0)*(i+1)/n)),5) for i in range(n)]
reeks('Hek - friesornament',comp(sum([kr(e*42,f*26,26,math.pi/2*(1 if e*f>0 else 1),math.pi/2+e*f*4.4) for e in(-1,1) for f in(-1,1)],[])+[Part.makeSphere(15,V(0,0,0))]),KR,HG,'ijzer')
vl2=[]
for A_,B_ in((GA,GM),(GM,GB)):                    # poortvleugels: bovenkant loopt op naar de stijlen
    A_,B_=np.array(A_),np.array(B_); L_=np.linalg.norm(B_-A_); t=math.atan2(*(B_-A_)[::-1]); hh=lambda s:1.16+.42*(abs(2*0+((s if A_ is not None and tuple(A_)==GM else 1-s))))**1.7; g_=[]
    for i in range(1,6): s_=i/6; g_+=[buis((s_*L_*1000,0,60),(s_*L_*1000,0,hh(s_)*1000+90),8),Part.makeCone(12,0,95,V(s_*L_*1000,0,hh(s_)*1000+90))]
    for i in range(12): s_=(i+.5)/12; g_+=[buis((s_*L_*1000,0,60),(s_*L_*1000,0,640),7),Part.makeCone(10,0,75,V(s_*L_*1000,0,640))]
    for i in range(8): a,b=i/8,(i+1)/8; g_+=[staaf((a*L_*1000,0,(hh(a)+d)*1000),(b*L_*1000,0,(hh(b)+d)*1000),12,28) for d in(0,-.15)]
    g_+=[box(0,L_*1000,-6,6,z,z+30) for z in(70,520)]+[staaf((40,0,90),(L_*1000-40,0,520),10,24),staaf((40,0,520),(L_*1000-40,0,90),10,24)]; vl2.append(_tr(comp(g_),mz(*A_,t)))
zet('Poort - vleugels',comp(vl2+[_tr(box(-22,22,-22,22,40,1330),mz(*GM,.9))]),HG,'ijzer')
# tuinmuur aan de noordkant [A]
for a,b in(((-41.7,-11.0),NG[0]),(NG[0],NG[1]),(NG[1],(-14.6,14.4))):
    m_,l_,_=vlak(a,b) ; m2,_,_=vlak(b,a); zet('Tuinmuur %.0f'%a[0],_tr(box(0,l_,0,220,-800,1650),m2*schuif(0,-220,0)),G6+'/Tuinmuur','bakvoeg'); bekleed(assen(m_*schuif(0,-0,0)),sbox(0,-700,l_,1650),RB('bak'),G6+'/Tuinmuur') if False else None; bekleed(assen(m2*schuif(0,-220,0)),sbox(0,-700,l_,1650),RB('bak'),G6+'/Tuinmuur'); bekleed(assen(m_),sbox(0,-700,l_,1650),RB('bak'),G6+'/Tuinmuur'); zet('Tuinmuur %.0f - ezelsrug'%a[0],_tr(profiel([(-270,1650),(-110,1760),(50,1650)],-30,l_+30),m2),G6+'/Tuinmuur','pan')
# buisleuning langs het trottoir [F 1962]
lp_=[(-39.6,-25.0),(-36.4,-25.0),(-33.2,-25.0),(-30.0,-25.0),(-26.8,-25.0),(-23.6,-25.0)]; zet('Buisleuning langs de rijbaan',comp([buis((x*1000,y*1000,-600),(x*1000,y*1000,470),24) for x,y in lp_]+[buis((lp_[0][0]*1000,-25000,z),(lp_[-1][0]*1000,-25000,z),24) for z in(80,470)]),G6,'staal')
rs=[M4*schuif(u*1000,0,-60) for u in(1.75,6.45,10.1)]+[M5*schuif(u*1000,0,-60) for u in(3.1,6.27,9.0)]; reeks('Ventilatierooster',comp([box(-105,105,-14,6,0,130).cut(box(-92,92,-30,20,12,118))]+[box(x-6,x+6,-9,4,12,118) for x in range(-78,90,26)]),rs,G2,'ijzer')
reeks('Keldersleuf',box(-420,420,-27,12,-430,-330),[M4*schuif(u*1000,0,0) for u in(2.6,7.5)],G2,'nacht'); zet('Straatnaambord - bord',_tr(box(1020,1880,-20,4,3420,3600),M4),G2,'emaille'); zet('Straatnaambord - letters',_tr(pp(shapely.union_all([tekst('WOUWSESTRAAT',1450,3510,72),sbox(1035,3435,1865,3585).difference(sbox(1043,3443,1857,3577))]),-23,-19),M4),G2,'wit')
lp3=comp([draai([(95,0),(95,420),(62,480),(52,560),(44,2600),(60,2620),(60,2680),(38,2700),(30,5200),(0,5230)])]+[buis((0,0,5150),(0,-420,5480),17),buis((0,-420,5480),(0,-820,5430),17),Part.makeCone(210,70,150,V(0,-860,5270)),Part.makeCylinder(60,60,V(0,-860,5410))]); Mlp=[schuif(-21.2e3,-24.9e3,-430),schuif(12.5e3,-24.9e3,-430)]; reeks('Lantaarnpaal',lp3,Mlp,G6,'lantgroen'); reeks('Lantaarnpaal - bol',Part.makeSphere(120,V(0,-860,5250)),Mlp,G6,'lamp')
gl=comp([box(-60,60,-10,0,-120,120),buis((0,0,60),(0,-650,120),16),buis((0,0,-60),(0,-500,95),9),buis((0,-650,120),(0,-650,20),12),Part.makeCone(230,60,150,V(0,-650,-60)),Part.makeCone(40,20,80,V(0,-650,90))]); MGl=[M4*schuif(6500,0,3500)]; reeks('Wandlantaarn',gl,MGl,G2,'zwart'); reeks('Wandlantaarn - glas',Part.makeCone(90,190,230,V(0,-650,-290)),MGl,G2,'lamp')
# ================================================================ massa's en bekleding
for nm,(g,l) in MAS.items(): s=fuse(l); c=GAT.get(nm,[]); zet(nm+' - muren',s.cut(c) if c else s,g,'bakvoeg')
BD=0
for (g,kl),l in sorted(BUF.items()): t=np.concatenate([x for x in l if len(x)] or [np.zeros((0,3,3))]); BD+=len(t); mesh('%s - %s'%(g.split(' ',1)[1].replace('/',' '),kl),t,g,kl)
log('%d driehoeken bekleding'%BD)
_dub=[(round(p_.intersection(t_).area/1e6,2),tuple(round(k/1000,1) for k in a__[0])) for i_,(a__,p_) in enumerate(VLK) for b__,r__ in VLK[:i_] for t_ in[invlak(a__,b__,r__)] if t_ is not None and p_.intersection(t_).area>5e4]; log('DUBBEL: %d %s'%(len(_dub),_dub[:9]))
opslaan()

import json,math,random
exec(open('s5lib.py').read().split("random.seed(5)")[0])
def T(x,y,key,size,fill='#fff',stroke=None,sw=6,rot=0,align='center'):
    s={"t":"text","x":x,"y":y,"key":key,"size":size,"fill":fill,"align":align}
    if stroke: s["stroke"]=stroke; s["sw"]=sw
    if rot: s["rot"]=rot
    return s
PR=lib['props']
def pr(n,sh,grip=(0,0),upright=True):
    d={"grip":list(grip),"shapes":sh}
    if upright: d["upright"]=True
    PR[n]=d
SY=1250                                   # поверхность дороги
B=[1250,1300,1350,1470,1560,1780]         # границы слоёв: асфальт, связующий, щебень, песок, грунт
COL=['#3f424b','#585c66','#a8a39a','#e3cf95','#8a6a47']
X0,X1=-300,1380
def gauss(x,c,w): return math.exp(-((x-c)/w)**2)
def floor_of(bowl,x):
    if not bowl: return -1e9
    c,hw,dp,sh=bowl['c'],bowl['hw'],bowl['depth'],bowl.get('shape','round')
    u=(x-c)/hw
    if abs(u)>=1: return -1e9
    if sh=='box': return SY+dp if abs(u)<0.92 else SY+dp*(1-abs(u))/0.08
    return SY+dp*math.sqrt(max(0,1-u*u))
def section(nl=5,d=None,bowl=None,wet=None,cracks=(),ice=(),water=(),patches=(),extra=(),hole=False,seed=3):
    rnd=random.Random(seed); xs=list(range(X0,X1+1,10)); s=[]
    def yk(k,x):
        y=B[k]+(d(k,x) if d else 0)
        return max(y,floor_of(bowl,x)) if k<nl else y
    def runs(i,xa=X0,xb=X1):
        out=[];cur=[]
        for x in xs:
            if x<xa or x>xb:
                if cur: out.append(cur);cur=[]
                continue
            a,b=yk(i,x),yk(i+1,x)
            if b-a>1.5: cur.append((x,a,b))
            elif cur: out.append(cur);cur=[]
        if cur: out.append(cur)
        return out
    if bowl and nl==5:
        pts=[(x,floor_of(bowl,x)) for x in xs if floor_of(bowl,x)>-1e8]
        if pts: s.append(P([(pts[0][0],SY)]+pts+[(pts[-1][0],SY)],'#2e2218',OUT,4))
    for i in range(nl):
        for r in runs(i):
            s.append(P([(x,a) for x,a,b in r]+[(x,b) for x,a,b in reversed(r)],COL[i],OUT,4))
    # фактура
    for i in range(nl):
        n={0:70,1:40,2:150,3:140,4:140}[i]
        for _ in range(n):
            x=rnd.uniform(X0+20,X1-20); a,b=yk(i,x),yk(i+1,x)
            if b-a<22: continue
            y=rnd.uniform(a+9,b-9)
            if i==0: s.append(C(x,y,3,'#55596a',None,0))
            elif i==1: s.append(R(x,y,12,4,'#6e7280',2,None,0))
            elif i==2: s.append(C(x,y,rnd.uniform(6,12),'#8c877d',None,0))
            elif i==3: s.append(C(x,y,3,'#c9b47a',None,0))
            else: s.append(C(x,y,rnd.choice([4,5,8]),'#6e5238',None,0))
    if hole:                                   # тёмная яма в плите (плоский вид)
        pass
    if wet:
        wx0,wx1,k0=wet
        for i in range(k0,nl):
            for r in runs(i,wx0,wx1):
                s.append(P([(x,a) for x,a,b in r]+[(x,b) for x,a,b in reversed(r)],'rgba(40,100,190,.38)',None,0))
    for (x,y0,y1,w) in water:
        s.append(P([(x-w/2,y0),(x+w/2,y0),(x+w/4,y1),(x-w/4,y1)],'rgba(70,150,235,.85)',None,0))
    for (cx,cy,rx,ry) in ice:
        s.append(E(cx,cy,rx,ry,'#cdeeff',"#5aa6cf",4)); s.append(E(cx-rx*.25,cy-ry*.3,rx*.4,ry*.25,'rgba(255,255,255,.7)',None,0))
    for (x0,x1,y0,y1,f) in patches:
        s.append(R(x0,y0,x1-x0,y1-y0,f,3,OUT,4))
    for pl in cracks:
        for j in range(len(pl)-1): s.append(L(pl[j][0],pl[j][1],pl[j+1][0],pl[j+1][1],OUT,7))
    s+=list(extra)
    # обводка верха
    return s
def flat_pit():   # вид «снаружи»: плита асфальта 100 px лежит на земле, в ней яма
    s=section(2,bowl={'c':540,'hw':160,'depth':100,'shape':'box'})
    s.append(R(380,1250,320,100,'#3a2c20',None,None,0))
    s+=[C(450,1330,12,'#5d6372',OUT,3),C(610,1335,10,'#5d6372',OUT,3),C(540,1300,9,'#4a3826',None,0),L(380,1250,380,1350,OUT,5),L(700,1250,700,1350,OUT,5)]
    return s
pr('sec_flat',flat_pit())
pr('sec_full',section(5))
bulge=lambda b: (lambda k,x: -b*gauss(x,540,260)*(1 if k<4 else (0.55 if k==4 else 0)))
cr=[[(500,1250),(515,1280),(498,1320),(520,1350)],[(600,1250),(588,1290),(606,1330)]]
lens1=[(470,1590,60,10),(600,1630,80,12)]
lens2=[(440,1545,90,17),(540,1575,120,22),(660,1540,90,18),(520,1500,60,14)]
pr('sec_f1',section(5,ice=lens1,seed=3))
pr('sec_f2',section(5,d=bulge(60),ice=[(a,b-45*gauss(a,540,260),c,e+6) for a,b,c,e in lens2],seed=3))
sag=lambda k,x: 34*gauss(x,540,230)*(1 if k<3 else (0.7 if k==3 else (0.3 if k==4 else 0)))
pr('sec_thaw',section(5,d=sag,wet=(300,780,2),cracks=cr,water=[(480,1360,1520,16),(600,1380,1560,14)],seed=3))
pr('sec_crack',section(5,cracks=cr,wet=None,seed=3))
pr('sec_wet',section(5,cracks=cr,wet=(380,700,2),water=[(500,1260,1500,14),(606,1250,1470,12)],seed=3))
pit=dict(c=540,hw=170,depth=190,shape='round')
pr('sec_pit',section(5,bowl=pit,wet=(300,780,2),seed=3))
pr('sec_pit0',section(5,bowl=pit,seed=3))
rut=lambda k,x: (42*(gauss(x,380,70)+gauss(x,700,70)) if k==0 else (20*(gauss(x,380,100)+gauss(x,700,100)) if k==1 else (6*(gauss(x,380,100)+gauss(x,700,100)) if k==2 else 0)))
mesh=[[(300,1250),(318,1275),(340,1255),(362,1285)],[(340,1255),(350,1300)],[(660,1250),(682,1278),(704,1255),(726,1284)],[(704,1255),(712,1300)]]
pr('sec_rut',section(5,d=rut,cracks=mesh,seed=3))
pr('sec_patch',section(5,wet=(380,700,2),patches=[(390,690,1250,1300,'#2f323a')],water=[(500,1360,1480,14),(606,1380,1500,12)],seed=3))
cut=dict(c=540,hw=230,depth=400,shape='box')
pr('sec_cut',section(5,bowl=cut,water=[],extra=[E(540,1640,180,18,'rgba(70,150,235,.85)',OUT,3)],seed=3))
def pipe_shapes(): return [R(380,1625,320,20,'#6b7384',None,OUT,4)] if False else [R(400,1590,280,40,'#8f98a8',18,OUT,5),R(400,1600,280,10,'rgba(255,255,255,.5)',5,None,0)]
pr('sec_drain',section(5,bowl=cut,patches=[(310,770,1630,1650,'#a8a39a')],extra=pipe_shapes(),seed=3))
pr('sec_base',section(5,bowl=dict(c=540,hw=230,depth=100,shape='box'),patches=[(310,770,1350,1650,'#a8a39a')],extra=pipe_shapes(),seed=3))
pr('sec_new',section(5,patches=[(310,770,1350,1650,'#a8a39a'),(310,770,1250,1350,'#2f323a')],extra=pipe_shapes(),seed=3))
# подписи слоёв
for i,(k,y) in enumerate([('lb_asph',1275),('lb_bind',1327),('lb_grav',1415),('lb_sand',1520),('lb_soil',1680)]):
    pr(f'lb{i+1}',[T(-120,y+13,k,44,'#fff','#1e1b26',8,align='left')])
# ───── карточки ─────
CARD=lambda: R(-360,-230,720,460,'#fffdf5',26,OUT,6)
pr('sub_card',[CARD(),C(-250,-80,64,'#8fb7e8',OUT,5),C(-250,-100,22,'#fff',OUT,4),P([(-290,-40),(-250,-76),(-210,-40)],'#fff',OUT,4),
   T(-160,-100,'sub_t1',38,'#6b7384',align='left'),T(-160,-40,'sub_t2',46,'#1e1b26',align='left'),
   R(-300,40,600,6,'#e3dfd0',3,None,0),T(0,115,'sub_t3',34,'#e5493a'),P([(-30,160),(0,190),(30,160),(15,145),(0,158),(-15,145)],'#e5493a',OUT,3)])
def soil(x,col,dots,wetf):
    s=[R(x-70,-70,140,140,col,10,OUT,5)]
    for (a,b,r,c) in dots: s.append(C(x+a,b,r,c,None,0))
    if wetf: s+=[P([(x-30,-40),(x-22,-20),(x-38,-20)],'#5aa6ff',None,0),P([(x+30,10),(x+38,30),(x+22,30)],'#5aa6ff',None,0)]
    return s
sand=[(-40,-30,4,'#c9b47a'),(0,20,4,'#c9b47a'),(40,-10,4,'#c9b47a'),(-20,40,4,'#c9b47a'),(30,45,4,'#c9b47a'),(-45,15,4,'#c9b47a')]
grav=[(-35,-35,14,'#8c877d'),(25,-30,12,'#8c877d'),(-10,10,15,'#8c877d'),(40,20,12,'#8c877d'),(-40,40,11,'#8c877d')]
clay=[(0,0,0.1,'#c9803e')]
CK=lambda x,y: [L(x-24,y,x-6,y+22,'#3fa856',12),L(x-6,y+22,x+28,y-22,'#3fa856',12)]
CR=lambda x,y: [L(x-22,y-20,x+22,y+20,'#e5493a',12),L(x+22,y-20,x-22,y+20,'#e5493a',12)]
pr('soil_cards',[CARD()]+soil(-255,'#e3cf95',sand,False)+soil(-85,'#bdb7ac',grav,False)+soil(85,'#b5753a',clay,True)+soil(255,'#7d7466',clay,True)+
   CK(-255,125)+CK(-85,125)+CR(85,125)+CR(255,125)+
   [T(-255,-100,'soil_sand',28,'#1e1b26'),T(-85,-100,'soil_grav',28,'#1e1b26'),T(85,-100,'soil_clay',28,'#1e1b26'),T(255,-100,'soil_silt',28,'#1e1b26')])
def wardrobe(x,y,tilt=0):
    c=math.cos(math.radians(tilt)); sn=math.sin(math.radians(tilt))
    def tp(px,py): return (x+px*c-py*sn, y+px*sn+py*c)
    pts=[tp(-50,0),tp(50,0),tp(50,-130),tp(-50,-130)]
    s=[P(pts,'#8a5f3a',OUT,5)]
    a,b=tp(0,-130),tp(0,0); s.append(L(a[0],a[1],b[0],b[1],OUT,4))
    for sx in (-14,14): p=tp(sx,-62); s.append(C(p[0],p[1],5,'#ffd24a',OUT,2))
    return s
pr('wd_cmp',[CARD(),L(0,-200,0,200,'#e3dfd0',4),R(-300,60,200,40,'#c9ccd3',4,OUT,5)]+wardrobe(-200,60,0)+[C(-250,-140,0.1,'#fff',None,0)]+
   [R(40,60,200,50,'#f2d04a',22,OUT,5),C(80,85,8,'#c9a82a',None,0),C(130,78,10,'#c9a82a',None,0),C(180,90,8,'#c9a82a',None,0)]+wardrobe(140,60,14)+
   CK(-200,150)+CR(140,150)+[T(-200,-170,'wd_t1',30,'#1e1b26'),T(140,-170,'wd_t2',30,'#1e1b26')])
json.dump(lib,open(LIB,'w'),ensure_ascii=False,indent=2); print('ok16 props')

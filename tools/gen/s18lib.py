import json,math,random
exec(open('s5lib.py').read().split("random.seed(5)")[0])
def T(x,y,key,size,fill='#1e1b26',stroke=None,sw=6,rot=0,align='center'):
    s={"t":"text","x":x,"y":y,"key":key,"size":size,"fill":fill,"align":align}
    if stroke: s["stroke"]=stroke; s["sw"]=sw
    if rot: s["rot"]=rot
    return s
PR=lib['props']
def pr(n,sh,grip=(0,0),upright=True):
    PR[n]={"grip":list(grip),"shapes":sh,**({"upright":True} if upright else {})}
GY=1250
COLS=['#ff4d4d','#ffd24a','#4dd2ff','#7dff7d','#ff7de0']
def rgba(h,a): return f"rgba({int(h[1:3],16)},{int(h[3:5],16)},{int(h[5:7],16)},{a})"
def sag(p0,p1,drop,n=24):
    return [(p0[0]+(p1[0]-p0[0])*i/n, p0[1]+(p1[1]-p0[1])*i/n+drop*4*(i/n)*(1-i/n)) for i in range(n+1)]
def garl(pts,step=44,glow=24,seed=0):
    """гирлянда по ломаной: провод + лампочки в 3 мигающих группах"""
    segs=[]; acc=0; out=[]
    for (a,b) in zip(pts,pts[1:]):
        d=math.hypot(b[0]-a[0],b[1]-a[1]); 
        t=(step-acc) if acc else 0
        while t<=d:
            out.append((a[0]+(b[0]-a[0])*t/d,a[1]+(b[1]-a[1])*t/d)); t+=step
        acc=(d-(t-step)) if d>0 else acc
    groups=[[],[],[]]
    for i,(x,y) in enumerate(out):
        c=COLS[(i+seed)%5]
        groups[i%3]+= [C(x,y,glow,rgba(c,.28),None,0),C(x,y,11,c,OUT,3)]
    sh=[{"t":"poly","pts":[[round(x,1),round(y,1)] for x,y in pts],"stroke":"#17402b","sw":4,"closed":False}]
    for k,g in enumerate(groups): sh.append({"t":"g","x":0,"y":0,"anim":{"k":"blink","s":1.5+0.3*k,"a":0.18,"ph":k*1.1},"shapes":g})
    return sh
def house(x,w,h,col,roof,on,door=True):
    s=[R(x-w/2,-h,w,h,col,6,OUT,5),P([(x-w/2-26,-h),(x,-h-w*0.38),(x+w/2+26,-h)],roof,OUT,5)]
    wc='#ffd96a' if on else '#1d2a4d'
    nw=2 if w<260 else 3
    for i in range(nw):
        wx=x-w/2+w*(i+0.5)/nw
        if on: s.append(C(wx,-h*0.55,46,'rgba(255,217,106,.22)',None,0))
        s.append(R(wx-26,-h*0.55-30,52,60,wc,6,OUT,4))
    if door: s.append(R(x-22,-80,44,80,'#7a4f33',6,OUT,4))
    return s
NB=(110,240,230,'#e8c9a0','#b5483a'); H2=(400,200,190,'#cfe0ee','#4a6fa5'); MY=(800,340,280,'#f0e4c8','#8a3d3d')
def row(on): return house(NB[0],NB[1],NB[2],NB[3],NB[4],on)+house(H2[0],H2[1],H2[2],H2[3],H2[4],on)
pr('hrow_on',row(True)); pr('hrow_off',row(False))
pr('my_on',house(MY[0],MY[1],MY[2],MY[3],MY[4],True)); pr('my_off',house(MY[0],MY[1],MY[2],MY[3],MY[4],False))
# гирлянды (мировые координаты, спавн 0,0)
def roofline(h,pad=10): 
    x,w,hh=h[0],h[1],h[2]; return [(x-w/2-26-pad,-hh+4),(x,-hh-w*0.38-pad),(x+w/2+26+pad,-hh+4)]
def W(pts): return [(x,y+GY) for x,y in pts]
pr('gl_my',garl(W(roofline(MY)),46,26,1),upright=True)
pr('gl_h2',garl(W(roofline(H2)),42,22,2)); 
pr('gl_nb0',garl(W(roofline(NB)),42,22,3))
nbx=NB[0]
pr('gl_nb',garl(W(roofline(NB)),34,28,3)+garl(W([(nbx-120,-230),(nbx-120,0)]),40,24,0)+garl(W([(nbx+120,-230),(nbx+120,0)]),40,24,2)+
   garl(W([(nbx-120,-120),(nbx+120,-120)]),40,24,4)+garl(W([(nbx-120,-230),(nbx+120,-230)]),34,24,1))
pr('gl_far',garl(sag((NB[0],GY-NB[2]-NB[1]*0.38),(H2[0],GY-H2[2]-H2[1]*0.38),70),46,24,1)+garl(sag((H2[0],GY-H2[2]-H2[1]*0.38),(MY[0],GY-MY[2]-MY[1]*0.38),90),46,24,3))
pr('gl_yard',garl(sag((60,GY-6),(1020,GY-6),-40,30),46,22,2)+garl(sag((60,GY-120),(1020,GY-120),-70,30),46,22,0))
# ёлка
def fir(sc=1):
    s=[R(-24,-60,48,60,'#6f4a2b',6,OUT,5)]
    for i,(w,y) in enumerate([(200,-50),(160,-140),(120,-230)]):
        s.append(P([(-w,y),(0,y-150),(w,y)],['#2f8f4a','#2f8f4a'][0] if i<9 else '#2f8f4a',OUT,5))
    return s
pr('fir',fir())
pr('gl_fir',[{"t":"g","x":0,"y":0,"anim":{"k":"blink","s":1.8,"a":0.15,"ph":0},"shapes":[C(x,y,22,rgba(COLS[i%5],.3),None,0)]} for i,(x,y) in enumerate([(-130,-90),(-60,-120),(40,-110),(120,-80),(-90,-190),(10,-200),(90,-170),(-45,-280),(40,-290),(0,-340)])]+
   [C(x,y,10,COLS[i%5],OUT,3) for i,(x,y) in enumerate([(-130,-90),(-60,-120),(40,-110),(120,-80),(-90,-190),(10,-200),(90,-170),(-45,-280),(40,-290),(0,-340)])]+
   [P([(0,-420),(10,-396),(36,-394),(16,-378),(22,-352),(0,-366),(-22,-352),(-16,-378),(-36,-394),(-10,-396)],'#ffd24a',OUT,4)])
# лестница-стремянка, короткая
# розеточные колодки
def strip(x,y,n,cols):
    s=[R(x-60,y-16,120,28,'#f4f6f9',8,OUT,4)]
    for i in range(n): s.append(R(x-48+i*24,y-10,16,12,'#2a2f3d',3,None,0))
    return s
pr('strip1',strip(0,0,3,0)+[{"t":"poly","pts":[[60,-2],[130,0],[190,-6]],"stroke":'#2a2f3d',"sw":6,"closed":False}])
pr('strip_pile',strip(0,0,3,0)+strip(-30,-34,3,0)+strip(40,-68,3,0)+strip(-10,-102,3,0)+strip(30,-136,3,0)+
   [{"t":"poly","pts":[[-90,-10],[-130,-70],[-80,-120],[-140,-150]],"stroke":'#2a2f3d',"sw":6,"closed":False},{"t":"poly","pts":[[90,-60],[150,-90],[130,-150]],"stroke":'#e5493a',"sw":6,"closed":False}])
# щиток
def panel(on):
    s=[R(-70,-210,140,210,'#9aa3b2',10,OUT,6),R(-56,-196,112,150,'#c7cedb',6,OUT,4),R(-8,-186,16,110 if on else 70,'#4a5568',4,OUT,3),
       C(0,-190 if on else -130,16,'#e5493a' if not on else '#4a5568',OUT,4),C(0,-40,12,'#3fa856' if on else '#5a3030',OUT,4)]
    if on: s[2]=R(-8,-186,16,70,'#4a5568',4,OUT,3); s[3]=C(0,-186,16,'#3fa856',OUT,4)
    else: s[2]=R(-8,-136,16,70,'#4a5568',4,OUT,3); s[3]=C(0,-70,16,'#e5493a',OUT,4)
    return s
pr('pnl_off',panel(False)); pr('pnl_on',panel(True))
# манометр нагрузки
def gauge(ang):
    s=[R(-260,-230,520,400,'#fffdf5',26,OUT,6),T(0,-175,'gg_t',46)]
    def wedge(a0,a1,c):
        pts=[(0,60)]+[(210*math.cos(math.radians(a)),60-210*math.sin(math.radians(a))) for a in range(a0,a1-1,-6)]
        return P(pts,c,OUT,4)
    s+= [wedge(180,126,'#6bcf7a'),wedge(126,72,'#f2d04a'),wedge(72,0,'#e5493a')]
    a=math.radians(ang); s+=[L(0,60,170*math.cos(a),60-170*math.sin(a),OUT,10),C(0,60,16,OUT,None,0)]
    return s
pr('gg1',gauge(150)); pr('gg2',gauge(100)); pr('gg3',gauge(30))
pr('snd_shchelk',[T(0,0,'snd_shchelk',90,'#fff',OUT,9)])
# титры и тьма
pr('t1h',[R(-300,-80,600,160,'#1e1b26',34,'#ffffff',6),T(0,22,'t1h',84,'#ffe27a')])
pr('black18',[R(-3000,-1800,7000,4800,'rgba(3,6,22,.80)',None,None,0)])
# кот (из сюжета 17)
# локация «ночной двор»
sky=R(-600,-400,2400,1700,['#0b1230','#1d2b5c','#34457f'],None,None,0)
stars=[C(random.Random(i).randint(-300,1500),random.Random(i+50).randint(0,800),random.Random(i+9).choice([2,3,4]),'#fff',None,0) for i in range(60)]
lib['locations']['night_yard']={"groundY":1250,"views":{},"layers":[{"p":1,"shapes":[sky]+stars+[C(940,230,64,'#fff4c2',None,0),C(920,222,58,'#fffbe3',None,0),
  E(300,1245,520,100,'#1a2a44'),E(900,1245,520,110,'#18263f'),R(-600,1250,2400,700,['#2c4a45','#1f332f'],None,None,0),R(-600,1250,2400,12,'#3d6b55',None,None,0)]}]}
json.dump(lib,open(LIB,'w'),ensure_ascii=False,indent=2); print('ok18 props')

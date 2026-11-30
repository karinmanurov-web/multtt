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
CAT=PR['cat17']['shapes']
# кот в каске + бейдж
pr('cat_hat',CAT+[P([(-24,-86),(-20,-108),(0,-116),(20,-108),(24,-86)],'#ffd24a',OUT,4),R(-28,-90,56,8,'#f4b400',3,OUT,3),R(-8,-24,16,12,'#fffdf5',2,OUT,3)])
# кот лежит (на заборе/столе), длина ~110
pr('cat_lie',[{"t":"path","d":"M 52 -10 Q 96 -14 86 -40 Q 80 -52 68 -44","stroke":'#e08a3a',"sw":12,"fill":None},
  E(0,-22,56,22,'#e08a3a',OUT,5),C(-54,-34,20,'#e08a3a',OUT,5),
  P([(-70,-48),(-64,-72),(-52,-52)],'#e08a3a'),P([(-38,-50),(-42,-72),(-54,-52)],'#e08a3a'),
  C(-60,-36,3.5,OUT,None,0),C(-46,-36,3.5,OUT,None,0),P([(-56,-30),(-50,-30),(-53,-26)],'#f2a1a1',None,0),E(-6,-14,30,10,'#f6c58b')])
# забор с дырой
pr('fence19',[R(-250,-120,500,18,'#b98a52',3,OUT,4),R(-250,-70,500,18,'#b98a52',3,OUT,4)]+
   [R(-250+i*80,-170,34,170,'#d9a866',5,OUT,4) for i in (0,1,2,4,5,6)]+[R(-250+3*80,-150,34,150,'#c8924f',5,OUT,4,)] if False else
   [R(-260,-120,520,18,'#b98a52',3,OUT,4),R(-260,-70,520,18,'#b98a52',3,OUT,4)]+[R(-260+i*80,-170,34,170,'#d9a866',5,OUT,4) for i in (0,1,2,4,5,6)])
# стол с монитором (столешница y=-270)
pr('desk19',[R(-240,-270,480,26,'#a77a4d',6,OUT,5),R(-224,-244,26,244,'#8b6038',4,OUT,5),R(198,-244,26,244,'#8b6038',4,OUT,5),
  R(-170,-460,150,100,'#2a2f3d',10,OUT,5),R(-160,-450,130,80,'#7fc8ef',6,None,0),R(-110,-360,30,90,'#6c7686',4,OUT,4),R(-150,-290,110,20,'#6c7686',6,OUT,4),
  R(20,-286,130,18,'#d9d9e0',5,OUT,4)])
# листы чертежей (лежат на столе: низ = поверхность)
def sheet(col,mark=None):
    s=[R(-70,-14,140,14,col,3,OUT,4),L(-50,-8,50,-8,OUT,2)]
    if mark: s.append(C(20,-7,6,mark,None,0))
    return s
pr('bp_ok',sheet('#7fb4e6')); pr('bp_ok2',sheet('#7fb4e6')); pr('bp_bad',sheet('#7fb4e6','#e5493a'))
# карточка-расчёт
pr('calc19',[R(-330,-190,660,380,'#fffdf5',26,OUT,6),T(0,-120,'c19_t',52,'#c0392b'),L(-280,-84,280,-84,OUT,4),T(0,-20,'c19_1',46),T(0,60,'c19_2',46,'#1b7a3a'),T(0,140,'c19_3',40)])
# пропуск
pr('badge19',[R(-220,-260,440,520,'#fffdf5',30,OUT,6),R(-60,-260,120,36,'#9aa3b2',10,OUT,4),R(-220,-210,440,90,'#e08a3a',None,None,0),T(0,-146,'bd_1',46,'#fff',OUT,6),
  C(0,-30,80,'#e08a3a',OUT,6),P([(-70,-90),(-58,-150),(-30,-100)],'#e08a3a',OUT,5),P([(70,-90),(58,-150),(30,-100)],'#e08a3a',OUT,5),C(-28,-36,8,OUT,None,0),C(28,-36,8,OUT,None,0),P([(-8,-14),(8,-14),(0,-4)],'#f2a1a1',OUT,3),
  T(0,130,'bd_2',50),T(0,200,'bd_3',36,'#6c7686')])
# монтаж: 4 мини-панели
def panel(cx,cy,scene,key):
    s=[R(cx-150,cy-130,300,260,'#bfe3f5',16,OUT,5),R(cx-150,cy+40,300,90,'#7cb862',None,None,0),R(cx-150,cy-130,300,260,None,16,OUT,5) if False else R(cx-150,cy+36,300,4,OUT,None,None,0)]
    if scene==0: s+=[E(cx-40,cy+78,60,16,'#2e2218'),R(cx-150,cy+30,300,60,'#6b6f7a',None,None,0),E(cx-40,cy+60,56,16,'#2e2218',OUT,4)]
    if scene==1: s+=[P([(cx-50,cy+40),(cx-10,cy-90),(cx+30,cy+40)],'#2f8f4a',OUT,4)]+[C(cx-10+dx,cy-10+dy,7,c,OUT,2) for dx,dy,c in [(-14,0,'#ff4d4d'),(10,-30,'#ffd24a'),(8,10,'#4dd2ff'),(-8,-50,'#ff7de0')]]
    if scene==2: s+=[R(cx-70,cy+0,140,50,'#3f8f8a',12,OUT,4),R(cx-70,cy-30,140,40,'#4fa6a0',12,OUT,4),R(cx-110,cy-60,30,28,'#fff',5,OUT,3)]
    if scene==3: s+=[R(cx-80+i*30,cy+40-i*20-20,30,20,'#d9d2c3',2,OUT,3) for i in range(5)]
    cx2=cx+90; cy2=cy+24 if scene!=3 else cy-70
    s+=[E(cx2,cy2,14,12,'#e08a3a',OUT,3),C(cx2-6,cy2-14,9,'#e08a3a',OUT,3)]
    s+=[T(cx,cy-98,key,34)]
    return s
mt=[]
for i,(sc,k) in enumerate([(0,'mt_1'),(1,'mt_2'),(2,'mt_3'),(3,'mt_4')]): mt+=panel(-165 if i%2==0 else 165,-200 if i<2 else 120,sc,k)
pr('mont19',[R(-360,-380,720,760,'#fffdf5',30,OUT,6)]+mt)
# заголовки частей
for n,k in (('ttl19a','ttl_p1'),('ttl19b','ttl_p2'),('ttl19c','ttl_p3')):
    pr(n,[R(-400,-120,800,240,'#1e1b26',38,'#fff',6),T(0,-18,'ttl_n',70,'#fff'),T(0,70,k,56,'#ffe27a')])
# реплики (хвост слева/справа): anchor: хвост у края
def bub(name,keys,chars,side='left'):
    w=chars*21+70; hh=44+len(keys)*46; o=(w/2-60) if side=='left' else -(w/2-60)
    sh=[R(o-w/2,-hh-30,w,hh,'#fff',30,OUT,6),P([(-18,-30),(18,-30),(0,0)],'#fff',OUT,6),R(-14,-33,28,8,'#fff',None,None,0)]
    for i,k in enumerate(keys): sh.append(T(o,-hh-30+hh/2+(i-(len(keys)-1)/2)*46+12,k,38))
    pr(name,sh)
bub('bb19e',['bb_e1','bb_e2'],26,'left'); bub('bb19b',['bb_b'],15,'left')
pr('fish19',[E(0,-16,34,16,'#9ac3e6',OUT,4),P([(30,-16),(52,-32),(52,0)],'#9ac3e6',OUT,4),C(-16,-20,3,OUT,None,0)])
# каркас строящегося дома (низ по центру, ширина 380, коньки на -470)
W='#d9a866'
pr('frame19',[R(-190,-20,380,20,'#8b8f98',4,OUT,4)]+[R(x-12,-300,24,280,W,3,OUT,4) for x in (-170,-60,60,170)]+
  [R(-190,-310,380,22,W,3,OUT,4),R(-190,-160,380,18,W,3,OUT,4),L(-170,-20,-60,-300,'#b98a52',8),L(170,-20,60,-300,'#b98a52',8),
   L(-200,-300,0,-470,'#b98a52',16),L(200,-300,0,-470,'#b98a52',16),L(-100,-385,100,-385,'#b98a52',12),R(-8,-480,16,30,'#c0392b',3,OUT,3)])
# труба и течь
pr('pipe19',[R(-200,-50,400,50,'#c98a4a',14,OUT,5),R(-30,-62,60,16,'#8b5a2b',5,OUT,4),R(-210,-60,26,70,'#a8723a',6,OUT,4),R(184,-60,26,70,'#a8723a',6,OUT,4)])
pr('leak19',[E(0,-6,160,18,'#6ec1ee',OUT,4),{"t":"path","d":"M -20 -10 Q 0 -150 60 -20","stroke":'#6ec1ee',"sw":14,"fill":None}]+[C(x,y,8,'#9bd8f5',OUT,3) for x,y in [(30,-130),(70,-60),(-40,-80),(0,-170)]])
json.dump(lib,open(LIB,'w'),ensure_ascii=False,indent=2); print('ok19 props')

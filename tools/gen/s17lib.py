import json,math,random
exec(open('s5lib.py').read().split("random.seed(5)")[0])
def T(x,y,key,size,fill='#1e1b26',stroke=None,sw=6,rot=0,align='center'):
    s={"t":"text","x":x,"y":y,"key":key,"size":size,"fill":fill,"align":align}
    if stroke: s["stroke"]=stroke; s["sw"]=sw
    if rot: s["rot"]=rot
    return s
PR=lib['props']
def pr(n,sh,grip=(0,0),upright=True):
    d={"grip":list(grip),"shapes":sh}
    if upright: d["upright"]=True
    PR[n]=d
# диван (низ по центру, ширина 300, высота 190)
pr('sofa17',[R(-150,-190,300,110,'#3f8f8a',26),R(-150,-110,300,86,'#4fa6a0',22),R(-165,-130,50,106,'#357a76',20),R(115,-130,50,106,'#357a76',20),
  L(0,-108,0,-26,'#357a76',4),R(-130,-26,26,26,'#6b4a2f',6),R(104,-26,26,26,'#6b4a2f',6)])
# кот (сидит, низ по центру, высота ~90)
pr('cat17',[{"t":"path","d":"M 22 -8 Q 70 -10 60 -52 Q 56 -66 44 -54","stroke":'#e08a3a',"sw":12,"fill":None},
  E(0,-30,28,30,'#e08a3a',OUT,5),C(0,-72,22,'#e08a3a',OUT,5),
  P([(-20,-86),(-14,-112),(-2,-92)],'#e08a3a'),P([(20,-86),(14,-112),(2,-92)],'#e08a3a'),
  C(-8,-74,3.5,OUT,None,0),C(8,-74,3.5,OUT,None,0),P([(-3,-66),(3,-66),(0,-62)],'#f2a1a1',None,0),
  L(-14,-64,-34,-60,OUT,2),L(14,-64,34,-60,OUT,2),E(0,-22,14,16,'#f6c58b')])
# дерево (низ по центру)
pr('tree17',[R(-48,-430,96,430,'#8a5f3a',14),L(-14,-400,-14,-30,'#6f4a2b',5),L(18,-380,18,-60,'#6f4a2b',5),
  P([(0,-300),(130,-380),(150,-360),(20,-270)],'#8a5f3a'),
  E(0,-560,210,140,'#4f9d4a',OUT,6),E(-130,-480,120,90,'#5fb35a',OUT,6),E(140,-490,120,90,'#5fb35a',OUT,6),E(0,-620,130,90,'#6cc267',None,0)])
# реплика-облачко: низ-хвост = начало координат
def bub(name,key,chars):
    w=chars*21+70; o=-(w/2-60)
    pr(name,[R(o-w/2,-110,w,84,'#ffffff',30,OUT,6),P([(-18,-28),(18,-28),(0,0)],'#ffffff',OUT,6),R(-14,-31,28,8,'#ffffff',None,None,0),T(o,-52,key,38)],upright=True)
for n,k,c in [('bb_l','bb_l',11),('bb_l2','bb_l2',15),('bb_u','bb_u',10),('bb_sofa','bb_sofa',16),('bb_out','bb_out',15),('bb_tree','bb_tree',14),
              ('bb_ok','bb_ok',16),('bb_nice','bb_nice',9),('bb_disc','bb_disc',8),('bb_last','bb_last',18)]: bub(n,k,c)
# титр «3 дня назад»
pr('t3d',[R(-300,-80,600,160,'#1e1b26',34,'#ffffff',6),T(0,22,'t3d',84,'#ffe27a')])
CARD=lambda: R(-360,-230,720,460,'#fffdf5',26,OUT,6)
# смета
pr('bill17',[CARD(),T(0,-150,'bl_t',54),L(-300,-110,300,-110,OUT,4),
  T(-300,-45,'bl_1',40,align='left'),T(300,-45,'bl_1p',40,align='right'),
  T(-300,35,'bl_2',40,align='left'),T(300,35,'bl_2p',40,'#c0392b',align='right'),
  L(-300,80,300,80,OUT,4),T(-300,160,'bl_3',54,align='left'),T(300,160,'bl_3p',54,'#c0392b',align='right')])
# проект vs факт
def wallmini(x):
    return [R(x-140,-120,280,230,'#e3e8ee',12,OUT,5),R(x-140,70,280,40,'#c3cbd5',None,None,0),R(x-30,40,60,44,'#fff',8,OUT,4),C(x-12,62,5,'#2a2f3d',None,0),C(x+12,62,5,'#2a2f3d',None,0)]
pr('plan_cmp',[CARD(),L(0,-200,0,200,'#e3dfd0',4)]+wallmini(-190)+
  [R(110,-120,160,230,'#9ad0f5',12,OUT,5),R(130,60,120,50,'#7fae5c',None,None,0),R(172,-20,36,110,'#8a5f3a',6,OUT,4),E(190,-60,70,50,'#4f9d4a',OUT,5),R(178,20,24,18,'#fff',4,OUT,3),
   L(-250,150,-215,185,'#3fa856',12),L(-215,185,-150,115,'#3fa856',12),
   T(-190,-160,'pc_t1',34),T(190,-160,'pc_t2',34)])
json.dump(lib,open(LIB,'w'),ensure_ascii=False,indent=2); print('ok17 props')

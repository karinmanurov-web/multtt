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
GRN='#4cff8a'
# карточки «экрана»
def scr(): return [R(-340,-210,680,420,'#0b1510',26,'#3b6b4a',8)]
pr('scr_ask',scr()+[T(0,-130,'sc_t',46,GRN),L(-290,-96,290,-96,'#3b6b4a',4),T(0,-30,'sc_1',44,'#d8ffe6'),R(-250,40,200,80,'#1c3a28',14,GRN,5),T(-150,100,'sc_yes',46,GRN),R(50,40,200,80,'#1c3a28',14,'#3b6b4a',5),T(150,100,'sc_no',46,'#6fa586')])
pr('scr_err',[R(-340,-210,680,420,'#2a0b0b',26,'#c0392b',8),T(0,-90,'er_t',90,'#ff5a4a'),T(0,40,'er_1',50,'#ffb4aa')]+[R(-340,y,680,10,'#ff5a4a',None,None,0) for y in (-170,-20,90,160)])
pr('scr_res',scr()+[T(0,-130,'rs_t',44,GRN),L(-290,-96,290,-96,'#3b6b4a',4),T(0,-20,'rs_1',46,'#d8ffe6'),T(0,60,'rs_2',46,'#ffe27a')])
# падающие символы
for i,k in enumerate(['gl_a','gl_b','gl_c']): pr(f'gt{i+1}',[T(0,0,k,64,GRN,'#0b1510',6)])
# цветные плашки
pr('dark20',[R(-3000,-1800,7000,4800,'#050a07',None,None,0)])
pr('void20',[R(-3000,-1800,7000,4800,'#ffffff',None,None,0)]+[L(x,-1800,x,3000,'#e3e8ee',3) for x in range(-1200,2400,120)]+[L(-3000,y,4000,y,'#e3e8ee',3) for y in range(-1200,2400,120)])
pr('gcov20',[R(-3000,1250,7000,2000,'#dfe5ec',None,None,0),L(-3000,1250,4000,1250,'#1e1b26',6)])
# кнопка RESET
pr('btn_reset',[R(-90,-60,180,60,'#6c7686',10,OUT,6),E(0,-70,80,26,'#8a0f0f',OUT,6),E(0,-86,76,26,'#e5493a',OUT,6),T(0,-30,'rst',34,'#fff',OUT,5)])
# индикатор загрузки (4 стадии)
def lbar(p,k):
    return [R(-320,-90,640,240,'#0b1510',24,'#3b6b4a',8),T(0,-30,'ld_t',50,GRN),R(-270,20,540,36,'#1c3a28',8,GRN,4),R(-270,20,max(6,540*p),36,GRN,8,None,0),T(0,112,k,36,'#d8ffe6')]
for i,(p,k) in enumerate([(0.01,'ld_1'),(0.35,'ld_2'),(0.7,'ld_3'),(1.0,'ld_4')]): pr(f'lb20_{i}',lbar(p,k))
pr('err_tag',[R(-120,-50,240,70,'#c0392b',12,OUT,5),T(0,5,'err_t',48,'#fff')])
# кран
pr('crane20',[R(-22,-620,44,620,'#e8a83a',4,OUT,5),R(-260,-660,620,34,'#e8a83a',4,OUT,5),L(-200,-626,-200,-520,OUT,4),L(-200,-520,-200,-480,'#6c7686',6),R(-215,-480,30,20,'#6c7686',4,OUT,4),R(-70,-700,100,40,'#6c7686',6,OUT,5)]+
   [L(-22,-100*i,22,-100*(i+1),'#8a5f20',4) for i in range(6)])
# контур дома (дорисовывается по частям)
pr('ho1',[L(-190,0,190,0,OUT,8)]); pr('ho2',[L(-170,0,-170,-280,OUT,8),L(170,0,170,-280,OUT,8),L(-170,-280,170,-280,OUT,8)]); pr('ho3',[L(-200,-280,0,-440,OUT,8),L(200,-280,0,-440,OUT,8)])
pr('brick20',[R(-30,-18,60,18,'#c9663f',3,OUT,4)])
# буквы молотка
for i,ch in enumerate('МОЛОТОК'): LANGCH=ch
for i in range(7): pr(f'hm{i+1}',[T(0,0,f'hm{i+1}',84,'#1e1b26')])
# заголовки частей и реплики
for n,k in (('ttl20a','ttl_p1'),('ttl20b','ttl_p2'),('ttl20c','ttl_p3')): pr(n,[R(-400,-120,800,240,'#1e1b26',38,'#fff',6),T(0,-18,'ttl_n',70,'#fff'),T(0,70,k,56,'#ffe27a')])
def bub(name,keys,chars,side='left'):
    w=chars*23+70; hh=44+len(keys)*46; o=(w/2-60) if side=='left' else -(w/2-60)
    sh=[R(o-w/2,-hh-30,w,hh,'#fff',30,OUT,6),P([(-18,-30),(18,-30),(0,0)],'#fff',OUT,6),R(-14,-33,28,8,'#fff',None,None,0)]
    for i,k in enumerate(keys): sh.append(T(o,-hh-30+hh/2+(i-(len(keys)-1)/2)*46+12,k,38))
    pr(name,sh)
bub('bb20a',['bb_a'],12,'left'); bub('bb20b',['bb_b1','bb_b2'],18,'left')
json.dump(lib,open(LIB,'w'),ensure_ascii=False,indent=2); print('ok20 props')

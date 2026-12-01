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

import math
fs=[R(-230,-230,460,460,'#fff3d6',40,OUT,7),C(0,0,190,'#ffffff',OUT,6)]
for k in range(12):
    a=math.radians(k*30); fs.append(L(round(170*math.sin(a),1),round(-170*math.cos(a),1),round(188*math.sin(a),1),round(-188*math.cos(a),1),OUT,6))
pr('clk23',fs)
pr('ch23',[L(0,0,0,-105,OUT,16),C(0,0,14,OUT,OUT,2)])
pr('cm23',[L(0,0,0,-160,'#c0392b',10)])
BUBS={'bA':('Срочно проверь!',15),'bB':('Пять минут!',11),'bC':('Сколько времени?!',17),'bD':('Дедлайн был в обед.',19),
 'bE':('Засыплем!',9),'bF':('Опять?!',7),'bG':('Сделаем пруд.',13),'bI':('Кот, подвинься.',15),'bJ':('Нет.',5),'bK':('Строим тут.',11),'bL':('Мяу.',5)}
def bub(name,keys,chars,side='left'):
    w=chars*21+70; hh=44+len(keys)*46; o=(w/2-60) if side=='left' else -(w/2-60)
    sh=[R(o-w/2,-hh-30,w,hh,'#fff',30,OUT,6),P([(-18,-30),(18,-30),(0,0)],'#fff',OUT,6),R(-14,-33,28,8,'#fff',None,None,0)]
    for i,k in enumerate(keys): sh.append(T(o,-hh-30+hh/2+(i-(len(keys)-1)/2)*46+12,k,38))
    pr(name,sh)
for k,(t,c) in BUBS.items(): bub('bb23'+k,['bt_'+k],c,'left')
json.dump(lib,open(LIB,'w'),ensure_ascii=False,indent=2); print('ok23 props')

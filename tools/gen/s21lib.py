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
BK=['#c0392b','#2f6fb5','#3fa856','#e0a82a','#8a4fb5','#d9d2c3','#e08a3a']
# настенная полка с книгами (доска на y=0 по центру, книги стоят сверху; ширина 360)
sh=[R(-180,-8,360,22,'#8b6038',4,OUT,5),L(-150,14,-120,60,'#6f4a2b',8),L(150,14,120,60,'#6f4a2b',8)]
x=-165
for i,(w,h) in enumerate([(26,86),(22,70),(30,96),(24,78),(28,90),(22,66),(26,84),(30,92),(24,74),(26,88)]):
    sh.append(R(x,-8-h,w,h,BK[i%7],3,OUT,4)); x+=w+3
pr('shelf21',sh)
# закрытая «большая тяжёлая книга»
pr('book21',[R(-50,-18,100,18,'#2f4a7a',3,OUT,5),R(-46,-72,92,56,'#2f4a7a',4,OUT,5),R(-46,-72,92,56,'#2f4a7a',4,OUT,5),T(0,-36,'bk_t',24,'#ffe27a')])
# открытая книга (2 варианта)
def open_book(v):
    s=[R(-80,-14,160,14,'#e8e0cf',3,OUT,4),L(0,-14,0,0,OUT,4)]
    for i in range(4): s+=[L(-70,-10-i*0+0,-8,-10,'#c9bfa8',2)] if False else []
    s=[R(-84,-20,168,20,'#e8e0cf',3,OUT,5),L(0,-20,0,0,OUT,4)]
    for i in range(3): s+=[L(-70,-70+i*0,-10,-70,OUT,0)] if False else []
    s=[P([(-84,0),(-84,-52),(0,-62),(0,-8)],'#fffdf5',OUT,5),P([(84,0),(84,-52),(0,-62),(0,-8)],'#fffdf5',OUT,5)]
    for i in range(4): s+=[L(-70,-14-i*10,-12,-20-i*10,'#9aa3b2',3),L(12,-20-i*10,70,-14-i*10,'#9aa3b2',3)]
    if v: s+=[P([(0,-8),(0,-62),(46,-92),(60,-40)],'#fffdf5',OUT,4)]
    return s
pr('bko1',open_book(0)); pr('bko2',open_book(1))
# камера наблюдения
pr('cam21',[R(-34,-26,68,26,'#4a5568',6,OUT,5),R(26,-22,22,18,'#2a2f3d',4,OUT,4),C(40,-13,6,'#9ad0f5',OUT,2),{"t":"g","x":0,"y":0,"anim":{"k":"blink","s":1.2,"a":0.5,"ph":0},"shapes":[C(-20,-13,6,'#ff3b3b',None,0)]}])
# ночь и свечение монитора
pr('dark21',[R(-3000,-1800,7000,4800,'rgba(4,8,24,.55)',None,None,0)])
pr('glow21',[C(0,0,170,'rgba(150,210,255,.28)',None,0),C(0,0,100,'rgba(150,210,255,.25)',None,0)])
pr('zz21',[T(0,0,'zz',64,'#9ad0f5',OUT,5)])
# корм и стопка книг
pr('food21',[R(-42,-120,84,120,'#e8493a',8,OUT,5),R(-42,-84,84,44,'#fffdf5',None,None,0),E(-6,-62,22,12,'#9ac3e6',OUT,3),P([(14,-62),(30,-74),(30,-50)],'#9ac3e6',OUT,3),T(0,-100,'fd_t',24,'#fff'),R(-42,-120,84,120,None,8,OUT,5) if False else R(-42,-124,84,6,'#b83a2e',2,OUT,3)])
pr('books2',[R(-50,-26,100,26,'#2f6fb5',4,OUT,5),R(-44,-52,92,26,'#3fa856',4,OUT,5),R(-48,-76,96,24,'#c0392b',4,OUT,5)])
# экран с чертежом (вставка)
def scrp(ok):
    s=[R(-300,-190,600,380,'#0b1510',26,'#3b6b4a',8),T(0,-140,'bs_t',44,'#4cff8a'),R(-230,-90,460,200,'#123a2a',10,'#4cff8a',4),L(-210,-40,210,-40,'#4cff8a',3),L(-210,10,210,10,'#4cff8a',3),L(-210,60,210,60,'#4cff8a',3),L(-60,-90,-60,110,'#4cff8a',3),L(100,-90,100,110,'#4cff8a',3)]
    if ok: s+=[L(-120,150,-90,175,'#4cff8a',10),L(-90,175,-40,125,'#4cff8a',10),T(30,160,'bs_ok',40,'#4cff8a',None,0,0,'left')]
    else: s+=[L(-110,120,-70,165,'#ff5a4a',10),L(-70,120,-110,165,'#ff5a4a',10),T(20,160,'bs_bad',40,'#ff5a4a',None,0,0,'left')]
    return s
pr('bpscr_bad',scrp(False)); pr('bpscr_ok',scrp(True))
json.dump(lib,open(LIB,'w'),ensure_ascii=False,indent=2); print('ok21 props')

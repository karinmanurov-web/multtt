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

W=OUT
def room(n,x0,y0,x1,y1,key,fill='#ffffff'):
    pr(n,[R(x0,y0,x1-x0,y1-y0,fill,None,W,8),T((x0+x1)/2,(y0+y1)/2+10,key,34,'#1e1b26')])
# план относительно центра (0,0), 600x440
pr('paper22',[R(-330,-250,660,500,'#ffffff',6,W,6)])
room('rm_k',-300,-220,-60,0,'kit_t'); room('rm_l',-60,-220,300,0,'liv_t'); room('rm_b',-300,0,-60,220,'bed_t'); room('rm_c',-60,0,300,220,'cor_t')
room('rm_w',140,0,300,220,'wc_t'); room('rm_w2',-60,0,80,110,'wc_t')
# вход: проём в нижней стене + дуга двери + стрелка
pr('door22',[R(170,205,100,30,'#ffffff',None,None,0),L(170,220,270,220,'#ffffff',16),P([(170,220),(170,150),(240,150)],None,W,4) if False else L(170,220,170,150,W,6),{"t":"arc","x":170,"y":220,"r":70,"a0":-90,"a1":0,"stroke":W,"sw":4} if False else L(170,150,225,172,W,3),T(220,262,'in_t',28,'#1e1b26')])
pr('ring22',[{"t":"ellipse","x":0,"y":0,"rx":110,"ry":70,"fill":None,"stroke":'#ff2d2d',"sw":10} if False else E(0,0,110,70,None,'#ff2d2d',10)])
pr('qm22',[T(0,0,'q_t',90,'#ff2d2d')])
json.dump(lib,open(LIB,'w'),ensure_ascii=False,indent=2); print('ok22 props')

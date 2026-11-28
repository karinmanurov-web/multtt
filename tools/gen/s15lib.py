import json,math
exec(open('s5lib.py').read().split("random.seed(5)")[0])
exec(open('s15geo.py').read())
PR=lib['props']
def pr(n,sh,grip=(0,0),upright=False):
    d={"grip":list(grip),"shapes":sh}
    if upright: d["upright"]=True
    PR[n]=d
EARTH='#8a6a47'; EARTH2='#9b7a54'; GRASS='#6dbb55'; GRASS2='#58a243'
CON='#c9c5bb'; CON2='#a9a59a'; TOP='#e4e0d6'; BRK='#c4553a'
# ───── холм (мировые координаты, спавнить x=0 y=0) ─────
def hill():
    pts=[(FL,GY),(PX0,PY),(PX1,PY),(FR,GY)]
    s=[P(pts,EARTH,OUT,6)]
    for k in range(1,5):                                  # полосы грунта
        f=k/5; y=GY-H*f
        xl=FL+(PX0-FL)*f; xr=FR-(FR-PX1)*f
        s.append(L(xl+10,y,xr-10,y,'rgba(0,0,0,.10)',5))
    s+=[C(500,1160,16,'#a39d92',OUT,3),C(620,1060,12,'#a39d92',OUT,3),C(1900,1190,14,'#a39d92',OUT,3),C(1780,1090,11,'#a39d92',OUT,3),C(1250,860,13,'#a39d92',OUT,3)]
    g=30                                                 # травяная шапка
    s.append(P([(FL-4,GY),(PX0,PY),(PX1,PY),(FR+4,GY),(FR-34,GY),(PX1-10,PY+g),(PX0+10,PY+g),(FL+34,GY)],GRASS,OUT,5))
    s+=[L(PX0+40+i*70,PY+8,PX0+52+i*70,PY+22,GRASS2,5) for i in range(int((PX1-PX0-80)//70))]
    return s
pr('hill',hill(),upright=True)
# ───── дом на плато ─────
HX=1080; HW=380; HWH=470; DX=1190
def house():
    return [R(HX-HW/2,-HWH,HW,HWH,'#f3d88e',None,OUT,6),P([(HX-HW/2-26,-HWH),(HX,-HWH-170),(HX+HW/2+26,-HWH)],'#d9533b',OUT,6),
      R(HX+HW/2-110,-HWH-190,50,100,'#8f4528',None,OUT,5),
      R(HX-HW/2+34,-HWH+120,110,130,'#bfe3f7',8,OUT,5),L(HX-HW/2+89,-HWH+120,HX-HW/2+89,-HWH+250,OUT,4),L(HX-HW/2+34,-HWH+185,HX-HW/2+144,-HWH+185,OUT,4),
      R(DX-62,-380,124,380,'#8a5f3a',8,OUT,6),R(DX-44,-350,88,150,'#7a4f2f',6,None,0),C(DX+34,-190,8,'#ffd24a',OUT,3)]
pr('hs_house',house(),upright=True)
pr('door_step',[R(-92,-46,184,46,CON,6,OUT,6),R(-92,-46,184,12,TOP,6,None,0),L(-70,-24,70,-24,'rgba(0,0,0,.12)',4)],upright=True)
# ───── ступени и лестницы ─────
def blk(x,run,top,col=CON):
    return [R(x,-top,run,top,col,None,OUT,5),R(x+3,-top+2,run-6,14,TOP,None,None,0),L(x+4,-top+22,x+run-4,-top+22,'rgba(0,0,0,.10)',4)]
def stairs_shapes(spec):
    x0,rise,run,way=stair_spec(spec)
    pts=[(0,0)]; x=0; h=0; ch=[]
    for t in spec:
        if t=='s':
            h+=rise; pts+=[(x,-h),(x+run,-h)]; ch.append((x,x+run,h,'s')); x+=run
        else:
            pts+=[(x+LW,-h)]; ch.append((x,x+LW,h,'L')); x+=LW
    pts.append((x,0))
    s=[P(pts,CON,OUT,6)]
    for a,b,hh,k in ch:
        s.append(R(a+3,-hh+2,b-a-6,14 if k=='s' else 26,TOP if k=='s' else '#e8b84a',None,None,0))
        if k=='s': s.append(L(a+4,-hh+24,b-4,-hh+24,'rgba(0,0,0,.10)',4))
        else:
            s+=[L(a+8,-hh,a+8,-hh-120,'#d9533b',10),L(b-8,-hh,b-8,-hh-120,'#d9533b',10),L(a+8,-hh-120,b-8,-hh-120,'#d9533b',12),L(a+8,-hh-60,b-8,-hh-60,'#d9533b',8)]
    return s
for k,sp in SPECS.items(): pr('st_'+k,stairs_shapes(sp),upright=True)    # начало координат: x0 лестницы, земля
# отдельные ступени для постройки (A — высокие, B — низкие)
_,ra,rua,_=stair_spec(SPECS['A']); _,rb,rub,_=stair_spec(SPECS['B'])
for i in range(4): pr(f'sa{i+1}',blk(0,rua,ra*(i+1)),upright=True)
for i in range(8): pr(f'sb{i+1}',blk(0,rub,rb*(i+1)),upright=True)
# перила из досок (к ступеням A): наклонная доска вдоль лестницы
x0a=stair_spec(SPECS['A'])[0]
pr('rail_A',[L(x0a+30,GY-ra-110,x0a+4*rua-10,GY-4*ra-110,'#c9a06b',14),L(x0a+30,GY-ra-110,x0a+4*rua-10,GY-4*ra-110,OUT,4)]+
  [L(x0a+30+i*(rua*1.0),GY-ra*(i+1)-110,x0a+30+i*rua,GY-ra*(i+1),'#7a5a3a',8) for i in range(4)],upright=True)
# ───── осыпь, стена ─────
def ball(r): return [C(0,-r,r,'#7a5a3a',OUT,5),C(-r*.3,-r*1.2,r*.35,'#8a6a47',None,0)]
pr('mud_ball',ball(62),upright=True)
def heap(w,h): return [P([(-w/2,0),(-w*.35,-h*.5),(-w*.1,-h),(w*.2,-h*.8),(w/2,0)],'#7a5a3a',OUT,5),P([(-w*.2,-4),(0,-h*.6),(w*.2,-4)],'#8a6a47',None,0)]
pr('mud_heap',heap(230,130),upright=True); pr('mud_heap_b',heap(300,170),upright=True)
# подпорная стена вдоль склона над лестницей (мировые координаты)
def wall():
    x0,x1=FL+110,PX0+20; hh=190
    y0,y1=surf_left(x0)-72,surf_left(x1)-72
    s=[P([(x0,y0),(x1,y1),(x1,y1-hh),(x0,y0-hh)],'#b3523a',OUT,6)]
    n=7
    for j in range(1,n):
        f=j/n; s.append(L(x0+(x1-x0)*0,y0-hh*f+(y1-y0)*0,x1,y1-hh*f,'rgba(60,20,10,.35)',4))
    for i in range(0,10):
        xx=x0+(x1-x0)*(i+.5)/10; yy=y0+(y1-y0)*(i+.5)/10
        for j in range(n):
            if (i+j)%2==0: s.append(L(xx,yy-hh*j/n,xx,yy-hh*(j+1)/n,'rgba(60,20,10,.35)',4))
    s.append(P([(x0,y0-hh),(x1,y1-hh),(x1,y1-hh-26),(x0,y0-hh-26)],'#8d3d2a',OUT,6))
    return s
pr('ret_wall',wall(),upright=True)
# ───── вид сверху для inset (центр холма = 0,0) ─────
def aer(path=None,wall_=False,loop=False):
    s=[R(-380,-250,760,500,'#cfe9a8',24,OUT,6),C(0,0,200,'#6dbb55',OUT,6),C(0,0,140,'#8fcf72',None,0),C(0,0,80,'#a9de8c',None,0),R(-26,-26,52,52,'#f3d88e',4,OUT,4),P([(-34,-26),(0,-56),(34,-26)],'#d9533b',OUT,4)]
    if path=='straight': s+=[P([(-8,200),(8,200),(26,32),(10,32)],CON,OUT,4)]
    if path=='turn': s+=[P([(-300,40),(-300,56),(-190,56),(-190,40)],CON,OUT,4),P([(-206,56),(-190,56),(-190,200),(-206,200)],CON,OUT,4),P([(-206,200),(-190,200),(-40,120),(-52,110)],CON,OUT,4)]
    if wall_:
        s+=[R(-120,110,120,26,'#b3523a',4,OUT,4)]+[L(-120+i*20,110,-120+i*20,136,'rgba(60,20,10,.4)',3) for i in range(1,6)]
    return s
def spiral(turns,r0=205,r1=60,w=14):
    pts=[]; n=int(turns*40)
    for i in range(n+1):
        a=math.radians(90+360*turns*i/n); r=r0+(r1-r0)*i/n
        pts.append((r*math.cos(a),r*math.sin(a)))
    s=[]
    for i in range(len(pts)-1): s.append(L(pts[i][0],pts[i][1],pts[i+1][0],pts[i+1][1],OUT,w+8));
    for i in range(len(pts)-1): s.append(L(pts[i][0],pts[i][1],pts[i+1][0],pts[i+1][1],CON,w))
    return s
pr('aer_0',aer(),upright=True); pr('aer_1',aer('straight'),upright=True)
a=aer(); pr('aer_w',aer('straight')+[R(-60,60,120,26,'#b3523a',4,OUT,4)],upright=True)
# маршрут обходит стену
pr('aer_w2',aer()+spiral(0.5,205,150,14)+[R(-60,60,120,26,'#b3523a',4,OUT,4)],upright=True)
pr('aer_sp1',aer()+spiral(1.0),upright=True); pr('aer_sp2',aer()+spiral(1.75,215,62),upright=True)
# ───── карточки ─────
pr('no_steps',[R(-240,-240,480,480,'#fffdf5',26,OUT,6)]+[P([(-170+i*70,130-i*60),(-170+i*70+70,130-i*60),(-170+i*70+70,130),(-170+i*70,130)],CON,OUT,4) for i in range(4)]+
   [C(0,0,200,None,'#e5493a',26),L(-140,-140,140,140,'#e5493a',26)],upright=True)
pr('sw_long',[R(-240,-240,480,480,'#fffdf5',26,OUT,6),C(0,20,150,'#fff',OUT,8),R(-14,-190,28,36,'#9aa3b2',4,OUT,4),
   P([(0,20),(0,-150-0),(110*math.sin(math.radians(150)),20-110*math.cos(math.radians(150))*-1)],'rgba(229,73,58,.85)',None,0),L(0,20,0,-110,OUT,8),L(0,20,70,60,OUT,8),C(0,20,12,OUT,None,0)]+
   [L(130*math.sin(math.radians(a)),20-130*math.cos(math.radians(a)),145*math.sin(math.radians(a)),20-145*math.cos(math.radians(a)),OUT,6) for a in range(0,360,30)],upright=True)
# ───── фуникулёр ─────
def L2(x,y,x2,y2,col,w): return L(x,y,x2,y2,col,w)
def track():
    xa,xb=XU-150,XL+30
    s=[]
    ya,yb=track_y(xa),track_y(xb)
    for x in range(int(xa)+10,int(xb),70):                      # шпалы
        y=track_y(x); s.append(L(x,y+2,x+0,y+30,'#6b7384',9))
    s.append(L(xa,ya+4,xb,yb+4,OUT,16)); s.append(L(xa,ya+4,xb,yb+4,'#8f98a8',9))
    s.append(L(xa,ya-14,xb,yb-14,OUT,7))                        # канат
    return s
pr('fn_track',track(),upright=True)
def deck_up():
    x0,x1=PX1,XU+190; y=PY
    s=[]
    for x in range(int(x0)+30,int(x1),80):                         # опоры вниз до склона
        s.append(R(x-9,y,18,max(10,surf_right(x)-y+6),'#7a5a3a',None,OUT,4))
    s+=[R(x0,y,x1-x0,26,CON,4,OUT,6),R(x0,y,x1-x0,10,TOP,4,None,0)]
    s+=[R(x1-14,y-170,14,170,'#7a5a3a',None,OUT,4),R(x0+170,y-300,x1-x0-150,22,'#d9533b',6,OUT,5)]       # навес
    s+=[R(PX1+190,y-300,14,300,'#7a5a3a',None,OUT,4)]
    return s
pr('fn_up',deck_up(),upright=True)
pr('fn_motor',[R(PX1+30,PY-250,200,250,'#4d6fa0',10,OUT,6),R(PX1+60,PY-210,70,60,'#cfe9f7',6,OUT,4),C(PX1+210,PY-250,46,'#8f98a8',OUT,6),C(PX1+210,PY-250,14,OUT,None,0),L(PX1+210,PY-250,XU-120,track_y(XU-120)-14,OUT,6)],upright=True)
def deck_low():
    x0,x1=XL-150,XL+130; y=LOWDECK
    s=[R(x0,y,x1-x0,26,CON,4,OUT,6),R(x0,y,x1-x0,10,TOP,4,None,0)]
    for x in (x0+30,x1-40,(x0+x1)/2): s.append(R(x-9,y+26,18,GY-y-26,'#7a5a3a',None,OUT,4))
    s.append(P([(x1,y),(x1+270,GY),(x1+270,GY+26),(x1,y+26)],CON,OUT,6))                       # пандус
    s+=[R(x0+20,y-250,14,250,'#7a5a3a',None,OUT,4),R(x0+20,y-260,x1-x0-60,22,'#d9533b',6,OUT,5)]
    s+=[R(x1-60,y-250,14,250,'#7a5a3a',None,OUT,4)]
    return s
pr('fn_low',deck_low(),upright=True)
pr('fn_btn',[R(-14,-250,28,250,'#7a5a3a',4,OUT,5),R(-46,-330,92,90,'#3d4a5e',10,OUT,6),C(0,-285,30,'#e5493a',OUT,5),C(-8,-296,8,'rgba(255,255,255,.6)',None,0)],upright=True)
pr('fn_btn_on',[R(-14,-250,28,250,'#7a5a3a',4,OUT,5),R(-46,-330,92,90,'#3d4a5e',10,OUT,6),C(0,-285,30,'#5fbf6a',OUT,5)],upright=True)
CW=115; CWH=620
def cab_back():   # начало координат: точка на рельсе под центром кабины
    s=[P([(-CW,-FLOOR),(CW,-FLOOR),(CW,TK*CW+4),(-CW,-TK*CW+4)],'#6b7384',OUT,6)]
    s+=[L(-CW+10,-FLOOR+4,-CW+10,-TK*CW+8,OUT,4),L(CW-10,-FLOOR+4,CW-10,TK*CW,OUT,4),C(-CW+30,-TK*CW+22,22,'#2a2f3d',OUT,4),C(CW-30,TK*CW-10,22,'#2a2f3d',OUT,4)]
    s+=[R(-CW,-FLOOR-CWH,2*CW,CWH,'#f2b134',6,OUT,6),R(-CW+22,-FLOOR-CWH+60,2*CW-44,300,'#cfe9f7',10,OUT,5),R(-CW+30,-FLOOR-CWH+70,34,200,'rgba(255,255,255,.45)',6,None,0)]
    s+=[R(-CW-12,-FLOOR-CWH-18,2*CW+24,28,'#d9533b',8,OUT,5),L(0,-FLOOR-CWH-18,0,-FLOOR-CWH-80,OUT,4)]
    return s
def cab_front():
    s=[R(-CW,-FLOOR-270,2*CW,270,'#f2b134',6,OUT,6),R(-CW+10,-FLOOR-258,2*CW-20,28,'#fbd98a',6,None,0),R(-CW,-FLOOR-400,2*CW,130,'rgba(207,233,247,.35)',None,OUT,6)]
    s+=[R(-CW,-FLOOR-CWH,16,CWH,'#f2b134',None,OUT,5),R(CW-16,-FLOOR-CWH,16,CWH,'#f2b134',None,OUT,5)]
    return s
pr('fn_cab_b',cab_back(),upright=True); pr('fn_cab_f',cab_front(),upright=True)
pr('fn_base',[R(XL-145,GY-6,270,150,CON,6,OUT,6),R(XL-145,GY-6,270,14,TOP,6,None,0),L(XL-110,GY+60,XL+90,GY+60,'rgba(0,0,0,.12)',4)],upright=True)
def stairs_r():
    n=4; run=(FR-PX1)/n; rise=H/n; s=[]
    pts=[(PX1,PY)]; x=PX1
    for i in range(n):
        h=H-rise*(i+1); pts+=[(x+run,-(-PY)+0) if False else (x,PY+rise*(i+1)),(x+run,PY+rise*(i+1))]; x+=run
    pts+=[(FR,GY)]
    s=[P([(PX1,PY)]+[p for i in range(n) for p in ((PX1+run*i,PY+rise*(i+1)),(PX1+run*(i+1),PY+rise*(i+1)))]+[(PX1,GY)] if False else [(PX1,PY),(PX1,GY)]+[],CON,OUT,0)] if False else []
    for i in range(n):
        xa=PX1+run*i; ya=PY+rise*(i+1)
        s+=[R(xa,ya,run,GY-ya,CON,None,OUT,5),R(xa+3,ya+2,run-6,14,TOP,None,None,0)]
    s+=[L(PX1+10,PY-110,FR-20,GY-110,'#c9a06b',14)]
    return s
pr('st_R',stairs_r(),upright=True)
pr('ground_path',[R(FR,GY-4,420,26,CON,6,OUT,6),R(FR,GY-4,420,10,TOP,6,None,0)]+[R(FR+60+i*90,GY+22,50,8,'rgba(0,0,0,.15)',3,None,0) for i in range(4)],upright=True)
json.dump(lib,open(LIB,'w'),ensure_ascii=False,indent=2); print('ok15 props')

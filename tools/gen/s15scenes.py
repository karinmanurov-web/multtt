import os,json
exec(open('s5scenes.py').read().split("CX=440")[0])
exec(open('s15geo.py').read())
LANG={"snd_tuk":"Тук-тук-тук","snd_bam":"Бам!","snd_bum":"БУМ!","snd_shlep":"Шлёп!","snd_krak":"КРАК!","snd_trr":"Тр-р-р…"}
class S:
    def __init__(s,id,eng=(60,"right"),bld=(230,"right")):
        s.id=id; s.b=[]; s.prev=None; s.eng=eng; s.bld=bld
    def vo(s,key,text,gap=0.25,t=None):
        LANG[key]=text; bt={"do":"say","who":"narr","line":key}
        if s.prev is None: bt["t"]=0.3 if t is None else t
        else: bt.update(after=s.prev,gap=gap)
        s.b.append(bt); s.prev=key; return key
    def t0(s,t,do,**k): s.b.append({"t":t,"do":do,**k})
    def w(s,key,do,g=0,**k): s.b.append({"do":do,"with":key,"gap":g,**k})
    def done(s,tail=0.9):
        s.b.append({"do":"emote","after":s.prev,"gap":0,"who":"eng","emotion":"neutral","dur":tail})
        start={"location":"field","view":"main","chars":{"narr":NARR,"eng":{"x":s.eng[0],"face":s.eng[1]},"bld":{"x":s.bld[0],"face":s.bld[1]}}}
        json.dump({"id":s.id,"start":start,"defs":{},"beats":s.b},open(D+f'scenes/{s.id}.json','w'),ensure_ascii=False,indent=1)
def CAM(s,x,y,z,t=0,d=0.01,key=None,g=0):
    if key: s.w(key,"camera",g,x=x,y=y,zoom=z,dur=d,ease="easeInOut")
    else: s.t0(t,"camera",x=x,y=y,zoom=z,dur=d)
def SP(s,i,prop,x=0,y=0,layer="back",t=0,**k): s.t0(t,"spawn",id=i,prop=prop,x=x,y=y,layer=layer,**k)
def BASE(s):
    SP(s,"hill","hill"); SP(s,"house","hs_house",0,PY); SP(s,"dstep","door_step",1190,PY)
def X0(k): return stair_spec(SPECS[k])[0]
def STAIRS(s,id,k): SP(s,id,"st_"+k,X0(k),GY)
def SND(s,key,g,id,prop,x,y,dur=0.9,sc=1.0):
    s.w(key,"spawn",g,id=id,prop=prop,x=x,y=y,layer="front",scale=sc); s.w(key,"remove",g+dur,id=id)
def DUST(s,key,g,x,y,dur=0.8): s.w(key,"fx",g,kind="dust",x=x,y=y,dur=dur)
def SWAP(s,key,g,old,new,k,snd=None):
    s.w(key,"remove",g,id=old); s.w(key,"pop",g,id=new,prop="st_"+k,x=X0(k),y=GY,layer="back")
    if snd: SND(s,key,g+0.1,"x"+new,snd,X0(k)+300,GY-400,sc=1.3)
def HY(Y): return Y-GY
x0a,ra,rua,_=stair_spec(SPECS['A']); x0b,rb,rub,_=stair_spec(SPECS['B'])
# ═══════════════ ЧАСТЬ 1 ═══════════════
# ═════ S1 · Небольшой подъём ═════
s=S("story_15_s01",eng=(-10,"right"),bld=(225,"right")); BASE(s); CAM(s,620,1030,0.75)
s.t0(0,"give",who="bld",id="sv",prop="shovel")
n=s.vo("n01","Ты решил сделать несколько ступенек, чтобы спокойно подниматься на участок.")
s.w(n,"pose",0.3,who="eng",pose="point",dur=3.2); s.w(n,"emote",0.3,who="eng",emotion="happy",dur=3.0)
n=s.vo("n02","Всё просто: немного бетона, пара досок — и готово.")
s.w(n,"pose",0.0,who="bld",pose="rake",dur=2.6)
for i in range(4):
    g=0.2+0.7*i
    s.w(n,"pop",g,id=f"sa{i+1}",prop=f"sa{i+1}",x=x0a+rua*i,y=GY,layer="back")
    SND(s,n,g+0.05,f"sd{i}","snd_shlep",x0a+rua*i+60,GY-ra*(i+1)-120,dur=0.7,sc=0.9)
s.w(n,"stow",3.0,id="sv"); s.w(n,"give",3.05,who="bld",id="hm",prop="hammer")
s.w(n,"pose",3.1,who="bld",pose="hammer",dur=1.4)
s.w(n,"spawn",3.3,id="rail",prop="rail_A",x=0,y=0,layer="back"); DUST(s,n,3.3,700,900); SND(s,n,3.4,"sdt","snd_tuk",700,640,dur=1.0,sc=1.0)
s.w(n,"emote",4.0,who="eng",emotion="smug",dur=1.5); s.w(n,"pose",4.2,who="eng",pose="hips",dur=1.5)
s.done(0.9)
# ═════ S2 · Слишком высоко ═════
s=S("story_15_s02",eng=(190,"right"),bld=(40,"right")); BASE(s); CAM(s,620,1030,0.75)
for i in range(4): SP(s,f"sa{i+1}",f"sa{i+1}",x0a+rua*i,GY)
SP(s,"rail","rail_A")
n=s.vo("n03","Но первые ступеньки получились слишком высокими.")
s.w(n,"walk",0.2,who="eng",x=300,y=0,dur=1.0,face="right")
s.w(n,"pose",1.3,who="eng",pose="jump",dur=0.8); s.w(n,"walk",1.3,who="eng",x=370,y=HY(GY-ra),dur=0.7,ease="linear")
s.w(n,"emote",2.2,who="eng",emotion="surprised",dur=1.5); s.w(n,"pose",2.3,who="eng",pose="tired",dur=1.6)
n=s.vo("n04","Приходится переделывать их ниже и добавлять ещё несколько.")
s.w(n,"walk",0.0,who="eng",x=40,y=0,dur=1.4,face="left"); s.w(n,"walk",0.2,who="bld",x=250,y=0,dur=1.0,face="right")
s.w(n,"give",0.2,who="bld",id="hm",prop="hammer"); s.w(n,"pose",1.2,who="bld",pose="hammer",dur=2.2)
s.w(n,"remove",0.0,id="rail")
for i in range(4):
    j=3-i; g=1.2+0.45*i
    s.w(n,"remove",g,id=f"sa{j+1}"); DUST(s,n,g,x0a+rua*j+60,GY-ra*(j+1)); SND(s,n,g,f"sx{i}","snd_bam",x0a+rua*j+60,GY-ra*(j+1)-140,dur=0.6,sc=0.7)
for i in range(8):
    g=3.1+0.3*i
    s.w(n,"pop",g,id=f"sb{i+1}",prop=f"sb{i+1}",x=x0b+rub*i,y=GY,layer="back")
s.w(n,"walk",2.6,who="bld",x=-60,y=0,dur=1.0,face="right")
n=s.vo("n05","Теперь лестница почти в два раза длиннее.")
CAM(s,480,1000,0.56,d=1.6,key=n,g=0.1)
s.w(n,"emote",0.4,who="eng",emotion="surprised",dur=1.8); s.w(n,"pose",0.6,who="bld",pose="arms_cross"); s.w(n,"emote",0.6,who="bld",emotion="smug",dur=2.0)
s.done(0.9)
# ═════ S3 · Площадка ═════
s=S("story_15_s03",eng=(-300,"right"),bld=(-500,"right")); BASE(s); CAM(s,380,1000,0.56); STAIRS(s,"st","B")
n=s.vo("n06","Чтобы не уставать на подъёме, ты добавляешь промежуточную площадку.")
s.w(n,"emote",0.2,who="eng",emotion="tired",dur=2.0); s.w(n,"pose",0.2,who="eng",pose="wipe",dur=2.2)
SWAP(s,n,2.4,"st","st1","C1","snd_bum"); s.w(n,"emote",3.0,who="eng",emotion="happy",dur=1.5)
n=s.vo("n07","А потом ещё одну.")
SWAP(s,n,0.5,"st1","st2","C2","snd_bum"); s.w(n,"pose",0.6,who="bld",pose="hammer") if False else None
s.w(n,"emote",1.0,who="eng",emotion="surprised",dur=1.2)
n=s.vo("n08","И ещё одну — потому что между площадками тоже неудобно идти.",gap=0.2)
SWAP(s,n,1.0,"st2","st3","C3","snd_bum")
s.w(n,"pose",2.2,who="bld",pose="shrug",dur=1.8); s.w(n,"pose",2.4,who="eng",pose="facepalm",dur=2.2)
s.done(0.9)
# ═══════════════ ЧАСТЬ 2 ═══════════════
x0c=X0("C3")
# ═════ S4 · Склон осыпается ═════
s=S("story_15_s04",eng=(-300,"right"),bld=(-400,"right")); BASE(s); CAM(s,500,930,0.5); STAIRS(s,"st","C3")
n=s.vo("n09","После дождя склон начинает осыпаться прямо на ступеньки.")
s.w(n,"spawn",0.0,id="cl",prop="storm_cloud",x=-300,y=-120,layer="front",scale=1.5); s.w(n,"move",0.05,id="cl",x=900,dur=1.4,ease="easeOut")
for i,xx in enumerate((-1080,0,1080)): s.w(n,"spawn",0.8,id=f"rn{i}",prop="rain",x=xx,y=0,layer="front"); s.w(n,"remove",3.0,id=f"rn{i}")
s.w(n,"remove",3.1,id="cl")
wy=stair_spec(SPECS['C3'])[3]
for i,(xx,yy,k) in enumerate([w for w in wy if w[2]=='L']+[wy[0],wy[5]]):
    g=3.0+0.35*i
    s.w(n,"spawn",g,id=f"mb{i}",prop="mud_ball",x=PX0+20+i*30,y=PY-200,layer="front")
    s.w(n,"move",g+0.02,id=f"mb{i}",x=xx,y=yy,dur=0.6,ease="easeIn"); s.w(n,"remove",g+0.62,id=f"mb{i}")
    s.w(n,"spawn",g+0.62,id=f"mh{i}",prop="mud_heap",x=xx,y=yy,layer="front")
SND(s,n,3.5,"sh1","snd_shlep",300,500,dur=0.9,sc=1.4)
n=s.vo("n10","Теперь нужна подпорная стена.")
s.w(n,"walk",0.0,who="bld",x=-300,y=0,dur=0.9)
s.w(n,"give",0.0,who="bld",id="sv",prop="shovel"); s.w(n,"pose",0.9,who="bld",pose="rake",dur=1.4)
for i in range(4): s.w(n,"remove",0.6+0.3*i,id=f"mh{i}")
s.w(n,"stow",2.0,id="sv"); s.w(n,"give",2.05,who="bld",id="hm",prop="hammer"); s.w(n,"pose",2.1,who="bld",pose="hammer",dur=1.8)
s.w(n,"spawn",2.3,id="wall",prop="ret_wall",x=0,y=0,layer="back"); DUST(s,n,2.3,600,1000); DUST(s,n,2.5,760,780); SND(s,n,2.5,"sw1","snd_tuk",640,560,dur=1.1,sc=1.4)
n=s.vo("n11","Стена получается такой высокой, что лестницу приходится удлинять, чтобы обойти её.")
s.w(n,"inset",0.2,id="ia",prop="aer_w",x=560,y=-120,scale=2.2,dur=3.2)
s.w(n,"emote",0.4,who="eng",emotion="surprised",dur=1.5)
s.w(n,"inset",3.6,id="ib",prop="aer_w2",x=560,y=-120,scale=2.2,dur=2.4)
SWAP(s,n,3.7,"st","st2","D","snd_bum"); s.w(n,"walk",3.7,who="eng",x=-470,y=0,dur=0.8); s.w(n,"walk",3.7,who="bld",x=-560,y=0,dur=0.8); s.w(n,"pose",4.6,who="eng",pose="facepalm",dur=2.0)
s.done(0.9)
# ═════ S5 · Лестница вокруг холма ═════
s=S("story_15_s05",eng=(2040,"left"),bld=(2180,"left")); BASE(s); CAM(s,1150,930,0.45); SP(s,"wall","ret_wall"); STAIRS(s,"st","D")
n=s.vo("n12","Лестница уже не помещается на прямом участке.")
s.w(n,"inset",0.3,id="i1",prop="aer_1",x=1100,y=-90,scale=2.4,dur=3.0); s.w(n,"pose",0.4,who="eng",pose="shrug",dur=2.0)
n=s.vo("n13","Ты поворачиваешь её, затем ещё раз.")
s.w(n,"inset",0.2,id="i2",prop="aer_sp1",x=1100,y=-90,scale=2.4,dur=3.0)
s.w(n,"pop",0.6,id="stR",prop="st_R",x=0,y=0,layer="back"); DUST(s,n,0.6,1760,900); SND(s,n,0.7,"sk1","snd_bam",1750,640,dur=0.8,sc=1.3)
s.w(n,"emote",1.4,who="bld",emotion="happy",dur=1.4); s.w(n,"emote",1.4,who="eng",emotion="surprised",dur=1.4)
n=s.vo("n14","В итоге подниматься приходится почти вокруг всего холма.")
s.w(n,"inset",0.2,id="i3",prop="aer_sp2",x=1100,y=-90,scale=2.4,dur=3.6)
s.w(n,"pop",0.6,id="gp",prop="ground_path",x=0,y=0,layer="back"); DUST(s,n,0.6,2200,1240)
s.w(n,"emote",1.2,who="eng",emotion="tired",dur=2.0); s.w(n,"pose",1.2,who="eng",pose="tired",dur=2.4)
s.done(0.9)
# ═════ S6 · Последняя проблема ═════
s=S("story_15_s06",eng=(-470,"right"),bld=(-560,"right")); BASE(s); CAM(s,500,930,0.5); SP(s,"wall","ret_wall"); STAIRS(s,"st","D"); SP(s,"stR","st_R"); SP(s,"gp","ground_path")
way=stair_spec(SPECS['D'])[3]
n=s.vo("n15","Когда всё наконец готово, выясняется, что подниматься по ней слишком долго.")
for i,(xx,yy,k) in enumerate(way[:9]):
    s.w(n,"walk",0.3+0.52*i,who="eng",x=xx,y=HY(yy),dur=0.52,ease="linear",face="right")
s.w(n,"inset",1.5,id="sw",prop="sw_long",x=300,y=-100,scale=1.8,dur=3.2)
n=s.vo("n16","Ты смотришь на лестницу.")
s.w(n,"emote",0.2,who="eng",emotion="tired",dur=1.8); s.w(n,"pose",0.2,who="eng",pose="tired",dur=2.0)
n=s.vo("n17","Потом на строительную технику.")
SP(s,"exs","exc_seat",2080,GY); SP(s,"ex","excavator",2080,GY,layer="front",scale=0.9); SP(s,"dz","dozer",2560,GY,layer="front",scale=0.9)
CAM(s,1500,930,0.5,d=1.4,key=n,g=0.1); s.w(n,"face",0.2,who="eng",dir="right")
n=s.vo("n18","И принимаешь решение: больше никаких ступенек.")
s.w(n,"inset",0.2,id="ns",prop="no_steps",x=1100,y=-150,scale=2.6,dur=3.0); s.w(n,"pose",0.3,who="eng",pose="arms_cross"); s.w(n,"emote",0.3,who="eng",emotion="smug",dur=2.4)
s.done(0.9)
# ═══════════════ ЧАСТЬ 3 ═══════════════
FZ=0.55; FCX=1560; FCY=900
# ═════ S7 · Фуникулёр ═════
s=S("story_15_s07",eng=(2200,"left"),bld=(2330,"left")); BASE(s); CAM(s,FCX,FCY,FZ); SP(s,"wall","ret_wall"); STAIRS(s,"st","D")
SP(s,"exs","exc_seat",3000,GY); SP(s,"ex","excavator",3000,GY,layer="front",scale=0.9)
n=s.vo("n19","Вместо лестницы ты устанавливаешь фуникулёр.")
s.w(n,"place",0.0,who="bld",x=3000,y=0,face="left"); s.w(n,"pose",0.05,who="bld",pose="drive")
for i in ("exs","ex"): s.w(n,"move",0.1,id=i,x=2560,dur=2.0,ease="easeOut")
s.w(n,"walk",0.1,who="bld",x=2560,y=0,dur=2.0,ease="easeOut",face="left")
s.w(n,"pose",1.4,who="eng",pose="point",dur=2.0)
n=s.vo("n20","Рельсы, кабина, двигатель, станция…",gap=0.3)
s.w(n,"spawn",0.2,id="trk",prop="fn_track",x=0,y=0,layer="back"); DUST(s,n,0.2,1800,1000); SND(s,n,0.3,"s1","snd_tuk",1800,700,dur=0.9,sc=1.3)
s.w(n,"spawn",0.8,id="cb",prop="fn_cab_b",x=XL,y=GY,layer="back"); s.w(n,"spawn",0.8,id="cf",prop="fn_cab_f",x=XL,y=GY,layer="front"); DUST(s,n,0.8,XL,GY-100)
s.w(n,"spawn",1.4,id="mt",prop="fn_motor",x=0,y=0,layer="back"); DUST(s,n,1.4,1560,PY-100); SND(s,n,1.5,"s2","snd_bum",1560,PY-380,dur=0.9,sc=1.3)
s.w(n,"spawn",2.0,id="fu",prop="fn_up",x=0,y=0,layer="back"); s.w(n,"spawn",2.0,id="fl",prop="fn_low",x=0,y=0,layer="back"); s.w(n,"spawn",2.0,id="fb",prop="fn_base",x=0,y=0,layer="front"); DUST(s,n,2.0,1700,PY); DUST(s,n,2.1,XL,GY-60)
n=s.vo("n21","Теперь можно добраться наверх, просто нажав кнопку.")
s.w(n,"spawn",0.0,id="btn",prop="fn_btn",x=XL+410,y=GY,layer="back"); s.w(n,"pop",0.0,id="btnp",prop="fn_btn",x=XL+410,y=GY,layer="back",dust=True) if False else None
s.w(n,"walk",0.3,who="eng",x=XL+370,y=0,dur=1.0,face="left"); s.w(n,"pose",1.4,who="eng",pose="poke",dur=1.0)
s.w(n,"remove",1.6,id="btn"); s.w(n,"spawn",1.6,id="btn2",prop="fn_btn_on",x=XL+410,y=GY,layer="back")
s.w(n,"walk",2.3,who="eng",x=XL,y=HY(GY-FLOOR),dur=1.6,ease="linear",face="left")
s.done(0.9)
# ═════ S8 · Первый подъём ═════
def FUN(s,cabx,caby=None):
    SP(s,"trk","fn_track"); SP(s,"mt","fn_motor"); SP(s,"fu","fn_up"); SP(s,"fl","fn_low"); SP(s,"btn","fn_btn_on",XL+410,GY)
    SP(s,"cb","fn_cab_b",cabx,track_y(cabx)); SP(s,"cf","fn_cab_f",cabx,track_y(cabx),layer="front"); SP(s,"fb","fn_base",0,0,layer="front")
s=S("story_15_s08",eng=(XL,"left"),bld=(2300,"left")); BASE(s); CAM(s,1900,1000,0.55); SP(s,"wall","ret_wall"); STAIRS(s,"st","D"); FUN(s,XL)
s.t0(0,"place",who="eng",x=XL,y=HY(GY-FLOOR),face="left"); s.t0(0,"pose",who="eng",pose="hips")
s.t0(0,"place",who="bld",x=2300,y=0,face="left")
n=s.vo("n22","Фуникулёр медленно поднимается.")
RD=8.2
for i in ("cb","cf"): s.w(n,"move",0.3,id=i,x=XU,y=YU,dur=RD,ease="linear")
s.w(n,"walk",0.3,who="eng",x=XU,y=HY(PY),dur=RD,ease="linear",face="left")
CAM(s,1600,850,0.6,d=RD,key=n,g=0.3)
s.w(n,"emote",0.3,who="bld",emotion="happy",dur=2.0)
n=s.vo("n23","Ты наконец отдыхаешь и наслаждаешься видом.")
s.w(n,"give",0.3,who="eng",id="cp",prop="coffee"); s.w(n,"emote",0.4,who="eng",emotion="happy",dur=3.0); s.w(n,"pose",0.5,who="eng",pose="sit_cozy") if False else None
n=s.vo("n24","Всё работает идеально.")
s.w(n,"emote",0.3,who="eng",emotion="smug",dur=2.0)
s.done(0.9)
# ═════ S9 · Последняя ступенька ═════
s=S("story_15_s09",eng=(XU,"left"),bld=(2300,"left")); BASE(s); CAM(s,1380,820,0.7); SP(s,"wall","ret_wall"); STAIRS(s,"st","D")
SP(s,"trk","fn_track"); SP(s,"mt","fn_motor"); SP(s,"fu","fn_up"); SP(s,"fl","fn_low"); SP(s,"btn","fn_btn_on",XL+410,GY); SP(s,"fb","fn_base",0,0,layer="front")
cx0=XU+150; SP(s,"cb","fn_cab_b",cx0,track_y(cx0)); SP(s,"cf","fn_cab_f",cx0,track_y(cx0),layer="front")
s.t0(0,"place",who="eng",x=cx0,y=HY(PY+(track_y(cx0)-YU)) if False else HY(track_y(cx0)-FLOOR),face="left"); s.t0(0,"give",who="eng",id="cp",prop="coffee")
n=s.vo("n25","Кабина прибывает на верхнюю станцию.")
for i in ("cb","cf"): s.w(n,"move",0.2,id=i,x=XU,y=YU,dur=1.8,ease="easeOut")
s.w(n,"walk",0.2,who="eng",x=XU,y=HY(PY),dur=1.8,ease="easeOut",face="left")
s.w(n,"emote",1.0,who="eng",emotion="happy",dur=1.6)
n=s.vo("n26","Ты выходишь…")
s.w(n,"stow",0.0,id="cp"); s.w(n,"walk",0.2,who="eng",x=1345,y=HY(PY),dur=1.8,face="left")
n=s.vo("n27","И перед входной дверью оказывается одна маленькая ступенька.")
CAM(s,1260,800,0.92,d=1.6,key=n,g=0.2)
s.w(n,"emote",1.2,who="eng",emotion="surprised",dur=1.8)
n=s.vo("n28","После всего этого ты всё равно поднимаешься пешком.")
s.w(n,"emote",0.4,who="eng",emotion="tired",dur=1.6)
s.w(n,"pose",1.6,who="eng",pose="hop",dur=0.7); s.w(n,"walk",1.6,who="eng",x=1260,y=HY(PY-46),dur=0.7,ease="linear",face="left")
s.w(n,"walk",2.5,who="eng",x=1195,y=HY(PY-46),dur=0.9,face="left")
s.done(2.0)
json.dump({"lang":"ru","cps":15,"lines":LANG},open(D+'lang/story_15.ru.json','w'),ensure_ascii=False,indent=2)
print('ok',len(LANG))

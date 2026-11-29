import os,json
exec(open('s5scenes.py').read().split("CX=440")[0])
LANG={"snd_trr":"Тр-р-р…","snd_bam":"Бам!","t3d":"3 дня назад","bb_l":"Чуть левее!","bb_l2":"Ещё чуть левее!","bb_u":"Чуть выше!","bb_sofa":"Тут будет диван!",
 "bb_out":"Лучше на улице!","bb_tree":"Вот тут красиво!","bb_ok":"Это я и просила!","bb_nice":"Идеально!","bb_disc":"А скидку?","bb_last":"Теперь чуть левее!",
 "bl_t":"Смета","bl_1":"Розетка","bl_1p":"300 ₽","bl_2":"«Чуть левее» ×47","bl_2p":"479 700 ₽","bl_3":"Итого","bl_3p":"480 000 ₽","pc_t1":"По проекту","pc_t2":"Сейчас"}
CL={"type":"client","shirt":"#b05fd0","sleeve":"#b05fd0","pants":"#2f3b52","hair":"#3a2a4a","glasses":True}
HC="#3a2a4a"
CLIENT={"shirt":"#b05fd0","sleeve":"#b05fd0","pants":"#2f3b52","hair":HC,"glasses":True,"skin":"#f6d2b4","shoe":"#2d2a30","sy":0.98,"tw":106,
 "torso":[{"t":"poly","pts":[[-50,6],[50,6],[70,112],[-70,112]],"fill":"#2f3b52","stroke":"#1e1b26","sw":6},
  {"t":"rect","x":-54,"y":0,"w":108,"h":12,"r":5,"fill":"#e9c46a","stroke":"#1e1b26","sw":6},
  {"t":"poly","pts":[[-34,-204],[0,-160],[34,-204]],"fill":"#f3e3fb","stroke":"#1e1b26","sw":6}],
 "head_front":[{"t":"circle","x":-12,"y":-110,"r":30,"fill":HC,"stroke":"#1e1b26","sw":6},
  {"t":"poly","pts":[[-6,-122],[30,-160]],"stroke":"#e9c46a","sw":8,"closed":False},
  {"t":"path","d":"M -76 -10 Q -60 -78 8 -76 Q 52 -70 72 -30 Q 38 -52 4 -44 Q -34 -38 -76 -10 Z","fill":HC,"stroke":"#1e1b26","sw":6}]}
class S:
    def __init__(s,id,loc,eng,bld,cl):
        s.id=id; s.loc=loc; s.b=[]; s.prev=None; s.chars={"narr":NARR,"eng":{"x":eng[0],"face":eng[1]},"bld":{"x":bld[0],"face":bld[1]},"cl":{**CL,"x":cl[0],"face":cl[1]}}
    def vo(s,key,text,gap=0.25):
        LANG[key]=text; bt={"do":"say","who":"narr","line":key}
        if s.prev is None: bt["t"]=0.3
        else: bt.update(after=s.prev,gap=gap)
        s.b.append(bt); s.prev=key; return key
    def t0(s,t,do,**k): s.b.append({"t":t,"do":do,**k})
    def w(s,key,do,g=0,**k): s.b.append({"do":do,"with":key,"gap":g,**k})
    def done(s,tail=0.9):
        s.b.append({"do":"emote","after":s.prev,"gap":0,"who":"eng","emotion":"neutral","dur":tail})
        json.dump({"id":s.id,"start":{"location":s.loc,"view":"main","chars":s.chars},"defs":{"characters":{"client":CLIENT}},"beats":s.b},open(D+f'scenes/{s.id}.json','w'),ensure_ascii=False,indent=1)
def SP(s,i,prop,x,y,layer="back",t=0,**k): s.t0(t,"spawn",id=i,prop=prop,x=x,y=y,layer=layer,**k)
def BUB(s,key,g,id,prop,x,y=640,dur=1.9): s.w(key,"spawn",g,id=id,prop=prop,x=x,y=y,layer="front",scale=1.4); s.w(key,"remove",g+dur,id=id)
def DUST(s,key,g,x,y=1000,dur=0.8): s.w(key,"fx",g,kind="dust",x=x,y=y,dur=dur)
def SND(s,key,g,id,prop,x,y,dur=0.9,sc=1.2): s.w(key,"spawn",g,id=id,prop=prop,x=x,y=y,layer="front",scale=sc); s.w(key,"remove",g+dur,id=id)
def DRILL(s,key,g,x,y,sx,dur=1.2,face="right"):
    s.w(key,"walk",g,who="bld",x=sx,y=0,dur=0.4,face=face); s.w(key,"pose",g+0.4,who="bld",pose="drill",dur=dur)
    DUST(s,key,g+0.6,x,y,dur); SND(s,key,g+0.5,"sd"+str(int(g*100))+str(x),"snd_trr",x,y-150,dur)
def MOVESOCK(s,key,g,id,x,y,dur=0.5): s.w(key,"move",g,id=id,x=x,y=y,dur=dur,ease="inOut")
def CAMR(s): s.t0(0,"camera",x=540,y=1000,zoom=0.9,dur=0.01)
def CAT(s,x,y,id="cat"): SP(s,id,"cat17",x,y,layer="back")
GY=1250
# ═════ ЧАСТЬ 1 ═════
s=S("story_17_s01","yard",(150,"right"),(380,"right"),(600,"left")); CAMR(s)
SP(s,"tr","tree17",880,GY); SP(s,"so","socket",880,980,layer="back",scale=1.4); CAT(s,900,GY-560)
n=s.vo("n00","Розетка. На дереве. Заказчица в полном восторге.")
s.w(n,"pose",0.2,who="cl",pose="cheer",dur=3); s.w(n,"emote",0.2,who="cl",emotion="happy",dur=4)
s.w(n,"pose",0.2,who="eng",pose="tired"); s.w(n,"pose",0.2,who="bld",pose="tired"); s.w(n,"emote",0.2,who="bld",emotion="tired",dur=6)
n=s.vo("n01","А всё начиналось с самой обычной просьбы.")
s.w(n,"inset",0.1,id="t3",prop="t3d",x=540,y=420,scale=1.3,dur=2.6)
s.done()
s=S("story_17_s02","room",(700,"left"),(400,"right"),(950,"left")); CAMR(s)
SP(s,"mk","mark_x",600,1190,scale=0.8); CAT(s,330,1090)
n=s.vo("n02","Розетка. Ровно по проекту.")
s.w(n,"give",0.0,who="bld",id="dr",prop="drill"); s.w(n,"walk",0.0,who="bld",x=400,y=0,dur=0.4,face="right")
s.w(n,"pose",0.4,who="bld",pose="drill",dur=1.3); DUST(s,n,0.6,600,1190,1.1); SND(s,n,0.5,"sa","snd_trr",600,1040,1.2)
s.w(n,"remove",1.7,id="mk"); s.w(n,"spawn",1.7,id="so",prop="socket",x=600,y=1190,layer="back",scale=1.3); s.w(n,"stow",1.8,id="dr")
s.w(n,"pose",0.2,who="eng",pose="write",dur=1.8)
n=s.vo("n03","Заказчица смотрит и говорит: «Чуть левее».")
s.w(n,"pose",0.3,who="cl",pose="point",dur=2.0); BUB(s,n,0.4,"b1","bb_l",950)
s.w(n,"give",1.8,who="bld",id="dr2",prop="drill"); s.w(n,"walk",1.8,who="bld",x=330,y=0,dur=0.4,face="right")
s.w(n,"pose",2.2,who="bld",pose="drill",dur=1.0); MOVESOCK(s,n,2.5,"so",520,1190); DUST(s,n,2.5,520,1190,0.9); s.w(n,"stow",3.4,id="dr2")
n=s.vo("n04","Ещё чуть левее.")
s.w(n,"pose",0.1,who="cl",pose="point",dur=1.6); BUB(s,n,0.1,"b2","bb_l2",950); s.w(n,"emote",0.2,who="bld",emotion="tired",dur=2)
s.w(n,"walk",0.9,who="bld",x=250,y=0,dur=0.5,face="right"); MOVESOCK(s,n,1.5,"so",440,1190); DUST(s,n,1.5,440,1190,0.9)
s.done()
s=S("story_17_s03","room",(700,"left"),(250,"right"),(950,"left")); CAMR(s)
SP(s,"so","socket",440,1190,scale=1.3); CAT(s,330,1090)
n=s.vo("n05","А тут, кстати, будет диван.")
s.w(n,"pose",0.2,who="cl",pose="point",dur=2.0); BUB(s,n,0.3,"b3","bb_sofa",950)
SP(s,"sf","sofa17",1500,GY,layer="back",t=0.0)
s.w(n,"move",0.8,id="sf",x=440,dur=1.6,ease="inOut"); s.w(n,"emote",1.0,who="bld",emotion="surprised",dur=1.5)
s.w(n,"remove",3.2,id="cat"); s.w(n,"spawn",3.3,id="cat2",prop="cat17",x=380,y=1150,layer="back")
n=s.vo("n06","Значит, розетку — выше.")
s.w(n,"give",0.0,who="bld",id="dr",prop="drill"); s.w(n,"walk",0.1,who="bld",x=330,y=0,dur=0.4,face="right"); s.w(n,"pose",0.6,who="bld",pose="drill",dur=1.0)
MOVESOCK(s,n,0.9,"so",440,960,0.5); DUST(s,n,0.9,440,960,0.9); s.w(n,"stow",1.9,id="dr")
n=s.vo("n07","И ещё выше. Чуть-чуть.")
s.w(n,"pose",0.1,who="cl",pose="point",dur=1.6); BUB(s,n,0.1,"b4","bb_u",950); s.w(n,"emote",0.4,who="bld",emotion="tired",dur=2)
MOVESOCK(s,n,1.2,"so",440,780,0.5); DUST(s,n,1.2,440,780,0.9)
s.done()
# ═════ ЧАСТЬ 2 ═════
s=S("story_17_s04","room",(700,"left"),(250,"right"),(950,"left")); CAMR(s)
SP(s,"sf","sofa17",440,GY); 
for i,(hx,hy) in enumerate([(360,1000),(520,880),(420,700),(560,1090)]): SP(s,f"h{i}","wall_hole",hx,hy,scale=0.55)
SP(s,"so","socket",440,780,scale=1.3); CAT(s,870,640)
n=s.vo("n08","Стена постепенно превращается в сыр.")
s.w(n,"pose",0.2,who="bld",pose="tired"); s.w(n,"emote",0.2,who="bld",emotion="worried",dur=3)
s.w(n,"give",0.3,who="eng",id="cb",prop="clipboard"); s.w(n,"pose",0.5,who="eng",pose="write",dur=2.2); s.w(n,"emote",0.5,who="eng",emotion="worried",dur=2.5)
n=s.vo("n09","Инженер считает нагрузку. Заказчица — смотрит в окно.")
s.w(n,"stow",0.0,id="cb"); s.w(n,"pose",0.2,who="cl",pose="point",dur=2.0); BUB(s,n,0.4,"b5","bb_out",950)
s.w(n,"emote",0.5,who="eng",emotion="shocked",dur=2.0); s.w(n,"pose",0.6,who="eng",pose="facepalm",dur=2.0)
s.done()
s=S("story_17_s05","yard",(150,"right"),(380,"right"),(600,"left")); CAMR(s)
SP(s,"tr","tree17",880,GY); CAT(s,940,GY-430)
n=s.vo("n10","Из окна — на улицу. Заказчица находит идеальное место.")
s.w(n,"give",0.0,who="bld",id="so",prop="socket"); s.w(n,"pose",0.2,who="cl",pose="point",dur=2.2); BUB(s,n,0.5,"b6","bb_tree",600)
s.w(n,"walk",1.0,who="bld",x=740,y=0,dur=1.0,face="right")
n=s.vo("n11","И розетка находит свой дом.")
s.w(n,"pose",0.1,who="bld",pose="drill",dur=1.3); DUST(s,n,0.3,880,980,1.2); SND(s,n,0.2,"sd","snd_trr",880,820,1.2)
s.w(n,"stow",0.9,id="so"); s.w(n,"spawn",1.0,id="so2",prop="socket",x=880,y=980,layer="back",scale=1.4)
s.w(n,"pose",1.2,who="cl",pose="cheer",dur=2.0); s.w(n,"emote",1.2,who="cl",emotion="happy",dur=3)
s.done()
s=S("story_17_s06","yard",(150,"right"),(380,"right"),(600,"left")); CAMR(s)
SP(s,"tr","tree17",880,GY); SP(s,"so","socket",880,980,scale=1.4); CAT(s,900,GY-560)
n=s.vo("n12","Инженер сверяется с проектом.")
s.w(n,"give",0.0,who="eng",id="cb",prop="clipboard"); s.w(n,"pose",0.2,who="eng",pose="think",dur=2.0)
s.w(n,"inset",0.8,id="pc",prop="plan_cmp",x=540,y=420,scale=1.05,dur=5.0)
n=s.vo("n13","Оказывается, розетка уже стояла идеально.")
s.w(n,"pose",0.4,who="eng",pose="point",dur=2.0); s.w(n,"emote",0.4,who="cl",emotion="surprised",dur=1.5)
n=s.vo("n14","Заказчица: «Так это я и просила!»")
BUB(s,n,0.1,"b7","bb_ok",600); s.w(n,"pose",0.2,who="bld",pose="facepalm",dur=2.2); s.w(n,"stow",0.2,id="cb")
s.done()
# ═════ ЧАСТЬ 3 ═════
s=S("story_17_s07","room",(700,"left"),(400,"right"),(950,"left")); CAMR(s)
SP(s,"sf","sofa17",440,GY); SP(s,"so","socket",440,780,scale=1.3); CAT(s,870,640)
for i,(hx,hy) in enumerate([(360,1000),(520,880),(420,700),(560,1090)]): SP(s,f"h{i}","wall_hole",hx,hy,scale=0.55)
n=s.vo("n15","Всё вернули на место. Дыры заделали, диван унесли.")
for i in range(4): s.w(n,"remove",0.3+0.25*i,id=f"h{i}"); DUST(s,n,0.3+0.25*i,[360,520,420,560][i],[1000,880,700,1090][i],0.7)
s.w(n,"move",0.8,id="sf",x=1500,dur=1.6,ease="inOut"); s.w(n,"remove",1.0,id="so"); s.w(n,"spawn",1.0,id="so2",prop="socket",x=600,y=1190,layer="back",scale=1.3)
n=s.vo("n16","Заказчица счастлива.")
s.w(n,"pose",0.1,who="cl",pose="cheer",dur=2.0); BUB(s,n,0.1,"b8","bb_nice",950); s.w(n,"pose",0.2,who="eng",pose="cheer",dur=2.0)
s.w(n,"pose",0.2,who="bld",pose="tired"); s.w(n,"emote",0.2,who="bld",emotion="tired",dur=3)
s.done()
s=S("story_17_s08","room",(700,"left"),(400,"right"),(950,"left")); CAMR(s)
SP(s,"so","socket",600,1190,scale=1.3); CAT(s,330,1090)
n=s.vo("n17","Остаётся смета.")
s.w(n,"inset",0.2,id="bl",prop="bill17",x=540,y=420,scale=1.1,dur=5.6)
n=s.vo("n18","Розетка — триста рублей. «Чуть левее» — почти полмиллиона.")
s.w(n,"emote",0.5,who="eng",emotion="shocked",dur=2.5); s.w(n,"pose",0.6,who="bld",pose="arms_cross")
n=s.vo("n19","Заказчица кивает и спрашивает про скидку.")
s.w(n,"pose",0.2,who="cl",pose="hips",dur=2.5); BUB(s,n,0.4,"b9","bb_disc",950,dur=2.2); s.w(n,"pose",0.5,who="eng",pose="facepalm",dur=2.0)
s.done()
s=S("story_17_s09","yard",(150,"right"),(380,"right"),(600,"left")); CAMR(s)
SP(s,"tr","tree17",880,GY); SP(s,"so","socket",880,980,scale=1.4); CAT(s,900,GY-560)
n=s.vo("n20","Через неделю заказчица вернулась.")
s.w(n,"pose",0.2,who="eng",pose="tired"); s.w(n,"pose",0.2,who="bld",pose="tired"); s.w(n,"emote",0.2,who="bld",emotion="tired",dur=6)
s.w(n,"pose",0.6,who="cl",pose="point",dur=2.4); BUB(s,n,0.8,"b10","bb_last",600,dur=2.6)
n=s.vo("n21","Кто прав: заказчица или строитель? И заметили кота? Пишите в комментариях!")
s.w(n,"pose",0.2,who="cl",pose="cheer",dur=3); s.w(n,"emote",0.2,who="cl",emotion="happy",dur=5)
s.done(1.2)
json.dump({"lang":"ru","cps":15,"lines":LANG},open(D+'lang/story_17.ru.json','w'),ensure_ascii=False,indent=2)
print('ok',len(LANG))

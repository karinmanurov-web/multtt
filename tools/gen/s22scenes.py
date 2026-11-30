import os,json
exec(open('s5scenes.py').read().split("CX=440")[0])
GY=1250
LANG={"kit_t":"Кухня","liv_t":"Гостиная","bed_t":"Спальня","cor_t":"Коридор","wc_t":"Санузел","in_t":"ВХОД","q_t":"?"}
class S:
    def __init__(s,id,eng=(150,"right"),bld=(400,"right")):
        s.id=id; s.b=[]; s.prev=None; s.chars={"narr":NARR,"eng":{"x":eng[0],"face":eng[1]},"bld":{"x":bld[0],"face":bld[1]}}
    def vo(s,key,text,gap=0.25):
        LANG[key]=text; bt={"do":"say","who":"narr","line":key}
        if s.prev is None: bt["t"]=0.3
        else: bt.update(after=s.prev,gap=gap)
        s.b.append(bt); s.prev=key; return key
    def t0(s,t,do,**k): s.b.append({"t":t,"do":do,**k})
    def w(s,key,do,g=0,**k): s.b.append({"do":do,"with":key,"gap":g,**k})
    def done(s,tail=0.9):
        s.b.append({"do":"emote","after":s.prev,"gap":0,"who":"eng","emotion":"neutral","dur":tail})
        json.dump({"id":s.id,"start":{"location":"office","view":"main","chars":s.chars},"defs":{},"beats":s.b},open(D+f'scenes/{s.id}.json','w'),ensure_ascii=False,indent=1)
def SP(s,i,prop,x=0,y=GY,layer="back",t=0,**k): s.t0(t,"spawn",id=i,prop=prop,x=x,y=y,layer=layer,**k)
def CAMR(s): s.t0(0,"camera",x=540,y=1000,zoom=0.9,dur=0.01)

PX,PY=540,640
def PLAN(s,wc=True,w2=False,ring=False,cat=None):
    SP(s,"vd","void20",0,0); SP(s,"pp","paper22",PX,PY)
    for i,p in (("a","rm_k"),("b","rm_l"),("c","rm_b"),("d","rm_c")): SP(s,i,p,PX,PY)
    if wc: SP(s,"w","rm_w",PX,PY)
    if w2: SP(s,"w2","rm_w2",PX,PY)
    SP(s,"dr","door22",PX,PY,layer="front")
    if ring: SP(s,"rg","ring22",PX+222,PY+210,layer="front")
    if cat: SP(s,"ct",cat,PX+220,PY+250,layer="front")
def OFF(s,cat=True):
    CAMR(s); SP(s,"dk","desk19",700,GY); SP(s,"sh","shelf21",880,760)
    if cat: SP(s,"ct","cat17",800,GY-270)
H=((120,"right"),(980,"left"))
# 1 день, хук
s=S("story_22_s01",(150,"right"),(400,"right")); OFF(s); SP(s,"bp","bp_ok",640,GY-270)
n=s.vo("n00","Вход в дом — через санузел. Как мы до этого дошли?")
s.w(n,"emote",0.3,who="bld",emotion="surprised",dur=2.5); s.w(n,"pose",0.3,who="eng",pose="shrug",dur=2.5)
n=s.vo("n01","Давайте по порядку. Инженер как раз закончил проект дома.")
s.w(n,"emote",0.2,who="eng",emotion="smug",dur=3.0); s.w(n,"pose",0.4,who="eng",pose="point",dur=2.0)
s.done()
# 2 [BP] три комнаты
s=S("story_22_s02",*H); SP(s,"vd","void20",0,0); SP(s,"pp","paper22",PX,PY)
n=s.vo("n02","Кухня. Гостиная. Спальня. Широкий коридор.")
for i,(p,g) in enumerate((("rm_k",0.3),("rm_l",1.0),("rm_b",1.7),("rm_c",2.4))): s.w(n,"spawn",g,id="r%d"%i,prop=p,x=PX,y=PY,layer="back")
s.w(n,"spawn",3.0,id="dr",prop="door22",x=PX,y=PY,layer="front"); s.w(n,"emote",0.3,who="eng",emotion="smug",dur=3.0)
n=s.vo("n03","И парадная дверь прямо по центру коридора. Красота.")
s.w(n,"pose",0.3,who="bld",pose="think",dur=2.5)
s.done()
# 3 [BP] санузел
s=S("story_22_s03",*H); PLAN(s,wc=False)
n=s.vo("n04","Строитель смотрит и спрашивает: а где санузел?")
s.w(n,"pose",0.3,who="bld",pose="point",dur=2.5); s.w(n,"spawn",2.0,id="q",prop="qm22",x=PX+222,y=PY-40,layer="front"); s.w(n,"remove",3.6,id="q")
n=s.vo("n05","Инженер вздыхает и рисует его в углу.")
s.w(n,"spawn",0.8,id="w",prop="rm_w",x=PX,y=PY,layer="back"); s.w(n,"remove",0.8,id="dr"); s.w(n,"spawn",0.8,id="dr2",prop="door22",x=PX,y=PY,layer="front")
s.w(n,"emote",0.2,who="eng",emotion="neutral",dur=2.5)
s.done()
# 4 [BP] кот
s=S("story_22_s04",*H); PLAN(s)
n=s.vo("n06","В кабинет заходит кот. Садится прямо у входа.")
s.w(n,"spawn",0.2,id="ct",prop="cat17",x=PX+220,y=250,layer="front"); s.w(n,"move",0.4,id="ct",x=PX+220,y=PY+250,dur=0.7,ease="in")
n=s.vo("n07","И обводит его лапой.")
s.w(n,"spawn",0.5,id="rg",prop="ring22",x=PX+222,y=PY+210,layer="front",scale=0.6); s.w(n,"move",0.5,id="rg",scale=1.0,dur=0.5)
s.w(n,"emote",0.3,who="bld",emotion="surprised",dur=2.5); s.w(n,"emote",0.3,who="eng",emotion="surprised",dur=2.5)
s.done()
# 5 [BP] осознание
s=S("story_22_s05",*H); PLAN(s,ring=True,cat="cat17")
n=s.vo("n08","Вход — через санузел.")
s.w(n,"pose",0.3,who="bld",pose="point",dur=2.2)
n=s.vo("n09","Гости сразу будут знать, куда идти.")
s.w(n,"emote",0.2,who="bld",emotion="happy",dur=3.0); s.w(n,"emote",0.2,who="eng",emotion="surprised",dur=3.0)
s.done()
# 6 [BP] переделка
s=S("story_22_s06",*H); PLAN(s,ring=True,cat="cat17")
n=s.vo("n10","Инженер стирает и переносит санузел.")
s.w(n,"remove",0.4,id="w"); s.w(n,"remove",0.4,id="rg"); s.w(n,"spawn",0.8,id="w2",prop="rm_w2",x=PX,y=PY,layer="back"); s.w(n,"remove",0.4,id="dr"); s.w(n,"spawn",0.4,id="dr2",prop="door22",x=PX,y=PY,layer="front")
s.w(n,"pose",0.3,who="eng",pose="point",dur=2.0)
n=s.vo("n11","Теперь вход — это вход.")
s.w(n,"emote",0.2,who="eng",emotion="smug",dur=3.0); s.w(n,"emote",0.2,who="bld",emotion="happy",dur=3.0)
s.done()
# 7 день, финал
s=S("story_22_s07",(150,"right"),(400,"right")); OFF(s,cat=False); SP(s,"bp","bp_ok",640,GY-270); SP(s,"ct","cat_hat",800,GY-270)
n=s.vo("n12","Кот принят в штат. Консультации — за корм.")
s.w(n,"pose",0.3,who="eng",pose="cheer",dur=2.5); s.w(n,"pose",0.3,who="bld",pose="cheer",dur=2.5)
n=s.vo("n13","А какую самую странную дверь вы видели в доме? Пишите в комментариях!")
s.w(n,"emote",0.2,who="eng",emotion="happy",dur=4.0); s.w(n,"emote",0.2,who="bld",emotion="happy",dur=4.0)
s.done(1.2)
json.dump({"lang":"ru","cps":15,"lines":LANG},open(D+'lang/story_22.ru.json','w'),ensure_ascii=False,indent=2); print('ok',len(LANG))

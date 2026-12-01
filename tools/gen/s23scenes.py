import os,json
exec(open('s5scenes.py').read().split("CX=440")[0])
GY=1250
LANG={}
class S:
    def __init__(s,id,loc,eng=(250,"right"),bld=(450,"right")):
        s.id=id; s.loc=loc; s.b=[]; s.prev=None; s.chars={"narr":NARR,"eng":{"x":eng[0],"face":eng[1]},"bld":{"x":bld[0],"face":bld[1]}}
    def vo(s,key,text,gap=0.6):
        LANG[key]=text; bt={"do":"say","who":"narr","line":key}
        if s.prev is None: bt["t"]=0.3
        else: bt.update(after=s.prev,gap=gap)
        s.b.append(bt); s.prev=key; return key
    def t0(s,t,do,**k): s.b.append({"t":t,"do":do,**k})
    def w(s,key,do,g=0,**k): s.b.append({"do":do,"with":key,"gap":g,**k})
    def done(s,tail=1.6):
        s.b.append({"do":"emote","after":s.prev,"gap":0,"who":"eng","emotion":"neutral","dur":tail})
        json.dump({"id":s.id,"start":{"location":s.loc,"view":"main","chars":s.chars},"defs":{},"beats":s.b},open(D+f'scenes/{s.id}.json','w'),ensure_ascii=False,indent=1)
def SP(s,i,prop,x=0,y=GY,layer="back",t=0,**k): s.t0(t,"spawn",id=i,prop=prop,x=x,y=y,layer=layer,**k)
def CAMR(s): s.t0(0,"camera",x=540,y=1000,zoom=0.9,dur=0.01)

def FIN(num):
    global LANG
    json.dump({"lang":"ru","cps":12,"lines":LANG},open(D+f'lang/story_{num}.ru.json','w'),ensure_ascii=False,indent=2); LANG={}
# ===== №23 Пять минут (office)
LANG={}
s=S("story_23_s01","office",(250,"right"),(-300,"right")); CAMR(s); SP(s,"dk","desk19",760,GY); SP(s,"kt","kettle",860,GY-270); SP(s,"ct","cat17",640,GY-270)
n=s.vo("n00","Перерыв. Всего пять минут.")
s.w(n,"give",0.3,who="eng",id="cp",prop="cup"); s.w(n,"emote",0.3,who="eng",emotion="smug",dur=2.0)
n=s.vo("n01","Инженер наливает чай.")
s.w(n,"pose",0.2,who="eng",pose="sit",dur=2.0)
s.done()
s=S("story_23_s02","office",(250,"right"),(-300,"right")); CAMR(s); SP(s,"dk","desk19",760,GY)
SP(s,"cl","clk23",540,760,layer="front"); SP(s,"hh","ch23",540,760,layer="front",rot=90); SP(s,"mm","cm23",540,760,layer="front",rot=0)
n=s.vo("n02","Пять минут проходят.")
s.w(n,"move",0.3,id="mm",rot=360,dur=1.6); s.w(n,"move",0.3,id="hh",rot=120,dur=1.6)
n=s.vo("n03","Потом ещё пять. И ещё.")
s.w(n,"move",0.0,id="mm",rot=1440,dur=2.4); s.w(n,"move",0.0,id="hh",rot=210,dur=2.4)
s.done()
s=S("story_23_s03","office",(250,"right"),(-300,"right")); CAMR(s); SP(s,"dk","desk19",760,GY); SP(s,"kt","kettle",860,GY-270); SP(s,"ct","cat17",640,GY-270)
s.t0(0,"give",who="eng",id="cp",prop="cup")
n=s.vo("n04","Строитель приносит срочный чертёж. Чай давно остыл.")
s.w(n,"give",0.0,who="bld",id="rl",prop="roll"); s.w(n,"walk",0.1,who="bld",x=470,y=0,dur=2.4,face="right")
s.w(n,"emote",0.2,who="eng",emotion="surprised",dur=2.5)
n=s.vo("n05","Сколько длится ваш «пятиминутный» перерыв?")
s.w(n,"pose",0.2,who="eng",pose="facepalm",dur=3.0)
s.done(2.0)
FIN(23)
# ===== №24 Лужа (field)
s=S("story_24_s01","field",(150,"right"),(400,"right")); CAMR(s); SP(s,"pd","puddle",760,GY+14,layer="front",scale=2.2)
n=s.vo("n00","Здесь всегда лужа.")
s.w(n,"pose",0.3,who="bld",pose="point",dur=2.0); s.w(n,"emote",0.3,who="eng",emotion="smug",dur=2.0)
n=s.vo("n01","Строитель решает вопрос щебнем.")
s.w(n,"spawn",0.3,id="gp",prop="gravel_pile",x=760,y=GY,layer="front"); s.w(n,"remove",0.3,id="pd")
s.done()
s=S("story_24_s02","field",(150,"right"),(400,"right")); CAMR(s); SP(s,"gp","gravel_pile",760,GY,layer="front")
n=s.vo("n02","Идёт дождь.")
s.w(n,"spawn",0.2,id="rn",prop="rain",x=0,y=0,layer="front")
n=s.vo("n03","Лужа переезжает на метр левее.")
s.w(n,"spawn",0.5,id="pd",prop="puddle",x=560,y=GY+14,layer="front",scale=2.2); s.w(n,"emote",0.3,who="bld",emotion="surprised",dur=2.0)
s.done()
s=S("story_24_s03","field",(150,"right"),(400,"right")); CAMR(s); SP(s,"gp","gravel_pile",760,GY,layer="front"); SP(s,"pd","puddle",300,GY+14,layer="front",scale=2.2); SP(s,"rn","rain",0,0,layer="front")
n=s.vo("n04","Ещё щебень. Ещё лужа. Теперь она под ногами у Инженера.")
s.w(n,"pose",0.3,who="eng",pose="facepalm",dur=3.0)
n=s.vo("n05","Вода всегда знает, где ниже. А вы это знали?")
s.w(n,"emote",0.2,who="bld",emotion="surprised",dur=3.0)
s.done(2.0)
FIN(24)
# ===== №25 Место для дома
s=S("story_25_s01","office",(250,"right"),(-300,"right")); CAMR(s); SP(s,"dk","desk19",760,GY); SP(s,"bp","bp_ok",720,GY-270); SP(s,"ct","cat_lie",740,GY-270)
n=s.vo("n00","Инженер выбирает место для дома.")
s.w(n,"pose",0.3,who="eng",pose="point",dur=2.0)
n=s.vo("n01","Но на плане лежит кот.")
s.w(n,"emote",0.3,who="eng",emotion="surprised",dur=2.5)
s.done()
s=S("story_25_s02","field",(150,"right"),(400,"right")); CAMR(s); SP(s,"m1","mark_x",640,GY,layer="back"); SP(s,"ct","cat_lie",920,GY)
n=s.vo("n02","Колышки ставят в другом месте. Кот переезжает.")
s.w(n,"move",0.4,id="ct",x=640,dur=0.6,ease="inOut"); s.w(n,"spawn",2.0,id="m2",prop="mark_x",x=900,y=GY,layer="back"); s.w(n,"move",2.6,id="ct",x=900,dur=0.6,ease="inOut")
n=s.vo("n03","Ещё раз. И ещё.")
s.w(n,"spawn",0.2,id="m3",prop="mark_x",x=700,y=GY,layer="back"); s.w(n,"move",0.8,id="ct",x=700,dur=0.6,ease="inOut")
s.w(n,"pose",0.3,who="eng",pose="facepalm",dur=2.0)
s.done()
s=S("story_25_s03","field",(150,"right"),(400,"right")); CAMR(s); SP(s,"hs","frame19",760,GY); SP(s,"ct","cat_lie",760,GY-474)
n=s.vo("n04","Дом построили прямо вокруг кота.")
s.w(n,"pose",0.3,who="eng",pose="cheer",dur=2.5); s.w(n,"pose",0.3,who="bld",pose="cheer",dur=2.5)
n=s.vo("n05","А вы бы стали его будить?")
s.w(n,"emote",0.2,who="eng",emotion="happy",dur=3.0); s.w(n,"emote",0.2,who="bld",emotion="happy",dur=3.0)
s.done(2.0)
FIN(25)

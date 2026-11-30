import os,json
exec(open('s5scenes.py').read().split("CX=440")[0])
GY=1250
LANG={"bk_t":"СНиП","fd_t":"КОРМ","zz":"Z z z","bs_t":"ЧЕРТЁЖ","bs_bad":"Ошибка в расчёте","bs_ok":"Исправлено"}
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
def ROOM(s,cam=True,cat="cat17",cx=800,cy=GY-270):
    CAMR(s); SP(s,"dk","desk19",700,GY); SP(s,"sh","shelf21",880,760)
    if cam: SP(s,"cm","cam21",1010,760)
    if cat: SP(s,"ct",cat,cx,cy)
def NIGHT(s,t=0): SP(s,"nt","dark21",0,0,layer="front",t=t)
# 1
s=S("story_21_s01"); ROOM(s,cam=False); SP(s,"bp","bp_bad",640,GY-270)
n=s.vo("n00","Кот находит ошибки в чертежах. Но откуда он всё знает?")
s.w(n,"pose",0.3,who="eng",pose="think",dur=3.0); s.w(n,"pose",0.3,who="bld",pose="shrug",dur=3.0)
n=s.vo("n01","Инженер решает проверить. Ночью. Без свидетелей.")
s.w(n,"emote",0.2,who="eng",emotion="smug",dur=2.5); s.w(n,"pose",0.4,who="eng",pose="point",dur=2.0)
s.done()
# 2
s=S("story_21_s02"); ROOM(s,cam=False); SP(s,"bp","bp_bad",640,GY-270)
n=s.vo("n02","Кота оставляют в офисе одного. На полку ставят камеру.")
s.w(n,"give",0.1,who="eng",id="cmh",prop="cam21"); s.w(n,"stow",1.8,id="cmh"); s.w(n,"spawn",1.8,id="cm",prop="cam21",x=1010,y=760,layer="back")
s.w(n,"walk",0.0,who="eng",x=800,y=0,dur=1.6,face="right") if False else None
n=s.vo("n03","Свет гаснет. Дверь закрывается.")
s.w(n,"walk",0.2,who="eng",x=-260,y=0,dur=1.8,face="left"); s.w(n,"walk",0.2,who="bld",x=-260,y=0,dur=2.1,face="left"); s.w(n,"spawn",1.2,id="nt",prop="dark21",x=0,y=0,layer="front")
s.done()
# 3  [CCTV]
s=S("story_21_s03",(-300,"right"),(-300,"right")); ROOM(s); NIGHT(s); SP(s,"bp","bp_bad",640,GY-270)
n=s.vo("n04","03:12. Кот запрыгивает на полку.")
s.w(n,"move",0.3,id="ct",x=880,y=760,dur=0.8,ease="inOut")
n=s.vo("n05","И достаёт самую тяжёлую книгу.")
s.w(n,"spawn",0.2,id="bk",prop="book21",x=870,y=760,layer="front"); s.w(n,"move",1.3,id="bk",x=740,y=GY-270,dur=1.0,ease="in"); s.w(n,"move",2.0,id="ct",x=760,y=GY-270,dur=0.8,ease="inOut")
s.done()
# 4  [CCTV]
s=S("story_21_s04",(-300,"right"),(-300,"right")); ROOM(s,cx=790); NIGHT(s); SP(s,"bp","bp_bad",640,GY-270); SP(s,"bo","bko1",730,GY-270,layer="front")
n=s.vo("n06","Кот открывает её и читает.")
s.w(n,"remove",1.4,id="bo"); s.w(n,"spawn",1.4,id="bo2",prop="bko2",x=730,y=GY-270,layer="front")
n=s.vo("n07","Страница за страницей. Без единого «мяу».")
s.w(n,"remove",0.6,id="bo2"); s.w(n,"spawn",0.6,id="bo3",prop="bko1",x=730,y=GY-270,layer="front"); s.w(n,"remove",1.9,id="bo3"); s.w(n,"spawn",1.9,id="bo4",prop="bko2",x=730,y=GY-270,layer="front")
s.done()
# 5  [CCTV]
s=S("story_21_s05",(-300,"right"),(-300,"right")); ROOM(s,cx=730); NIGHT(s); SP(s,"gw","glow21",610,GY-400,layer="front")
n=s.vo("n08","Потом он садится за компьютер.")
s.w(n,"move",0.2,id="ct",x=780,y=GY-292,dur=0.8,ease="inOut")
n=s.vo("n09","Находит вчерашний чертёж и исправляет ошибку.")
s.w(n,"inset",0.2,id="s1",prop="bpscr_bad",x=700,y=470,scale=0.62,dur=2.4); s.w(n,"inset",2.7,id="s2",prop="bpscr_ok",x=700,y=470,scale=0.62,dur=2.2)
s.done()
# 6  [CCTV]
s=S("story_21_s06",(-300,"right"),(-300,"right")); ROOM(s,cx=780,cy=GY-292); NIGHT(s)
n=s.vo("n10","Работа сделана. Кот идёт на полку.")
s.w(n,"move",0.3,id="ct",x=880,y=760,dur=0.9,ease="inOut")
n=s.vo("n11","И засыпает среди книг.")
s.w(n,"remove",0.3,id="ct"); s.w(n,"spawn",0.3,id="cl",prop="cat_lie",x=880,y=760,layer="back")
for i in range(3): s.w(n,"spawn",0.8+0.9*i,id=f"z{i}",prop="zz21",x=850+i*14,y=680,layer="front"); s.w(n,"move",0.8+0.9*i,id=f"z{i}",y=580,dur=1.2); s.w(n,"remove",0.8+0.9*i+1.2,id=f"z{i}")
s.done()
# 7  день
s=S("story_21_s07",(150,"right"),(400,"right")); CAMR(s); SP(s,"dk","desk19",700,GY); SP(s,"sh","shelf21",880,760); SP(s,"cm","cam21",1010,760); SP(s,"cl","cat_lie",880,760); SP(s,"bp","bp_ok",640,GY-270)
n=s.vo("n12","Утром Инженер и Строитель смотрят запись.")
s.w(n,"pose",0.3,who="eng",pose="think",dur=2.2); s.w(n,"emote",0.3,who="bld",emotion="surprised",dur=2.5)
n=s.vo("n13","Строитель идёт за кормом. Инженер — за книгами.")
s.w(n,"walk",0.2,who="bld",x=-260,y=0,dur=2.0,face="left"); s.w(n,"walk",0.2,who="eng",x=-260,y=0,dur=2.2,face="left")
s.w(n,"walk",2.6,who="bld",x=400,y=0,dur=2.4,face="right"); s.w(n,"walk",2.6,who="eng",x=150,y=0,dur=2.2,face="right")
s.w(n,"give",5.1,who="bld",id="fd",prop="food21"); s.w(n,"give",5.1,who="eng",id="b2",prop="books2")
s.done()
# 8
s=S("story_21_s08",(150,"right"),(400,"right")); CAMR(s); SP(s,"dk","desk19",700,GY); SP(s,"sh","shelf21",880,760); SP(s,"cm","cam21",1010,760); SP(s,"bp","bp_ok",640,GY-270); SP(s,"ct","cat_hat",800,GY-270)
s.t0(0,"give",who="bld",id="fd",prop="food21"); s.t0(0,"give",who="eng",id="b2",prop="books2")
n=s.vo("n14","Так у нас появился главный инспектор.")
s.w(n,"pose",0.3,who="eng",pose="cheer",dur=2.5); s.w(n,"pose",0.3,who="bld",pose="cheer",dur=2.5)
n=s.vo("n15","Какую книгу вы бы подарили коту? Пишите в комментариях!")
s.w(n,"emote",0.2,who="eng",emotion="happy",dur=4.0); s.w(n,"emote",0.2,who="bld",emotion="happy",dur=4.0)
s.done(1.2)
json.dump({"lang":"ru","cps":15,"lines":LANG},open(D+'lang/story_21.ru.json','w'),ensure_ascii=False,indent=2); print('ok',len(LANG))

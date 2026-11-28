
# Сюжет №15 «Лестница» — геометрия (мировые координаты, земля y=1250)
GY=1250
HC=1160; HB=840; H=520; PHW=340            # холм: центр, полуоснование, высота, полуплато
PX0=HC-PHW; PX1=HC+PHW; PY=GY-H            # плато x 820..1500, верх y=730
FL=HC-HB; FR=HC+HB                         # подножия 320 / 2000
SLOPE=H/(PX0-FL)                           # крутизна склона (≈1.04)
LW=120                                     # ширина площадки
def surf_left(x):  return GY-(x-FL)*SLOPE
def surf_right(x): return PY+(x-PX1)*SLOPE
def stair_spec(spec):
    """spec — строка из 's' (ступень) и 'L' (площадка); возвращает (x0, rise, run, [(xc,y,kind)…])"""
    ns=spec.count('s'); nl=spec.count('L')
    rise=H/ns
    run=(PX0-FL)/ns if spec=='ssss' else (70 if ns==10 else 84)
    x0=PX0-(ns*run+nl*LW)
    way=[]; x=x0; h=0
    for t in spec:
        if t=='s': h+=rise; way.append((x+run/2,GY-h,'s')); x+=run
        else: way.append((x+LW/2,GY-h,'L')); x+=LW
    return x0,rise,run,way
SPECS={'A':'ssss','B':'s'*8,'C1':'ssssLssss','C2':'ssLssLssss','C3':'ssLssLssLss','D':'ssLssLssLssLss'}
# ── фуникулёр (правый склон) ──
TK=SLOPE                                   # крутизна рельсов = склон
XU=1640; YU=PY+125                         # верхняя остановка: начало координат кабины (пол на PY)
FLOOR=125                                  # пол кабины над рельсом
XL=XU+(GY-YU)/TK                           # нижняя остановка (кабина на земле y=GY)
def track_y(x): return YU+TK*(x-XU)
LOWDECK=GY-FLOOR                           # пол нижней станции (1125)

from core import *
from sports import sports,upgrades
from entry import gate,plaza,security_perimeter
from trees import *
ROADS='10  天府四街  |  道路与街具'
URBAN='11  城市参照  |  周边体量'
SITE='07  校内  |  道路与庭院'
def paving_plan():
    with part('院落  ·  绿地与校内道路',SITE):
        box(grass,0,0,-.64,4000,4000,.74)
        box(concrete,-30,65,-.302,402,243,.49)
        prism(asphalt,[(-138,-.95),(-164.74,36),(-164.74,165.98),(77.2,165.98),(105.22,13.44),(94,-.98)],-.32,-.025)
        prism(paving,[(-94,3),(-94,156),(71,156),(97,11),(92,3)],-.3,-.012)
        box(grass,0,98,-.018,57,16,.082)
        box(paving,0,97,.024,69,5.92,.03)
        box(paving,-31,100,-.021,16.92,115,.049)
        box(paving,26.77,99,-.021,8.9,33.5,.054)
        for x in [25.87,-27.24]:
            box(grass,x,61,.01,3.32,36,.036)
            frame(stone,x,61,.08,3.37,36,.15,.18)
        for x,y,w,d in [(-35,33,4,60),(-50,1,40,3),(-32,135,9.54,43),(76,127,4,55),(56.2,2,73.2,4.31)]:
            box(grass,x,y,-.019,w,d,.063)
        for y in [27.23,62]:
            box(paving,62,y,-.001,28,18,.035)
            for s in [-1,1]:
                box(grass,62,y+s*5.76,.014,27,4.08,.041)
                frame(stone,62,y+s*5.76,.157,27.03,4.12,.29,.26)
            box(warm,62,y,.032,27,3.73,.021)
            disk(warm,61.3,y,.052,5.18)
            circle(edge,61.3,y,.062,5.2,.267)
            circle(stone,61.3,y,.065,4.43,.147)
            disk(grass,61.3,y,.075,3.37)
            line(C,[(61.3+3.35*cos(t*tau/64),y+3.35*sin(t*tau/64)) for t in range(64)],.22,.31,.32,True)
        for x in row(9,72,20):
            frame(stone,x,97,.025,5.42,5.41,.038,.11)
        box(asphalt,-38.76,106.78,-.009,5.94,101,.019)
        for y in row(24,99,106.83):box(ivory,-38.83,y,.005,.096,1.62,.015)
        for x in [73.5,-94.31]:
            for y in row(7,20,141):
                box(ivory,x,y,.008,4.4,.08,.015)
def grounds():
    paving_plan();sports();upgrades();gate();plaza();security_perimeter()
    print('planting',flush=True);create_assets();forecourt();gardens()
    if 'test' not in sys.argv:
        from city import surroundings,street_trees,west_context
        surroundings();street_trees();west_context()
    small_plants();west_yard();release_assets()

def west_yard():
    from city import vehicle,carp
    with part('西院  ·  西街小径与庭院树池',SITE):
        # axial pedestrian route aligned to the southern forecourt
        box(warm,22,97,.044,115.2,3.9,.021)
        for s in [-1,1]:box(edge,22,97+s*1.97,.059,115.3,.157,.032)
        for x in [-16.13,71.46]:
            box(stone,x,97.02,.07,6.9,6.9,.13)
            frame(edge,x,97,.15,6.28,6.28,.031,.171)
            disk(grass,x,97.02,.158,2.08)
            line(C,[(x+2.1*cos(t*tau/36),97+2.1*sin(t*tau/36)) for t in range(36)],.36,.28,.51,True)
        for y,w in [(103.15,14.81),(90.42,13.57)]:
            box(grass,67.01,y,.07,w,4.56,.21)
            frame(stone,67.01,y,.181,w+.26,4.66,.23,.21)
        for x,y,wd,d in [(80.33,114.32,4.82,14.65),(80,75.62,4.41,12.91),
                         (88.67,34.56,7.23,26.88),(75.68,134.5,2.41,6.82)]:
            box(grass,x,y,.03,wd,d,.14)
            frame(concrete,x,y,.129,wd+.2,d+.2,.19,.21)
        for x in [80.78,84.33]:
            box(C,x,98.2,1.79,.47,.47,3.58)
            box(C2,x,98.2,3.55,.72,.72,.26)
        box(B,83.65,91.1,1.83,4.43,5.06,3.66)
        box(C,83.65,91.1,3.66,4.77,5.45,.32)
        box(felt,83.65,91.1,3.89,4.39,5.15,.13)
        box(blue,83.7,93.71,1.81,3.55,.181,1.54)
        box(blue,85.9,91.1,1.8,.12,4.13,1.51)
        for y in [28.61,53,83.44,122.02]:
            for j in range(4):box(ivory,104.32-.181*y-6,y+j*2.83,.036,5.12,.099,.017)
        for y in row(11,15,96.2):
            with at(95.41-(y-90)*.18,y,.18):box(ivory,0,0,.063,3.33,.56,.023)
    for y in [30.03,32.86,54.38,84.88,123.33,129.03]:
        vehicle(104.32-.181*y-6.34,y,pi+.18,pick(carp))
    for y in [91.97,103.1]:
        for x in [53.3,61.3,68.3,73.1]:tree(x,y,rf(.78,1.11))
    for y in row(7,37,32):tree(92,y,rf(.72,.91))
    for y in [111.5,118.5]:tree(80,y,.76)
    for x in [-16.13,71.46]:shrub(x,97.02,.22,3.47,1.68,0)

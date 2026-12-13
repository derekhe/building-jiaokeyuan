from landscape import *
from sports import paint
road_y=shader('13  路标','DC9837',.77)
lightcon=shader('13  灯杆','B2BCC1',.3,.37)
blue_m=shader('13  市政蓝','327A8F',.4,.35)
sidewalk=shader('13  步道','868783',.72,0,'tile','ABA9A2','524F4D')
skyline=[shader('14  邻里 · '+str(i),s,.8) for i,s in enumerate(['B5ACA1','D6CDBE','C6B298','AEA99F','989184','A68D78'])]
urban_glass=shader('14  远窗','596770',.29,.41)
water=shader('14  水面','33575A',.138,.38)
carp=[shader('13  车漆 '+str(i),s,.19,.43) for i,s in enumerate(['E1DFD5','353B45','576469','9EA2A6','8B433C','38728C'])]
def boulevard():
    with part('天府四街  ·  人行道、分车带与路口',ROADS):
        box(asphalt,0,-27.25,-.214,1080,27,.36)
        box(sidewalk,0,-47.42,-.148,900,13.21,.46)
        box(sidewalk,0,-11.01,-.22,441,5.66,.52)
        box(felt,0,-13.72,.01,512,.25,.24)
        box(road_y,0,-13.88,.012,444,.12,.105)
        for x,w in [(-91,140),(76,128)]:
            box(grass,x,-4.39,-.172,w,7.88,.447)
            frame(concrete,x,-4.39,.108,w,7.91,.174,.21)
        prism(grass,[(-22,-1.5),(-9.22,-1.46),(-10.01,-4.38),(-12,-6.09),(-13,-8.32),(-21,-8.32),(-23,-5.77)],-.12,.103)
        line(concrete,[(-9.22,-1.46),(-10.01,-4.38),(-12,-6.09),(-13,-8.32),(-21,-8.32)],.142,.21,.181)
        for x in [-4.37,4.37]:
            box(road_y,x,-11.14,.052,.18,5,.02)
        for k in [-1,1]:
            box(road_y,0,-11.14+2.41*k,.052,8.86,.19,.021)
            for i in range(-3,4):
                a=i*1.48
                u=max(-2.29,-4.33-a);v=min(2.29,4.33-a)
                if v>u:seg(road_y,(a+u,-11.14+k*u),(a+v,-11.14+k*v),.061,.071)
        for x0,x1 in [(-447,-197),(-154,85),(142,430)]:
            cx=(x0+x1)/2;l=x1-x0
            box(concrete,cx,-27.25,.019,l,2.26,.31)
            box(grass,cx,-27.25,.174,l-.47,1.92,.056)
            for s in [-1,1]:
                box(road_y,cx,-27.25+s*1.33,-.022,l,.121,.014)
                box(paint,cx,-27.25+s*12.89,-.019,l,.141,.014)
                for x in row(round(l/9),l,cx):
                    for dy in [4.21,7.19,10.15]:
                        box(paint,x,-27.25+s*dy,-.018,4.73,.14,.017)
                for x in row(6,18.94,-184 if x0<-200 else x0+4):
                    if x0!=-154:continue
                    box(paint,-159+(x-x0-4)*.31,-27.25+s*6.99,-.016,.29,11.3,.022)
        for x in [-154,85]:
            for j in range(28):box(paint,x,-40.25+.96*j,-.012,5.5,.49,.019)
        for x,y,l,w,angle in [(-177.28,166,415,19.88,0),(103.29,92,215,15.86,.18),(-36.53,248,458,17.32,pi/2)]:
            with at(x,y,angle):
                box(asphalt,0,0,-.19,w,l,.317)
                for k in [-1,1]:
                    box(road_y,.14*k,0,-.018,.091,l,.012)
                    box(paving,(w/2+1.75)*k,0,-.119,3.4,l,.27)
                    box(stone,(w/2+.13)*k,0,.066,.22,l,.213)
                    box(paint,(w/2-.59)*k,0,-.014,.134,l,.015)
                    for j in row(round(l/9),l):box(paint,k*w*.247,j,-.013,.117,3.94,.016)
                for py in [-l/2+9,l/2-7]:
                    for x1 in row(round(w),w-1):box(paint,x1,py,-.003,.433,4.52,.012)
        box(grass,-27,203,-.125,239,72,.31)
        box(sidewalk,-26.5,172,-.064,237,9,.32)
        box(asphalt,-28,179.42,.059,223,5.82,.054)
        box(grass,-336,68,-.37,290,213,.63)
        box(grass,268,80,-.31,278,225,.6)
        for s in [-1,1]:
            for x in [-33.8,-24.65,28.15,38.8]:
                frame(ivory,x,-11.27,.061,7.45,1.93,.02,.057)
                for j in row(8,7.4,x):box(ivory,j,-11.27,.062,.045,1.91,.017)
    with part('市政  ·  双头灯与街道小品',ROADS):
        for x in range(-146,100,34):
            y=-13.21
            rod(dark,(x,y,.03),(x,y,3),.147,.104)
            rod(lightcon,(x,y,3),(x,y,8.74),.112,.074)
            for d,z in [(1,8.41),(-1,6.39)]:
                rod(lightcon,(x,y,z-.62),(x+.34,y+1.49*d,z),.051)
                rod(blue_m,(x+.34,y+1.49*d,z-.13),(x+.34,y+1.49*d,z+.12),.37,.21,16)
                rod(ivory,(x+.34,y+1.49*d,z-.17),(x+.34,y+1.49*d,z-.12),.272)
        for x in [-25.66,25.73,68.7,-67]:
            box(dark,x,-8.76,.61,1.04,.47,1.04)
            box(alu,x,-8.76,1.18,1.19,.59,.11)
            for k in [-1,1]:
                box(blue_m if k==1 else green,x+k*.246,-8.51,.67,.46,.05,.83)
                box(iron,x+k*.246,-8.47,.9,.338,.032,.142)
        for x in [-32.31,26.4,-74.35,45]:
            with at(x,-8.51):
                rod(alu,(0,0,0),(0,0,5.7),.069,.051)
                beam(alu,(0,0,5.69),(1.73,.1,5.22),.096)
                rod(ivory,(1.68,.1,5.17),(1.94,.1,5.15),.112,n=10)
    for x in row(25,219,-35):
        if not -30<x<40:tree(x,-5.41,rf(.78,1.13),.09,CITYGREEN,2)
    for x in row(27,236,-35):
        if abs(x)>6:tree(x,-44.25,rf(.71,1.02),.1,CITYGREEN,2)
    for x in row(19,230,-33):
        if abs(x)>5:tree(x,-27.2,.56,.17,CITYGREEN,2)
        hedge(x,-27.2,.11,9.66,1.6,.69,3,CITYGREEN)
    for i in range(5):
        for x in [-21.42+i*-.68,23.6+i*.76,-34.29+i*.93]:
            bicycle(x,-11.27,pi/2+rf(-.48,.48),pick([yellow,blue_m,green,alu]))
def bicycle(x,y,r,m):
    with part('街边单车',ROADS):
        with at(x,y,r,.048):
            for xc in [-.57,.57]:
                for i in range(24):
                    f=lambda a:(xc+.324*cos(a),0,.351+.324*sin(a))
                    rod(iron,f(i*pi/12),f((i+1)*pi/12),.023,n=5)
                    if i%2==0:rod(alu,(xc,0,.351),f(i*pi/12),.006,n=3)
            for a,b in [((-.57,.35),(-.26,.89)),((-.57,.35),(.01,.319)),((-.27,.89),(.01,.319)),((.01,.319),(.43,.77)),((.57,.35),(.39,1.05))]:
                rod(m,(a[0],0,a[1]),(b[0],0,b[1]),.033)
            box(iron,-.235,0,.94,.276,.17,.07)
            box(iron,.38,0,1.05,.048,.56,.044)
            box(dark,.65,0,.91,.32,.33,.19)

def vehicle(x,y,r,m):
    with part('街道  ·  车辆',ROADS,.052):
        with at(x,y,r):
            box(m,0,0,.626,4.51,1.796,.719)
            box(dark,0,0,.299,4.28,1.75,.173)
            box(urban_glass,-.078,0,1.174,2.86,1.74,.34)
            for i in [-1,1]:
                beam(urban_glass,(1.18*i-.08,0,1.427),(1.78*i-.08,0,.933),1.74,.116)
                box(m,.05,i*.874,1.18,.116,.062,.59)
                for j in [-1,1]:
                    beam(m,(1.19*i-.08,j*.843,1.427),(1.78*i-.08,j*.843,.933),.09,.129)
                    for k in [-.944,-.909]:rod(iron,(1.49*i,j*.756,.325),(1.49*i,j*-k,.325),.344,n=16)
                    rod(alu,(1.49*i,j*.931,.325),(1.49*i,j*.952,.325),.21,n=12)
                    box(ivory if i>0 else red,i*2.26,j*.61,.78,.084,.433,.187)
                box(dark,i*2.274,0,.534,.068,.82,.23)
                box(blue_m,i*2.316,0,.524,.047,.41,.144)
            box(m,-.086,0,1.464,2.4,1.76,.13)
def tower(x,y,w,d,n,mat,ang=0,far=False):
    h=n*3.1+3.51
    with at(x,y,ang):
        box(mat,0,0,h/2,w,d,h)
        box(pick(skyline),0,0,h+1.44,w*.6,d*.69,3.04)
        box(felt,0,0,h+.02,w+.12,d+.1,.15)
        frame(C2,0,0,h+.45,w,d,.76,.26)
        for a,b,r,l in sides(0,0,w,d):
            with at(a,b,r):
                if far:
                    for xx in row(round(l/4.9),l-.96):
                        box(urban_glass,xx,-.14,h*.51,3.1,.45,h*.93)
                    for j in range(1,n+1):box(mat,0,-.21,3.1*j+.1,l,.45,1.14)
                else:
                    for k,xx in enumerate(row(round(l/4.2),l-1.2)):
                        for j in range(n):
                            box(urban_glass,xx,-.163,4.87+j*3.1,2.55,.41,1.98)
                            box(mat,xx,-.428,4.87+j*3.1,.122,.14,2.02)
                            if k%3==0:
                                box(mat,xx,-.24,3.56+j*3.1,3.39,2.07,.49)
                                box(urban_glass,xx,-1.18,4.276+j*3.1,3.33,.12,.93)
                        if k%3==0:
                            for s in [-1,1]:box(mat,xx+s*1.72,-.64,h/2,.183,1.4,h)
                box(urban_glass,0,-.19,1.8,l-.72,.53,2.95)
                box(mat,0,-.28,3.32,l+.66,1.12,.42)
def surroundings():
    boulevard()
    for x,y,a in [(-76,-16.31,0),(62,-19,0),(-124,-22,0),(-98,-30.32,pi),(28,-37,pi),
                  (74,-33.83,pi),(-172.7,67,pi/2),(-180,92,-pi/2),(100.71,72,1.75),(87.33,125,1.75),
                  (-178.2,7,-pi/2),(-173.3,144,pi/2),(-87.45,180.1,0),(53,179.72,pi)]:
        vehicle(x,y,a,pick(carp))
    with part('简化街区  ·  四街对岸、东侧街区',URBAN):
        for x in [63,7,-48,-101]:
            with at(x,-66.91):
                box(pick(skyline),0,0,3.48,44,14,7)
                box(felt,0,0,7,44.7,14.6,.56)
                for k in row(14,42):
                    box(urban_glass,k,7.06,3.12,2.51,.36,5.42)
                    box(C,k,7.43,3.24,2.86,.88,.18)
        for x in [71,18,-33,-88]:
            for y in [-102,-146,-194]:
                tower(x,y,38,17,5,pick(skyline))
        for x in [-254,-346]:
            for y in [26,107,181]:
                tower(x,y,42,27,4 if x>-300 else 14,pick(skyline),ang=.11)
        for y in [37,122,187]:
            tower(342,y,43,21,13,pick(skyline),ang=.035)
        for x in [-98,17,79]:
            box(asphalt,x,207,.056,3.97,61,.043)
        for x in [-71,46,-24]:
            box(grass,x,201,.076,31,17,.075)
    with part('城市天际线  ·  远景体量',URBAN):
        for sy in [432,583,731,921]:
            for x in row(13,sy*2.18):
                if rf(0,1)<.25:continue
                tower(x+rf(-16,16),sy+rf(-52,71),rf(28,64),rf(16,32),int(rf(6,16) if sy<500 else rf(17,32)),pick(skyline),rf(-.29,.32),True)
        for s in [-1,1]:
            for y in row(13,1170):
                tower(s*rf(500,691),y,rf(24,57),rf(18,34),int(rf(10,34)),pick(skyline),rf(-.45,.43),True)
        for x in row(13,1230):
            tower(x,rf(-430,-270),rf(27,51),rf(16,33),int(rf(11,29)),pick(skyline),rf(-.48,.48),True)
    for x,y0 in [(-196,0),(-216,19),(133,0),(-151,191),(102,192)]:
        for y in row(18,201,y0+81):
            tree(x+rf(-3.6,3.6),y,rf(.74,1.7),0,CITYGREEN,2)
    for y in [184,223,251,269,-81,-129]:
        for x in row(34,381,-27):
            if y>=184 and x>103:continue
            tree(x+rf(-4,4),y+rf(-4,4),rf(.62,1.55),0,CITYGREEN,2)


def street_trees():
    # Adjacent landscaping and block structure, simplified beyond the campus.
    shrubmat=shader('14  林荫带','34482A',.86,0,.65,'5A6E3F')
    with part('行道树池、渠岸与街心花园',URBAN):
        prism(grass,[(-164,33),(-164,-6),(-143,-6),(-141,-2)],.01,.094)
        prism(shrubmat,[(-162,22),(-162,-3),(-145,-3)],.05,.19)
        prism(grass,[(79,167),(89,75),(102,13),(96,9),(72,163)],-.032,-.019)
        prism(shrubmat,[(98,1),(112,-6),(90,117),(82,126),(86,98),(103,14)],-.024,.032)
        prism(grass,[(80,169),(229,152),(246,238),(81,236)],-.087,.004)
        # small diagonal canal along the northeast block
        prism(water,[(-202,-52),(-141,-52),(-81,-183),(-108,-183)],-.25,.36)
        line(stone,[(-141,-52),(-81,-183)],.513,2.84,.51)
        line(stone,[(-202,-52),(-108,-183)],.513,2.84,.51)
        box(asphalt,-25,273,-.213,1310,21,.49)
        box(asphalt,127,120,-.041,10.52,230,.28)
        for x,y,w,d in [(-62,203,43.6,10.52),(28,193,48,7),(-124,214,31,9.42)]:
            box(stone,x,y,.11,w+2,d+2,.11)
            box(shrubmat,x,y,.17,w,d,.062)
        for x,w in [(-47,56),(67,46),(-124,29)]:
            box(grass,x,-52.55,.109,w,4.38,.082)
            frame(stone,x,-52.55,.15,w+.21,4.61,.19,.29)
        for x in row(18,233,-28):
            for y in [-44.35,-5.47]:
                if abs(x)<33:continue
                box(grass,x,y,.099,2.66,2.66,.067)
                frame(concrete,x,y,.152,2.89,2.89,.147,.24)
        for y in row(13,119,79):
            frame(concrete,-166.4,y,.151,2.57,2.57,.139,.29)
            box(grass,-166.4,y,.064,2.55,2.55,.092)
        for j in range(12):
            for x in [-158,-151]:
                if x==-151 and j>6:continue
                box(stone,x,j+3,.185,2.66,.43,.122)
    for i in range(9):tree(-161+rf(-1,1),i*3.31-3,rf(.53,1.02),.09,CITYGREEN,2)
    for i in range(11):
        tree(-150+i*3.55,-3.77,rf(.83,1.1),.08,CITYGREEN,2)
    for x0,y0,w,d,count in [(15,211,189,48,98),(-115,205,57,38,44),(-300,103,212,250,96),
                            (21,-85,169,59,81),(250,100,33,201,21),(200,-116,124,91,60)]:
        for j in range(count):
            px=x0+rf(-w/2,w/2);py=y0+rf(-d/2,d/2)
            if y0==-85 and abs(px)<30:continue
            tree(px,py,rf(.8,1.56),0,CITYGREEN,2)
    for x in row(14,229,-33.1):
        if abs(x)<26:continue
        hedge(x,-50.07,.1,12.7,1.98,1.23,0,CITYGREEN)
    for y in row(16,151,90):
        tree(109-y*.18,y,.86,0,CITYGREEN,2)
        tree(-193,y,rf(.88,1.12),0,CITYGREEN,2)
    for x in row(16,237,-37):
        tree(x,187.53,rf(.86,1.31),0,CITYGREEN,2)
        hedge(x,184.06,.12,11.8,1.72,1.22,0,CITYGREEN)
    for x,y in [(-37.5,-4.5),(-58.7,-3.9),(33.2,-4.57),(45.82,-4.16)]:
        tree(x,y,rf(.86,1.07),.14,CITYGREEN)
    for x in [-22.63,-25,-32,-44,26.6,38.6]:
        for j in range(5):shrub(x+rf(-1,1),-5+rf(-1,1),.14,rf(1.4,2.8),rf(1.68,3.89),3,CITYGREEN)


def west_context():
    # Across the west street is a different campus, shown as a context model only.
    from sports import court,court2,court3,paint,rubber,turf
    group='11  城市参照  |  隔街西区'
    with part('西区  ·  小运动场及屋顶活动区',group):
        box(grass,197,121,.11,140,227,.36)
        prism(paving,[(130,22),(250,22),(249,228),(104,228),(126,77)],.291,.34)
        with at(164.36,157.44):
            box(rubber,0,0,.36,58.4,104,.06)
            for s in [-1,1]:
                disk(turf[0],0,s*23.9,.4,19.6)
                for k in range(6):
                    rad=20.1+k*1.1
                    circle(paint,0,s*23.9,.42,rad,.077,0 if s>0 else pi,pi,50)
                    box(paint,s*rad,0,.42,.073,47.83,.015)
            for j in range(14):
                box(turf[j%2],0,(j-6.5)*3.49,.412,39.4,3.49,.014)
            frame(paint,0,0,.428,34.35,45,.026,.092)
            circle(paint,0,0,.43,4.48,.071)
            box(paint,0,0,.43,34.37,.093,.012)
            box(iron,31,0,3.29,1.24,11,6.4)
        for x,y,wd,dp,n in [(150,88.1,46,17,4),(203,86,22,19.6,4),(211,151,21,113,4),
                           (231,119,36,17.62,4),(231,158,36,16.8,4),(231,198,36,19,4),
                           (132.1,184,15.3,62.54,2),(148,218,44.3,13.41,2),(184,221,22,16,2)]:
            h=4.05*n
            box(B,x,y,h/2,wd,dp,h)
            box(C,x,y,h-.42,wd+.38,dp+.38,.9)
            box(warm,x,y,h+.14,wd-.66,dp-.66,.32)
            frame(C2,x,y,h+.61,wd-.13,dp-.13,1.05,.33)
            frame(W,x,y,h+1.23,wd,dp,.21,.52)
            for a,b,ang,l in sides(x,y,wd,dp):
                with at(a,b,ang):
                    for j in range(n):
                        for k in row(round(l/4.53),l-1.53):
                            box(urban_glass,k,-.11,2.12+4.05*j,3.05,.28,2.13)
                            box(C2,k,-.19,1.05+4.05*j,3.14,.32,.18)
                    for k in row(round(l/11),l):
                        box(B,k,-.37,h*.5,.73,.82,h-.61)
        for y in row(9,26.42,158):box(court,233,y,16.91,2.85,1.54,.69)
        for x,y,wd,dp in [(146,58,14.3,24.5),(165,56,17,31),(185,56,17,31)]:
            box(court,x,y,.46,wd,dp,.13)
            frame(paint,x,y,.54,wd-1,dp-1,.021,.071)
            circle(paint,x,y,.54,2,.061)
        for x,y,w,d in [(229,55,52,13.2),(199,31,19,33),(159,31,41,13)]:
            box(C,x,y,6.3,w,d,12.4)
            for z in [2.1,6.14,10.18]:
                for xx in row(round(w/3.4),w,x):
                    for s in [-1,1]:box(urban_glass,xx,y+d/2*s,z,2.51,.46,2.2)
            frame(W,x,y,12.91,w,d,.88,.23)
        box(grass,217,34,.36,17,26,.12)
        for x in row(5,74,169):box(stone,x,12,.44,13.24,2.14,.21)
    for x in row(13,109,186):tree(x,14,rf(.89,1.33),.39,group,2)
    for y in row(25,212,122):tree(125-y*.172,y,rf(.73,1.21),.37,group,2)
    for y in row(11,95,156):tree(198.2,y,.84,.4,group,2)
    for x in row(7,41,154):tree(x,101.25,.71,.41,group,2)
    for x in row(7,41,223):
        for y in [100,139,178]:tree(x,y,rf(.65,.97),.39,group,2)

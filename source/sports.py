from architecture import *
SPORT='05  东操场  |  田径与球场'
rubber=shader('10  PU 跑道','AC4236',.76,0,52,'C66350')
rubber2=shader('10  跑道缓冲带','A44C3C',.8,0,45,'BA5945')
court=shader('10  篮球场 蓝','367FA1',.71,0,25,'4A7E9D')
court2=shader('10  球场 绿','367965',.71,0,25,'4F9472')
court3=shader('10  硅PU 橙红','C66B52',.71,0,25,'DE8560')
turf=[shader('10  草皮浅','488045',.83,0,36,'70A343'),shader('10  草皮深','3B6C39',.83,0,36,'62934B')]
paint=shader('10  白色标线','EEE8D8',.79)
seat=[shader('10  座椅 '+str(i),s,.45) for i,s in enumerate(['2E6285','447D9D','F3C57F','DBE0D8'])]
def sports():
    with part('环形跑道  ·  分道、接力区与直道',SPORT):
        prism(rubber2,[(-142,3),(-88,3),(-88,66),(-96,66),(-96,159),(-104,163),(-161,163),(-162,36)],-.14,.043)
        with at(-130.03,95.4):
            a=36.85;r=25.28;lane=1.22
            box(rubber,0,0,.046,(r+6*lane)*2,2*a,.018)
            for s in [-1,1]:
                disk(rubber,0,s*a,.056,r+lane*6,128)
                disk(turf[1],0,s*a,.061,r,120)
            for k in range(7):
                rr=r+lane*k
                for s in [-1,1]:
                    seg(paint,(s*rr,-a),(s*rr,a),.072,.065)
                    circle(paint,0,s*a,.073,rr,.066,0 if s==1 else pi,pi,n=100)
                seg(paint,(rr,-a-17.72),(rr,-a),.074,.066)
                seg(paint,(rr,a),(rr,a+11.7),.074,.066)
                if k==6:continue
                for s in [-1,1]:
                    for j in range(2):
                        theta=(k*2*pi*lane+(.28 if k else 0))/rr+j*2.8+(pi if s<0 else 0)
                        seg(paint,(rr*cos(theta),s*a+rr*sin(theta)),((rr+lane)*cos(theta),s*a+(rr+lane)*sin(theta)),.079,.081)
                    for z in [0,1,2,3]:
                        t=(z+.45)*.844+(0 if s>0 else pi)
                        seg(yellow,(rr*cos(t),s*a+rr*sin(t)),((rr+.46)*cos(t),s*a+(rr+.46)*sin(t)),.078,.084)
                    for y in range(-30,36,10):
                        seg(paint,(s*rr,y),(s*(rr+.34),y),.078,.071)
            for y in [-a-17.72,-a,-a+2,a,a+11.7]:
                seg(paint,(r,y),(r+lane*6,y),.086,.086)
            for j in range(6):
                for x in [-1,1]:
                    for y in [-15,12,31]:
                        xc=x*(r+lane*(j+.5))
                        line(paint,[(xc-.24,y-x*.4),(xc,y+x*.32),(xc+.24,y-x*.4)],.083,.055)
            for x in [-1,1]:
                for t in [-1,1]:
                    circle(concrete,0,x*a,.062,r+lane*6+.15,.16,0 if x==1 else pi,pi,n=90)
            box(rubber2,0,-a-11,.062,r*1.88,21.86,.011)
            disk(rubber2,0,-a,.064,r,128)
            # End zones
            box(rubber2,0,a+9,.062,r*1.8,17.8,.011)
            disk(rubber2,0,a,.064,r,128)
            for s in [-1,1]:
                prism(concrete,[(-8,s*42),(10,s*42),(-3,s*53)],.069,.084)
                circle(paint,-2,s*48,.096,1.18,.092)
            for i in range(18):
                box(turf[i%2],0,(i-8.5)*4.12,.072,50.39,4.12,.023)
            h=.104;w=23.43;d=35.44
            line(paint,[(-w,-d),(w,-d),(w,d),(-w,d)],h,.115,close=True)
            seg(paint,(-w,0),(w,0),h,.11)
            circle(paint,0,0,h,6.12,.116);disk(paint,0,0,h+.012,.22)
            for s in [-1,1]:
                for a1,b1 in [(14.7,11.16),(7.16,4.45)]:
                    line(paint,[(-a1,s*d),(-a1,s*(d-b1)),(a1,s*(d-b1)),(a1,s*d)],h,.11)
                disk(paint,0,s*(d-7.4),h+.01,.18)
                circle(paint,0,s*(d-7.4),h,5.68,.13,(-pi/2*s)-.842,1.684,40)
                for t in [-1,1]:
                    circle(paint,t*w,s*d,h,.84,.09,atan2(-s,-t)-pi/4,pi/2,18)
                    rod(alu,(t*w,s*d,.1),(t*w,s*d,1.73),.039)
                    face(red,[(t*w,s*d,1.73),(t*w+.48,s*d,1.56),(t*w,s*d,1.38)])
                with at(0,s*d,0 if s>0 else pi):
                    for x in [-3.21,3.21]:
                        rod(ivory,(x,0,.1),(x,0,2.4),.066)
                        beam(alu,(x,0,2.4),(x,1.06,2.4),.06)
                        beam(alu,(x,1.06,2.4),(x,2,.1),.06)
                        for k in range(1,12):
                            rod(lit,(x,0,.1+k*.19),(x,2-k*.078,.1+k*.19),.008,n=4)
                    rod(ivory,(-3.21,0,2.4),(3.21,0,2.4),.066)
                    for k in row(36,6.42):
                        rod(lit,(k,1.06,2.4),(k,2,.1),.008,n=4)
                        rod(lit,(k,1.06,2.4),(k,0,2.4),.008,n=4)
                    for k in range(13):rod(lit,(-3.21,2-.078*k,.1+.19*k),(3.21,2-.078*k,.1+.19*k),.009,n=4)
    with part('蓝绿球场  ·  篮架、网球与排球场',SPORT):
        for x,y in [(-43.79,20),(-61.97,20),(-61.97,51.55)]:
            with at(x,y):
                box(court,0,0,.043,17.84,31.36,.067)
                box(court2,0,0,.079,15,28,.012)
                line(paint,[(-7.5,-14),(7.5,-14),(7.5,14),(-7.5,14)],.102,.079,close=True)
                seg(paint,(-7.5,0),(7.5,0),.104,.075)
                disk(court3,0,0,.093,1.8);circle(paint,0,0,.103,1.8,.069)
                for t in [-1,1]:
                    with at(0,t*14,pi if t>0 else 0):
                        box(court3,0,2.9,.089,4.9,5.8,.012)
                        line(paint,[(-2.45,0),(-2.45,5.8),(2.45,5.8),(2.45,0)],.105,.075)
                        circle(paint,0,5.8,.11,1.8,.071)
                        circle(paint,0,1.575,.108,6.75,.074,.12,pi-.24)
                        circle(paint,0,1.575,.11,1.25,.071,0,pi,n=28)
                        for xx in [-6.7,6.7]:box(paint,xx,1.19,.105,.077,2.38,.013)
                        box(green,0,-.84,.38,1.18,1.26,.6)
                        beam(green,(0,-1,.52),(0,-.67,2.8),.3,.28)
                        beam(green,(0,-.67,2.74),(0,1.15,3.47),.21,.19)
                        for dx in [-.71,.71]:beam(green,(0,-.62,2.63),(dx,1.11,3.69),.046)
                        box(blue,0,1.18,3.67,1.8,.08,1.05)
                        for ww,hh,zz in [(1.79,1.04,3.67),(.59,.45,3.36)]:
                            for j in [-1,1]:
                                box(ivory,j*ww/2,1.238,zz,.04,.025,hh)
                                box(ivory,0,1.238,zz+j*hh/2,ww,.025,.046)
                        circle(red,0,1.51,3.15,.232,.036,n=24)
                        for j in range(12):
                            a=j*pi/6
                            rod(ivory,(.23*cos(a),1.51+.23*sin(a),3.14),(.145*cos(a+.3),1.51+.145*sin(a+.3),2.78),.009,n=4)
        for x,y,wd,dp,h in [(-80.47,22,11,23.76,1.05),(-80.47,53,9,18,2.35)]:
            with at(x,y):
                a,b=wd/2,dp/2
                box(court3,0,0,.052,17.63,35 if y<30 else 26,.061)
                box(court2,0,0,.086,wd,dp,.014)
                line(paint,[(-a,-b),(a,-b),(a,b),(-a,b)],.107,.073,close=True)
                for j in [-1,1]:
                    seg(paint,(-a,j*b*.55),(a,j*b*.55),.106,.073)
                    if y<30:seg(paint,(j*4.1,-b),(j*4.1,b),.106,.073)
                    rod(green,(j*(a+.64),0,.052),(j*(a+.64),0,h+.19),.069)
                if y<30:seg(paint,(0,-6.55),(0,6.55),.106,.077)
                for j in range(9):box(dark,0,0,h-j*.102,wd+1.27,.014,.012)
                for j in row(96,wd+1.26):box(dark,j,0,h-.41,.013,.014,.82)
                box(ivory,0,0,h,wd+1.26,.044,.055)
        box(rubber,-92.82,24.3,.063,5.25,40.5,.069)
        for i in [-1.82,-.61,.61,1.82]:box(paint,-92.82+i,24.32,.11,.071,38,.017)
        box(stone,-92.82,40.23,.11,4.82,6.9,.04)
    stands()

def stands():
    with part('东看台  ·  白色弧棚、座椅与主席台',SPORT):
        with at(-96.72,94,-pi/2):
            for j in range(8):
                y=.86+j*.91;z=.39*(j+1)
                box(concrete,0,y,z/2,50.1,.92,z)
                box(stone,0,y-.435,z,50.1,.074,.082)
                for k in [-2,-1,0,1,2]:
                    if j>2 and k==0:continue
                    for x in row(16,8.43,k*9.87):
                        m=seat[(j//2+int(abs(k)==1))%4]
                        box(m,x,y-.11,z+.25,.466,.422,.16)
                        box(m,x,y+.08,z+.41,.46,.091,.34)
                        box(dark,x,y-.11,z+.097,.29,.25,.2)
                    if k!=2:box(concrete,k*9.87+4.92,y-.24,z-.19,1.34,.43,.23)
            box(B,0,5.49,1.59,8.7,5.48,3.18)
            box(C,0,5.46,3.23,8.95,5.82,.26)
            box(B,0,2.8,3.68,8.94,.51,1.01)
            box(W,0,2.8,4.21,9.12,.58,.11)
            for x in row(11,49.5):
                box(C,x,7.89,4.5,.34,.42,8.85)
                beam(alu,(x,7.89,5.71),(x,4.5,7.11),.135)
                for k in range(6):
                    p=lambda j:(x,8.85-1.47*j,6.57+2.02*(j/6)**1.6)
                    beam(alu,p(k),p(k+1),.153,.217)
                    if x<22:
                        a,b=p(k),p(k+1)
                        face(ivory,[a,b,(b[0]+4.95,b[1],b[2]),(a[0]+4.95,a[1],a[2])])
            box(alu,0,.058,8.61,50.1,.17,.29)
        for x,y,r in [(-162,37,-1.57),(-162,97,-1.57),(-162,145,-1.57),
                       (-95.7,42,1.57),(-95.7,135,1.57),(-34.11,18,1.57),(-34.11,48,1.57)]:
            with at(x,y,r):
                z=14.2 if x<-80 else 8.12
                rod(alu,(0,0,.11),(0,0,z),.163,.091,12)
                box(dark,0,0,z-.52,2.66,.16,.095)
                for xx in row(4,2.4):
                    box(alu,xx,0,z,.58,.26,.68)
                    box(lit,xx,-.14,z,.51,.045,.59)


def upgrades():
    # Empty support structures seen from behind in the west drone view.
    with part('体育馆屋面  ·  四组字架（文字待考）',EAST):
        for y in [86.65,100.67,114.69,128.71]:
            with at(-82.44,y,-pi/2):
                for z in [16.49,17.45,18.49,19.54]:
                    box(alu,0,0,z,11.28,.089,.074)
                for xx in row(5,13.94):
                    box(alu,xx,0,17.19,.098,.096,4.78)
                    beam(alu,(xx,0,19.38),(xx,1.59,16.38),.086)
                    box(alu,xx,.84,16.44,.11,1.76,.11)
                    if y>118:
                        box(alu,xx,1.58,14.6,.14,.14,3.79)
                        box(concrete,xx,1.58,12.96,.53,.58,.28)
                    if xx<5.4:
                        beam(alu,(xx,.016,16.63),(xx+2.76,.016,19.43),.042)
                        beam(alu,(xx,.016,19.43),(xx+2.76,.016,16.63),.042)
    with part('东操场  ·  看台栏杆和场地边线',SPORT):
        with at(-96.72,94,-pi/2):
            for x in [-24.9,-14.81,-4.94,4.94,14.81,24.9]:
                for j in range(8):
                    v=.86+j*.91;z=.39*(j+1)
                    rod(alu,(x,v,z),(x,v,z+1.01),.032)
                    if j:
                        for h in [.54,1.02]:
                            rod(alu,(x,v-.91,z+h-.39),(x,v,z+h),.036)
            for x in [-24.88,24.95]:
                for z in [1.17,3.54,5.24,6.39]:
                    beam(C,(x,7.77,z),(x,.35,z+2.9 if z<2 else z),.18)
            for x in row(10,47.93):
                box(dark,x,5.1,7.07,1.38,.28,.097)
                box(lit,x,5.1,7.002,1.28,.23,.07)
        for y in [10,17,24,31,38,45,52,59]:
            for x in [-94.13,-91.09]:
                box(paint,x,y,.121,.37,.078,.015)
    with part('北弯道外  ·  升旗台',SPORT,.019):
        for j in range(3):
            box(stone,-130,18.4,.178+j*.185,6.17-j*.56,4.65-j*.58,.19)
        box(B,-130,18.4,.88,4.77,3.25,.58)
        box(stone,-130,18.4,1.22,4.91,3.46,.15)
        for j in [-1,0,1]:
            h=15.4 if not j else 14.08
            rod(alu,(-130+1.71*j,18.4,1.27),(-130+1.71*j,18.4,h),.093,.049,n=16)
            rod(brass,(-130+1.71*j,18.4,h),(-130+1.71*j,18.4,h+.18),.092,.049,n=12)
        for x in [-135.2,-124.8]:
            for y in row(3,3.2,18.4):box(green,x,y,.54,.69,.83,.89)
    silk=shader('10  旗面','D92121',.52)
    star=shader('10  五星','FFDE00',.47)
    def cloth(u,v,a=0):
        return (-130+3.38*u+.04,18.4+.63*u+.29*sin(u*9+.65*v)*u+.117*u*sin(u*15+2*v)+a,15.23-2.26*v-.84*u**1.6+.147*sin(u*10+.43*v)*u)
    with part('旗面  ·  微风',SPORT):
        for i in range(56):
            for j in range(24):face(silk,[cloth(x/56,y/24) for x,y in [(i,j),(i,j+1),(i+1,j+1),(i+1,j)]])
        for u,v,r,a in [(5,5,3,pi/2),(10,2,1,atan2(-3,-5)),(12,4,1,atan2(-1,-7)),(12,7,1,atan2(2,-7)),(10,9,1,atan2(4,-5))]:
            for off in [-.012,.012]:
                for j in range(10):
                    def point(k):
                        radius=r if k%2==0 else r*.382
                        ang=a+k*pi/5
                        return cloth((u+radius*cos(ang))/30,(v-radius*sin(ang))/20,off)
                    face(star,[cloth(u/30,v/20,off),point(j),point(j+1)])

"""Instanced botanical geometry. Randomness fixed at build time. No textures required."""
from core import *
PLANTS='08  植栽  |  银杏与造型松'
SCAPE='09  植栽  |  校内乔灌木'
CITYGREEN='11  城市参照  |  街树'
bark=shader('12  樟树皮','493A32',.91,0,8,'887764')
bark2=shader('12  银杏树皮','645140',.92,0,11,'A58B71')
def leaves(name,colors):
    return [shader('12  '+name+' · '+str(i),color,.73,0,'leaf') for i,color in enumerate(colors.split())]
gold=leaves('银杏','C98818 E8B821 F4C537 FFDB54 D29C1B B3A720')
lime=leaves('香樟','526B27 697831 738837 8C9F4A 536626 39551B')
jade=leaves('冬青','293F19 3D5727 28451A 5F7434 485C22 536C2F')
pine=leaves('造型松','1E3814 2C4C1F 263B14 344F1C 4B6925 4A6822')
wine=leaves('红花檵木','782D24 6A302A 8F3529 B1452D 5B2219 542D23')
bud=leaves('花境','F7CD49 EEA710 D93328 D06648 B81D37 D96A72')
def unit(a,z):
    l=sqrt(max(0,1-z*z));return Vector((l*cos(a),l*sin(a),z))
def blade(m,center,a,s,fall=0):
    # Two tapered faces per folded leaf
    v=unit(a,rf(-.65,.81)-fall)*s
    w=Vector((-sin(a),cos(a),rf(-.28,.28)))*s*rf(.22,.458)
    tip=center+v
    mid=center+.58*v
    l=mid-w;r=mid+w
    face(m,[tuple(i) for i in [center,l,tip,r]])
def sprig(center,v,n,mats,size,L):
    a=rf(0,tau)
    for i in range(n):
        d=rf(.05,1);basept=center+v*d
        blade(mats[pick((0,0,1,2,4,5))] if d<.5 else mats[pick((1,2,3,3,4,5))],basept,a+i*2.4,size*rf(.65,1.33),L)
def twig(p,q,m,r,sub=4):
    d=(q-p)/sub
    prev=p
    for k in range(1,sub+1):
        nxt=p+d*k+unit(rf(0,tau),rf(-1,1))*r*1.23 if k<sub else q
        rod(m,prev,nxt,r*(1-.61*(k-1)/sub),r*(1-.62*k/sub),n=6)
        prev=nxt
def make_tree(ident,ginkgo=False,small=False):
    mats=gold if ginkgo else pick((lime,jade));wood=bark2 if ginkgo else bark
    with part(('银杏' if ginkgo else '香樟')+str(ident),PLANTS,center=False) as obj:
        a0=rf(0,6)
        root=Vector((0,0,-.2));p=root
        h=12.1 if ginkgo else 9.8
        top=Vector((rf(-.45,.45),rf(-.67,.67),h))
        for i in range(12):
            z=(i+1)/12
            nxt=top*z+unit(a0+i*.65,0)*.129
            f=.123 if ginkgo else .241
            rod(wood,p,nxt,f*(1-i*.079),f*(1-(i+1)*.079),10)
            p=nxt
        for i in range(6):
            a=i*tau/6
            rod(wood,(0,0,.63),(.48*cos(a),.48*sin(a),.01),.136,.061,n=6)
        count=34 if ginkgo else (19 if small else 27)
        for i in range(count):
            t=i/count
            z=.24+.738*t
            start=top*z+unit(a0+(z*12-1)*.65,0)*.129
            a=a0+i*2.3999+rf(-.41,.42)
            # irregularly tiered, narrow crowns vs spreading canopies
            width=((1.12+1.04*sin(pi*(t+.12)))*(1-.69*t) if ginkgo else 3.69*(1-.5*t)*sqrt(1-t*t))*rf(.75,1.22)
            tip=start+Vector((cos(a)*width,sin(a)*width,(1-t)*rf(2.24,4.7)+.34))
            rad=(.044 if ginkgo else .107)*(1-t*.71)
            c1=start.lerp(tip,.51);c1.z-=.35*(1-t)
            rod(wood,start,c1,rad,rad*.58,7)
            rod(wood,c1,tip,rad*.58,.012,6)
            for j in range(6 if small else 8):
                f=(j+1)/8.1
                origin=start.lerp(c1,2*f) if f<.5 else c1.lerp(tip,2*f-1)
                a1=a+(-1 if j%2 else 1)*rf(.37,1.96)
                length=rf(.64,1.47)*(1-.52*t)*(.91 if ginkgo else 1.34)
                end=origin+unit(a1,rf(.13,.98))*length
                rod(wood,origin,end,.022*(1-.61*t),.005,n=5)
                for l in range(4 if small else 7):
                    fr=rf(.2,1.04)
                    start2=origin.lerp(end,fr)
                    a2=a1+rf(-2.1,2.1)
                    tip2=start2+unit(a2,rf(-.19,.97))*rf(.26,.78)*(1-.32*t)
                    rod(wood,start2,tip2,.008,.003,n=4)
                    sprig(start2,tip2-start2,7 if ginkgo else 13,mats,rf(.115,.197) if ginkgo else rf(.17,.276),.025)
                    if not small:
                        vec=unit(a2+rf(-1.4,1.4),rf(-.56,.71))*rf(.21,.45)
                        sprig(tip2,vec,7,mats,.121 if ginkgo else .225,.082)
    return obj.obj
def make_bush(mats,n=3440,flat=False):
    with part('修剪绿篱',SCAPE,center=False) as b:
        for j in range(n):
            if flat:
                p=Vector((rf(-.5,.5),rf(-.5,.5),rf(-.5,.5)))
                p[2 if j%2==0 else j%3]=.48 if j%2==0 else pick([-.5,.5])
            else:
                p=unit(rf(0,tau),rf(-1,1))*rf(.421,.512)
            blade(pick(mats),p,rf(0,tau),rf(.051,.109))
        if flat:box(mats[0],0,0,0,.88,.88,.86)
        else:
            for j in range(75):
                p=unit(rf(0,tau),rf(-1,1));rod(mats[pick([0,1,2])],(0,0,0),p*.39,.095,.035,n=4)
    return b.obj
def make_palm():
    with part('苏铁',PLANTS,center=False) as palm:
        rod(bark,(0,0,0),(0,0,.62),.16,.12)
        for i in range(26):
            a=2.39996*i;l=rf(.9,1.51)*(1-.43*i/26)
            def atp(t):return Vector((l*t*cos(a),l*t*sin(a),.56+.26*sin(t*pi)+t*(i/26-.39)))
            for j in range(5):rod(pick(jade),atp(j*.2),atp(j*.2+.2),.018,.012,5)
            for j in range(4,29):
                t=j/29
                for s in [-1,1]:
                    v=unit(a+s*.99,.09)*(.05+.183*sin(t*pi))
                    mid=atp(t)+v
                    face(pick(jade),[atp(t),mid,atp(t+.029)])
    return palm.obj
def create_assets():
    global tall,gink,far,balls,hedges,palm
    tall=[make_tree(i) for i in range(4)]
    gink=[make_tree(i,True) for i in range(4)]
    far=[make_tree(i,small=True) for i in range(3)]
    balls=[make_bush(m,3390) for m in [jade,lime,wine,pine,bud]]
    hedges=[make_bush(m,1570,True) for m in [jade,lime,wine,pine,bud]]
    palm=make_palm()

def release_assets():
    for ob in tall+gink+far+balls+hedges+[palm]:bpy.data.objects.remove(ob,do_unlink=True)
def shrub(x,y,z,r,h=None,k=0,group=SCAPE,d=None):
    h=h or r*.82;d=d or r
    inst(balls[k],group,x,y,z+h*.45,(r,d,h),rf(-.16,.16),'灌木')
def hedge(x,y,z,w,d,h,k=0,group=SCAPE):
    nx=max(1,round(w/1.37));ny=max(1,round(d/1.37))
    for u in row(nx,w,x):
        for v in row(ny,d,y):
            inst(hedges[k],group,u,v,z+h/2,(w/nx*1.06,d/ny*1.06,h*rf(.956,1.026)),0,'绿篱')
def tree(x,y,s=1,z=0,g=SCAPE,kind=0):
    inst(pick([tall,gink,far][kind]),g,x,y,z,(s*rf(.85,1.16),s*rf(.9,1.1),s*rf(.88,1.13)),rf(0,tau),'银杏' if kind==1 else '香樟')

def forecourt():
    with part('前庭  ·  造型松枝干、落叶与花境',PLANTS):
        for x in [-21.57,-12.42,12.42,21.57]:
            for y in [14.4,21.54,28.68]:
                tree(x,y,rf(.9,1.035),.5,PLANTS,1)
                hedge(x,y,.49,2.6,2.57,.36,1,PLANTS)
                for k in range(220):
                    a=rf(0,tau);r=rf(2,6)
                    blade(pick(gold),Vector((x+r*cos(a),y+r*sin(a),.052)),a,rf(.062,.132))
        for y in [12.48,20.47,28.46]:
            for x in [-1.71,1.71]:hedge(x,y,.51,.76,3.95,.56,0,PLANTS)
            for v in [y-1.71,y+1.71]:hedge(0,v,.51,2.85,.76,.58,0,PLANTS)
            h=rf(4.33,5.04)
            for j in range(6):
                a=j*2.413
                p=Vector((cos(a)*.26,y+sin(a)*.26,.53+j*h/6))
                q=Vector((cos(a+2.413)*.26,y+sin(a+2.413)*.26,.53+(j+1)*h/6))
                rod(bark,p,q,.152-j*.015,.14-j*.015,n=9)
                if j>0:
                    t=q+Vector((cos(a),sin(a),.25))*(1.18-.12*j)
                    rod(bark,q,t,.113,.053,n=8)
                    shrub(t.x,t.y,t.z-.3,2.33-.16*j,.944,3,PLANTS)
            shrub(0,y,h+.18,2.35,1.29,3,PLANTS)
        for s in [-1,1]:
            for j in range(3):
                z=1.34+j*1.06;y=37.1+j*5.35
                hedge(s*16.66,y-1.89,z,12.9,.92,.55,j%2,PLANTS)
                hedge(s*16.66,y+1.65,z,12.9,1.46,.64,(j+1)%2,PLANTS)
                hedge(s*16.66,y-.73,z,12.9,1.18,.67,2 if j==1 else 3,PLANTS)
                for x in row(6,11.67,16.66):shrub(s*x,y+.21,z,rf(1.26,1.98),rf(1,1.84),pick([0,1,2]),PLANTS)
            for x in [14,19,22]:shrub(x*s,52,3.75,3.09,2.43,0)
            for x in [11.8,21.5]:tree(x*s,47,rf(.45,.59),3.25,PLANTS)
        hedge(32.58,15,6.35,2.65,8.43,.65,0)
        for x,y in [(-11.94,-4.28),(-15.91,-2.8),(-20.03,-3.2),(-19.2,-5.7),(16.15,-2.69)]:
            inst(palm,PLANTS,x,y,.1,(rf(.62,.81) if -18<x<-9 else rf(.91,1.28)),rf(-2,2))
        for i in range(36):
            x=rf(-19.8,-10.76);y=rf(-4.09,-1.82)
            shrub(x,y,.1,rf(.65,1.75),rf(.54,.934),pick([0,0,1,2,3]),PLANTS)
        for i in range(2):
            for x in row(23,7.86,-13.35):
                shrub(x,-2.2-i*.44,.11,.53,.65-i*.19,4,PLANTS)
        for x in [-15.81,-25.97,-33,21,29.2,38,48.5,-61,-47]:
            if x!=-15.81:tree(x,-2.7,rf(.58,.87),.11,PLANTS)
        for x,w in [(-57,69),(51,63)]:
            hedge(x,-2.3,.09,w,2.3,1.35)
            hedge(x,-3.86,.12,w,1,.68,2)
            for i in row(17,w,x):shrub(i,-2.6,.15,rf(1.55,2.9),rf(.8,2.45),pick([0,1,3]))
        for y in row(8,59,32):
            for x in [-33.08,-36.58]:tree(x+rf(-.59,.59),y,.71,0,SCAPE)
        for x in [-35,-37.52]:hedge(x,33,.04,2,58,1.21)
        for x in [-27.98,26.88]:
            for y in [41.65,50,61.65,72,81.2]:tree(x+rf(-.4,.4),y,.72,0,SCAPE)
        for x in [25.47,26.83]:hedge(x,58.63,.03,1.13,34.4,.68)
        for x in [-27.43,-26.07]:hedge(x,59.56,.03,1.2,34.42,.66)
        for y in row(5,18,53.3):tree(-49,y,.72)
def gardens():
    for y in [26.6,62.39]:
        for s in [-1,1]:
            for x in [51.5,58.69,67,74.69]:
                tree(x,y+s*5.61,rf(.54,.77))
                hedge(x,y+s*5.61,.03,5.52,2,.87,0)
        shrub(61,y,.05,2.04,1.43)
        hedge(61,y,.04,6.01,1.55,.69,2)
    for y in [92.8,103.8]:
        for x in row(13,105,21):
            tree(x+rf(-1,1),y,rf(.69,1.11))
            if x>23 or x<-21:shrub(x,y,.06,3.89,2.49)
    for x in row(8,58,9):hedge(x,104.11,.06,6.91,2.2,1.09)
    for y in row(18,152,80):
        tree(104-y*.18-2.52,y,.82,g=SCAPE,kind=2)
    for x in row(29,228,-43.8):tree(x,165,.71,g=SCAPE,kind=2)
    for x in [-34.4,-29.66,76.65]:
        for y in row(6,43,133):
            tree(x,y,.81)
            shrub(x,y,.06,3.61,1.91,0)
    for x in row(8,59,-65.76):
        tree(x,1.64,.59,kind=2)
    for x in row(9,63,60.84):tree(x,2.15,.66,kind=2)
    for x in row(4,31,54):
        for j in [-1,1]:shrub(x,156.96+j,.09,2.4,1.68,1)
    for y in row(12,114,90):
        tree(-166.62,y,.61,kind=2)


def small_plants():
    # Fine greenery and floral drifts along the name wall
    with part('校名石  ·  草丛与小花',PLANTS):
        for k in range(3400):
            x=rf(-22,-10.32);y=rf(-8.21,-2.28)
            if x> -13.25 and y< -3.19+(x+10.12)*1.43:continue
            ht=rf(.068,.19)+min(.18,(y+6.92)*.06)
            for j in range(8):
                a=rf(0,tau);l=rf(.59,1.35)*ht
                d=Vector((cos(a),sin(a),0))
                c=Vector((x,y,.097))+d*rf(0,.052)
                w=Vector((-sin(a),cos(a),0))*rf(.01,.032)
                face(pick(lime),[c+w,c-w,c+d*l*.55+Vector((0,0,l))])
        for j in range(1350):
            x=rf(-18.18,-9.61)
            y=(-5.44+.213*sin(x*1.08) if x<-12 else -3.78)+rf(-.315,.315)
            z=rf(.355,.572)+.069*sin(x*1.5)
            a=rf(0,tau)
            p=Vector((x,y,z));basept=Vector((x,y,.125))
            if j%4==0:rod(jade[3],basept,p,.007,n=4)
            for i in range(5):blade(pick(lime),p-Vector((0,0,rf(.09,.26))),rf(0,tau),.093)
            m=pick(bud[:2]) if x<-13 or x>-10.5 else pick(bud[3:])
            for i in range(5):
                d=unit(a+tau*i/5,rf(.1,.86))
                v=d*.047;w=Vector((-d.y,d.x,.02))*.032
                face(m,[p,p+v+w,p+v*1.3,p+v-w])
        for x in [-19.53,-16.67,-12.89,-15.1,-18.99]:
            y=rf(-4.86,-3.12)
            for i in range(54):
                a=rf(0,tau)
                p=Vector((x,y,.14));d=unit(a,rf(.36,1))
                v=d*rf(.51,1.03)
                w=Vector((-sin(a),cos(a),0))*.053
                face(pick(jade),[p,p+.38*v+w,p+v,p+.38*v-w])
    random.seed(825)
    for y in row(5,24,31.5):
        tree(-31.87,y,.57,.1,SCAPE,2)
    for x in [-72.7,-92.2,-111,-132]:
        tree(x,1.61,.76,.08,SCAPE,2)
    for x,y in [(-17.39,.11),(-19.11,-1.38),(-20.1,.66)]:
        tree(x,y,.74,.1,PLANTS,1)
    for x in [-9.49,-18.6,-19.78,-17.98,-21.82,-22.16,-20.37]:
        shrub(x,-2.24,.08,.97,1.04,0,PLANTS)
    for x in [54.2,68.4]:
        for y in [26.8,62.14]:
            for s in [-1,1]:
                for j in range(3):shrub(x+j,y+s*4.85,.05,1,.87,2)


    # Clumps at the gatehouse and verge as seen from Tianfu 4th Street
    for x,y,s in [(18.41,-3.93,.82),(22.52,-5.02,.7),(31.6,-6.28,.84),(39.6,-3.3,.96),(-23.34,-3.76,.82),(-28.5,-3.99,1.03),(-40.7,-2.78,1)]:
        tree(x,y,s,.11,PLANTS)
    for x,y,z in [(13.1,-2.0,1.71),(14.8,-2.1,1.42),(17.77,-2.6,2.65),(16.6,-2.68,1.98),(15.7,-3.24,1.13),(19,-4.67,1.49),(-21.61,-4.1,2.62),(-24.1,-5.1,2.45)]:
        shrub(x,y,.1,z*.87,z,0,PLANTS)
    for j in range(32):
        shrub(rf(13.37,25),rf(-4.41,-2.85),.1,rf(.64,1.57),rf(.51,1.32),pick([1,0,2]),PLANTS)

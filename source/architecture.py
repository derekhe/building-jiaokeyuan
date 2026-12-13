# Campus architecture. All dimensions in metres.
from core import *
MAIN='01  中央楼  |  礼阶与中庭'
WEST='02  西教学楼  |  两进庭院'
EAST='03  体育馆  |  钟楼与看台'
SOUTH='04  南院  |  后排建筑'
def cornice(x,y,w,d,h):
    box(C2,x,y,h-.5,w+.1,d+.1,.2)
    box(C,x,y,h-.31,w+.56,d+.56,.32)
    box(W,x,y,h-.125,w+.78,d+.78,.12)
    box(C2,x,y,h-.025,w+.94,d+.94,.09)
def pitch(a,b,c,d,rows=True):
    # a,b eave ends and d,c high edge. hip and valley seams are separate mesh pieces.
    a,b,c,d=map(Vector,(a,b,c,d))
    face(slate,[tuple(a),tuple(b),tuple(c),tuple(d)] if (c-d).length>.001 else [tuple(a),tuple(b),tuple(c)])
    if rows:
        n=max(2,int((d.z-a.z)/.125))
        for k in range(1,n):
            p=a.lerp(d,k/n);q=b.lerp(c,k/n)
            p.z+=.013;q.z+=.013
            # Folded lower lip of each course
            beam(ridge,p,q,.038,.027)
def hip(x,y,w,d,z,rise,run=None,l=1,r=1,rows=True):
    if d>w:
        with at(x,y,pi/2):hip(0,0,d,w,z,rise,run,l,r,rows)
        return
    run=min(w,d)/2 if run is None else run
    lo=x-w/2;hi=x+w/2;f=y-d/2;b=y+d/2
    p=(lo+l*run,y,z+rise);q=(hi-r*run,y,z+rise)
    a=(lo,f,z);e=(hi,f,z);u=(hi,b,z);v=(lo,b,z)
    pitch(a,e,q,p,rows);pitch(u,v,p,q,rows)
    for k,m,j,hipped in [(e,u,q,r),(v,a,p,l)]:
        if hipped:pitch(k,m,j,j,rows)
        else:face(slate,[k,m,j])
        for end in [k,m]:rod(ridge,end,j,.083,n=8)
    rod(ridge,p,q,.114,n=10)
    box(slate,x,y,z-.054,w,d,.125)
def ringroof(x,y,w,d,run,z,rise,inside=0,rows=True):
    # hipped trapezoids, optionally returning down to an open light court
    for a,b,r,l in sides(x,y,w,d):
        with at(a,b,r):
            o=(-l/2,0,z);p=(l/2,0,z);q=(l/2-run,run,z+rise);s=(-l/2+run,run,z+rise)
            pitch(o,p,q,s,rows);rod(ridge,o,s,.095);rod(ridge,q,s,.097)
            if inside:
                u=(-l/2+run+inside,run+inside,z);v=(l/2-run-inside,run+inside,z)
                pitch(v,u,s,q,rows);rod(ridge,u,s,.08)
            box(slate,0,0,z-.05,l,.26,.13)
def glasswall(x,y,z,w,h,n,levels=(),pane=None,depth=.102,th=.075):
    # Spandrels and mullions sit in front of subtly varying glass.
    for i,xc in enumerate(row(n,w,x)):
        box(pane or pick(glass),xc,y,z+h/2,w/n,.048,h)
    for i in range(n+1):
        box(dark,x-w/2+w*i/n,y-.039,z+h/2,th,depth,h+.055)
    for hh in (0,h,*levels):
        box(dark,x,y-.043,z+hh,w+.09,depth,.073)
def frontdoor(x,y,z,w,h,n):
    glasswall(x,y,z,w,h,n,[h-.84,.22])
    for xc in row(n//2,w,x):
        for k in [-1,1]:
            box(alu,xc+k*.135,y-.16,z+1.25,.043,.048,.73)
            for hh in [.91,1.59]:box(alu,xc+k*.135,y-.113,z+hh,.04,.12,.035)
def arch(m,x,y,bt,w,h,th,depth):
    # Segmental, constant-width reveal. Endpoints tangent to crown via circular arc.
    radius=(w*w/4+h*h)/(2*h)
    a=math.asin(w/2/radius)
    def pt(i,r,j):return (x+sin(i)*r,y+j,bt+h-radius+cos(i)*r)
    for i in range(40):
        a0=a*(i/20-1);a1=a*((i+1)/20-1)
        curpts=[pt(aa,r,j) for j in (0,depth) for aa,r in [(a0,radius),(a1,radius),(a1,radius+th),(a0,radius+th)]]
        for f in BOX:face(m,[curpts[k] for k in reversed(f)])
def ac(x,y,z):
    box(lit,x,y,z,.88,.35,.55)
    rod(alu,(x-.12,y-.18,z),(x-.12,y-.196,z),.225,n=16)
    for i in range(-3,4):box(dark,x-.12,y-.205,z+i*.05,.4-abs(i)*.038,.012,.012)
    for j in [-.32,.32]:box(dark,x+j,y,z-.31,.04,.42,.06)
def main_hall():
    with part('明堂  ·  红砖翼墙与二层门廊',MAIN,.022):
        block(B,-22,22,56.6,83.6,0,12.43)
        block(C,-22.12,22.12,56.6,83.63,12.43,17.36)
        block(base,-22,22,56.5,83.7,0,.69)
        for side in [-1,1]:
            x=side*18.08
            box(B,x,56.25,6.21,7.92,1.62,12.42)
            box(C,x,56.24,14.94,7.99,1.81,5.02)
            box(base,x,56.28,.38,8,1.85,.76)
            for h,w,m in [(12.1,.14,C2),(12.31,.31,C),(12.56,.11,W)]:
                box(m,x,55.38,h,8.14,.52,w)
            # return and shaded window between front pavilion and side masses
            box(B2,side*14,54.8,6,1.1,3.68,12)
            box(C,side*14,54.8,14.8,1.1,3.68,5.67)
            box(B,side*11.33,52.96,6.02,4.06,3,12.04)
            box(base,side*11.34,52.95,.66,4.15,3.12,1.32)
            box(C,side*10.8,53.62,14.85,5.23,2.9,5.1)
        box(B,0,52.82,11.91,26.78,2.74,.58)
        for h,w,d,m in [(12.17,.16,3.57,C2),(12.37,.22,3.6,C),(12.55,.125,3.68,W)]:
            box(m,0,52.9,h,27.28,d,w)
        # Deep red masonry behind arched porch
        block(B2,-10.2,10.2,55.22,56.75,4.15,12.05)
        block(C,-13.49,13.49,53.1,56.8,12.45,17.68)
        block(C,-13.22,13.22,52.2,53.17,16.43,17.45)
        block(C,-13.22,13.22,52.16,53.17,12.42,12.92)
        block(C,-22,22,55.6,84.3,16.94,17.3)
        for x in [-10.5,10.5]:
            block(C,x-2.46,x+2.46,52.11,55.95,12.72,16.99)
        cornice(0,54.82,26.91,6.8,17.81)
        cornice(0,69.85,44.77,28.96,17.57)
        for x in (-5.25,5.25):
            box(C,x,54.56,7.84,1.75,1.1,6.92)
            box(base,x,54.36,5.04,1.91,1.55,1.49)
            box(C,x,54.03,9.04,1.85,.45,.42)
        box(C,0,54.46,10.52,11.71,.95,2.56)
        for x in [-3.85,0,3.85]:box(B,x,53.95,10.84,2.2,.12,1.16)
        for x in [-6.1,6.1]:
            box(C,x,54.33,8.2,.25,1.2,6.1)
        for side in [-1,1]:
            for i in range(3):
                box(base,side*(6.65+i),53.05,5.03,1,2.69,1.45)
        box(stone,0,52.4,2.19,19.28,6.5,4.38)
    with part('弧形石拱  ·  落地门窗与长窗',MAIN):
        frontdoor(0,54.91,4.41,8.94,3.75,8)
        glasswall(0,54.86,8.2,9.1,1.66,8,[.66],blue)
        for s in [-1,1]:
            box(C,s*5.49,53.95,8.13,1.58,1.04,6.53)
            box(base,s*5.49,53.91,5.04,1.73,1.2,1.42)
        arch(C,0,53.31,8.45,9.2,1.12,.66,1.18)
        arch(C2,0,53.23,8.45,9.14,1.12,.145,.17)
        arch(W,0,53.2,8.45,9.46,1.17,.13,.28)
        glasswall(0,52.67,12.92,16.4,3.85,10,[1.73,2.77],blue,.15,.101)
        for x in row(10,16.4):
            box(dark,x,52.52,13.68,.044,.08,1.47)
            box(pick(glass),x,52.6,13.68,1.59,.024,1.54)
        for s in [-1,1]:
            glasswall(s*8.08,54.96,4.47,3.48,7.43,3,[1.8,3.65,5.56])
            glasswall(s*14.23,53.84,.62,2.04,16.61,2,[3.2,7.4,11.6,14.4])
            for y in [58.42,61.15,63.89,66.6,69.4,72.1,74.85,77.57,80.29]:
                with at(22.146*s,y,pi/2*s):
                    for z in [1.05,5.21,9.28,13.62]:
                        glasswall(0,-.019,z,1.92,2.59,2,[1.92])
                        box(C2,0,-.082,z-.04,2.1,.2,.12)
            with at(22*s,70,pi/2*s):
                box(C,0,-.1,12.42,28.33,.35,.39)
        with at(0,83.78,pi):
            for i,x in enumerate(row(14,41)):
                for z in [.99,5.24,9.22,13.57]:
                    glasswall(x,-.06,z,2.05,2.7,2,[1.98])
                    box(C2,x,-.12,z-.04,2.17,.25,.12)
                if i%2:box(C,x-1.46,-.2,7,.64,.37,10.77)
            box(C,0,-.13,12.38,44.4,.38,.39)
    with part('重叠坡顶  ·  中庭采光顶',MAIN):
        # interrupted north slope and extended entrance hip
        ringroof(0,69.77,45.87,30.2,7.73,17.62,4.52)
        hip(0,58.76,27.92,15.89,17.88,4.64,run=5.2)
        box(felt,0,69.77,21.82,30.65,15.01,.54)
        box(slate,0,69.7,22.13,16,10.08,.3)
        for xc in row(5,14.48):
            for s in [-1,1]:
                a=[(xc-1.39,69.7,22.8),(xc-1.39,69.7+s*4.33,22.42),
                   (xc+1.39,69.7+s*4.33,22.42),(xc+1.39,69.7,22.8)]
                face(blue,a if s<0 else a[::-1])
                for j in [-1,1]:
                    beam(alu,(xc+j*1.42,69.7,22.83),(xc+j*1.42,69.7+s*4.33,22.36),.11)
                for j in [0,.5,1]:
                    box(alu,xc,69.7+s*4.33*j,22.83-.47*j,2.9,.095,.097)
        for x in [-7.28,7.28]:
            face(dark,[(x,65.37,22.28),(x,74.03,22.28),(x,69.7,23.34)])
    with part('双跑礼阶  ·  踏步与石栏板',MAIN,.016):
        for b in [0,1]:
            sy=36+b*7.08;h=b*2.19
            for i in range(15):
                top=h+.146*(i+1)
                box(stone,0,sy+.19+i*.38,top/2,18.25,.383,top)
                box(C2,0,sy+i*.38,top-.025,18.35,.05,.05)
            block(stone,-9.25,9.25,sy+5.7,sy+7.09,0,h+2.19)
            for s in [-1,1]:
                x=9.36*s
                block(B2,x-.49,x+.49,sy,sy+7.1,0,h+.96)
                for i in range(15):box(B2,x,sy+.19+i*.38,h+.98+(i+1)*.073,.98,.39,(i+1)*.146)
                beam(C,(x,sy,h+1.17),(x,sy+5.7,h+3.36),1.07,.32)
                box(B2,x,sy+6.39,(h+3.27)/2,.98,1.38,h+3.27)
                box(C,x,sy+6.39,h+3.36,1.08,1.44,.3)
        for s in [-1,1]:
            for j in range(3):
                z=1+j*1.06;y=37.1+j*5.35
                box(B,s*16.66,y,z/2,13.49,5.45,z)
                box(stone,s*16.66,y,z,13.59,5.51,.27)
                box(earth,s*16.66,y,z+.16,12.9,4.91,.18)
            box(B,s*16.66,53.43,1.8,13.4,6,3.6)
            box(stone,s*16.66,53.43,3.6,13.58,6,.27)

def mass(x,y,w,d,h):
    box(B,x,y,h/2,w,d,h)
    box(base,x,y,.4,w+.17,d+.17,.8)
    box(C,x,y,2.42,w+.09,d+.09,3.33)
    box(C2,x,y,4.09,w+.42,d+.42,.245)
    box(C,x,y,4.26,w+.34,d+.34,.11)
    box(C,x,y,h-3.04,w+.25,d+.25,5.25)
    for m,z,t,o in [(C2,h-5.66,.19,.46),(W,h-5.43,.17,.56),(C2,h-3.15,.11,.4)]:
        box(m,x,y,z,w+o,d+o,t)
    cornice(x,y,w+.25,d+.25,h)
def facade(w,n,fl=5,typ=0):
    # Narrow end bays, classroom glazing or open-air gallery bays.
    step=(w-.86)/n
    for k,x in enumerate(row(n,w-.86)):
        if typ==1:
            ww=step*(.305 if k%3!=2 else .53)
            box(C,x,-.09,10.3,ww+.69,.28,12)
        elif typ==2:ww=step-.53
        else:
            ww=step-.85
            box(C2,x,-.129,10.28,ww+.26,.26,11.96)
            box(C,x,-.178,10.28,ww+.095,.22,11.9)
            if k%3==0 and k>0:
                box(B2,x-step/2,-.16,10.26,.66,.42,11.99)
                box(C,x-step/2,-.22,18.86-(5-fl)*4.12,.7,.58,5.13)
        for j in range(fl):
            bottom=4.12*j
            if typ==2 and j<fl-1:
                # dark recess, plaster piers and gallery rails
                box(C2,x,-.162,bottom+2.12,step,.077,4.08)
                if k%3==0:
                    frontdoor(x,-.232,bottom+.56,1.89,2.77,2)
                    box(C2,x,-.284,bottom+3.48,2.12,.19,.18)
                else:
                    glasswall(x,-.22,bottom+1.53,step-.59,1.83,3,[1.34],None,.06,.05)
                    box(W,x,-.28,bottom+1.47,step-.44,.27,.12)
                box(C,x-step*.5,-1.93,bottom+2.08,.54,.56,4.16)
                box(C,x,-1.13,bottom+.26,step,2.17,.52)
                box(stone,x,-1.13,bottom+.53,step,2.21,.09)
                box(C2,x,-2.19,bottom+.58,step,.2,.14)
                box(dark,x,-2.11,bottom+1.68,step,.062,.07)
                box(dark,x,-2.11,bottom+.78,step,.044,.04)
                box(C,x,-1.14,bottom+4.01,step,2.2,.24)
                for jx in row(22,step,x):box(dark,jx,-2.11,bottom+1.13,.029,.038,1.092)
                continue
            h=2.21 if j not in (0,fl-1) else (2.48 if j==0 else 2.36)
            z=bottom+(.85 if j==0 else (1.08 if j==fl-1 else .88))
            if typ==1 and j>0:h=1.99;z+=.28
            if j==fl-1 and typ!=1:
                if typ==2:box(C,x,-1.08,bottom+.21,step,2.14,.49)
                box(C2,x,-.135,z+h*.48,ww+.32,.27,h+.4)
            glasswall(x,-.315,z,ww,h,2 if ww<1.99 else 3,[h-.56],None,.078,.047)
            box(C2,x,-.27,z-.075,ww+.19,.42,.15)
            box(W,x,-.33,z-.016,ww+.24,.35,.042)
            if j>0 and typ!=1:
                box(dark,x,-.514,z+.55,ww,.053,.051)
                for xc in row(max(5,int(ww*8)),ww,x):box(dark,xc,-.514,z+.27,.018,.025,.57)
            if typ==1 and k%3==2 and j in [2,3,4]:ac(x,-.48,z-.52)
            if j==fl-1 and typ!=1 and k%2:
                ac(x,-.49,z-.57)
    if typ!=1:
        for x in [-1,1]:box(C,x*(w/2-.2),-.26,10.26,.38,.45,12.05)
def school_west():
    # E-shaped teaching block on the west side, plus one narrow return gallery
    for i,(y,xmax) in enumerate([(12,88.7),(43.2,88.7),(80.16,81.68)]):
        x0=34.35;x1=xmax-.69;w=x1-x0;xc=(x0+x1)*.5
        with part('教学楼  ·  '+['北翼','中翼','南翼'][i]+'  |  主体',WEST,.018):
            mass(xc,y,w,13.2,21.91)
        with part('教学楼  ·  '+str(i+1)+'  |  立面与空调',WEST):
            with at(xc,y-6.6):
                if i==0:facade(w,12,typ=1)
                else:
                    with at(6.78,0):facade(w-13.56,11 if i==1 else 9,typ=2)
            with at(xc,y+6.6,pi):
                if i!=2:
                    with at(-6.78,0):facade(w-13.56,12)
                else:facade(w,14)
            with at(x1,y,pi/2):
                for sign in [-1,1]:
                    xx=sign*5.72
                    glasswall(xx,-.257,.83,1.91,20.05,2,[k*1.88 for k in range(1,11)],blue)
                    for side in [-1,1]:box(C,xx+side*1.03,-.29,10.48,.22,.42,20.81)
                if i==0 or i==1:
                    box(B,0,-.058,10.22,9.37,.26,11.78)
            with at(x1-.69,y,-pi/2):
                box(C2,0,0,21.9,7.31,4.82,.54)
                box(felt,0,0,22.14,7.03,4.52,.25)
                frame(W,0,0,22.46,7.3,4.7,.58,.16)
        with part('教学楼  ·  '+str(i+1)+'  |  青瓦屋面及楼梯间',WEST):
            hip(xc,y,w+1.72,14.92,21.99,4.39,l=1,r=1)
            for hx in row(2,w-15,xc+2):
                box(slate,hx,y-5.3,23.28,3.1,1.7,.91)
                box(ridge,hx,y-5.3,23.78,3.2,1.8,.16)
                for j in range(5):box(alu,hx,y-6.17,23.1+j*.112,2.8,.08,.032)
            # western end stair cap
            box(C,x1-.9,y,21.26,4.1,7.12,3.48)
            box(C,x1-.9,y,22.85,4.17,7.28,.54)
            box(felt,x1-.9,y,23.17,4.2,7.31,.19)
            frame(C2,x1-.9,y,23.5,4.18,7.28,.58,.16)
    with part('东向长廊  ·  双院脊柱',WEST):
        mass(40.95,46.08,13.14,81.2,21.94)
        hip(40.95,46.08,14.92,83.0,22.025,4.45)
        # inner court facades
        for y,d in [(27.61,18.31),(61.68,23.89)]:
            with at(47.52,y,pi/2):facade(d,round(d/3.5),typ=2)
        for y,d in [(15.91,20.8),(38.72,24.8),(62.08,21.7),(79.82,13.94)]:
            with at(34.37,y,-pi/2):
                facade(d,round(d/3.47),typ=0 if d>15 else 1)
                for s in [-1,1]:
                    box(B,s*(d/2-.63),-.32,10.24,1.08,.78,12.13)
                    box(C,s*(d/2-.63),-.35,18.97,1.08,.85,5.11)
        for y in (26.4,51.0,72.9):
            with at(34.28,y,-pi/2):
                box(B,0,-.53,8.1,3.72,1.55,16.23)
                box(C,0,-.57,18.95,3.89,1.56,5.25)
                glasswall(0,-1.36,.41,1.6,20.55,2,[i*2.04 for i in range(1,10)])
        with at(32.58,15,-pi/2):
            box(base,0,0,.43,9.5,3.88,.86)
            box(C,0,0,3.29,9.5,3.88,4.86)
            box(C2,0,0,5.79,9.76,4.12,.42)
            box(C,0,0,6.12,9.74,4.03,.33)
            for x in [-3.36,-1.14,1.14,3.36]:glasswall(x,-2,3.83,1.35,1.51,2)
            frontdoor(0,-2,.08,4.27,3.24,4)
            box(earth,0,0,6.32,9.27,3.6,.13)
    with part('西跨廊  ·  庭院与连桥',WEST):
        for x in (77.64,82.66):
            for y in row(5,18.06,27.61):
                box(C,x,y,9.6,.56,.54,19.2)
        for j in range(5):
            box(C,80.15,27.61,j*4.12+.24,6.65,18.86,.48)
            for x in [77.13,83.18]:
                box(iron,x,27.61,j*4.12+1.54,.067,18.43,.071)
                for y in row(110,18.43,27.61):box(dark,x,y,j*4.12+1,.025,.025,1.08)
        cornice(80.15,27.61,6.62,19.1,20.7)
        hip(80.15,27.61,7.71,21.06,20.79,2.34,l=0,r=0)
        for z in [4.18,8.28,12.38,16.48]:
            box(C2,28.13,79.38,z,13,3.63,.37)
            for s in [-1,1]:
                box(C,28.13,79.38+s*1.71,z+.46,13,.24,.74)
                box(iron,28.13,79.38+s*1.71,z+1.3,13,.072,.079)
                for x in row(84,12.7,28.13):box(iron,x,79.38+s*1.71,z+1.05,.026,.026,.51)
        for s in [-1,1]:
            for x in [23.12,33.3]:box(C,x,79.38+s*1.49,8.2,.54,.56,16.5)
        with at(67.1,80.24):
            box(C2,0,6.86,4,12.4,1.66,7.97)
            for x in [-5,0,5]:box(C,x,7.59,4,.47,.47,7.89)
def south_blocks():
    for idx,(x0,x1,y0,y1,n) in enumerate([(17.63,40.1,110.32,152.78,5),(-21.48,17.63,138.84,152.78,4),
                                       (60.1,72.1,111.72,147.81,2),(44.32,61.3,111.72,123.02,2),
                                       (42.58,68.51,141.45,152.71,2)]):
        w=x1-x0;d=y1-y0;x=(x0+x1)/2;y=(y0+y1)/2;h=4.12*n+1.28
        with part('南院  ·  '+['长楼','南翼','西楼','北廊','南廊'][idx],SOUTH):
            if idx<2:mass(x,y,w,d,h)
            else:
                box(B,x,y,h*.5,w,d,h)
                box(C,x,y,1.82,w+.075,d+.075,3.64)
                box(base,x,y,.31,w+.15,d+.15,.62)
                box(C2,x,y,3.96,w+.27,d+.27,.24)
                cornice(x,y,w+.21,d+.21,h)
            for i,(a,b,r,l) in enumerate(sides(x,y,w,d)):
                if (idx==1 and i==1) or (idx in (3,4) and i==1):continue
                with at(a,b,r):
                    if idx<2:facade(l,round(l/3.53),n,typ=(1 if l<19 else 0))
                    else:
                        for tx in row(round(l/3.53),l-1):
                            glasswall(tx,-.098,5.21,2.14,2.75,3,[1.79])
                            box(C,tx,-.15,5.07,2.38,.46,.22)
                            box(C2,tx,-.18,8.08,2.48,.43,.18)
                            if idx==2 and i==1 and abs(tx)<5:
                                frontdoor(tx,-.18,.18,2.91,3.46,4)
                            else:glasswall(tx,-.179,1.22,2.33,2.41,3,[1.84])
                            box(C,tx-1.51,-.2,4.08,.42,.46,7.91)
                        if idx==2 and i==1:
                            for tx in [-5.81,-1.97,1.97,5.81]:
                                box(C,tx,-1.78,2.04,.69,.69,4.08)
                                box(base,tx,-1.78,.58,.82,.82,1.16)
                            box(C,0,-1.11,4.19,12.79,2.61,.44)
                            box(B,0,-1.15,4.52,12.7,2.42,.26)
            if idx==0:
                ringroof(x,y,w+1.5,d+1.5,7.45,h+.12,3.29)
                box(felt,x,y,h+3.09,w-13,d-13,.56)
            else:hip(x,y,w+1.47,d+1.47,h+.11,2.94 if idx>=2 else 3.42)
    with part('南院  ·  平台与设备庭院',SOUTH):
        for x0,x1,y0,y1,h in [(-21.5,18,108,139.14,8.62),(41.78,60.1,122.68,141.82,7.74)]:
            x=(x0+x1)/2;y=(y0+y1)/2;w=x1-x0;d=y1-y0
            box(B,x,y,h/2,w,d,h);box(C,x,y,h-.41,w+.69,d+.6,.63)
            box(felt,x,y,h,w,d,.17);frame(C,x,y,h+.53,w,d,1.06,.24)
            for i,(a,b,r,l) in enumerate(sides(x,y,w,d)):
                if i==2 or i==1:continue
                with at(a,b,r):
                    for j in [1.1,5.47]:
                        for t in row(round(l/4.6),l-1):glasswall(t,-.17,j,3.57,2.49,4,[1.83])
            if x>30:
                box(alu,x,y,h+.67,16.8,18.43,1.24)
                for u in row(3,16,x):
                    for v in row(4,17.87,y):
                        box(lit,u,v,h+1.38,5.12,4.18,.22)
                        frame(dark,u,v,h+1.51,5.21,4.29,.22,.17)
                for u in row(3,15.57,x):
                    box(felt,u,139.73,h+1.64,4.2,2.75,.63)
                continue
            for u in row(3,w*.84,x):
                for v in row(2,d*.65,y):
                    box(alu,u,v,h+.35,2.67,1.29,.52)
                    for k in [-.7,.7]:
                        disk(dark,u+k,v,h+.62,.52,20)
                        for l in range(3):circle(alu,u+k,v,h+.65,.17+l*.12,.026,n=18)
            for v in row(2,d*.65,y):box(alu,x,v,h+.32,w*.9,.06,.12)
        for x in [38,41.48]:
            for y in [117,144]:box(C,x,y,4.26,.47,.47,8.52)
        for z in [4.17,8.27]:
            box(C,41.8,117,z,5,4,.38);box(C,41.8,145,z,5,4,.38)


def clock():
    with part('钟楼  ·  砖砌角柱、玻璃竖窗',EAST,.022):
        with at(-44.72,44.4):
            box(B,0,0,7.95,4.6,4.6,15.9)
            box(base,0,0,.33,4.72,4.72,.66)
            box(C,0,0,17.73,5.09,5.09,3.77)
            for z,w,h,m in [(15.61,5.31,.19,C2),(15.91,5.72,.41,C),(16.18,5.34,.17,W),
                            (18.9,5.44,.16,C2),(19.12,5.97,.32,C),(19.37,6.21,.19,W),(19.52,5.69,.18,C2)]:
                box(m,0,0,z,w,w,h)
            for a,b,r,l in sides(0,0,4.6,4.6):
                with at(a,b,r):
                    glasswall(0,-.048,.76,2.49,14.42,2,[j*1.2 for j in range(1,12)],blue,.122,.085)
                    for s in [-1,1]:box(B,s*1.86,-.15,7.75,1.09,.65,15.5)
            hip(0,0,5.69,5.69,19.66,3.79)
    with part('四面钟  ·  分针、时针与分刻度',EAST):
        for a,b,r,l in sides(-44.72,44.4,5.12,5.12):
            with at(a,b,r,17.54):
                box(C2,0,-.036,0,2.19,.12,2.19)
                box(dark,0,-.109,0,2.04,.06,2.04)
                for rad,d,m in [(1.02,.19,brass),(.974,.207,iron),(.916,.224,W)]:
                    rod(m,(0,-.12,0),(0,-d,0),rad,n=64)
                for i in range(60):
                    t=pi/30*i;k=.67 if i%5==0 else .79
                    beam(iron,(sin(t)*k,-.25,cos(t)*k),(sin(t)*.88,-.25,cos(t)*.88),.067 if k<.7 else .021,.032)
                for t,rad,w in [(-.91,.58,.102),(pi/3,.768,.064)]:
                    beam(iron,(-sin(t)*.1,-.292,-cos(t)*.1),(sin(t)*rad,-.292,cos(t)*rad),w,.054)
                rod(brass,(0,-.23,0),(0,-.35,0),.093,n=20)
                for i in range(12):
                    a=i*pi/6
                    for d in [-.043,.043]:
                        beam(dark,(sin(a+d)*.68,-.265,cos(a+d)*.68),(sin(a+d)*.86,-.265,cos(a+d)*.86),.031,.036)
    with part('钟楼  ·  连廊与树池',EAST):
        for j in range(6):
            for s in [-1,1]:box(B,-44.7+s*1.68,47.12+j*4.18,2.79,.52,.52,5.58)
        box(C,-44.7,57.09,5.4,4.22,21.87,.53)
        box(felt,-44.7,57.09,5.72,4.13,21.8,.19)
        frame(C2,-44.7,57.09,5.92,4.14,21.8,.42,.17)


def gym():
    clock()
    with part('体育馆  ·  主体、长窗与门厅',EAST):
        box(B,-65.84,110.45,5.87,45.19,84.6,11.74)
        box(base,-65.84,110.45,.46,45.34,84.79,.92)
        box(C,-65.84,110.45,10.55,45.59,84.9,2.81)
        for a,b,r,l in sides(-65.84,110.45,45.19,84.6):
            with at(a,b,r):
                box(C,0,-.16,8.98,l+.86,.68,.54)
                box(C2,0,-.17,8.52,l+.71,.38,.21)
                for x in row(round(l/4.34),l-1):
                    glasswall(x,-.23,9.37,3.41,1.9,3,[1.38])
                for x in row(round(l/21)+1,l*1.23):
                    if abs(x)>l*.5-.55:continue
                    box(C2,x,-.18,5.84,.72,.78,11.68)
                    glasswall(x,-.6,.63,1.2,10.72,2,[3.5,7.25])
                for x in row(round(l/9),l-2):
                    glasswall(x,-.091,1.07,6.85,2.68,6,[1.8])
                    box(C,x,-.183,3.91,7.28,.35,.29)
        with at(-65.84,68.12):
            box(B,0,-.51,3.79,31.18,1.32,7.63)
            box(C2,0,-1.25,5.58,28.91,.62,2.1)
            for x in [-12.87,-3.11,4.39,12.87]:
                box(C,x,-1.45,2.83,.98,.94,5.62)
            frontdoor(0,-1.27,.15,22.99,4.03,18)
            box(C,0,-1.43,3.22,3.17,.83,6.4)
            for x in [-14.7,14.7]:
                box(B,x,-1.4,3.74,2.23,1.25,7.46)
            box(C2,0,-1.33,7.54,31.43,1.56,.22)
        cornice(-65.84,110.45,45.91,85.26,12.29)
    with part('体育馆  ·  四道条形天窗与屋面设备',EAST):
        ringroof(-65.84,110.45,47.3,86.86,7.03,12.39,4.23)
        box(felt,-65.84,96,16.27,33.5,45.19,.54)
        box(felt,-65.84,132.34,12.58,33.65,30.36,.45)
        for x in [-82.4,-49.24]:
            box(B,x,132.5,14.02,.26,29.3,4.93)
        for y in [118.37,146.43]:box(B,-65.84,y,14.14,33.29,.4,4.91)
        for y in [83.8,92.91,102.02,111.13]:
            box(C2,-69.95,y,16.78,19.85,3.93,.67)
            box(blue,-69.95,y,17.2,19.63,3.76,.18)
            for x in row(14,19.57,-69.95):box(alu,x,y,17.35,.082,3.82,.18)
            frame(alu,-69.95,y,17.32,19.63,3.79,.16,.13)
        box(B,-65.84,151.42,10.04,31.31,6.6,5.08)
        hip(-65.84,151.22,32.85,8.04,12.53,2.76)
        for x in [-77,-71,-60,-52]:
            for y in [124.5,138]:
                box(concrete,x,y,13.86,3.3,2.6,2.39)
                box(alu,x,y,15.03,3.45,2.75,.17)
                disk(dark,x,y,15.16,1.03)
                for i in range(1,7):circle(alu,x,y,15.2,i*.145,.034,n=24)
        box(alu,-64,132.31,13.41,.65,28,.58)
        for y in [124,138.8]:box(alu,-65,y,13.41,28,.65,.58)


def details():
    # fine metalwork and flashings, visible from oblique and street views
    with part('门厅  ·  玻璃分格、扶手与檐线',MAIN):
        for x in row(10,16.4):
            box(alu,x,52.48,13.6,.034,.049,1.38)
        for z in [12.97,13.1,14.67,15.71]:
            box(dark,0,52.43,z,16.04,.085,.053)
        for s in [-1,1]:
            box(C,s*13.52,52.46,14.84,.48,1.06,4.92)
            box(C2,s*8.19,52.36,14.74,.28,.84,4.69)
            for x in [9.37,13.18]:
                box(B2,s*x,51.36,8.05,.14,.29,7.57)
            for x in [4.57,6.06]:
                box(C2,s*x,53.48,7.23,.145,.21,3.06)
                box(C,s*x,53.28,7.29,.101,.174,3.02)
            # balcony parapet top and metal inlay
            box(base,s*7.89,51.55,5.71,3.43,.72,.16)
            box(alu,s*7.89,51.51,5.83,3.48,.056,.055)
            for b in range(2):
                b0=36+b*7.08
                z0=b*2.19
                for i in range(15):
                    box(base,0,b0+.089+i*.38,z0+.146*(i+1)+.005,18.12,.043,.009)
                x=s*8.87
                for j in range(5):
                    y=b0+.17+1.42*j;z=z0+.5475*j+.1
                    rod(alu,(x,y,z),(x,y,z+1),.034)
                rod(alu,(x,b0+.17,z0+1.1),(x,b0+5.85,z0+3.29),.041)
                rod(alu,(x,b0+5.85,z0+3.29),(x,b0+7.25,z0+3.29),.041)
            for x in [15.84,21.68]:
                rod(B2,(s*x,55.29,.23),(s*x,55.29,12.23),.066)
                rod(C2,(s*x,55.29,12.21),(s*x,55.29,17.27),.066)
        for x in [0,-2.18,2.18]:box(alu,x,54.71,6.08,.056,.046,3.35)
    with part('教学楼  ·  饰带、雨水管与檐沟',WEST):
        for y,xend in [(12,88.7),(43.2,88.7),(80.16,81.68)]:
            x0=34.35;x1=xend-.69
            for side in [-1,1]:
                yy=y+side*6.6
                for x in [x0+15.18,x1-1.39]:
                    rod(C2,(x,yy+side*.48,.35),(x,yy+side*.48,21.5),.072)
                    for j in range(11):box(C2,x,yy+side*.25,j*1.93+.37,.171,.57,.07)
                box(C2,(x0+x1)/2,yy+side*.31,16.03,x1-x0,.295,.09)
            for x in row(12,x1-x0-.86,(x0+x1)/2):
                for z in [8.14,12.25,16.37]:
                    if y==12:
                        box(C2,x,5.195,z,1.94,.131,.081)
        for y in [6.88,23.68,42.9,61.16,74.23,85.63]:
            rod(C2,(33.82,y,.36),(33.82,y,21.31),.08)
            for j in range(11):box(C2,34,y,.59+j*1.96,.73,.18,.071)
    with part('体育馆  ·  屋面收口与横向腰线',EAST):
        for s in [-1,1]:
            x=-65.84+s*22.61
            for z in [5.4,8.52,11.35]:
                box(C2,x+s*.18,110.43,z,.2,84.66,.108)
            for y in [69.74,87.09,114.2,138.3,150.7]:
                rod(C2,(x+.42*s,y,.11),(x+.42*s,y,12.01),.073)
        for y in [77.3+i*1.31 for i in range(31)]:box(concrete,-65.94,y,16.557,32.53,.043,.047)
        for x in row(18,32.4,-65.94):box(concrete,x,96.12,16.54,.057,43.92,.058)
        box(alu,-62.43,132.64,13.51,2.6,23.3,.51)
        box(alu,-69.42,132.64,13.51,1.64,23.3,.43)


def aerial_changes():
    # West curtain wall, visible in the oblique video at ~00:22
    with part('西立面  ·  竖窗与腰线',WEST):
        with at(82.67,27.58,pi/2):
            box(B,0,0,10.31,19.26,.54,20.45)
            box(C,0,-.21,18.01,19.26,.57,4.46)
            box(C2,0,-.43,15.83,19.55,.45,.26)
            box(C2,0,0,.36,19.33,.85,.72)
            for u in row(6,18.35):
                box(C,u,-.29,10.26,.41,.64,19.68)
                for j in range(5):
                    glasswall(u+1.41,-.48,j*3.98+.96,2.06,2.38,2,[1.73])
                ac(u+1.38,-.56,19.58)
            for s in [-1,1]:box(C,9.45*s,-.39,10.23,.48,.73,20.43)
        for i,(x,y) in enumerate([(88.21,12),(88.21,43.2),(81.35,80.16)]):
            for j in range(5):
                if j in (0,3):box(C2,x,y,4.1*j+4.24,.29,12.82,.139)
                for s in [-1,1]:

                    with at(x,y+6.13*s,pi/2):
                        glasswall(0,-.07,4.08*j+.87,1.74,3.15,2,[1.32,2.55],blue)
                        for t in [-1,1]:box(C,t*.99,-.13,4.07*j+2.49,.18,.38,4.12)
    with part('体育馆西面  ·  米色门廊',EAST):
        with at(-43.01,105.74,pi/2):
            box(C,0,-.28,3.82,19.91,1.31,7.55)
            for x in [-6.78,-2.25,2.25,6.78]:
                glasswall(x,-.962,.37,4.09,4.55,4,[3.14])
                box(C,x-2.26,-1.19,2.61,.49,.57,5.28)
            box(C,0,-1.31,5.31,19.91,.84,.52)
            box(stone,0,-1.71,.14,19.94,1.35,.28)
            box(stone,0,-2.01,.055,19.94,1.77,.15)
    with part('南楼低台  ·  风管、连桥和基座',SOUTH):
        for x in [-18.18,14.27]:
            for y in [112.5,132.38]:
                box(concrete,x,y,9.44,4.04,3.93,1.55)
                box(felt,x,y,10.29,4.15,4.04,.19)
                for u in [-.85,.85]:
                    for v in [-.91,.91]:
                        disk(dark,x+u,y+v,10.42,.65)
                        for k in range(5):circle(alu,x+u,y+v,10.44,.168+k*.104,.033,n=20)
        for y in [117,145]:
            for s in [-1,1]:
                box(C,41.57,y+s*1.79,8.79,5.57,.23,1.11)
                box(C2,41.57,y+s*1.79,9.39,5.65,.31,.12)

from architecture import *
GATE='06  校门  |  题字与门房'
SQUARE='07  前庭  |  铺地与树池'
gate_stone=shader('11  题字墙 · 黄锈石','C4AB8D',.51,.03,'plinth','D3BC9F','958978')
gate_sign=shader('11  题字 · 青铜','68513A',.26,.82)
awning=shader('11  阳光板','39765E',.34,.27)
fence_m=shader('11  深灰围栏','253535',.51,.56)
def letters(label,font,x,y,z,w,h,m=gate_sign,group=GATE,deep=.026):
    da=bpy.data.curves.new(label,'FONT')
    ob=bpy.data.objects.new(label,da);col(group).objects.link(ob)
    da.font=bpy.data.fonts.load('C:/Windows/Fonts/'+font,check_existing=True)
    da.body=label;da.align_x='CENTER';da.align_y='CENTER'
    da.resolution_u=8;da.extrude=deep;da.bevel_depth=.003;da.bevel_resolution=2
    da.materials.append(m)
    bpy.context.view_layer.update()
    mesh=bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    dim=ob.dimensions.copy();bpy.data.objects.remove(ob,do_unlink=True)
    ob=bpy.data.objects.new(label,mesh);col(group).objects.link(ob)
    ob.scale=(w/dim.x,h/dim.y,1);ob.rotation_euler.x=pi/2;ob.location=(x,y,z)
    return ob
def gate():
    with part('镌名石  ·  黄锈石干挂',GATE,.024):
        box(gate_stone,-13.59,-.97,1.43,9.16,.91,2.86)
        box(base,-13.59,-.964,.12,9.22,.986,.24)
        box(gate_stone,-13.59,-.965,2.862,9.21,.934,.093)
        box(B,-18.51,-.97,1.54,.72,.84,3.08)
        box(C2,-18.51,-.97,3.08,.93,1.05,.17)
        box(C,-18.51,-.97,3.27,.79,.91,.24)
    letters('成都教科院附属学校','STXINGKA.TTF',-13.62,-1.47,1.935,7.25,.732)
    letters('Chengdu Institute of Educational Science Affiliated School','timesbd.ttf',-13.59,-1.463,1.312,7.22,.224,deep=.017)
    with part('门房  ·  四坡屋面与门窗',GATE,.014):
        x=13.61;y=1.65
        box(C,x,y,1.53,8.61,5.44,3.06)
        box(base,x,y,.3,8.76,5.52,.6)
        cornice(x,y,8.62,5.49,3.52)
        hip(x,y,9.77,6.58,3.57,1.72)
        glasswall(13.65,-1.119,1,3.12,1.49,4,[1.1])
        glasswall(16.85,-1.119,.135,1.36,2.54,2,[2.05])
        for r,xx in [(pi/2,17.97),(-pi/2,9.23)]:
            with at(xx,y,r):glasswall(0,0,.99,3.49,1.53,4,[1.14])
        with at(x,4.4,pi):glasswall(0,0,.91,6.5,1.56,7,[1.09])
        box(green,10.46,-1.136,2.54,.73,.049,.28)
        box(dark,11.25,-1.139,1.61,.56,.058,.84)
        for j in range(5):box(lit,11.25,-1.181,1.85-.093*j,.44,.02,.018)
    letters('1717','Dengb.ttf',10.46,-1.175,2.54,.57,.16,ivory,deep=.009)
    with part('伸缩门  ·  廊棚与栏杆',GATE):
        for s in [-1,1]:
            for y in [-1.5,1.45,4.4]:box(green,6.73+1.89*s,y,1.71,.093,.108,3.42)
        for i in range(12):
            p=lambda k:(4.71+k*.34,3.31+.38*sin(k*pi/12))
            a,b=p(i);c,d=p(i+1)
            face(awning,[(a,-1.76,b),(c,-1.76,d),(c,4.61,d),(a,4.61,b)])
            for y in [-1.78,1.51,4.61]:beam(green,(a,y,b),(c,y,d),.087)
            if i%3==0:box(green,a,1.45,b,.065,6.43,.045)
        for x in row(4,3.72,6.75):
            box(alu,x,-1.01,.54,.24,1.57,1.05)
            box(iron,x,-1.02,1.1,.25,1.58,.11)
            box(blue,x,-1.05,1.16,.176,.26,.047)
        for j in range(29):
            x=-8.85+.454*j
            box(alu,x,-1.21,.93,.056,.213,1.67)
            for t in [-1,1]:
                beam(alu,(x,-1.24+t*.11,.81-.56*t),(x+.9,-1.24+t*.11,.81+.56*t),.042)
            box(alu,x,-1.22,1.71,.121,.263,.17)
            if j%2==0:rod(dark,(x,-1.43,.125),(x,-1.06,.125),.129,n=12)
        box(alu,4.12,-1.21,1.02,.52,.45,2.02)
        box(B,4.31,-.31,1.97,.86,.75,3.95)
        box(C2,4.31,-.31,3.97,.96,.88,.14)
        box(dark,4.31,-.71,2.21,.43,.054,2.95)
        for x in [-9.28,9.28]:
            for j in range(3):
                rod(alu,(x-j*.69,-3.6,0),(x-j*.69,-3.6,.83),.079)
                for h in [.63,.73]:rod(yellow,(x-j*.69,-3.6,h),(x-j*.69,-3.6,h+.046),.081)
        for i in range(47):box(edge,-8.36+i*.268,-2.05,.053,.108,.35,.022)
def fence(p,q,ht=2.39,pitch=4.05,light=False):
    a,b=Vector(p),Vector(q);d=b-a;count=max(1,round(d.length/pitch));l=d.length/count
    with at(*p,atan2(d.y,d.x)):
        if not light:box(base,d.length/2,0,.169,d.length,.28,.34)
        for i in range(count+1):
            x=i*l
            if not light and i%3==0:
                box(B,x,0,(ht+.1)*.5,.49,.49,ht+.1)
                box(C2,x,0,ht+.11,.66,.66,.12)
                box(C,x,0,ht+.23,.56,.56,.163)
            else:box(fence_m,x,0,ht/2,.109,.12,ht)
            if i==count:break
            for z in ([.12,ht*.48,ht-.08] if light else [.45,ht-.42,ht-.16]):
                box(fence_m,x+l/2,0,z,l,.062,.056)
            for k in row(int(l/(.25 if light else .135)),l,x+l/2):
                box(fence_m,k,0,(ht+.07)/2,.022 if light else .034,.036,ht-.084)
            if light:
                for j in range(1,int(ht*4)):box(fence_m,x+l/2,0,j*.25,l,.016,.013)
def security_perimeter():
    with part('校界  ·  砖柱、通透栏杆与球场围网',GATE):
        for pts in [[(-18.5,-.96),(-138,-.96),(-164.74,36),(-164.74,163.88),(-162,166),(77,166),(105,13),(94,-.98),(17.9,-.98)]]:
            for p,q in zip(pts,pts[1:]):fence(p,q)
        for p,q in [((-34.6,3),(-34.6,56)),((-34.6,3),(-91,3)),((-71.11,4),(-71.11,66)),
                    ((-89.6,3),(-89.6,65)),((-163,37),(-163,154)),((-34.6,36),(-71.11,36))]:
            fence(p,q,4.26,3.53,True)
def plaza():
    with part('前庭  ·  石板分缝与银杏树池',SQUARE):
        box(paving,0,26.1,-.049,65,54.8,.128)
        box(paving,-.42,-5.14,-.044,26.24,10.22,.13)
        box(warm,0,17.5,.017,19.37,37,.022)
        for x in [-29.45,-9.08,-2.79,2.79,9.08,29.45]:
            box(edge,x,17.57,.034,.47,36.86,.015)
            for s in [-1,1]:box(stone,x+.376*s,17.61,.036,.153,36.9,.017)
        for y in [4.69,10.84,17.97,25.06,32.23]:
            box(edge,0,y,.035,59.41,.34,.017)
            for s in [-1,1]:box(stone,0,y+s*.246,.038,59.2,.11,.017)
        for x in [-21.57,-12.42,12.42,21.57]:
            for y in [14.4,21.54,28.68]:
                box(stone,x,y,.22,2.93,2.9,.45)
                box(C,x,y,.41,3.02,3.02,.13)
                box(earth,x,y,.491,2.67,2.67,.13)
                for side in range(3):
                    a=side*tau/3+.2
                    beam(B2,(x+.19*cos(a),y+.19*sin(a),3.21),(x+1.18*cos(a),y+1.18*sin(a),.44),.077,.077)
        for y in [12.48,20.47,28.46]:
            box(stone,0,y,.25,4.54,4.54,.51)
            box(earth,0,y,.53,4.28,4.28,.1)
        for x in [-2.16,2.18]:
            box(alu,x,7,.97,1.05,.19,1.95)
            box(lit,x,6.88,1.05,.98,.04,1.69)
        box(dark,0,7,.87,3.1,.2,1.74)
        box(lit,0,6.875,.85,2.71,.07,1.44)
        for x in [-2.5,2.5]:box(iron,x,7.2,1.6,.11,.09,3.2)
        for x in [-32.65,31.87]:
            for y in [14,21,28,35,42,49]:
                with at(x,y,pi/2*(1 if x<0 else -1)):
                    box(dark,0,0,1.13,2.41,.12,1.22)
                    box(lit,0,-.082,1.13,2.29,.065,1.12)
                    for s in [-1,1]:box(iron,s*1.11,0,.5,.071,.084,1)
    letters('文明','simkai.ttf',2.18,6.826,1.12,.88,.611,red,SQUARE,.009)

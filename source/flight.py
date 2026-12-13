"""Camera rail for the model and the rendered silent tour. Each take is independent."""
from core import *
SHOTS=[
    # label, seconds, P0, P1, target0, target1, focal length
    ('天府四街',5, (-2.36,-67.94,26.84),(-.35,-36,20.2),(-3.272,32.06,13.728),(-.38,52,10.26),27.14),
    ('校名石',4, (-16.5,-16.8,2.03),(-14.88,-14.95,2.36),(-15.86,.3,2.92),(-15.61,.2,3.15),28.7),
    ('前庭银杏',5, (-6.48,6.62,2.28),(-6.4,25.83,3.5),(-2.17,52.7,8.4),(0,52.76,8.94),22.6),
    ('钟楼',4, (-24.1,3.26,16.02),(-15.7,18.68,22.07),(-49.7,50,13.19),(-45.22,44.5,15.31),36),
    ('西院',4, (86.8,63,12.4),(69.94,61.74,7.13),(49,61.67,8.4),(48,61.42,8.36),21.8),
    ('球场看台',5, (-177,168,36),(-165.6,107,25),(-54,94,9.4),(-66,80,10.05),29),
    ('校园全景',6, (-298,-198,211),(-205,-291,264),(-32.9,74,4),(-35,74.7,7),41.5)]
def add_rail(cams,collection):
    camdata=bpy.data.cameras.new('漫游镜头')
    camdata.clip_end=2700;camdata.clip_start=.14;camdata.lens=27.14
    camdata.passepartout_alpha=.96
    ob=bpy.data.objects.new('08  |  校园漫游  ·  播放时间轴',camdata)
    col(collection).objects.link(ob);cams['08']=ob
    cursor=1;fps=scene.render.fps
    for name,duration,p0,p1,t0,t1,lens in SHOTS:
        frames=duration*fps
        scene.timeline_markers.new(name,frame=cursor)
        # Keyframe every frame, preventing auto handles from bridging the cuts.
        for i in range(frames):
            t=i/(frames-1)
            f=cursor+i
            u=.67*t+.33*t*t*(3-2*t)
            if name=='校园全景':
                center=Vector((-33,75,0))
                v0=Vector(p0)-center;v1=Vector(p1)-center
                a=atan2(v0.y,v0.x)*(1-u)+atan2(v1.y,v1.x)*u
                r=(v0.xy.length*(1-u)+v1.xy.length*u)
                p=center+Vector((r*cos(a),r*sin(a),p0[2]+(p1[2]-p0[2])*u))
            else:p=Vector(p0).lerp(Vector(p1),u)
            target=Vector(t0).lerp(Vector(t1),u)
            ob.location=p;ob.rotation_euler=(target-p).to_track_quat('-Z','Y').to_euler()
            ob.keyframe_insert(data_path='location',frame=f);ob.keyframe_insert(data_path='rotation_euler',frame=f)
        for f in [cursor,cursor+frames-1]:
            camdata.lens=lens;camdata.keyframe_insert(data_path='lens',frame=f)
        cursor+=frames
    scene.frame_end=cursor-1;scene.frame_start=1;scene.camera=ob
    scene.frame_set(1)
def haze():
    # Put haze behind the site at all camera altitudes, including top view.
    world=scene.world
    driver=world.mist_settings.driver_add("start").driver
    driver.type='SCRIPTED'
    for i,name in enumerate('xyz'):
        v=driver.variables.new();v.name=name;v.type='SINGLE_PROP'
        target=v.targets[0];target.id_type='SCENE';target.id=scene;target.data_path='camera.location['+str(i)+']'
    driver.expression='max(131,sqrt((x+34)**2+(y-76)**2+z**2)-33)'

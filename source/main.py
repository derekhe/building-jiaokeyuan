"""Run with Blender --background --factory-startup --python source/main.py -- [draft|save|all|...]."""
import sys,os,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from architecture import *
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ['save']
draft='draft' in args
limited='frame' in args
t0=time.time()
def msg(x):print(f'{time.time()-t0:6.2f}  >>  {x}',flush=True)
OUT=ROOT/'renders';OUT.mkdir(exist_ok=True)
scene.render.engine='CYCLES'
def gpu():
    try:
        prefs=bpy.context.preferences.addons['cycles'].preferences
        prefs.compute_device_type='OPTIX';prefs.refresh_devices()
        for d in prefs.devices:d.use=d.type=='OPTIX'
        scene.cycles.device='GPU' if any(d.use for d in prefs.devices) else 'CPU'
    except Exception as ex:print(ex);scene.cycles.device='CPU'
gpu()
scene.cycles.samples=8 if draft else 64
scene.cycles.max_bounces=5;scene.cycles.diffuse_bounces=2;scene.cycles.glossy_bounces=2
scene.cycles.use_denoising=True
scene.cycles.adaptive_threshold=.06 if draft else .02
scene.cycles.sample_clamp_indirect=3
scene.render.resolution_x=1152 if draft else 2880;scene.render.resolution_y=scene.render.resolution_x*9//16
scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG';scene.render.image_settings.color_mode='RGB'
scene.render.fps=25
scene.view_settings.view_transform='AgX'
scene.view_settings.look='AgX - Medium High Contrast'
scene.view_settings.exposure=-.3
CAM='12  镜头  |  天光'
def lighting():
    env=bpy.data.worlds.new('成都盆地  |  秋日天空');env.use_nodes=True;scene.world=env
    tree=env.node_tree;bg=tree.nodes.get('Background')
    sky=tree.nodes.new('ShaderNodeTexSky');sky.location=(-500,175)
    sky.sky_type='MULTIPLE_SCATTERING';sky.sun_disc=False;sky.sun_elevation=radians(30);sky.sun_rotation=radians(114)
    sky.air_density=1.05
    if hasattr(sky,'aerosol_density'):sky.aerosol_density=2.4
    bg.inputs['Strength'].default_value=.223
    tree.links.new(sky.outputs[0],bg.inputs[0])
    sun=bpy.data.lights.new('十月  ·  斜阳','SUN');sun.energy=6.45;sun.angle=radians(1.42);sun.color=(1,.754,.399)
    ob=bpy.data.objects.new('秋阳',sun);col(CAM).objects.link(ob);ob.location=(-80,-42,72)
    ob.rotation_euler=Vector((.94,.291,-.51)).to_track_quat('-Z','Y').to_euler()
cams={}
def cam(n,name,P,Q,f,ortho=None):
    da=bpy.data.cameras.new(name);ob=bpy.data.objects.new(n+'  |  '+name,da)
    col(CAM).objects.link(ob);ob.location=P
    ob.rotation_euler=(Vector(Q)-Vector(P)).to_track_quat('-Z','Y').to_euler()
    da.lens=f;da.sensor_width=36;da.clip_end=2800;da.clip_start=.16;da.passepartout_alpha=.96
    if ortho:da.type='ORTHO';da.ortho_scale=ortho
    cams[n]=ob
def cameras():
    cam('01','天府四街  ·  航拍对照',(-2.36,-67.94,26.84),(-3.272,32.06,13.728),27.14)
    cam('02','东区  ·  全景',(-244,-245,241),(-35,74.7,7),45)
    cam('03','门前  ·  校名石',(-15.72,-15.77,1.94),(-16.04,4.23,3.16),28.4)
    cam('04','银杏大道  ·  礼阶',(-6.78,9.31,2.24),(-1.4,53,8.1),24)
    cam('05','操场  ·  看台',(-182,164,39),(-52,83,8),31)
    cam('06','屋顶  ·  总平面',(-30,78,390),(-30,78,0),40,334)
    cams['06'].rotation_euler=(0,0,pi)
    cam('07','西院  ·  回廊',(85,64.5,8.05),(48,60.7,8.56),23)
    cam('09','西望东  ·  航拍复核',(309,134,187),(15,79,7),39.5)
    cam('10','钟楼  ·  操场眺望',(-18.32,11.31,15.68),(-46,45,13.81),32)
    scene.camera=cams['01']
def air():
    layer=bpy.context.view_layer;layer.use_pass_mist=True
    mist=scene.world.mist_settings;mist.start=146;mist.depth=620;mist.falloff='QUADRATIC'
    g=bpy.data.node_groups.new('薄雾  ·  远景空气透视','CompositorNodeTree')
    scene.compositing_node_group=g
    g.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
    src=g.nodes.new('CompositorNodeRLayers');src.location=(-580,200);src.scene=scene
    out=g.nodes.new('NodeGroupOutput');out.location=(345,120)
    mix=g.nodes.new('ShaderNodeMix');mix.data_type='RGBA';mix.location=(90,212)
    mix.inputs[7].default_value=(2.7,3.1,3.58,1)
    def lk(a,b):g.links.new(a,b)
    fall=g.nodes.new('ShaderNodeMath');fall.operation='MULTIPLY';fall.inputs[1].default_value=.87;fall.location=(-210,-140)
    lk(src.outputs['Mist'],fall.inputs[0]);lk(fall.outputs[0],mix.inputs[0])
    lk(src.outputs['Image'],mix.inputs[6]);lk(mix.outputs[2],out.inputs[0])
def display():
    for screen in bpy.data.screens:
        for a in screen.areas:
            if a.type=='VIEW_3D':
                space=a.spaces.active;space.clip_end=4000;space.clip_start=.1
                space.overlay.show_overlays=False
                space.shading.color_type='MATERIAL';space.shading.show_cavity=True
                space.shading.cavity_type='WORLD';space.shading.show_shadows=True
                space.shading.light='STUDIO'
                r=space.region_3d;r.view_distance=190;r.view_location=(-30,76,6)
                r.view_rotation=cams['02'].rotation_euler.to_quaternion()
                r.view_perspective='CAMERA';r.view_camera_zoom=12
    scene.render.filepath='//renders/'
def snap(id):
    scene.camera=cams[id]
    bpy.context.view_layer.update()
    scene.render.filepath=str(OUT/(('draft_' if draft else '')+id+'.png'))
    msg('render '+id)
    bpy.ops.render.render(write_still=True)
msg('main hall')
main_hall()
msg('west buildings')
school_west()
msg('sports hall')
gym();south_blocks();details();aerial_changes()
if limited:
    with part('base','00'):
        box(paving,-20,74,-.26,300,180,.48)
        box(grass,0,0,-1,1600,1600,1)
else:
    from landscape import grounds
    grounds()
lighting();cameras();air()
from flight import add_rail,haze
add_rail(cams,CAM);haze()
bpy.context.view_layer.update()
msg(f'{len(bpy.data.objects)} objects, {sum(len(m.polygons) for m in bpy.data.meshes)} unique faces')
if 'save' in args:
    for da in list(bpy.data.curves):
        if not da.users:bpy.data.curves.remove(da)
    for font in list(bpy.data.fonts):
        if font.filepath and font.filepath!='<builtin>':bpy.data.fonts.remove(font,do_unlink=True)
    doc=bpy.data.texts.new('00  ·  东区校园  |  阅读与参考.txt')
    doc.write('天府四街 1717 号   /   成都市教育科学研究院附属学校东区\n\n08 为漫游镜头。空格播放，25 fps，共 825 帧。可在时间轴上按七个中文标记定位。\n01–07、09、10 为九个固定机位。选中相机后用 Ctrl + 数字键盘 0 切换，再按 F12 渲染。\n单位为米。正门为北，局部 +X 指向西，+Y 指向南，+Z 向上。\n公开资料推估的室外建筑与景观。背立面、远景、树种和屋面为近似，体育馆字牌仅做支架。\n\n')
    if (ROOT/'参考资料.md').is_file():doc.write((ROOT/'参考资料.md').read_text(encoding='utf-8-sig'))
    display();bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'天府四街1717号_教科院附校东区.blend'),compress=True)
for i in cams:
    if ('all' in args and i!='08') or i in args:snap(i)
if 'scout' in args:
    scene.camera=cams['08'];scene.render.resolution_x=768;scene.render.resolution_y=432
    scene.cycles.samples=4;scene.render.use_persistent_data=True
    for m in list(scene.timeline_markers):
        for f in (m.frame, min(scene.frame_end,next((a.frame for a in scene.timeline_markers if a.frame>m.frame),scene.frame_end+1)-1)):
            scene.frame_set(f)
            scene.render.filepath=str(OUT/f'p{f:04}.jpg')
            scene.render.image_settings.file_format='JPEG'
            print(f,scene.world.mist_settings.start,flush=True)
            bpy.ops.render.render(write_still=True)
msg('finished')

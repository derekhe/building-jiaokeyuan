"""Render a contiguous or partial sequence from the saved Blender model.
blender -b scene.blend -P source/tour.py -- 1 825 1920 24
"""
import bpy,sys
from pathlib import Path
s=bpy.context.scene
a=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
first,last,width,samples=map(int,a or (1,s.frame_end,1920,24))
out=Path(bpy.data.filepath).parent/'frames'
out.mkdir(exist_ok=True)
s.camera=next(o for o in s.objects if o.name.startswith('08  |') and o.type=='CAMERA')
s.render.resolution_x=width;s.render.resolution_y=9*width//16
s.render.resolution_percentage=100
s.cycles.samples=samples;s.cycles.adaptive_threshold=.03
s.render.use_persistent_data=True
s.render.image_settings.file_format='PNG'
s.render.image_settings.compression=12
s.render.image_settings.color_mode='RGB'
s.render.filepath=str(out/'t_####')
s.frame_start=first;s.frame_end=last
prefs=bpy.context.preferences.addons['cycles'].preferences
try:
    prefs.compute_device_type='OPTIX';prefs.refresh_devices()
    for d in prefs.devices:d.use=d.type=='OPTIX'
    s.cycles.device='GPU' if any(d.use for d in prefs.devices) else 'CPU'
except Exception:s.cycles.device='CPU'
print('tour',s.frame_start,s.frame_end,s.cycles.device,width,samples,flush=True)
bpy.ops.render.render(animation=True)

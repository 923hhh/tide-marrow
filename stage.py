# Lighting rig, view stations and output
group('09   光场')
for m in bpy.data.materials:
    bs=m.node_tree.nodes.get('Principled BSDF')
    if bs:
        bs.inputs['Base Color'].default_value=m.diffuse_color
        bs.inputs['Metallic'].default_value=m.metallic
        bs.inputs['Roughness'].default_value=m.roughness
bs=fire.node_tree.nodes.get('Principled BSDF')
bs.inputs['Emission Color'].default_value=(1,.24,.054,1)
bs.inputs['Emission Strength'].default_value=4
sc.world=bpy.data.worlds.new('潮雾')
sc.world.use_nodes=True
bg=sc.world.node_tree.nodes['Background']
bg.inputs[0].default_value=(.48,.55,.61,1)
bg.inputs[1].default_value= .195
def light(name,p,target,power,color,size,kind='AREA'):
    d=bpy.data.lights.new(name,kind)
    o=obj(name,d)
    o.location=p
    o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
    d.energy=power
    d.color=color
    if kind=='AREA':
        d.shape='DISK'
        d.size=size
    elif kind=='SUN': d.angle=size
    else: d.shadow_soft_size=size
    return o
cool=(.61,.83,1)
warm=(1,.82,.66)
red=(1,.32,.12)
light('逆潮',(80,50,130),(0,0,0),3.1,warm,.16,'SUN')
light('西窗',(-110,-124,126),(0,-25,44),337000,cool,66)
light('天井',(0,4,163),(0,0,23),390000,cool,48)
light('薄暮',(36,192,118),(0,0,51),690000,warm,55)
light('髓光',(0,-34,58),(0,-90,30),60000,red,9,'POINT')
for i,y in enumerate([-34,-10,14,34]):
    light('侧漏',((-1)**i*11,y,12),(0,y-4,2),2200,cool if i%2 else warm,5)
light('腔光',(-7,27,21),(0,38,12),3200,warm,6)
light('轮廓',(8,33,12),(0,36,14),660,cool,4)
for x,y in [(-.37,-164),(.55,-5),(-1,29)]:
    light('孤岛',(x-2,y+3,6),(x,y,0),710,warm,2.5)
for y in [-19,23]:
    for x in [-25,-11,11,25]:
        light('耳穴',(x,y,3.57),(x,y,0),130,warm,1.5)
light('天漏',(1,2,19),(0,-4,0),2900,cool,5)
light('门灯',(0,-58,9),(0,-48,9),2200,warm,6)
light('眶顶',(-3.5,30,17),(0,35,13),360,(.79,.88,1),3.3)
light('底返',(-5,26,3),(0,36,12),1100,(.8,.57,.43),6)
light('隐约',(-2,-29,9),(0,-17,11),1970,(.72,.74,.72),9)
light('内沿',(2,-1,4),(0,8,12),1400,(.75,.67,.57),7)
light('深孔',(0,38,11),(0,18,13),2800,red,4)
group('10   五个观察点')
cams=[]
def camera(name,loc,aim,f):
    d=bpy.data.cameras.new(name)
    d.lens=f
    d.clip_end=2000
    d.clip_start=.08
    o=obj(name,d)
    o.location=loc
    o.rotation_euler=(Vector(aim)-o.location).to_track_quat('-Z','Y').to_euler()
    cams.append(o)
camera('01  潮髓',(0,-224,5.7),(0,-4,52),27)
camera('02  吞咽',(-.76,-28,1.65),(0,32,15),19)
camera('03  蛰动',(2.4,16.6,11.75),(0,35,14.35),32)
camera('04  肺叶',(132,-122,222),(0,0,51),24)
camera('05  俯听',(-2.25,16,1.65),(0,35,9),16)
sc.camera=cams[0]
for i,o in enumerate(cams):
    marker=sc.timeline_markers.new(o.name,frame=i+1)
    marker.camera=o
    if i==2:
        o.data.dof.use_dof=True
        o.data.dof.focus_distance=17.24
        o.data.dof.aperture_fstop=.38
sc.frame_end=len(cams)
for area in bpy.context.screen.areas:
    if area.type=='VIEW_3D':
        sp=area.spaces.active
        sp.clip_end=2000
        sp.overlay.show_overlays=False
        sp.shading.color_type='MATERIAL'
        sp.shading.show_cavity=True
        sp.region_3d.view_distance=187
        sp.region_3d.view_location=(0,0,42)
        sp.region_3d.view_perspective='CAMERA'
sc.render.engine='CYCLES'
pref=bpy.context.preferences.addons['cycles'].preferences
try:
    pref.compute_device_type='OPTIX'
    pref.refresh_devices()
except TypeError:
    pass
for device in pref.devices:
    device.use=device.type=='OPTIX'
if any(d.use for d in pref.devices): sc.cycles.device='GPU'
sc.cycles.samples=12 if preview else 64
sc.cycles.max_bounces=7
sc.cycles.diffuse_bounces=3
sc.cycles.glossy_bounces=4
sc.cycles.adaptive_threshold=.018
sc.cycles.use_fast_gi=True
sc.cycles.ao_bounces=3
sc.world.light_settings.ao_factor=.42
sc.world.light_settings.distance=1.8
sc.cycles.use_denoising=True
sc.cycles.sample_clamp_indirect=6
sc.render.resolution_x=800 if preview else 2400
sc.render.resolution_y=500 if preview else 1500
sc.render.resolution_percentage=100
sc.render.image_settings.file_format='PNG'
sc.render.image_settings.color_mode='RGB'
sc.view_settings.view_transform='AgX'
sc.view_settings.look='AgX - Medium High Contrast'
sc.render.filepath='//renders/'
sc.render.image_settings.color_depth='8' if preview else '16'
sc.render.image_settings.compression=30
sc.render.use_persistent_data=True
sc.frame_set(1)
bpy.ops.object.select_all(action='DESELECT')
bpy.context.view_layer.objects.active=None
print('GEOMETRY',len(sc.objects),sum(len(m.polygons) for m in bpy.data.meshes),flush=True)
if 'save' in args:
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(root/'潮髓.blend'),compress=True)
for i,o in enumerate(cams,1):
    if str(i) in args or 'all' in args:
        sc.frame_set(i)
        sc.camera=o
        sc.render.filepath=str(root/('work' if preview else 'renders')/('0%d.png'%i))
        bpy.ops.render.render(write_still=True)


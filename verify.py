"""Reopen the native scene, check cameras, contacts and the walking line."""
import bpy
from mathutils import Vector
s=bpy.context.scene
for i in range(1,6):
    s.frame_set(i)
    print('CAM',i,s.camera.name,tuple(round(v,2) for v in s.camera.location))
    assert s.camera.name.startswith('0'+str(i))
s.frame_set(1)
meshes=[o for o in s.objects if o.type=='MESH']
print('SCENE',len(meshes),sum(len(o.data.polygons) for o in meshes),len(bpy.data.materials),s.render.engine)
print('EXTERNAL',list(bpy.utils.blend_paths()))
for o in meshes:
    if o.name.startswith('盐雾') or o.users_collection[0].name.startswith('17'):
        o.hide_set(True)
bpy.context.view_layer.update()
dg=bpy.context.evaluated_depsgraph_get()
def walk(p):
    fails=[]
    for x,y in p:
        hit,loc,normal,idx,o,mat=s.ray_cast(dg,(x,y,2.1),(0,0,-1),distance=2.49)
        if not hit or not -.32<loc.z<.19:
            fails.append((x,y,o.name if hit else 'VOID',round(loc.z,3)))
    print('ROUTE',len(p),'BLOCKED',len(fails),fails[:8])
walk([(x,i*.5) for x in [-.7,0,.7] for i in range(-370,69)])
for y in [-19,23]:
    walk([(i*.5,y+d) for i in range(-60,61) for d in [-.5,0,.5]])


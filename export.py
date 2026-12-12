"""Batch the lighter preview by material, retaining all five camera poses."""
# The preview omits the landscape so orbit viewers frame the building itself.
bpy.ops.object.select_all(action='DESELECT')
batches={}
for o in list(sc.objects):
    if o.type=='MESH' and not o.users_collection[0].name.startswith('01'):
        batches.setdefault(o.active_material,[]).append(o)
for m,objects in batches.items():
    for o in objects: o.select_set(True)
    bpy.context.view_layer.objects.active=objects[0]
    bpy.ops.object.join()
    objects[0].name=m.name
    bpy.ops.object.select_all(action='DESELECT')
for objects in batches.values():
    objects[0].select_set(True)
for cam in cams: cam.select_set(True)
bpy.ops.export_scene.gltf(filepath=str(root/'潮髓.glb'),export_format='GLB',use_selection=True,
                           export_cameras=True,export_animations=False,export_texcoords=False)


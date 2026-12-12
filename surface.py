# All scales use metres in world space, including on the smallest tendons.
for m in [bone,armor,iron,brass,meat,hide,glass,sea,stone,cloth]:
    nt=m.node_tree
    bs=nt.nodes.get('Principled BSDF')
    def node(kind,x,y):
        n=nt.nodes.new('ShaderNode'+kind)
        n.location=(x,y)
        return n
    link=nt.links.new
    xyz=node('NewGeometry',-1250,0).outputs['Position']
    def noise(scale,y,detail):
        n=node('TexNoise',-990,y)
        link(xyz,n.inputs[0])
        n.inputs['Scale'].default_value=scale
        n.inputs['Detail'].default_value=detail
        n.inputs['Roughness'].default_value=.69
        n.inputs['Distortion'].default_value=.39
        return n.outputs[0]
    mottled=noise(.46 if m!=sea else .12,390,6)
    fine=noise(11 if m!=sea else .94,-80,3)
    def ramp(val,x,y,cols):
        n=node('ValToRGB',x,y)
        r=n.color_ramp
        r.elements.remove(r.elements[1])
        for i,(p,c) in enumerate(cols):
            e=r.elements.new(p) if i else r.elements[0]
            e.position=p
            e.color=(*c,1)
        link(val,n.inputs[0])
        return n.outputs[0]
    c=np.array(m.diffuse_color[:3])
    stain=ramp(mottled,-680,440,[(.23,c*.092),(.396,c*np.array([.49,.36,.27])),(.51,c*.86),(.67,c*1.55)])
    rough=m.roughness
    link(ramp(fine,-665,90,[(.26,[rough*.47]*3),(.72,[rough*1.53]*3)]),bs.inputs['Roughness'])
    link(stain,bs.inputs['Base Color'])
    prev=None
    for i,(v,d) in enumerate([(mottled,.173),(fine,.019)]):
        bump=node('Bump',-627+i*252,-234)
        bump.inputs['Strength'].default_value=.39 if m!=glass else .075
        bump.inputs['Distance'].default_value=d*(3 if m in [stone,sea] else 1)
        link(v,bump.inputs['Height'])
        if prev: link(prev,bump.inputs['Normal'])
        prev=bump.outputs[0]
    link(prev,bs.inputs['Normal'])
    if m in [meat,hide,glass,bone]:
        bs.inputs['Coat Weight'].default_value=.32 if m!=bone else .14
        bs.inputs['Coat Roughness'].default_value=.143
    if m in [glass,hide]:
        bs.inputs['Transmission Weight'].default_value=.34
        bs.inputs['IOR'].default_value=1.39
# Limited volume. Its boundaries are outside the cameras.
group('18   气溶胶')
fog=bpy.data.materials.new('潮雾 · 冷盐')
fog.use_nodes=True
nt=fog.node_tree
nt.nodes.remove(nt.nodes['Principled BSDF'])
n=nt.nodes.new('ShaderNodeVolumeScatter')
n.inputs['Color'].default_value=(.61,.73,.81,1)
n.inputs['Density'].default_value=.00092
n.inputs['Anisotropy'].default_value=.54
nt.links.new(n.outputs[0],nt.nodes['Material Output'].inputs['Volume'])
bpy.ops.mesh.primitive_cube_add(size=2,location=(0,0,64))
mist=bpy.context.object
mist.name='盐雾'
mist.scale=(370,344,161)
mist.display_type='WIRE'
mist.data.materials.append(fog)
mist.hide_set(True)


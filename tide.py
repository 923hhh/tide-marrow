"""潮髓 | Blender 4.2 LTS. Run in a new background process."""
import bpy, sys, math, random
from pathlib import Path
import numpy as np
from numpy import sin, cos, pi, exp
from mathutils import Vector
root=Path(__file__).resolve().parent
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
web='glb' in args
preview='preview' in args
block='block' in args
rng=random.Random(4315)
R=rng.uniform
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.unit_settings.system='METRIC'
def group(name):
    global col
    col=bpy.data.collections.new(name)
    sc.collection.children.link(col)
def obj(name,data):
    o=bpy.data.objects.new(name,data)
    col.objects.link(o)
    return o

# Continuous lofts. Lateral guides follow each arch, even on nonplanar paths.
def norm(v):
    return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-8)
def spline(points,n):
    p=np.array(points,float)
    x=np.linspace(0,len(p)-1,n)
    i=np.minimum(x.astype(int),len(p)-2)
    u=(x-i)[:,None]
    a,b,c,d=p[np.maximum(i-1,0)],p[i],p[i+1],p[np.minimum(i+2,len(p)-1)]
    return b+.5*u*(c-a+u*(2*a-5*b+4*c-d+u*(3*(b-c)+d-a)))
faces={}
def grid(name,m,xyz,wrap=True):
    xyz=np.asarray(xyz,dtype='f')
    if web and name not in ['无名氏 · 连续面壳','黑潮']:
        n0,w0=xyz.shape[:2]
        def samples(count,step,cyclic):
            return np.linspace(0,count if cyclic else count-1,max(2,math.ceil(count/step)),endpoint=not cyclic).round().astype(int)
        xyz=xyz[samples(n0,2 if n0>13 else 1,False)][:,samples(w0,2 if w0>=12 else 1,wrap)]
    n,w=xyz.shape[:2]
    key=(n,w,wrap)
    if key not in faces:
        p=np.arange(n*w,dtype='i').reshape(n,w)[:-1]
        q=np.roll(p,-1,axis=1)
        f=np.stack([p,q,q+w,p+w],axis=2)
        faces[key]=np.ascontiguousarray(f if wrap else f[:,:-1]).ravel()
    f=faces[key]
    # Clear the transverse galleries. Their continuous inner skin hides the cut edges.
    if not (col.name.startswith('15') and name in ('导液管','铜筋')) and col.name[:2] in ('02','03','11','15','19') and xyz[:,:,2].min()<2.5 and xyz[:,:,2].max()>-.6:
        pts=xyz.reshape(-1,3)[f.reshape(-1,4)]
        low,high=pts.min(1),pts.max(1)
        cut=(low[:,2]<3.15)&(high[:,2]>-.5)&(low[:,0]<32)&(high[:,0]>-32)
        cut&=((low[:,1]<-17.42)&(high[:,1]>-20.58))|((low[:,1]<24.58)&(high[:,1]>21.42))
        if cut.all(): return
        f=f.reshape(-1,4)[~cut].ravel()
    me=bpy.data.meshes.new(name)
    center=xyz.mean((0,1))
    me.vertices.add(n*w)
    me.vertices.foreach_set('co',(xyz-center).ravel())
    me.loops.add(len(f))
    me.loops.foreach_set('vertex_index',f)
    me.polygons.add(len(f)//4)
    me.polygons.foreach_set('loop_start',np.arange(0,len(f),4,dtype='i'))
    me.polygons.foreach_set('use_smooth',np.ones(len(f)//4,dtype=bool))
    me.materials.append(m)
    me.update()
    o=obj(name,me)
    o.location=center
    return o
front=(0,-1,0)
up=(0,0,1)
def tube(m,p,r,name='脉束',w=12,guide=front,flat=1,flute=0,beats=0,depth=.085,twist=0):
    p=np.array(p)
    n=len(p)
    r=np.broadcast_to(np.asarray(r),(n,))[:,None,None]
    t=np.linspace(0,1,n)[:,None,None]
    a=np.arange(w)[None,:,None]*(2*pi/w)+t*twist
    d=norm(np.gradient(p,axis=0))
    x=norm(np.cross(guide,d))
    y=np.cross(d,x)
    h=1
    if flute: h=h+.078*cos(a*flute)+.046*cos(3*a+t*5)
    if beats: h=h+depth*np.cos(t*beats*2*pi)
    v=p[:,None,:]+r*h*(x[:,None,:]*cos(a)+y[:,None,:]*flat*sin(a))
    return grid(name,m,v)
def sweep(m,keys,name='骨弓',n=45,**kw):
    v=spline(keys,n)
    return tube(m,v[:,:3],np.maximum(.004,v[:,3]),name,**kw)
def bulb(m,c,d,name='核',w=24,n=17,lobes=0):
    t=np.linspace(-pi/2,pi/2,n)[:,None]
    a=np.arange(w)[None,:]*2*pi/w
    r=cos(t)*(1+.07*cos(a*lobes+t*2) if lobes else 1)
    return grid(name,m,np.stack(np.broadcast_arrays(r*cos(a),r*sin(a),sin(t)),axis=2)*d+c)
def loop(m,x,y,z,rx,rz,r,name='环窦',n=97,w=12,beats=0,tilt=0,k=0):
    a=np.linspace(0,2*pi,n)
    p=np.c_[x+rx*sin(a)*(1-k*cos(a)),y+tilt*sin(a),z+rz*cos(a)]
    return tube(m,p,r,name,w,beats=beats)

def base(name,c,met,rough):
    m=bpy.data.materials.new(name)
    m.use_nodes=True
    m.diffuse_color=(*c,1)
    m.metallic=met
    m.roughness=rough
    return m
bone=base('牙本质 · 风蚀象灰',(.38,.316,.227),.32,.39)
armor=base('硬甲 · 硫化锡',(.115,.126,.119),.68,.33)
iron=base('骨缝 · 乌铁',(.033,.041,.044),.77,.29)
brass=base('阀线 · 旧铜',(.255,.138,.066),.67,.28)
meat=base('筋膜 · 淤褐',(.134,.049,.036),.18,.32)
hide=base('覆膜 · 脂蜡',(.34,.146,.083),.17,.24)
glass=base('髓液 · 深石榴',(.05,.009,.006),.38,.14)
stone=base('礁床 · 盐壳',(.057,.052,.043),.14,.72)
sea=base('卤水',(.021,.031,.029),.42,.19)
fire=base('残热',(.55,.16,.036),.16,.32)
cloth=base('勘测者 · 赭衣',(.55,.123,.021),.08,.66)
sides=(-1,1)
group('01   潮间带  /  礁与渊')
u=np.linspace(-340,340,481)
X,Y=np.meshgrid(u,u)
Z=-24+np.minimum(1,(abs(X)/97)**3)*(14+4*sin(.14*X+.08*Y)+2*sin(.29*Y)+1.4*cos(X*.83+Y*.2)+.6*cos(2*Y-X)+1.4*sin(X*3+cos(2*Y))*sin(Y*2.1))
grid('盐蚀谷',stone,np.stack([X,Y,Z],2),False)
grid('黑潮',sea,[[(-900,-900,-18.5),(900,-900,-18.5)],[(-900,900,-18.5),(900,900,-18.5)]],False)
def strata(a,z):
    return sum(sin(a*(2.17**i)+sin(a*1.7+z*.24)+z*(.19+sin(i)*.12)*2**i)*.54**i for i in range(7))
for s in sides:
    a,z=np.meshgrid(np.linspace(-12,28,1601),np.linspace(-2,16,175))
    f=strata(a*3,z)
    h=82+43*sin(a*.76)+26*cos(a*2.27)+14*strata(a*2,-1)
    v=np.stack([s*(151+22*sin(a*.55)+14*f+4*z),a*12,z*12-13-21*np.maximum(z-h/12,0)**2],2)
    v[:,:,0]+=s*16*np.minimum(5,np.maximum(z-h/12,0)**2)
    grid('垂直风蚀',stone,v,False)
group('02   负重的肺  /  开放肋廊')
bays=np.linspace(-38,34,13)
def rib(y,s):
    f=.87+.22*cos((y-5)*.077)+.08*sin(y*.19)
    return [(s*x*f,y+dy,z*f,r) for x,dy,z,r in [
        (35,1,-30,6),(23,0,-6,4.1),(15,-1,2,2.4),(16,0,11,1.9),
        (18,2,18,2.2),(14,4,24,2.65),(6,5,28,1.6),(0,5,29,1.3)]]
for j,y in enumerate(bays):
    for s in sides:
        key=rib(y,s)
        sweep(bone,key,'承重肋',n=73,w=32,flat=1.2,flute=7)
        if j:
            a,b=[spline(rib(q,s),64)[:,:3] for q in (y-6,y)]
            u=np.linspace(0,1,13)[None,:,None]
            v=(1-u)*a[:,None]+u*b[:,None]
            v+=sin(pi*u)*np.array([s*1.35,0,1.2])
            grid('肋间壁',armor if j%3 else hide,v[25:] if j%3 else v[41:],False)
sweep(iron,[(0,y+5,rib(y,1)[-1][2],2.2) for y in bays],'颚轴',guide=up,w=32,flute=8,n=181)
group('03   翼冠  /  归潮外骨骼')
def wing(s,j):
    y=-27+7.6*j
    f=1-.038*j
    z=1-.078*j
    return [(s*x*f,y+dy,h*z,r*f) for x,dy,h,r in [
        (86,4,-28,10),(70,2,-1,6.6),(49,-2,14,4.2),(36,-1,36,5.4),
        (40,3,53,6.7),(56,7,68,4.7),(68,13,82,1.95),(72,19,96,.025)]]
for s in sides:
    for j in range(10):
        a=wing(s,j)
        sweep(armor,a,'外翻鳃翼',n=80,w=40,flute=8,flat=1.14)
        if j:
            a0,a1=[spline(wing(s,i),63)[:,:3] for i in [j-1,j]]
            t=np.linspace(0,1,12)[None,:,None]
            v=a0[:,None]*(1-t)+a1[:,None]*t
            v[:,:,0]+=s*2.2*sin(pi*t[:,:,0])
            grid('肺叶',iron,v[7:49-j],False)
        sweep(iron,[(s*73,a[1][1],-25,6),a[2],(s*28,a[3][1],21,5),(s*13,a[3][1],24,3)],'横生软骨',w=26,flute=6)
    for j in range(6):
        y=-14+j*10
        h=1-.044*j
        sweep(armor,[(s*x,y+dy,z*h,r) for x,dy,z,r in [
            (36,0,-24,9),(27,0,16,8),(25,3,54,10),(16,6,85,8),
            (8,11,106,5),(12,16,125,2.3),(20,20,140,.01)]],'双生冠',w=42,flute=9,n=93)
group('04   垂体  /  前庭')
def brow(s):
    return [(x*s,y,z,r) for x,y,z,r in [
        (48,-47,-25,7),(29,-46,-4,5.3),(20,-45,14,3),(23,-41,33,4.8),
        (26,-37,52,5.4),(19,-35,73,4.7),(6,-31,91,3.75),(0,-25,111,.05)]]
for s in sides:
    sweep(bone,brow(s),'颊弓',w=42,n=94,flute=8,flat=1.4)
    sweep(armor,[(s*13,-52,-23,5),(s*10,-50,4,3.2),(s*12,-48,14,2.35),(s*10,-47,20,2.45),(s*4,-47,25,2.1),(0,-47,26,1.8)],'唇骨',w=30,flute=6)
    sweep(iron,[(s*9,-49,6,3),(s*14,-41,18,4),(s*16,-30,26,5),(s*12,-12,40,5),(s*12,16,65,8)],'软颚',w=30,flute=8)
sweep(iron,[(0,-48,19,.04),(0,-46,36,6),(0,-40,53,15),(0,-35,70,12),(0,-25,96,5),(0,-19,117,.02)],'悬髓',w=64,n=106,flute=12)
group('05   回流阀  /  内殿')
loop(armor,0,47,16,22,22,5,'盲腔',w=40,n=161)
bulb(iron,(0,56,16),(24,10,25),'阀背',52,37,13)
group('06   舌桥  /  分流栈道')
def bridge(x,y,z,length,width,side=False):
    q=np.linspace(-1,1,18)
    p=np.linspace(-.5,.5,101)
    a,b=np.meshgrid(q,p)
    v=np.stack([x+(length*b if side else width*a),y+(width*a if side else length*b),z-.12*a**4],2)
    grid('行走面',armor,v,False)
    for h in [-.93,0,.93]:
        path=v[:,9].copy()
        path[:,int(side)]=(y if side else x)+width*h
        path[:,2]=z-((.84 if side else .69) if h else width*.53)
        tube(iron,path,.73 if h else width*.58,'桥腹',24,up,1 if h else .88,7)
bridge(0,-83,0,252,4.4)
for y in [-19,23]: bridge(0,y,-.08,64,2.5,True)

if not block:
    exec((root/'detail.py').read_text('utf8'))
    if not web: exec((root/'surface.py').read_text('utf8'))
exec((root/'stage.py').read_text('utf8'))
if web: exec((root/'export.py').read_text('utf8'))

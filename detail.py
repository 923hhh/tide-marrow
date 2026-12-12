# Bundled fibres and interlocking mineral plates on the load-bearing lofts.
def cables(keys,paths,stretch=1):
    v=spline(keys,87)
    p,r=v[:,:3],v[:,3:]
    x=norm(np.cross(front,np.gradient(p,axis=0)))
    for side,out,width,m in paths:
        q=p+r*(x*side+np.array(front)*out*stretch)
        tube(m,q,width*r[:,0],'腱索',10)
def scutes(keys,lo,hi,count,stretch=1):
    p=spline(keys,301)
    for j in range(count):
        a,b=np.rint(np.array([j,j+1])*(hi-lo)/count+lo).astype(int)
        v=p[a:b+1]
        t=np.linspace(0,pi,len(v))
        tube(bone if j%5 else armor,v[:,:3],v[:,3]*(1.055+.13*sin(t)),'关节箍',28,flat=stretch,flute=7)
def cord(keys,r,name='导液管',m=iron,h=24):
    p=spline(keys,6*h+1)
    tube(m,p,r,name,w=14,beats=h,depth=.115)
    for i in [-1,1]:
        tube(brass,p+np.array([i*.56,-.83,0])*r,r*.075,'铜筋',7)
group('11   鳃窗  /  双重腱索')
for s in sides:
    for j in range(10):
        keys=wing(s,j)
        cables(keys,[(s*.94,.41,.17,bone),(-s*1,.29,.19,iron),(-s*.39,.99,.13,brass)],1.14)
        y=keys[2][1]
        if j in [0,3,6,9]: scutes(keys,65,138,11,1.15)
        # A secondary inverted spring spans the open bays.
        sweep(bone,[(s*65,y+4,-21,3.8),(s*49,y,-1,1.74),(s*41,y,13,1.35),
                    (s*33,y,27,1.7),(s*24,y+6,29,2.8),(s*13,y+10,25,.68)],'内鳃支架',w=18,flute=5)
        for k in range(3):
            t=3*k+j*.9
            sweep(armor if k else bone,[(s*17,y+3,30,2.5),(s*(27+k),y,37+t,1.65),
                (s*(30+k*1.5),y-4,55+t,1.1),(s*(22+k),y+1,74+t,.87),(s*12,y+6,88,.26)],'悬韧带',w=12)
        if j<6:
            for i in range(3):
                y0=-14+j*10
                h=1-.044*j
                sweep(iron if i!=1 else brass,[(s*(30+i*2),y0-1,19,2),(s*(32+i*1.6),y0+1,56*h,1.7),
                    (s*(23+i),y0+5,85*h,1.2),(s*(13+i),y0+11,107*h,.9),(s*14,y0+16,126*h,0)],'冠沟',w=13)
    keys=brow(s)
    cables(keys,[(s*.92,.68,.25,iron),(s*.58,.95,.18,brass),(-s*.73,.84,.26,armor),
                 (-s*.98,.42,.14,brass),(-s*.27,1,.09,iron)],1.4)
    scutes(keys,45,114,10,1.41)
    scutes(keys,190,270,14,1.42)
    for i in range(6):
        k=i*.91
        q=[(s*(10+k),-45,77-k*1.8),(s*(20+k),-46,64-k*2.2),(s*(24+k),-47,44-k),
           (s*(33+k*1.9),-39,27+k*.22),(s*(44+k*1.6),-26,29+k*.46),(s*(40+k),-12,47+k)]
        if i in [0,4]: cord(q,1.41,h=55)
        else: sweep(armor if i%2 else bone,[(*p,r) for p,r in zip(q,[.12,1.4,1.1,1.14,1.8,.15])],w=20,flute=5)
    for i in range(13):
        t=i/12
        sweep(bone if i%4 else armor,[(s*(27-t*6),-43,35+t*32,.47),
              (s*(35-t*5),-39,33+t*29,1.15),(s*(44-t*5),-28,34+t*27,1.38),
              (s*(48-t*7),-16,39+t*22,.4)],'肋片',w=14,flat=1.82)
    for j in range(5):
        k=j*1.4
        q=[(s*(49+k*1.8),-42+k,-21),(s*(29+k),-48+k,-3),(s*(20+k),-47+k,16),
           (s*(22+k),-41+k,30),(s*(34+k),-28+k,45)]
        cord(q,1.1+.15*sin(j),m=iron if j%2 else armor,h=51)
    # Rootlets break the waterline.
    for i in range(19):
        x=R(23,61)
        y=R(-57,-36)
        sweep(armor,[(s*(x+R(6,15)),y,-23,2.4),(s*x,y,-12,1.6),(s*(.56*x+7),y+2,0,.9),
                     (s*23,-44,R(10,26),.01)],'汲根',w=11,flute=4)
group('12   盲眼  /  悬髓裂缝')
for s in sides:
    for j in range(9):
        t=j/8
        key=[(s*(.4+2*t),-48,19+t*11,.04),(s*(2+7*t),-54+t*3,36,.8+t*.6),
             (s*(4+12*t),-57+t*11,54,1+t*1.4),(s*(3+9*t),-49+t*7,70,.9+t*.9),
             (s*(1+4*t),-39,86,.5+t*.5),(s*4,-25,102,.01)]
        sweep([bone,iron,brass,armor][j%4],key,'髓鞘',n=71,w=18,flute=5)
    for j in range(22):
        t=j/21
        z=31+t*51
        w=sin(t*pi)**.83
        sweep(bone if j%3 else armor,[(s*(2+5*w),-52-3*w,z-4,.01),(s*(6+6*w),-53+5*t,z-2,.84),
            (s*(11+8*w),-44,z+1,1.28),(s*(10+13*w),-38,z+7,.41)],'横韧片',n=25,w=14,flat=1.35)
    for k in range(4):
        x=1.8+k*1.96
        sweep(armor,[(s*x,-52,10+k*2,.01),(s*(x+1),-51,24,.7),(s*(x+2),-52,38,1.2),(s*13,-44,57,.2)],'感觉须',w=12)
bulb(glass,(0,-52,53),(4.4,5.6,20),'晶囊',40,45,7)
for r,m in [(4.1,brass),(2.85,meat),(1.48,fire)]:
    loop(m,0,-57.5,53,r,r*3.5,.23 if m==fire else .63,'嗅隙',n=181,beats=36,k=.18)
bulb(glass,(0,-57.6,53),(1.34,1.32,5.4),'视漏',32,25)
for j in range(11):
    z=26+j*1.5
    bulb(brass,(0,-53-j*.44,z),(.35+j*.11,.5,.52),'髓节',14,9)
    bulb(fire,(0,-53.45-j*.44,z),(.09,.11,.16),'余热',10,7)


group('13   失语者  /  感压膜')
# A relief grown out of an ellipsoid. The same surface runs from the chin to the crown.
def relief(x,z):
    def g(cx,cz,rx,rz):
        return exp(-((x-cx)/rx)**2-((z-cz)/rz)**2)
    x=abs(x)
    return (1.04*g(0,.02,.53,1.87)+1.06*g(0,-.68,.63,.51)+.23*g(.51,-.76,.32,.29)
            -.24*g(.4,-.94,.21,.135)-.36*g(0,-1.08,.74,.17)
            -.61*g(1.56,.67,1.06,.71)+.43*g(1.52,1.52,1.42,.46)
            +.43*g(2.16,-.38,.93,.74)-.31*g(2.38,-1.74,.75,1.34)
            +.33*g(0,-2,1.74,.96)+.25*g(0,-3.52,1.23,.7)
            -.22*g(0,-2.82,1.15,.3)+.13*g(.19,-1.45,.095,.41)
            +.12*g(1.17,3.72,.22,2.1))
def faceY(x,z):
    return 38-4.45*np.sqrt(np.maximum(.002,1-((z-1.52)/6.1)**2-(x/(4.48+.24*np.minimum(z,1)))**2))-relief(x,z)
z0=13
a,t=np.meshgrid(np.linspace(-pi,pi,200,endpoint=False),np.linspace(-pi/2,pi/2,176))
z=1.52+6.1*sin(t)
x=(4.48+.24*np.minimum(z,1))*cos(t)*sin(a)
y=38-4.45*cos(t)*cos(a)-relief(x,z)*np.maximum(0,cos(a))**.3
grid('无名氏 · 连续面壳',bone,np.stack([x,y,z+z0],2))
for s in sides:
    u=np.linspace(-1,1,51)
    x=s*(1.55+u*1.04)
    z=.64+.18*u+.11*u*u
    y=faceY(x,z)
    h=np.maximum(0,1-u*u)**.65
    tube(iron,np.c_[x,y-.055,z+z0],.43*h,'眶沟',20,flat=.94)
    tube(bone,np.c_[x,y-.19,z+z0],.33*h,'钙化眼膜',22,flat=1.12)
    for sign in sides:
        v=z+sign*.33*h
        tube(armor if sign>0 else brass,np.c_[x,y-.32,v+z0],.081*h,'睑缘',10)
        v=z+sign*.49*h
        tube(bone,np.c_[x,faceY(x,v)-.055,v+z0],.135*h,'睑褶',12)
    bulb(iron,(s*.41,faceY(.41,-.94)-.028,z0-.94),(.126,.087,.066),'气孔',14,9)
    for j in range(4):
        k=j*.32
        sweep(bone if j%2==0 else armor,[(s*(1.5+k),35.5,z0+.7,.025),(s*3.7,34.9,z0+.4-k,.13+k*.19),
            (s*(5.6+k),34.6,z0+1.4-k*1.9,.45),(s*(6.2+2*k),36,z0+4,.32),
            (s*(5+k),36,z0+8,.46),(s*3.5,40,z0+10,0)],'颞管',w=16,flute=4)
    for j in range(7):
        k=j*.37
        key=[(s*(.27+k),35.1+k*.47,z0+1.6+sin(j*.65),.008),(s*(.47+k),33.98+.36*k,z0+4,.19),
             (s*(1.6+k),34+k*.22,z0+7,.31),(s*(2.4+k),36,z0+11,.54),
             (s*(2+k),40,z0+16,.62),(s*(1+k),46,z0+21,.24)]
        sweep([iron,brass,bone,armor][j%4],key,'额冠',w=14,flute=4)
    for j in range(6):
        u=j/5
        cord([(s*(1.1+u),36+u,10),(s*(1.5+u*3),36+u*3,8),
              (s*(1.6+u*5),36+u,4),(s*(4+u*6),39,2),(s*(9+u*5),46,-4)],.25+.18*u,h=32)
u=np.linspace(-1,1,81)
x=u*1.32
z=-2.06+.06*cos(6*u)-.08*exp(-(u/.15)**2)
h=(1-u*u)**1.3
tube(iron,np.c_[x,faceY(x,z)-.084,z+z0],.064*h,'唇缝')
for s in sides:
    v=z+s*(.155-.024*s)*h
    tube(bone,np.c_[x,faceY(x,v)-.061,v+z0],(.149-.027*s)*h,'闭唇',18,flat=1.45)
for j in range(11):
    z=17.2+j*.98
    r=.43+j*.061
    y=34.07+.22*j
    bulb(armor,(0,y,z),(r,.61,r*.83),'额椎',19,13,5)
    loop(bone,0,y-.46,z,r*.54,r*.4,.127,n=33,w=8)
    bulb(iron,(0,y-.5,z),(r*.45,.14,r*.31),'椎孔',12,9)
group('14   心室  /  偏转阀盘')
for i,(r,y,m,w) in enumerate([(5.7,39,meat,1.42),(6.9,38.7,iron,.7),(7.55,39,brass,.29),
            (8.5,39.4,armor,.87),(10.8,41,meat,1.6),(12,41,bone,.43),
            (12.7,41.7,iron,.44),(13.5,42.4,brass,.29),(14.6,43.6,armor,1),
            (16.3,44,bone,1.36),(18,45,iron,.8)]):
    loop(m,0,y,15,r,r*1.05,w,'偏心轮',n=481,w=18,beats=72 if i%2 else 0,tilt=sin(i*1.54)*1.69,k=.08)
for j in range(64):
    a=2*pi*j/64
    p=[(r*sin(a+da),y,15+r*cos(a+da),d) for r,y,da,d in
       [(6.3,40,0,.05),(8,39,.06,.24),(10,38.7,.17,.42),(13,41,.31,.39),(16,42,.38,.58),(20,44,.46,.18)]]
    sweep(bone if j%3 else armor,p,'旋叶',n=32,w=13,flute=4)
    x,y,z,d=p[2]
    bulb(hide,(x,y+.29,z),(.49,.79,.62),'软泡',12,9)
    if j%4==0:
        bulb(fire,(x,y-.49,z),(.085,.12,.086),'微光',9,7)
for s in sides:
    for j in range(9):
        k=j*.86
        q=[(s*(2+k*.28),38,10+k*.26),(s*(6+.63*k),35+k*.3,7+k*.38),
           (s*(10+k*.73),32,9+k*.61),(s*(13+.6*k),28,15+k*.53),
           (s*(15+.4*k),19,17+k*.35)]
        if j%3==0: cord(q,.6,h=54)
        else: sweep(armor if j%2 else bone,[(*p,d) for p,d in zip(q,[.03,.34,.52,.63,1.5])],w=18,flute=6)


group('15   椎管  /  侧廊')
for j,y in enumerate(bays):
    z=rib(y,1)[-1][2]
    bulb(armor,(0,y+4,z-1.8),(3.1,3.25,2.2),'椎体',24,16,6)
    for s in sides:
        key=rib(y,s)
        cables(key,[(s*.91,.52,.23,iron),(s*1.04,.28,.1,brass),(s*.64,.87,.135,armor),
                     (s*.38,.98,.1,brass),(-s*.26,1,.15,iron)],1.22)
        scutes(key,118,217,7,1.25)
        x=abs(key[3][0])
        # Inner vault splits into a window and two load paths.
        sweep(armor,[(s*(x+4),y,-11,2.5),(s*(x-2),y-1,-1,1.5),
            (s*(x-4),y-2,6,1),(s*(x-3),y-2,12,1.4),(s*(x-4),y,17,1.32),
            (s*6,y+1,z-5,.83),(s*2,y+3,z-2,1.43),(0,y+5,z-1,.39)],'次拱',w=24,flute=6)
        for k in range(3):
            q=[(s*(x-3-k*.49),y-2,8),(s*(x-4.3-k*.57),y-2.4,13),
               (s*(x*.58-k*.62),y-1,z-7.4),(s*3,y+1.4,z-4.9+k*.55),(0,y+4,z-3)]
            if k==1: cord(q,.36,h=29)
            else: sweep(bone,[(*p,r) for p,r in zip(q,[.1,.49,.68,.46,.25])],w=14)
        for k in range(5):
            z1=k*1.03+3
            sweep(bone,[(s*(x+.6),y-2,z1+1,.15),(s*(x-2),y-3,z1,.41),
                  (s*(x-4),y-2,z1+.3,.35),(s*(x-4.7),y,z1+1,.01)],n=19,w=12)
        if j%2:
            for k in range(4):
                q=[(s*(x-1),y,14+k),(s*(x-5-k*.56),y-2,9+k*.25),
                   (s*(x-6-k*.5),y-3,4-k*.29),(s*8,y-1,1-k*.4),(s*4.3,y+1,-1-k*.6)]
                if j in (3,11):
                    offset=-4.2 if j==3 else 2.8
                    q=[(a,b+offset*min(i/2,1),c) for i,(a,b,c) in enumerate(q)]
                cord(q,.51-k*.061,h=26)
        if j not in [3,4,10,11]:
            sweep(bone,[(s*3,y,-3,1.4),(s*6,y,-2.5,1),(s*(x-6),y,0,.59),
                    (s*(x-4),y-2,5,1.02),(s*(x-2),y,9,.1)],w=16,flute=6)
        for k in range(3):
            q=[(s*(2+k),y+3,z-1),(s*(1+k*.6),y+5,z-4),(s*(.4+k),y+9,z-3.5),(s*3,y+12,z-1)]
            sweep(iron if k==1 else bone,[(*p,d) for p,d in zip(q,[.61,.49,.35,.18])],guide=up,n=24,w=12)
for s in sides:
    for j in range(6):
        p=[(s*(abs(rib(y,s)[4][0])-1),y,7+j*1.14+1.1*cos(y*.12)) for y in bays]
        tube(iron if j%2 else meat,spline(p,401),.65,'胸导管',14,up,beats=94)
group('16   舌纹  /  侧线')
for s in sides:
    for i in range(7):
        x=2.83+i*.242
        q=np.linspace(-208,43,1281)
        p=np.c_[s*(x+.047*sin(q*.88+i*.3)),q,.024*i+.015*cos(q*2)]
        p[:,2]-=.41*(exp(-((q+19)/1.84)**4)+exp(-((q-23)/1.84)**4))
        tube([brass,iron,armor,bone][i%4],p,.067+i*.019,'触须轨',10,up,beats=251)
    for j,y in enumerate(np.arange(-181,42,2.1)):
        if min(abs(y+19),abs(y-23))<2.4: continue
        q=[(s*1.52,y-1.4,-.09,.025),(s*2.69,y-.41,.03,.094),(s*3.85,y,.21,.18),
           (s*4.36,y,.12,.25),(s*4.5,y-.26,-1,.19),(s*3.2,y,-2,.01)]
        sweep(bone if j%4 else armor,q,'齿缘',n=21,w=11)
        if j%3==0:
            bulb(iron,(s*3.87,y,.3),(.21,.31,.22),'节囊',12,9)
            bulb(fire,(s*3.81,y-.21,.39),(.054,.095,.063),'余烬',10,7)
    for y in np.arange(-166,39,8):
        sweep(armor,[(s*3.94,y,0,.31),(s*4.35,y,-6,.78),(s*6,y+2,-13,1.2),
                     (s*11,y+3,-22,1.42)],'桥墩',n=21,w=16,flute=4)
        sweep(iron,[(s*4.2,y,-1,.18),(s*4.6,y+2,-3,.27),(s*4.6,y+6,-3,.31),
                    (s*4.2,y+8,-1,.18)],'侧索',guide=up,n=24,w=10)
# Interdigitated shallow floor tiles.
for y in np.arange(-165,42,1.36):
    a,b=np.meshgrid(np.linspace(-1,1,33),np.linspace(0,1,7))
    grid('舌甲',armor,np.stack([3.24*a,y+1.326*b+.77*np.sqrt(a*a+.025),.019+.048*sin(pi*b)-.023*a**4],2),False)
group('17   尺度  /  来客')
people=[(-.37,-164),(.55,-5),(-1,29)]
for x,y in people:
    def suit(keys,m):
        sweep(m,[(x+a,y+b,c+.04,r) for a,b,c,r in keys],'来客',n=19,w=14,flat=.76)
    for s in sides:
        suit([(.119*s,.03*s,.9,.105),(.13*s,.073*s,.56,.086),(.143*s,.09*s,.36,.079),(.16*s,.101*s,.081,.056)],iron)
        bulb(iron,(x+s*.16,y+.06+.101*s,.104),(.073,.14,.065),'靴')
        suit([(.191*s,0,1.36,.094),(.265*s,-.024*s,1.16,.074),(.29*s,.047*s,.94,.058),(.3*s,.04*s,.85,.03)],cloth)
        bulb(iron,(x+.3*s,y+.04*s,.877),(.05,.061,.087),'手套')
    suit([(0,0,.69,.001),(0,0,.72,.235),(0,0,1.1,.177),(0,0,1.32,.23),(0,0,1.435,.127),(0,0,1.49,.07)],cloth)
    bulb(iron,(x,y-.139,1.23),(.144,.097,.21),'背包')
    bulb(armor,(x,y,1.62),(.126,.125,.17),'头盔')
    bulb(fire,(x,y-.226,1.31),(.057,.016,.019),'定位灯',12,9)


group('19   睑下神经  /  钙化孔带')
for s in sides:
    # Grooves follow the actual membrane instead of floating in front of it.
    for j in range(5):
        p=spline([(.51+j*.24,1.64),(.73+j*.33,2.78),(1.66+j*.32,4.6),(1.7+j*.14,5.85)],39)
        x,z=p.T
        r=(.023+.034*(j%2))*sin(np.linspace(0,pi,39))**.62
        tube(armor if j%2 else bone,np.c_[s*x,faceY(x,z)-.019,z+z0],r,'额缝',10)
    for j in range(4):
        p=spline([(1.39+j*.33,.21),(2.18+j*.27,-.49),(2.49+j*.146,-1.48),
                  (1.77+j*.14,-2.71),(1.18,-3.81)],66)
        x,z=p.T
        r=(.021+.022*(j%2))*sin(np.linspace(0,pi,len(z)))**.65
        tube(armor if j%2 else bone,np.c_[s*x,faceY(x,z)-.014,z+z0],r,'颊缝',9)
    for j in range(9):
        x,z=2.32-.073*j,-1.18-.137*j
        y=faceY(x,z)
        bulb(iron,(s*x,y-.045,z0+z),(.046,.046,.046),'毛孔',10,7)
    for j in range(6):
        k=j*.18
        sweep(armor if j%2 else brass,[(s*(2.5+k),35.8,12.7,.02),(s*(3.9+k),34.7,12.76+k,.084),
            (s*5.6,34.3,12.9+k,.095),(s*(6+k),34.9,16,.122),(s*6,36,19,.06)],'听神经',w=10)
    for j in range(15):
        t=j/14
        x=s*(3.84+4.63*t)
        y=36.1-1.05*sin(pi*t)+1.53*t
        z=7.41+1.48*t
        bulb(meat,(x,y,z),(.27,.33,.29),'孢膜',14,10,5)
        loop(brass,x,y-.28,z,.14,.14,.045,n=21,w=7)
        bulb(glass,(x,y-.29,z),(.132,.11,.117),'卵',11,9)
    for j in range(6):
        # Paired lateral siphons connect the crest to the lower wing.
        y=-14+j*10
        f=1-j*.044
        q=[(s*18,y+12,104*f),(s*25,y+6,86*f),(s*34,y+3,65*f),
           (s*33,y,49*f),(s*35,y-1,33*f),(s*47,y-1,18*f)]
        cord(q,1.24,h=51,m=iron)
        for k in range(11):
            x,yy,z=spline(q,41)[8+2*k]
            bulb(armor,(x+s*.78,yy,z),(1.49,2.1,1.56),'耳石',14,10,5)
            bulb(iron,(x+s*2.03,yy,z),(.49,1.18,.91),'耳窝',12,9)
    for i in range(4):
        k=i*.43
        q=[(s*9,-33,10+k),(s*(10+k),-42,13+k),(s*(7+k),-48,17+k),
           (s*3,-50,18+k),(0,-50,19+k)]
        cord(q,.31,h=30,m=armor if i%2 else bone)
    # The root bed reaches past the lens.
    for i in range(7):
        k=i*1.35
        key=[(s*(38+k),-232,-6+k,2.4),(s*(27+k),-198,-11+k,2.3),
            (s*(19+k*2),-164,-17+k,1.8),(s*(33+k*2.4),-116,-13+k,1.6),
            (s*(39+k*2.9),-79,-15+k,2.9),(s*(42+k),-36,0,2.3)]
        sweep(iron if i%3 else armor,key,'回流根',n=505,w=19,flute=5,guide=up,beats=88 if i%2 else 0,depth=.043)
        for dx in [-1,1]:
            sweep(brass if i==4 else armor,[(x+dx*r*.58,y,z+r*.76,r*.128) for x,y,z,r in key],'根弦',n=131,w=9,guide=up)
    for i in range(25):
        y=R(-94,48)
        x=R(69,92)
        sweep(iron,[(s*(x+14),y,-21,2.44),(s*x,y+5,-10,1.8),
            (s*(x-10),y+6,R(-7,6),1.25),(s*(x-13),y+8,R(8,26),.01)],'滩刺',w=13,flute=4)


for s in sides:
    for i in range(3):
        t=np.linspace(-188,42,521)
        tube(iron if i else brass,np.c_[np.full_like(t,s*(1.94+.138*i)),t,np.full_like(t,.039)],.038,'纵缝',8,up)
    for j in range(14):
        t=j/13
        q=[(s*(1.52+1.1*t),35.7,10.1),(s*(2.22+1.8*t),34.9,8.7),
           (s*(2.5+4.54*t),34.92+t,6.2),(s*(3.4+5.12*t),36,3.3),(s*(6+5*t),39,1.4)]
        sweep(meat if j%2 else brass,[(*p,r) for p,r in zip(q,[.012,.077,.086,.11,.012])],'滤须',n=34,w=9)


group('20   耳蜗  /  横向通廊')
for y in (-19,23):
    for s in sides:
        a=np.linspace(-.34,pi+.34,45)
        for i in range(9):
            t=np.linspace(0,1,17)[:,None]
            x=s*(6.4+2.94*(i+t))
            r=2.12+.088*cos(t*6*pi)+.11*sin(t*pi)
            v=np.stack(np.broadcast_arrays(x,y+r*cos(a),.72+1.76*r*sin(a)),2)
            grid('内耳薄壁',hide if i in (1,7) else armor,v,False)
            p=np.c_[a*0+x[0,0],y+2.05*cos(a),.72+3.64*sin(a)]
            tube(bone,p,.155+.14*cos(a)**4,'耳廓',12,guide=(1,0,0),flute=4)
            for side in sides:
                bulb(fire,(x[0,0],y+1.74*side,.76),(.05,.077,.11),'听点',10,7)
        bulb(meat,(s*32.4,y,1.4),(.86,2.65,3.37),'鼓膜',28,18,8)


        # Collar continuous over the ear passage, enclosing the roots of the arch.
        a=np.linspace(-.24,pi+.24,49)
        t=np.linspace(0,1,68)[:,None]
        bulge=sin(pi*t)**.65
        x=s*(6.36+15.4*t)
        r=2.26+1.43*bulge+.132*sin(17*pi*t)
        grid('耳甲',armor,np.stack(np.broadcast_arrays(x,y+r*cos(a),.7+1.81*r*sin(a)),2),False)
        for k in range(9):
            u=.043+k*.087
            d=2.26+1.43*sin(pi*u)**.65
            p=np.c_[a*0+s*(6.36+15.4*u),y+d*cos(a),.7+1.81*d*sin(a)]
            tube(bone if k%3==0 else iron,p,.16+.11*cos(a)**2,'听骨环',14,guide=(1,0,0),flute=5)


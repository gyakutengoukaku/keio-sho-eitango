from s import *
import numpy as np
GOLD=(1,.62,.22);NAVY=(.004,.012,.05)
def grid(n,m,x0,x1,y0,y1,fz,mt,yp=1):
    xs=np.linspace(x0,x1,n);t=np.linspace(0,1,m)**yp;ys=y0+(y1-y0)*t
    X,Y=np.meshgrid(xs,ys);Z=fz(X,Y);V=np.stack([X,Y,Z],-1).reshape(-1,3)
    i=np.arange(n*m).reshape(m,n);F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)
    return mesh('g',V.tolist(),F.tolist(),mt)
rng=np.random.default_rng(3)
def waves(X,Y,n=60,lo=.4,hi=6,amp=.02,seed=1,spread=1.2):
    r=np.random.default_rng(seed);Z=0
    for _ in range(n):
        L=lo*(hi/lo)**r.random();a=r.normal(0,spread)+math.pi/2;k=2*math.pi/L
        Z=Z+amp*L**.9*np.sin(k*(X*np.cos(a)+Y*np.sin(a))+r.random()*7)
    return Z
def fbm(X,Y,f=1,o=6,seed=0,ridge=False):
    r=np.random.default_rng(seed);out=0;a=1
    for k in range(o):
        fx=X*f;fy=Y*f;xi=np.floor(fx).astype(int);yi=np.floor(fy).astype(int);u=fx-xi;v=fy-yi;u=u*u*u*(u*(6*u-15)+10);v=v*v*v*(v*(6*v-15)+10)
        P=r.random((256,256));h=lambda i,j:P[i%256,j%256]
        n=(h(xi,yi)*(1-u)+h(xi+1,yi)*u)*(1-v)+(h(xi,yi+1)*(1-u)+h(xi+1,yi+1)*u)*v
        out=out+a*((1-abs(2*n-1))**2 if ridge else n);a*=.5;f*=2.03
    return out
def emi(col,st):
    m=bpy.data.materials.new('e');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();e=nt.nodes.new('ShaderNodeEmission');o=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(e.outputs[0],o.inputs[0]);e.inputs[0].default_value=(*col,1);e.inputs[1].default_value=st;return m,e,nt
def sphere(loc,r,m,seg=48):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,radius=r,location=loc);o=bpy.context.object;o.data.materials.append(m);o.data.shade_smooth();return o
def box(loc,dim,m,bev=.01):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.scale=dim;bpy.ops.object.transform_apply(location=False,scale=True);o.data.materials.append(m)
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3
    return o
def fog(dens,loc=(0,0,0),size=100,ani=.6,col=(1,1,1)):
    m=bpy.data.materials.new('f');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();v=nt.nodes.new('ShaderNodeVolumeScatter');o=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(v.outputs[0],o.inputs[1]);v.inputs['Density'].default_value=dens;v.inputs['Anisotropy'].default_value=ani;v.inputs[0].default_value=(*col,1)
    return box(loc,size if isinstance(size,tuple) else (size,)*3,m,0)

def soft(loc,dim,c,e):
    m,em,nt=emi(c,e);tc=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeVectorMath');mp.operation='MULTIPLY_ADD';mp.inputs[1].default_value=(2,2,0);mp.inputs[2].default_value=(-1,-1,0);ln=nt.nodes.new('ShaderNodeVectorMath');ln.operation='LENGTH';mr=nt.nodes.new('ShaderNodeMapRange');mr.interpolation_type='SMOOTHERSTEP';mr.inputs[1].default_value=1;mr.inputs[2].default_value=0;mr.inputs[4].default_value=e
    nt.links.new(tc.outputs['UV'],mp.inputs[0]);nt.links.new(mp.outputs[0],ln.inputs[0]);nt.links.new(ln.outputs[1],mr.inputs[0]);nt.links.new(mr.outputs[0],em.inputs[1])
    bpy.ops.mesh.primitive_plane_add(size=1,location=loc,rotation=(R(90),0,0));o=bpy.context.object;o.scale=(*dim,1);o.data.materials.append(m);o.visible_camera=False;return o
def sky(hor,zen,st,p=.35):
    s=bpy.context.scene;nt=s.world.node_tree;b=nt.nodes.get('Background') or nt.nodes.new('ShaderNodeBackground')
    out=nt.nodes.get('World Output') or nt.nodes.new('ShaderNodeOutputWorld');nt.links.new(b.outputs[0],out.inputs[0])
    g=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');r=nt.nodes.new('ShaderNodeValToRGB');nt.links.new(g.outputs['Generated'],sp.inputs[0]);nt.links.new(sp.outputs[2],r.inputs[0]);nt.links.new(r.outputs[0],b.inputs[0]);b.inputs[1].default_value=st
    r.color_ramp.interpolation='EASE';e=r.color_ramp.elements;e[0].position=0;e[0].color=(*hor,1);e[1].position=p;e[1].color=(*zen,1);return b

def moon(st):
    sky((.010,.022,.062),(.0008,.003,.014),1 if st else .5,.32)
    cam((0,0,2.2),(0,60,9.3),42)
    m,p,nt=mat('sea',Base_Color=(.002,.006,.02),Roughness=.09,IOR=1.33)
    grid(700,1100,-60,60,3,900,lambda X,Y:waves(X,Y,90,.25,9,.0105,2)*np.clip(1.1-Y/700,.2,1),m,3)
    m,e,nt=emi((1,.93,.78),2.2 if st else .16)
    tc=nt.nodes.new('ShaderNodeTexCoord');n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.6;n.inputs['Detail'].default_value=9;n.inputs['Roughness'].default_value=.55;r=nt.nodes.new('ShaderNodeValToRGB');nt.links.new(tc.outputs['Object'],n.inputs[0]);nt.links.new(n.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],e.inputs[0]);r.color_ramp.elements[0].position=.36;r.color_ramp.elements[0].color=(.42,.36,.27,1);r.color_ramp.elements[1].position=.6;r.color_ramp.elements[1].color=(1,.90,.70,1);r.color_ramp.elements[0].position=.40
    lw=nt.nodes.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.35;mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[3].default_value=e.inputs[1].default_value;mr.inputs[4].default_value=e.inputs[1].default_value*.45;nt.links.new(lw.outputs[1],mr.inputs[0]);nt.links.new(mr.outputs[0],e.inputs[1])
    o=sphere((0,600,92),34,m,96);o.scale=(1,1,1);o.data.transform(__import__('mathutils').Matrix.Scale(1,4));nt.nodes['Noise Texture'].inputs['Scale'].default_value=.03
    o.visible_glossy=False
    light('SUN',(0,600,92),(0,0,0),(2.6 if st else .03),(1,.82,.55),R(2.2))
def fire(st):
    world((.002,.004,.014),1)
    cam((0,-4.2,1.5),(0,1.2,1.75),50,.55,2.7)
    m,p,nt=mat('coal',Base_Color=(.012,.010,.010),Roughness=.8)
    tc=nt.nodes.new('ShaderNodeTexCoord');v=nt.nodes.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=1.7
    n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.2;n.inputs['Detail'].default_value=8
    mx=nt.nodes.new('ShaderNodeVectorMath');mx.operation='MULTIPLY_ADD';nt.links.new(n.outputs[1],mx.inputs[0]);mx.inputs[1].default_value=(.45,)*3;nt.links.new(tc.outputs['Object'],mx.inputs[2]);nt.links.new(mx.outputs[0],v.inputs['Vector'])
    r=nt.nodes.new('ShaderNodeValToRGB');nt.links.new(v.outputs[0],r.inputs[0]);e=r.color_ramp.elements;e[0].position=0;e[0].color=(1,.24,.03,1);e[1].position=.075;e[1].color=(0,0,0,1);q=e.new(.018);q.color=(.55,.05,.003,1)
    n2=nt.nodes.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=.8;m2=nt.nodes.new('ShaderNodeMapRange');m2.inputs[1].default_value=.44;m2.inputs[2].default_value=.70;m2.inputs[3].default_value=.0;m2.inputs[4].default_value=9 if st else 1.1;nt.links.new(tc.outputs['Object'],n2.inputs[0]);nt.links.new(n2.outputs[0],m2.inputs[0])
    nt.links.new(r.outputs[0],p.inputs['Emission Color']);nt.links.new(m2.outputs[0],p.inputs['Emission Strength'])
    b=nt.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=1;b.inputs['Distance'].default_value=.14;r2=nt.nodes.new('ShaderNodeMapRange');r2.inputs[2].default_value=.14;nt.links.new(v.outputs[0],r2.inputs[0]);
    n3=nt.nodes.new('ShaderNodeTexNoise');n3.inputs['Scale'].default_value=14;n3.inputs['Detail'].default_value=8;ad=nt.nodes.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';nt.links.new(n3.outputs[0],ad.inputs[0]);ad.inputs[1].default_value=.35;nt.links.new(r2.outputs[0],ad.inputs[2]);nt.links.new(ad.outputs[0],b.inputs['Height']);nt.links.new(b.outputs[0],p.inputs['Normal'])
    grid(300,400,-6,6,-4,12,lambda X,Y:fbm(X+50,Y+50,.8,5,4)*.5-.5,m)
    if st:
        rr=random.Random(8)
        for i in range(150):
            m,e,nt=emi((1,rr.uniform(.2,.42),.05),rr.uniform(4,40));y=rr.uniform(-2.6,5);d=y+4.2;h=rr.random()**1.7
            o=sphere((rr.uniform(-.26,.26)*d,y,.35+h*(.30*d+.9)),rr.uniform(.0025,.0065)*(1+d*.12),m,8);o.scale=(1,1,rr.uniform(1,3.2));o.rotation_euler=(rr.uniform(-.6,.6),rr.uniform(-.6,.6),0)
    light('AREA',(-3,3,5),(0,1,0),170,(.25,.4,1),4)
def water(st):
    world((.002,.006,.022),1)
    cam((0,-5.2,1.75),(0,.6,.42),50,1.8,5.3)
    m,p,nt=mat('w',Base_Color=(.001,.005,.02),Roughness=.03,IOR=1.33,Specular_IOR_Level=.9)
    def f(X,Y):
        r=np.hypot(X,Y);return .034*np.sin(9.5*r-1)*np.exp(-r*.62)*np.clip(r*2.2,0,1)*(r<5.2)+waves(X,Y,24,.7,5,.0007,3)
    grid(900,1300,-7,7,-5,14,f,m)
    if st:
        pass
    # 光: 奥の横長の金の帯と、上の紺の面
    def strip(z,h,e,c,y=13,w=9,x=0):
        mm,_,_=emi(c,e);o=box((x,y,z),(w,.05,h),mm,0);o.visible_camera=False;return o
    soft((0,13,2.6),(15,5),(1,.56,.20),4.2 if st else .3);soft((0,14,7.5),(26,5),(1,.72,.42),1.3 if st else .1);soft((0,16,15),(46,16),(.05,.14,.75),.35)
def ginkgo(st):
    world((.003,.008,.03),1)
    cam((0,-6,0),(0,0,0),70,1.6,6)
    m=bpy.data.materials.new('leaf');m.use_nodes=True;nt=m.node_tree;p=nt.nodes['Principled BSDF'];p.inputs['Roughness'].default_value=.42;p.inputs['Base Color'].default_value=(.75,.40,.02,1)
    tr=nt.nodes.new('ShaderNodeBsdfTranslucent');tr.inputs[0].default_value=(1,.55,.03,1);mx=nt.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.55;nt.links.new(p.outputs[0],mx.inputs[1]);nt.links.new(tr.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],nt.nodes['Material Output'].inputs[0])
    at=nt.nodes.new('ShaderNodeAttribute');at.attribute_name='c';mc=nt.nodes.new('ShaderNodeMixRGB');mc.blend_type='MULTIPLY';mc.inputs[0].default_value=1;mc.inputs[1].default_value=(.95,.50,.025,1);nt.links.new(at.outputs[0],mc.inputs[2]);nt.links.new(mc.outputs[0],p.inputs[0]);nt.links.new(mc.outputs[0],tr.inputs[0])
    def leaf(seed,cup,notch=.32):
        r=np.random.default_rng(seed);na,nr=361,70;a=np.linspace(-1,1,na);ph=r.random(6)*7
        A=a*1.12  # 半角
        edge=1-.10*abs(a)**3+.018*np.sin(a*17+ph[0])+.013*np.sin(a*31+ph[1])+.008*np.sin(a*67+ph[2])-notch*np.exp(-(abs(a-.02)/.035)**1.15)-.10*np.exp(-((a+.52)/.02)**2)-.07*np.exp(-((a-.47)/.018)**2)
        edge*=1-np.clip((abs(a)-.93)/.07,0,1)**2*.25
        V=[];C=[]
        for j in range(nr):
            t=j/(nr-1);rad=.03+t*(edge)*1.0
            vein=np.sin(a*150*(1 if t>.45 else 1)+ph[3]);vein2=np.abs(np.sin(a*75+ph[3]))
            z=cup*(rad**2)*(.5+a**2*.9)+.05*np.sin(a*5+ph[4])*rad**2+.05*np.sin(a*9+ph[5])*rad**3+.0016*vein*min(1,t*3)
            V+=list(zip(np.sin(A)*rad,z,np.cos(A)*rad));c=.84+.16*vein2**.7;c=c*(1-.35*max(0,t-.93)/.07);C+=c.tolist()
        F=[[j*na+i,j*na+i+1,(j+1)*na+i+1,(j+1)*na+i] for j in range(nr-1) for i in range(na-1)]
        o=mesh('leaf',[tuple(map(float,x)) for x in V],F,m);at=o.data.color_attributes.new('c','FLOAT_COLOR','POINT');at.data.foreach_set('color',np.repeat(np.array(C)[:,None],4,1).ravel())
        cu=bpy.data.curves.new('s','CURVE');cu.dimensions='3D';cu.bevel_depth=.017;sp=cu.splines.new('BEZIER');sp.bezier_points.add(1);b=sp.bezier_points;b[0].co=(0,0,.05);b[1].co=(.16,-.1,-.85);b[0].handle_left=(0,0,.1);b[0].handle_right=(0,0,-.3);b[1].handle_left=(.02,-.06,-.6);b[1].handle_right=(.2,-.1,-1);b[1].radius=.8
        so=bpy.data.objects.new('s',cu);bpy.context.collection.objects.link(so);cu.materials.append(m);so.parent=o;return o
    o=leaf(1,.28);o.location=(.12,0,-1.2);o.rotation_euler=(R(-16),R(-15),R(18));o.scale=(1.02,)*3
    rr=random.Random(11)
    for i,(x,y,z,s) in enumerate([(-1.5,2.8,1.9,.7),(1.7,3.4,-2.2,.75),(1.35,5,2.7,.8),(-2.3,5.5,-1.7,.9),(.9,-2.6,-1.25,.5),(-.95,-2.9,.98,.42),(2.6,7,.8,.8),(-.4,8,-3.4,.9)]):
        q=leaf(i+5,rr.uniform(.1,.5));q.location=(x,y,z);q.scale=(s,)*3;q.rotation_euler=(rr.uniform(-1,1),rr.uniform(-3,3),rr.uniform(-1,1))
    light('AREA',(2.2,4.5,2.5),(0,0,-.6),(900 if st else 60),(1,.74,.4),1.6);light('AREA',(-3,-3,3),(0,0,-.6),(70 if st else 7),(1,.86,.65),2);light('AREA',(-4,2,-2),(0,0,-.6),26,(.2,.38,1),3)
def gate(st):
    world((.002,.004,.014),1)
    cam((0,-13,1.9),(0,0,3.6),38)
    m,p,nt=mat('iron',Base_Color=(.02,.035,.085),Metallic=1,Roughness=.36)
    tc=nt.nodes.new('ShaderNodeTexCoord');n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=3;n.inputs['Detail'].default_value=10;mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[3].default_value=.24;mr.inputs[4].default_value=.52;nt.links.new(tc.outputs['Object'],n.inputs[0]);nt.links.new(n.outputs[0],mr.inputs[0]);nt.links.new(mr.outputs[0],p.inputs['Roughness'])
    b=nt.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=.12;b.inputs['Distance'].default_value=.02;nt.links.new(n.outputs[0],b.inputs['Height']);nt.links.new(b.outputs[0],p.inputs['Normal'])
    g,_,_=mat('gold',Base_Color=(.9,.52,.16),Metallic=1,Roughness=.24)
    gap=.075 if st else .012
    for s in(-1,1):
        W=3.1;cx=s*(gap+W/2);box((cx,0,5),(W,.28,10),m,.02)
        for z,h in((1.35,1.9),(3.75,2.3),(6.25,2.1),(8.6,1.9)):
            for k in(-1,1):
                x=cx+k*.74;box((x,-.17,z),(1.16,.1,h),m,.035);box((x,-.235,z),(.86,.08,h-.3),m,.05)
        box((s*(gap+.045),-.17,5),(.05,.1,10),g,.012)
        for z in(.2,2.45,5.05,7.45,9.8):box((cx,-.16,z),(W,.05,.05),g,.012)
        box((s*(gap+W+.5),-.2,5),(.9,.8,10),m,.03);bpy.ops.mesh.primitive_torus_add(location=(s*(gap+.42),-.36,3.05),rotation=(R(90),0,0),major_radius=.19,minor_radius=.028,major_segments=64);bpy.context.object.data.materials.append(g);bpy.context.object.data.shade_smooth();sphere((s*(gap+.42),-.27,3.27),.06,g)
    f,p,nt=mat('floor',Base_Color=(.006,.008,.014),Roughness=.16)
    n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=9;n.inputs['Detail'].default_value=8;b=nt.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=.16;b.inputs['Distance'].default_value=.03;nt.links.new(n.outputs[0],b.inputs['Height']);nt.links.new(b.outputs[0],p.inputs['Normal'])
    box((0,-4,-.05),(40,30,.1),f,0)
    mm,_,_=emi((1,.66,.28),45 if st else 3);box((0,1.2,5),(1.2,.1,11),mm,0)
    fog(.006 if st else .003,(0,-6.2,6),(14,11.6,13),.55)
    light('AREA',(-5,-8,9),(0,0,4),(900 if st else 330),(.35,.5,1),2,6);light('AREA',(5,-9,5),(0,0,3),(520 if st else 60),(1,.72,.42),1,5)
def hills(st):
    sky((.80,.30,.085) if st else (.035,.05,.12),(.003,.010,.045) if st else (.0015,.005,.024),.62 if st else .5,.23)
    cam((0,0,15),(0,60,20.5),58)
    N=8;far=np.array((.20,.095,.075) if st else (.012,.020,.055));near=np.array((.0012,.0035,.017) if st else (.0008,.002,.009));mist=np.array((.50,.20,.08) if st else (.022,.035,.085))
    for i in range(N):
        y=30+i*i*9+i*14;t=(i/(N-1))**1.15
        w=40+y*.5;xs=np.linspace(-w,w,2600);s=.9/(18+i*8)
        n=(fbm(xs+i*133+500,xs*0+i*7,s,3,i+2)-.9)*(8+i*3.6)+(fbm(xs+i*71+500,xs*0+3,s*4,8,i+30,True)-.9)*(1.5+i*.55)
        top=n+3.2+i*2.5;c=near*(1-t)+far*t;H=7+i*4.5
        m,e,nt=emi((1,1,1),1);tc=nt.nodes.new('ShaderNodeAttribute');tc.attribute_name='c';nt.links.new(tc.outputs[0],e.inputs[0])
        rows=[0,.02,.10,.25,.5,1];V=[];C=[]
        for q in rows:
            V+=[(x,y,z-q*H) for x,z in zip(xs,top)];k=q**1.1*(.03+.8*t);rim=(1.35 if q==0 else 1);C+=[(*(c*rim*(1-k)+mist*k*(.35+.65*t)),1)]*len(xs)
        V+=[(x,y,-60) for x in xs];C+=[C[-1]]*len(xs);M=len(xs)
        F=[(a*M+b,a*M+b+1,(a+1)*M+b+1,(a+1)*M+b) for a in range(len(rows)) for b in range(M-1)]
        o=mesh('h',V,F,m,False);at=o.data.color_attributes.new('c','FLOAT_COLOR','POINT');at.data.foreach_set('color',np.array(C).ravel())
def leafcard(m,name,pts,rr,sz):
    # 銀杏の葉(扇形)をまとめて1つの網に
    n=len(pts);q=rr.normal(size=(n,3));q/=np.linalg.norm(q,axis=1)[:,None];t=rr.normal(size=(n,3));t-=(t*q).sum(1)[:,None]*q;t/=np.linalg.norm(t,axis=1)[:,None];b=np.cross(q,t)
    a=np.array([-1.0,-.5,-.06,.06,.5,1.0]);ra=np.array([.86,1,.98,.98,1,.86]);s=(sz*rr.uniform(.7,1.25,n))[:,None]
    V=[pts];
    for x,rd in zip(a,ra):V.append(pts+s*rd*(np.sin(x)*t+np.cos(x)*b+.18*x*x*q))
    V=np.stack(V,1).reshape(-1,3);B=np.arange(n)[:,None]*7;F=np.concatenate([B+[0,1,2],B+[0,2,3],B+[0,4,5],B+[0,5,6]]);o=mesh(name,V.tolist(),F.tolist(),m,False)
    c=np.repeat(rr.uniform(.45,1.1,n),7);at=o.data.color_attributes.new('c','FLOAT_COLOR','POINT');at.data.foreach_set('color',np.repeat(c[:,None],4,1).ravel());return o
def avenue(st,gold=1,home=0):
    # st 0=夜明け前 1=朝日  gold 0=まだ色づかない 1=黄葉
    sky((.85,.36,.12) if st else (.05,.06,.13),(.004,.018,.085) if st else (.002,.007,.035),.9 if st else .6,.36)
    cam((0,-7,1.75),(0,40,6.9),40,2.8,22) if not home else cam((0,-9,1.8),(0,40,6.3),31,2.8,20)
    m=bpy.data.materials.new('lf');m.use_nodes=True;nt=m.node_tree;p=nt.nodes['Principled BSDF'];p.inputs['Roughness'].default_value=.5
    base=(.95,.50,.03,1) if gold else (.05,.11,.30,1)
    tr=nt.nodes.new('ShaderNodeBsdfTranslucent');mx=nt.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.55;nt.links.new(p.outputs[0],mx.inputs[1]);nt.links.new(tr.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],nt.nodes['Material Output'].inputs[0])
    at=nt.nodes.new('ShaderNodeAttribute');at.attribute_name='c';mc=nt.nodes.new('ShaderNodeMixRGB');mc.blend_type='MULTIPLY';mc.inputs[0].default_value=1;mc.inputs[1].default_value=base;nt.links.new(at.outputs[0],mc.inputs[2]);nt.links.new(mc.outputs[0],p.inputs[0]);nt.links.new(mc.outputs[0],tr.inputs[0])
    bark,_,_=mat('bark',Base_Color=(.03,.026,.028),Roughness=.9)
    trees=[]
    for k in range(3):
        rr=np.random.default_rng(40+k);P=[];cu=bpy.data.curves.new('b','CURVE');cu.dimensions='3D';cu.bevel_depth=1;cu.bevel_resolution=3
        def line(ps,rs):
            sp=cu.splines.new('POLY');sp.points.add(len(ps)-1)
            for q,a,r_ in zip(sp.points,ps,rs):q.co=(*a,1);q.radius=r_
        H=12.5;line([(.12*math.sin(z*.7+k),.1*math.cos(z*.9+k),z) for z in np.linspace(0,H,14)],np.linspace(.27,.03,14))
        for i in range(46):
            z=rr.uniform(3.0,H-.5);an=rr.random()*2*math.pi;L=(1-(z-2.6)/(H-1.6))**.7*rr.uniform(2.0,3.5)+.35;up=rr.uniform(.35,.8);n=8;t=np.linspace(0,1,n)
            ps=np.stack([np.cos(an+t*.4)*t*L,np.sin(an+t*.4)*t*L,z+up*t*L-.15*t*t*L],1);line(ps.tolist(),np.linspace(.07,.012,n)*(L/2.5))
            for q in range(int(150*L)):
                u_=rr.uniform(.18,1.04);c=np.array([np.interp(u_,t,ps[:,d]) for d in range(3)]);P.append(c+rr.normal(0,.27,3))
        o=bpy.data.objects.new('b',cu);bpy.context.collection.objects.link(o);cu.materials.append(bark);l=leafcard(m,'l',np.array(P),rr,.105);trees.append((o,l));o.location=l.location=(0,-500,0)
    rr=np.random.default_rng(9)
    for i in range(17):
        for s in(-1,1):
            o,l=trees[(i*2+(s>0)+i//3)%3];an=rr.random()*6;sc=rr.uniform(.92,1.1)
            for src in(o,l):
                c=src.copy();bpy.context.collection.objects.link(c);c.location=(s*(5.0+rr.uniform(-.15,.15)),1.5+i*5.6,0);c.rotation_euler=(0,0,an);c.scale=(sc,)*3
    g,p,nt=mat('road',Base_Color=(.035,.04,.055),Roughness=.38)
    n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=60;n.inputs['Detail'].default_value=6;b=nt.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=.35;b.inputs['Distance'].default_value=.02;tc=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(tc.outputs['Object'],n.inputs[0]);nt.links.new(n.outputs[0],b.inputs['Height']);nt.links.new(b.outputs[0],p.inputs['Normal'])
    box((0,90,-.05),(300,220,.1),g,0)
    N=60000;x=np.concatenate([rr.normal(0,1.5,N//2)*rr.choice([-1,1],N//2)+rr.choice([-5,5],N//2),rr.uniform(-9,9,N//2)]);y=-6+100*rr.random(N)**1.6;pts=np.stack([x,y,rr.uniform(.01,.05,N)],1);keep=(abs(x)>1.6)|(rr.random(N)<.35);leafcard(m,'fall',pts[keep],rr,.075)
    if st:mm,_,_=emi((1,.80,.50),30);sphere((0,400,31),9,mm,48)
    light('SUN',(0,400,33 if st else 60),(0,0,0),(7 if st else .1),(1,.66,.34) if st else (.5,.6,1),R(1.5))
    light('AREA',(0,-14,14),(0,14,4),(900 if st else 500),(.35,.5,1),12)
    fog(.0032 if st else .003,(0,60,8),(60,170,24),.72,(1,.88,.74))
def home_g(st):avenue(1,1,1)
def home_b(st):avenue(1,0,1)
S=dict(moon=moon,fire=fire,water=water,ginkgo=ginkgo,gate=gate,hills=hills,avenue=avenue,home_g=home_g,home_b=home_b)
if __name__=='__main__':
    n=sys.argv[1].split(',');st=[int(c) for c in sys.argv[2]];w=int(sys.argv[3]);sp=int(sys.argv[4])
    for k in n:
        for t in st:
            try:random.seed(1);reset(w,round(w*(1.077 if 'home' in k else 2.1667)),sp);S[k](t);render(f'/home/user/b3/o/{k}{t}.png')
            except Exception as ex:import traceback;traceback.print_exc()

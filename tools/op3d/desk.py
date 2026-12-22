# 慶應商 英単語のオープニング: 夜の机、開いた辞書の上の金の懐中時計（9:58＝試験開始の直前）。a=灯りが入る前、b=灯りが入った後
# 使い方: v/bin/python desk.py <a|b|h> <w> <h> <samples> out.png   (h=ホーム用の横長の画角)
import sys,math
from s import *
from math import radians as R
import numpy as np
def box(loc,dim,m,bev=.01):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.scale=dim;bpy.ops.object.transform_apply(location=False,scale=True);o.data.materials.append(m)
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3
    return o
from mathutils import Vector,Matrix
kind,W,H,SP,OUT=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
lit=kind not in ('a','ha')
s=reset(W,H,SP)
world((.004,.008,.022),.25 if lit else .2)

def tex_wood(nt,p):
    tc=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,9,1)
    wv=nt.nodes.new('ShaderNodeTexWave');wv.inputs['Scale'].default_value=.35;wv.inputs['Distortion'].default_value=9;wv.inputs['Detail'].default_value=6;wv.inputs['Detail Roughness'].default_value=.7
    cr=nt.nodes.new('ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].color=(.010,.0045,.0022,1);e[1].color=(.05,.022,.010,1)
    nt.links.new(tc.outputs['Object'],mp.inputs[0]);nt.links.new(mp.outputs[0],wv.inputs[0]);nt.links.new(wv.outputs[0],cr.inputs[0]);nt.links.new(cr.outputs[0],p.inputs['Base Color'])
# 机
m,p,nt=mat('wood',Roughness=.32,Coat_Weight=.6,Coat_Roughness=.12);tex_wood(nt,p)
box((0,0,-.5),(200,200,1),m,0)

# 開いた本(左右2枚の紙の束、のどに向かって沈む)
def paper_mat():
    m,p,nt=mat('paper',Base_Color=(.80,.74,.60),Roughness=.75)
    p.inputs['Subsurface Weight'].default_value=.08
    tc=nt.nodes.new('ShaderNodeTexCoord');sx=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Object'],sx.inputs[0])
    # 行: y方向の縞 × 語の切れ目(xのノイズ)
    m1=nt.nodes.new('ShaderNodeMath');m1.operation='MULTIPLY';m1.inputs[1].default_value=2*math.pi/0.30;nt.links.new(sx.outputs['Y'],m1.inputs[0])
    sn=nt.nodes.new('ShaderNodeMath');sn.operation='SINE';nt.links.new(m1.outputs[0],sn.inputs[0])
    st=nt.nodes.new('ShaderNodeMapRange');st.inputs[1].default_value=.70;st.inputs[2].default_value=.92;nt.links.new(sn.outputs[0],st.inputs[0])
    nz=nt.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=2.2;nz.inputs['Detail'].default_value=2
    mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(7,.6,1);nt.links.new(tc.outputs['Object'],mp.inputs[0]);nt.links.new(mp.outputs[0],nz.inputs[0])
    wd=nt.nodes.new('ShaderNodeMapRange');wd.inputs[1].default_value=.42;wd.inputs[2].default_value=.5;nt.links.new(nz.outputs[0],wd.inputs[0])
    # 余白: |x| が 1.2〜7.8 の間、y は -10〜10 の間だけ字がある
    ax=nt.nodes.new('ShaderNodeMath');ax.operation='ABSOLUTE';nt.links.new(sx.outputs['X'],ax.inputs[0])
    g1=nt.nodes.new('ShaderNodeMath');g1.operation='GREATER_THAN';g1.inputs[1].default_value=1.3;nt.links.new(ax.outputs[0],g1.inputs[0])
    g2=nt.nodes.new('ShaderNodeMath');g2.operation='LESS_THAN';g2.inputs[1].default_value=7.6;nt.links.new(ax.outputs[0],g2.inputs[0])
    ay=nt.nodes.new('ShaderNodeMath');ay.operation='ABSOLUTE';nt.links.new(sx.outputs['Y'],ay.inputs[0])
    g3=nt.nodes.new('ShaderNodeMath');g3.operation='LESS_THAN';g3.inputs[1].default_value=10.2;nt.links.new(ay.outputs[0],g3.inputs[0])
    mul=lambda a,b:(lambda n:(nt.links.new(a,n.inputs[0]),nt.links.new(b,n.inputs[1]),n)[2])(nt.nodes.new('ShaderNodeMath'))
    a=mul(st.outputs[0],wd.outputs[0]);a.operation='MULTIPLY';b=mul(a.outputs[0],g1.outputs[0]);b.operation='MULTIPLY';c=mul(b.outputs[0],g2.outputs[0]);c.operation='MULTIPLY';d=mul(c.outputs[0],g3.outputs[0]);d.operation='MULTIPLY'
    mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs['A'].default_value=(.80,.74,.60,1);mx.inputs['B'].default_value=(.52,.46,.38,1)
    f=nt.nodes.new('ShaderNodeMath');f.operation='MULTIPLY';f.inputs[1].default_value=.85;nt.links.new(d.outputs[0],f.inputs[0]);nt.links.new(f.outputs[0],mx.inputs['Factor'])
    nt.links.new(mx.outputs['Result'],p.inputs['Base Color'])
    return m
pm=paper_mat()
def page(side):
    n,mm=90,60;xs=np.linspace(0,9,n);ys=np.linspace(-12,12,mm);V=[];F=[]
    for j,y in enumerate(ys):
        for i,x in enumerate(xs):
            z=1.6*(1-np.exp(-x/0.9))-0.05*x+.15*np.exp(-((x-8.6)/0.6)**2)*0
            V.append((side*x,y,z+0.0))
    for j in range(mm-1):
        for i in range(n-1):
            a=j*n+i;f=[a,a+1,a+n+1,a+n]
            F.append(f if side>0 else f[::-1])
    o=mesh('pg',V,F,pm);o.modifiers.new('sol','SOLIDIFY').thickness=0.9
    return o
L=page(-1);Rr=page(1)
# 表紙(紺の布)
cm,cp,_=mat('cloth',Base_Color=(.008,.018,.06),Roughness=.7,Sheen_Weight=.6)
box((0,0,.05),(19.4,25,.3),cm,.08)
bk=bpy.data.objects
for o in (L,Rr):o.location=(0,0,.25)
book_rot=R(-8)
for o in list(bpy.data.objects):
    if o.name.startswith(('pg','Cube')) and o.location.z<1 and o.dimensions.x<30:
        o.rotation_euler.z+=book_rot

# 懐中時計
gold,gp,_=mat('gold',Base_Color=(1.0,.72,.36),Metallic=1,Roughness=.16)
dark,_,_=mat('steel',Base_Color=(.01,.015,.05),Metallic=1,Roughness=.25)
enam,_,_=mat('enamel',Base_Color=(.92,.89,.82),Roughness=.18,Coat_Weight=1,Coat_Roughness=.02)
C=Vector((3.9,-2.2,2.12));tilt=Matrix.Rotation(R(-4),4,'Y')
def at(o):o.location=C+o.location;return o
bpy.ops.mesh.primitive_cylinder_add(vertices=128,radius=2.5,depth=.55,location=(0,0,0));case=bpy.context.object;case.data.materials.append(gold);bv=case.modifiers.new('b','BEVEL');bv.width=.22;bv.segments=8;case.data.shade_smooth();at(case)
bpy.ops.mesh.primitive_torus_add(major_radius=2.35,minor_radius=.13,major_segments=128,minor_segments=24,location=(0,0,.3));bz=bpy.context.object;bz.data.materials.append(gold);bz.data.shade_smooth();at(bz)
bpy.ops.mesh.primitive_cylinder_add(vertices=128,radius=2.26,depth=.04,location=(0,0,.29));fc=bpy.context.object;fc.data.materials.append(enam);at(fc)
for k in range(60):
    a=math.pi/2-k*math.pi/30;big=k%5==0;r=1.95 if big else 2.03
    o=box((r*math.cos(a),r*math.sin(a),.325),(.30 if big else .1,.07 if big else .025,.02),dark,0);o.rotation_euler.z=a;at(o)
# 小さい秒針の窓
bpy.ops.mesh.primitive_torus_add(major_radius=.42,minor_radius=.012,location=(0,-1.15,.315));sr=bpy.context.object;sr.data.materials.append(dark);at(sr)
def hand(ang,ln,wd,z):
    a=math.pi/2-ang;o=box((ln/2*math.cos(a),ln/2*math.sin(a),z),(ln,wd,.02),dark,0);o.rotation_euler.z=a;return at(o)
# ローマ数字
fnt=bpy.data.fonts.load('/home/user/op3d/ssr.ttf')
for k,t in ((0,'XII'),(3,'III'),(9,'IX')):
    a=math.pi/2-k*math.pi/6;r=1.48
    bpy.ops.object.text_add(location=(r*math.cos(a),r*math.sin(a),.322));tx=bpy.context.object;tx.data.body=t;tx.data.font=fnt;tx.data.size=.5;tx.data.align_x='CENTER';tx.data.align_y='CENTER';tx.data.materials.append(dark);tx.data.extrude=.005;at(tx)
bpy.ops.object.text_add(location=(0,.72,.322));tx=bpy.context.object;tx.data.body='MMXXVII';tx.data.font=fnt;tx.data.size=.16;tx.data.space_character=1.5;tx.data.align_x='CENTER';tx.data.align_y='CENTER';tx.data.materials.append(dark);at(tx)
hand(2*math.pi*(9+58/60)/12,1.25,.11,.35);hand(2*math.pi*58/60,1.85,.07,.37)
sh=hand(2*math.pi*.12,.38,.025,.33);sh.location+=Vector((0,-1.15,0))
bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=.09,depth=.08,location=(0,0,.38));pin=bpy.context.object;pin.data.materials.append(gold);at(pin)
# ガラス
glass=bpy.data.materials.new('glass');glass.use_nodes=True;gn=glass.node_tree;gn.nodes.clear();gb=gn.nodes.new('ShaderNodeBsdfGlass');go=gn.nodes.new('ShaderNodeOutputMaterial');gn.links.new(gb.outputs[0],go.inputs[0]);gb.inputs['Roughness'].default_value=0;gb.inputs['IOR'].default_value=1.5
lp=gn.nodes.new('ShaderNodeLightPath');tr=gn.nodes.new('ShaderNodeBsdfTransparent');mx=gn.nodes.new('ShaderNodeMixShader');gn.links.new(lp.outputs['Is Shadow Ray'],mx.inputs[0]);gn.links.new(gb.outputs[0],mx.inputs[1]);gn.links.new(tr.outputs[0],mx.inputs[2]);gn.links.new(mx.outputs[0],go.inputs[0])
bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=48,radius=6,location=(0,0,.3-6+.34));gl=bpy.context.object;gl.data.materials.append(glass);gl.data.shade_smooth()
bo=gl.modifiers.new('bo','BOOLEAN');bpy.ops.mesh.primitive_cylinder_add(vertices=96,radius=2.3,depth=3,location=(0,0,.3+1.5));cut=bpy.context.object;bo.object=cut;bo.operation='INTERSECT';cut.hide_render=True;cut.hide_viewport=True;at(gl);at(cut)
# 竜頭と環
bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=.32,depth=.5,location=(0,2.72,0),rotation=(R(90),0,0));cr=bpy.context.object;cr.data.materials.append(gold);cr.data.shade_smooth();at(cr)
bpy.ops.mesh.primitive_torus_add(major_radius=.62,minor_radius=.1,location=(0,3.45,-.05),rotation=(R(8),0,0));bw=bpy.context.object;bw.data.materials.append(gold);bw.data.shade_smooth();at(bw)
# 鎖: 環から本の上を流れて手前へ
pts=[C+Vector((0,4.0,-.05))]
cur=[(0,4.0),(-1.2,5.3),(-3.0,5.6),(-5.0,4.6),(-6.2,2.6),(-6.6,.2),(-6.0,-2.4),(-4.6,-4.6),(-3.2,-6.8),(-3.0,-9.4),(-3.8,-12.2),(-4.4,-15)]
from scipy_free import spline
P=spline(cur,0.42)
for i in range(len(P)-1):
    (x0,y0),(x1,y1)=P[i],P[i+1];mx_,my_=(x0+x1)/2,(y0+y1)/2;a=math.atan2(y1-y0,x1-x0)
    wx,wy=C.x+mx_,C.y+my_
    # 紙の高さ(本の外は机)
    lx=wx*math.cos(-book_rot)-wy*math.sin(-book_rot);ly=wx*math.sin(-book_rot)+wy*math.cos(-book_rot)
    z=(.25+1.6*(1-math.exp(-abs(lx)/0.9))-0.05*abs(lx)) if (abs(lx)<9 and abs(ly)<12) else .0
    bpy.ops.mesh.primitive_torus_add(major_radius=.24,minor_radius=.055,major_segments=24,minor_segments=10,location=(wx,wy,z+.1),rotation=(R(90) if i%2 else 0,0,a))
    o=bpy.context.object;o.scale=(1.35,1,1);o.data.materials.append(gold);o.data.shade_smooth()

# 灯り
if lit:
    sp=light('SPOT',(-9,9,26),(3.6,-2.4,1.8),11000,(1,.70,.40),1.2);sp.data.spot_size=R(25);sp.data.spot_blend=.75      # 卓上ランプ(左奥、光の輪)
    light('AREA',(-16,14,22),(2,-2,0),90,(1,.70,.40),5)
    light('AREA',(18,-6,9),(3,-2,1),200,(.35,.5,1),8)           # 窓の青い光(右)
else:
    light('AREA',(18,-6,9),(3,-2,1),110,(.35,.5,1),8)
# カメラ
if kind.startswith('h'):
    cam((1.5,-15,13.5),(1.2,-1.4,1.8),50,.14)
else:
    cam((7.4,-16.5,21),(3.5,.2,1.9),58,.12)
bpy.context.scene.camera.data.dof.focus_object=fc
render(OUT)

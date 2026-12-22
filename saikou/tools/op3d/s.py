import bpy,sys,math,random,time
from mathutils import Vector,noise
from math import radians as R
def reset(w=540,h=1170,sp=48):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=sp;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.sample_clamp_indirect=6
    s.render.resolution_x=w;s.render.resolution_y=h;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
    s.render.image_settings.file_format='PNG'
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;return s
def world(col,st):
    b=bpy.context.scene.world.node_tree.nodes.get('Background') or bpy.context.scene.world.node_tree.nodes.new('ShaderNodeBackground')
    b.inputs[0].default_value=(*col,1);b.inputs[1].default_value=st;return b
def cam(loc,look,lens=50,f=None,focus=None):
    d=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',d);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler();d.lens=lens;d.sensor_fit='VERTICAL';d.sensor_height=36;d.clip_end=1e5
    if f:d.dof.use_dof=True;d.dof.aperture_fstop=f;d.dof.focus_distance=focus or (Vector(look)-Vector(loc)).length
    bpy.context.scene.camera=o;return o
def light(kind,loc,look,e,col=(1,1,1),size=1,sy=None):
    d=bpy.data.lights.new('l',kind);o=bpy.data.objects.new('l',d);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler();d.energy=e;d.color=col
    if kind=='AREA':d.size=size;d.shape='RECTANGLE';d.size_y=sy or size
    elif kind=='SUN':d.angle=size
    else:d.shadow_soft_size=size
    return o
def mat(name,**k):
    m=bpy.data.materials.new(name);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF')
    for a,v in k.items():
        a=a.replace('_',' ');v=(*v,1) if isinstance(v,tuple) and len(v)==3 else v;p.inputs[a].default_value=v
    return m,p,m.node_tree
def mesh(name,v,f,m,smooth=True):
    me=bpy.data.meshes.new(name);me.from_pydata(v,[],f);me.update();o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o);me.materials.append(m)
    if smooth:me.shade_smooth()
    return o
def render(p):
    s=bpy.context.scene;s.render.filepath=p;t=time.time();bpy.ops.render.render(write_still=True);print('RT',p,round(time.time()-t,1),flush=True)

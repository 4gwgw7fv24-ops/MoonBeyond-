"""Renders the raw studio 'photographs' that concept C cuts out and halftones. All geometry is original or CC0 (car: CC BY). usage: cutouts.py OUTDIR name[,name...]"""
import sys,os,math
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../../../..')); sys.path.insert(0,ROOT+'/engine/blender')
import bpy
from mathutils import Vector
import street as st, humans as hu
OUT,names=sys.argv[1],sys.argv[2].split(','); os.makedirs(OUT,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
sc.render.engine='CYCLES'; c=sc.cycles; c.samples=20; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=6; c.transmission_bounces=6; sc.render.film_transparent=True; sc.view_settings.view_transform='Standard'
sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.8,.85,.9,1); w.node_tree.nodes['Background'].inputs[1].default_value=.35
def area(p,to,e,s): l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=s; o=st.link(bpy.data.objects.new('a',l)); o.location=p; o.rotation_euler=(Vector(to)-Vector(p)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False
def light(k=1.,s=1.): area((-3*s,-4*s,4.5*s),(0,0,1*s),620*k*s*s,1.2*s); area((3.5*s,-1.5*s,2*s),(0,0,1*s),120*k*s*s,2.5*s); area((1.5*s,3.5*s,3.5*s),(0,0,1.2*s),480*k*s*s,1.*s)
cd=bpy.data.cameras.new('c'); cam=st.link(bpy.data.objects.new('c',cd)); sc.camera=cam
def shoot(name,p,to,w_,h_,lens=60): cam.location=p; cam.rotation_euler=(Vector(to)-Vector(p)).to_track_quat('-Z','Y').to_euler(); cd.lens=lens; cd.sensor_fit='VERTICAL' if h_>=w_ else 'HORIZONTAL'; cd.sensor_width=36; cd.sensor_height=36; sc.render.resolution_x=w_; sc.render.resolution_y=h_; sc.render.filepath=f'{OUT}/{name}.png'; bpy.ops.render.render(write_still=True); print('SHOT',name,flush=True)
AMB=(.86,.36,.02)
CAST=dict(lady=('female',(.32,.33,.36),1.,{}),man=('male',(.10,.10,.11),.55,{}),m2=('male',(.45,.44,.42),1.,{}),w2=('female',(.08,.08,.09),1.,{}),m3=('male',(.22,.22,.24),.6,{}),w3=('female',(.55,.54,.52),.7,{}))
def person(n):
    sx,coat,cl,_=CAST[n]; return hu.build(n,sx,coat=coat,coat_len=cl,legs=(.09,.09,.10),skin=(.55,.36,.27),hair=(.05,.04,.03))
def kill(): 
    for o in list(bpy.data.objects):
        if o.type in('MESH','ARMATURE','EMPTY','CURVE'): bpy.data.objects.remove(o,do_unlink=True)
if any(n not in('car','bus','drop') for n in names): light()
for n in names:
    if n in CAST:                                            # 8-pose walk cycle, side-on, for stop-motion walking
        H=person(n); H['arm'].rotation_euler=(0,0,math.radians(62))
        for i in range(8): hu.set_pose(H,hu.walk(i/8,amp=1.1,arms=1.1)); shoot(f'{n}{i}',(0,-6.2,1.05),(0,0,.93),440,840,105)
    elif n=='leap':
        H=person('man'); H['arm'].rotation_euler=(0,0,math.radians(70)); P=hu.walk(.25,amp=1.9,arms=2.,lean=14); shoot('leap',(0,-6.2,1.05),(0,0,.93),900,900,95) if hu.set_pose(H,P) is None else 0
    elif n=='hero':
        H=hu.build('you','male',coat=AMB,legs=(.02,.022,.03),hood=True,shiny=.6,puff=1.1,coat_len=.82,skin=(.0015,.0015,.002))
        for i in range(8): H['arm'].rotation_euler=(0,0,math.radians(35)); hu.set_pose(H,hu.walk(i/8,amp=.9,arms=.9)); shoot(f'hero{i}',(0,-6.2,1.05),(0,0,.93),440,840,105)
        H['arm'].rotation_euler=(0,0,0)
        for i,u in enumerate((0,.35,.75,1.)):
            P=hu.walk(.1,amp=.04,arms=.05,lean=0)
            for sd,s in(('l',1),('r',-1)): P['upperarm_'+sd]=[('y',s*(48-52*u)),('x',-6*u)]; P['lowerarm_'+sd]=[('y',s*(8-26*u)),('x',-14)]; 
            P['head']=[('x',-14*u)]; hu.set_pose(H,P); shoot(f'arms{i}',(0,-6.6,.75),(0,0,1.0),1000,1000,95)
    elif n=='bus':
        S=st.Street(y0=0,y1=12); keep=set(bpy.data.objects); bus=st.bus(S); [bpy.data.objects.remove(o,do_unlink=True) for o in keep if o.type=='MESH']; [setattr(x.inputs['Emission Strength'],'default_value',x.inputs['Emission Strength'].default_value*.04) for m in bpy.data.materials if m.use_nodes for x in m.node_tree.nodes if 'Emission Strength' in x.inputs and not x.inputs['Emission Strength'].is_linked]; light(1.,3.4); shoot('bus',(-10.5,-13,2.6),(.2,4.6,2.15),1500,1100,46)
    elif n=='car':
        h,_=st.car(os.environ['MB_CAR'],(.42,.43,.46),'car'); light(1.,1.8); shoot('car',(-5.2,-7.2,1.7),(0,.1,.55),1500,900,58)
    elif n=='drop':
        w.node_tree.nodes['Background'].inputs[1].default_value=1.; e=w.node_tree.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(os.environ['MB_HDRI']); w.node_tree.links.new(e.outputs[0],w.node_tree.nodes['Background'].inputs[0])
        sc.render.film_transparent=True; bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=64,radius=1); o=bpy.context.object
        for v in o.data.vertices: v.co.z*=.86 if v.co.z>0 else .70; v.co.x*=1.02
        o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); o.data.materials.append(st.pbr('wat',(1,1,1),0,Transmission_Weight=1.,IOR=1.33)); light(1.2,2.); shoot('drop',(0,-7,0),(0,0,0),900,900,95)
    kill()

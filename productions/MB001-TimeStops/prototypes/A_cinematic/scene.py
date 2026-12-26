"""MB001 concept A. usage: python scene.py OUTDIR start end [step] [--res 0.667] [--spp 24]   frames are 30 fps, EXR multilayer (combined + depth)"""
import sys,os,math,random,argparse
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../../../..')); sys.path.insert(0,ROOT+'/engine/blender')
import bpy,numpy as np
from mathutils import Vector,Quaternion,Matrix
import street as st, humans as hu
a=argparse.ArgumentParser(); a.add_argument('out'); a.add_argument('start',type=int); a.add_argument('end',type=int); a.add_argument('step',type=int,nargs='?',default=1); a.add_argument('--res',type=float,default=2/3); a.add_argument('--spp',type=int,default=24); a.add_argument('--png',action='store_true'); a=a.parse_args()
FPS=30; TF=2.62; TD0,TD1=11.45,12.42                       # freeze; darkness wave leaves the tower / reaches the hero
sm=lambda x:(lambda p:p*p*(3-2*p))(max(0.,min(1.,x))); seg=lambda t,a,b:sm((t-a)/(b-a)); lerp=lambda a,b,p:a+(b-a)*p
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; random.seed(3); rng=np.random.default_rng(3)
S=st.Street()
# signs
sg=lambda n,rgb,g,y:S._emit(n,rgb,g,y,False)
st.sign("MOONEY'S CLOCKS",-1,8.6,3.52,sg('s1',(1,.62,.2),7,8.6),.52); st.sign('FISH & CHIPS',1,13.5,3.52,sg('s2',(.3,.9,1),7,13.5),.55); st.sign('BOOKS',-1,21,3.52,sg('s3',(1,.8,.5),5,21),.55); st.sign('CAFE',1,27,3.52,sg('s4',(1,.35,.3),7,27),.6)
NEAR={}
def tag(n0,y):
    for i in range(n0,len(S.em)): c,s,rgb,g,_=S.em[i]; S.em[i]=(c,s,rgb,g,y)
n0=len(S.em); BUS=st.bus(S); tag(n0,20.)
CARP=os.environ['MB_CAR']; hero,hn=st.car(CARP,(.030,.036,.05),'hero'); c2,_=st.car(CARP,(.11,.012,.012),'car2'); c3,_=st.car(CARP,(.10,.11,.12),'car3')
c2.location=(-2.5,16.5,.16); c2.rotation_euler=(0,0,math.pi); c3.location=(2.5,40,.16)
CE=[]
for m in bpy.data.materials:                                 # imported car lamps: collect so they can be recoloured / killed
    if m.use_nodes and 'Principled BSDF' in m.node_tree.nodes:
        s=m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; 
        if s.default_value>0 and max(m.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value[:3])>0: CE.append((s,s.default_value))
HL=[]
bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
for par,y in((hero,0.),(c3,40.)):
    for x in(-.80,.80):
        ok_,hp,*_h=sc.ray_cast(dg,Vector((x,-6,.47)),Vector((0,1,0)),distance=9); fy=hp.y if ok_ and hp.y<0 else -2.1
        l=bpy.data.lights.new('chl','SPOT'); l.energy=1; l.spot_size=1.2; l.spot_blend=.7; l.shadow_soft_size=.06; l.color=(1,.94,.84); o=st.link(bpy.data.objects.new('chl',l)); o.location=(x,fy-.12,.47); o.rotation_euler=(math.pi/2-.05,0,math.pi); o.parent=par
        em=S._emit('hlc'+str(x)+str(y),(1,.95,.86),170,y,False); bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=8,radius=.055,location=(x,fy-.005,.47)); q=bpy.context.object; q.scale=(1.7,.5,.62); q.parent=par; q.data.materials.append(em); q.visible_diffuse=False; HL.append((l,420,y))
for x in(-.8,.8):                                            # tail lamps of the red car
    em=S._emit('tl'+str(x),(1,.03,.02),30,16.5,False); bpy.ops.mesh.primitive_cube_add(size=1,location=(x,1.90,.72)); q=bpy.context.object; q.scale=(.42,.05,.05); q.parent=c2; q.data.materials.append(em)
# --- people
W=lambda ph,**k:hu.walk(ph,**k)
lady=hu.build('lady','female',coat=(.045,.05,.075),legs=(.02,.02,.025),pose={**W(.14,arms=.4),'upperarm_r':[('y',-46),('x',-38)],'lowerarm_r':[('x',-92),('z',-12)]},puff=1.05); lady['arm'].location=(-1.55,4.6,0); lady['arm'].rotation_euler=(0,0,-.95)
man=hu.build('man','male',coat=(.035,.032,.03),legs=(.03,.032,.04),coat_len=.55,pose={**W(.25,amp=1.75,arms=1.9,lean=14),'upperarm_l':[('y',50),('x',-70)],'lowerarm_l':[('x',-95)]}); man['arm'].location=(-.55,11.0,.36); man['arm'].rotation_euler=(0,0,1.15)
extras=[('male',(.02,.02,.028),(-6.6,7.5),.3,2.9,.05),('female',(.09,.02,.025),(-7.1,13.2),.0,0,.3),('male',(.03,.035,.03),(6.7,10.5),.2,3.1,.6),('male',(.028,.028,.03),(6.4,18.5),.4,.1,.1),('female',(.03,.045,.05),(-6.5,19.5),.1,2.8,.8),('male',(.05,.04,.03),(-3.6,30),.2,1.5,.2),('female',(.02,.02,.03),(3.5,33),.2,-1.4,.7)]
for i,(sx,c,(x,y),_,rz,ph) in enumerate(extras):
    h=hu.build(f'ex{i}',sx,coat=c,coat_len=.6 if sx=='male' else 1,pose=W(ph)); h['arm'].location=(x,y,.13 if abs(x)>5 else 0); h['arm'].rotation_euler=(0,0,rz)
you=hu.build('you','male',coat=(.86,.30,.012),legs=(.02,.022,.03),hood=True,shiny=.8,puff=1.1,coat_len=.82,skin=(.0015,.0015,.002)); Y0=26.
glowL=bpy.data.lights.new('you','AREA'); glowL.size=1.6; glowL.color=(1,.66,.32); gO=st.link(bpy.data.objects.new('you',glowL)); gO.visible_glossy=False
rimL=bpy.data.lights.new('manrim','AREA'); rimL.size=1.2; rimL.color=(.62,.80,1); rO=st.link(bpy.data.objects.new('manrim',rimL)); rO.visible_glossy=False; rO.location=(-2.6,8.6,3.6); rO.rotation_euler=(Vector((-.55,11,1.2))-rO.location).to_track_quat('-Z','Y').to_euler()
def umbrella(at,tilt,r=.60):
    g=st.Geo(); n=8; m=4; P=lambda i,j:(r*(j/m)*math.cos(math.tau*i/n)*(1-.0*j),r*(j/m)*math.sin(math.tau*i/n),.30*(1-(j/m)**2)+(.0 if i%1==0 else 0))
    N=48; vs=[];fs=[]
    for j in range(9):
        for i in range(N):
            th=math.tau*i/N; f=1-.10*abs(math.sin(th*4))*(j/8)**2; rr=r*j/8*f; vs.append((rr*math.cos(th),rr*math.sin(th),.27*(1-(j/8)**2.1)))
    for j in range(8):
        for i in range(N): q=j*N; fs.append((q+i,q+(i+1)%N,q+N+(i+1)%N,q+N+i))
    me=bpy.data.meshes.new('umb'); me.from_pydata(vs,[],fs); me.polygons.foreach_set('use_smooth',[True]*len(fs)); me.materials.append(st.pbr('umb',(.02,.022,.03),.32,Sheen_Weight=.3)); o=st.link(bpy.data.objects.new('umb',me)); mo=o.modifiers.new('s','SOLIDIFY'); mo.thickness=.006
    g.cyl(0,0,-.78,.33,.009,.009,0,8); p=g.obj('ustick',[S.dark]); p.parent=o; o.location=at; o.rotation_euler=tilt; return o
bpy.context.view_layer.update(); hb=lady['arm'].matrix_world@lady['arm'].pose.bones['hand_r'].tail; umbrella(hb+Vector((.03,0,.74)),(.10,-.12,.3))
# --- water
water=st.pbr('water',(1,1,1),.0,Transmission_Weight=1.,IOR=1.33)
def crown(x,y,r,h,seed):
    q=np.random.default_rng(seed); N,M=96,10; sp=np.zeros(N); 
    for _ in range(15): c=q.integers(N); d=np.minimum((np.arange(N)-c)%N,(c-np.arange(N))%N); sp=np.maximum(sp,q.uniform(.5,1)*np.exp(-(d/1.9)**2))
    vs=[];fs=[]
    for j in range(M):
        u=j/(M-1)
        for i in range(N): th=math.tau*i/N; rr=r*(.72+.5*u**1.6)*(1+.05*math.sin(5*th+seed)); vs.append((x+rr*math.cos(th),y+rr*math.sin(th),h*(u**.8)*(.42+.75*sp[i]*u)+.004))
    for j in range(M-1):
        for i in range(N): fs.append((j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i))
    me=bpy.data.meshes.new('crown'); me.from_pydata(vs,[],fs); me.polygons.foreach_set('use_smooth',[True]*len(fs)); me.materials.append(water); o=st.link(bpy.data.objects.new('crown',me)); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.012; m=o.modifiers.new('d','SUBSURF'); m.levels=m.render_levels=1
    D=[]
    for _ in range(70): th=q.uniform(0,math.tau); k=q.uniform(.9,2.6); D.append((x+r*k*math.cos(th),y+r*k*math.sin(th),h*q.uniform(.5,2.4)*math.exp(-(k-1)*.5),q.uniform(.004,.013)))
    return o,D
bpy.context.view_layer.update(); toe=man['arm'].matrix_world@man['arm'].pose.bones['foot_r'].tail; print('toe',toe[:])
CR=[];DD=[]
for (x,y,r,h,sd) in((toe.x,toe.y,.20,.34,5),(1.55,-2.75,.26,.30,8),(3.6,-2.6,.24,.34,9)): o,D=crown(x,y,r,h,sd); CR.append(o); DD+=D
# --- camera (one take)
KEY=[(0,(1.75,-7.6,.50),(1.35,20,4.0)),(TF,(1.86,-6.15,.78),(1.75,20,3.1)),(TF+.5,(1.82,-6.0,.86),(1.65,16,2.9)),(3.5,(.40,-4.72,1.12),(.2,8,2.35)),(4.25,(.29,-4.44,1.16),(.05,8,2.3)),(4.8,(-.14,-2.0,1.38),(-.55,9,1.85)),(5.5,(-.42,2.55,1.60),(-.75,10,1.62)),(6.6,(-.70,6.3,1.42),(-.45,12,1.35)),(7.7,(.62,9.7,1.32),(.2,20,1.6)),(8.7,(.42,15.2,1.12),(.05,26,1.5)),(10.0,(.12,20.0,.82),(0,27,1.62)),(11.4,(0,21.3,.62),(0,27,1.55)),(13.6,(0,21.75,.60),(0,27,1.6))]
def spline(t,c):
    K=[k[0] for k in KEY]; P=[k[c] for k in KEY]; i=max(0,min(len(K)-2,sum(k<=t for k in K)-1)); h=K[i+1]-K[i]; u=min(1,max(0,(t-K[i])/h)); r=[]
    def tan(j,d):
        if j==0 or j==len(K)-1: return 0. if j else (P[1][d]-P[0][d])/(K[1]-K[0])
        s0,s1=(P[j][d]-P[j-1][d])/(K[j]-K[j-1]),(P[j+1][d]-P[j][d])/(K[j+1]-K[j]); return 0. if s0*s1<=0 else 2*s0*s1/(s0+s1)
    for d in range(3):
        a0,b0,m0,m1=P[i][d],P[i+1][d],tan(i,d)*h,tan(i+1,d)*h; r.append((2*u**3-3*u*u+1)*a0+(u**3-2*u*u+u)*m0+(-2*u**3+3*u*u)*b0+(u**3-u*u)*m1)
    return Vector(r)
cd=bpy.data.cameras.new('cam'); cam=st.link(bpy.data.objects.new('cam',cd)); sc.camera=cam; cd.sensor_fit='VERTICAL'; cd.sensor_height=36; cd.lens=25; cd.clip_start=.02; cd.clip_end=600; cd.dof.use_dof=True; cam.rotation_mode='QUATERNION'
def camera(t):
    p=spline(t,1); L=spline(t,2); shake=.012*math.exp(-max(0,t-TF)*7)*(t>=TF)+.0035*(t<TF)
    p+=Vector((math.sin(t*61),math.sin(t*47+1),math.sin(t*53+2)))*shake; q=(L-p).to_track_quat('-Z','Y'); roll=.03*math.sin((t-TF)*.9)*seg(t,TF,TF+1)*(1-seg(t,9,10.5)); return p,Quaternion(q@Vector((0,0,-1)),roll)@q
FOC=[(0,7),(TF,2.0),(3.1,1.9),(3.45,.52),(4.2,.27),(4.6,4.2),(5.3,2.3),(6.3,4.6),(7.6,7),(8.7,10.5),(10,6),(11.4,4.7),(13.6,4.3)]
foc=lambda t:float(np.interp(t,*zip(*FOC)))
# --- rain
R=np.concatenate([np.stack([rng.uniform(-8,8,6500),rng.uniform(-7,48,6500),rng.uniform(0,7.5,6500)],1),np.stack([rng.uniform(-2.6,2.6,5200),rng.uniform(-6,27,5200),rng.uniform(.2,3.4,5200)],1)])
path=np.array([camera(t)[0][:] for t in np.arange(TF,13.6,.05)])
d=np.min(np.linalg.norm(R[:,None]-path[None],axis=2),1); body=(np.hypot(R[:,0],R[:,1]-Y0)<.55)&(R[:,2]<2.0); R=R[(d>.36)&~body]; 
um=np.hypot(R[:,0]-hb.x,R[:,1]-hb.y)<.62; R=R[~(um&(R[:,2]<hb.z+.95))]
hero_d=[]
for t,sx,dz,dd,r in((3.50,.035,.055,.40,.052),(3.5,-.13,.19,.56,.026),(3.5,-.125,-.03,.62,.021),(3.5,.20,-.075,.66,.022),(3.5,.13,.30,.74,.030),(3.5,-.05,.33,.95,.026),(4.6,.24,-.05,.7,.018),(5.0,-.12,.25,.85,.012),(6.1,.2,.2,.8,.014),(6.9,-.22,.05,.75,.016),(7.4,.16,-.12,.7,.012),(8.0,-.15,.2,.85,.015),(8.5,.2,.1,.8,.013),(9.3,-.2,-.1,.9,.014),(10.4,.21,.16,.95,.012)):
    p,q=camera(t+.35); hero_d.append((*(p+q@Vector((sx,dz,-dd))),r))
cls=rng.integers(0,4,len(R)); RAD=(.008,.011,.014,.0185)
def inst(name,me):
    base=bpy.data.meshes.new(name+'p'); o=st.link(bpy.data.objects.new(name+'p',base)); o.instance_type='VERTS'; ch=st.link(bpy.data.objects.new(name,me)); ch.parent=o; o.show_instancer_for_render=False; return o,ch
def drop_mesh(r,wob=0):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=r); o=bpy.context.object; m=o.data; o.select_set(False)
    for v in m.vertices: v.co.z*=.88+(.06 if v.co.z>0 else -.02); v.co.x*=1+wob*math.sin(v.co.z/r*3)
    m.polygons.foreach_set('use_smooth',[True]*len(m.polygons)); m.materials.append(water); bpy.data.objects.remove(o); return m
streakm=bpy.data.materials.new('streak'); streakm.use_nodes=True; tt=streakm.node_tree; b=tt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.7,.75,.85,1); b.inputs['Roughness'].default_value=.1; b.inputs['Alpha'].default_value=.38; b.inputs['Transmission Weight'].default_value=.5
g=st.Geo(); g.cyl(0,0,-.5,.5,.0022,.0022,0,6); so=g.obj('streakmesh',[streakm],True); sme=so.data; bpy.data.objects.remove(so)
DR=[];SK=[]
for k in range(4):
    o,ch=inst(f'drop{k}',drop_mesh(RAD[k],.03*k)); P=R[cls==k]; o.data.from_pydata(P.tolist(),[],[]); DR.append(o)
    o2,c2_=inst(f'streak{k}',sme); o2.data.from_pydata(P.tolist(),[],[]); SK.append((o2,c2_,P))
for i,(x,y,z,r) in enumerate(hero_d+DD): o=st.link(bpy.data.objects.new('hd',drop_mesh(r,.05) if i<len(hero_d) else None)) if i<len(hero_d) else None; \
    (setattr(o,'location',(x,y,z)),CR.append(o)) if o else None
o,_=inst('spl',drop_mesh(.008)); o.data.from_pydata([d_[:3] for d_ in DD],[],[]); CR.append(o); CR.append(_)
# --- world and settings
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; BG=w.node_tree.nodes['Background']
sc.render.engine='CYCLES'; cy=sc.cycles; cy.samples=a.spp; cy.use_adaptive_sampling=True; cy.adaptive_threshold=float(os.environ.get('AT','.03')); cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.max_bounces=int(os.environ.get('MB','7')); cy.diffuse_bounces=2; cy.glossy_bounces=int(os.environ.get('GB','3')); cy.transmission_bounces=6; cy.transparent_max_bounces=8; cy.caustics_reflective=cy.caustics_refractive=False; cy.sample_clamp_indirect=4; cy.sample_clamp_direct=0; cy.use_light_tree=True
sc.render.resolution_x=1080; sc.render.resolution_y=1920; sc.render.resolution_percentage=round(a.res*100); sc.render.use_persistent_data=True; sc.render.use_motion_blur=True; sc.render.motion_blur_shutter=.45; sc.render.fps=FPS; sc.view_settings.view_transform='AgX'
sc.view_layers[0].use_pass_z=True; im=sc.render.image_settings
if a.png: im.file_format='PNG'
else:
    if hasattr(im,'media_type'): im.media_type='MULTI_LAYER_IMAGE'
    im.file_format='OPEN_EXR_MULTILAYER'; im.color_depth='16'; im.exr_codec='DWAA'
COLD=(.36,.60,1.)
def lightfn(t):
    def f(y):
        d=abs(y-Y0)/102.; td=TD1-(TD1-TD0)*min(1,max(0,(y-18)/110)) if y>18 else TD1+(18-y)*.004
        k=1-seg(t,td,td+.07); k*=1-.75*(math.sin(t*90+y)>.2)*(td-.16<t<td); fz=seg(t,TF+max(0,y+5)/330,TF+.10+max(0,y+5)/330)
        return k*(1-.35*fz),.90*fz,COLD
    return f
def mv(o,fn,f):
    if o.animation_data: o.animation_data_clear()
    for q in(f-1,f,f+1):
        r=fn(q/FPS)
        if isinstance(r,tuple): o.location=r[0]; o.rotation_quaternion=r[1]; o.keyframe_insert('rotation_quaternion',frame=q)
        else: o.location=r
        o.keyframe_insert('location',frame=q)
def you_state(t):
    y=lerp(29.4,Y0,seg(t,6.6,10.1)); k=1-seg(t,9.5,10.1); ph=(29.4-y)/1.45+.1; P=hu.walk(ph,amp=.8*k+.02,arms=.9*k+.05,lean=2*k)
    u=seg(t,9.75,10.7)*(1-.55*seg(t,11.5,12.2)); br=math.sin(t*2.1)*1.2
    for sd,s in(('l',1),('r',-1)): P['upperarm_'+sd]=[('y',s*(50-30*u+br)),('x',P['upperarm_'+sd][1][1]*k-10*u)]; P['lowerarm_'+sd]=[('y',s*(8-14*u)),('x',-14-26*u)]; P['hand_'+sd]=[('x',14*u)]
    P['head']=[('x',-13*u+8*seg(t,11.7,12.3)),('z',9*math.sin(t*1.1)*(1-u))]; P['neck_01']=[('x',-6*u)]; return y,P
import time as _t
FR=[int(x) for x in os.environ['FRAMES'].split(',')] if os.environ.get('FRAMES') else range(a.start,a.end,a.step)
for f in FR:
    if os.path.exists(f'{a.out}/f{f:04d}.exr') and not a.png: continue
    _t0=_t.time()
    t=f/FPS; sc.frame_set(f); live=t<TF; sc.render.motion_blur_shutter=.45 if live else .16
    mv(cam,camera,f); p,_=camera(t); cd.dof.focus_distance=foc(t); cd.dof.aperture_fstop=1.6 if t<8 else 2.2
    for i,o in enumerate(CR): o.hide_render=live
    if live: mv(hero,lambda s:Vector((2.05,-1.35+17.0*max(0,TF-s),.16)),f); mv(BUS,lambda s:Vector((2.45,19.+7.5*max(0,TF-s),0)),f); mv(c2,lambda s:Vector((-2.5,16.5-6*max(0,TF-s),.16)),f)
    else: 
        for o,l in((hero,(2.05,-1.35,.16)),(BUS,(2.45,19,0)),(c2,(-2.5,16.5,.16))): o.animation_data_clear(); o.location=l
    if live:
        hu.set_pose(lady,{**W(.14-1.0*(TF-t),arms=.4),'upperarm_r':[('y',-46),('x',-38)],'lowerarm_r':[('x',-92),('z',-12)]}); hu.set_pose(man,{**W(.25-1.5*(TF-t),amp=1.75,arms=1.9,lean=14),'upperarm_l':[('y',50),('x',-70)],'lowerarm_l':[('x',-95)]}); s_=(TF-t); man['arm'].location=(-.55-3.6*s_*.91,11+3.6*s_*.41,.36*max(0,1-(s_/.42)**2) if s_<.42 else .02)
    else: man['arm'].location=(-.55,11,.36)
    k=seg(t,TF-.01,TF+.13)
    for o in DR: o.hide_render=k<1; 
    for o,ch,P in SK:
        o.hide_render=k>=1
        if k<1:
            Q=P.copy(); Q[:,2]=(P[:,2]+8.2*max(0,TF-t))%7.5 if live else P[:,2]; o.data.vertices.foreach_set('co',Q.ravel()); o.data.update(); ch.scale=(1+2*k,1+2*k,lerp(.30,.02,k))
    y,P=you_state(t); hu.set_pose(you,P); you['arm'].location=(0,y,0)
    mins=59+(t if live else TF)/FPS*3+5*60*2+(-.1); S.clock(11*60+58.6+min(t,TF)*.5)
    F=lightfn(t); S.lights(F)
    for l,e,yy in HL: g,m,c=F(max(yy,-3)); l.energy=e*g; l.color=[x*(1-m)+z*m for x,z in zip((1,.94,.84),c)]
    for s,e in CE: s.default_value=e*F(2)[0]
    dk=seg(t,TD0,TD1); last=1-seg(t,12.50,12.78); fz=seg(t,TF,TF+.4)
    rimL.energy=95*fz*(1-seg(t,8,9))
    glowL.energy=(44*seg(t,6.2,8))*last*(1+.6*dk); gO.location=(-1.7,y+.35,2.7); gO.rotation_euler=(Vector((0,y,1.2))-gO.location).to_track_quat('-Z','Y').to_euler()
    BG.inputs[0].default_value=(lerp(.055,.028,fz),lerp(.050,.048,fz),lerp(.062,.10,fz),1); BG.inputs[1].default_value=.55*(1-seg(t,TD0+.2,TD1+.05))
    sc.render.filepath=f'{a.out}/f{f:04d}'+('.png' if a.png else '.exr'); bpy.ops.render.render(write_still=True); print('FRAME',f,round(_t.time()-_t0,1),flush=True)

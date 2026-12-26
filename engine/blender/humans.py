"""Clothed, posed people from the CC0 MakeHuman/MPFB base mesh. Uses only the CC0 data files, none of the GPL code.
build(name, sex, coat_rgb, trouser_rgb, pose, hood=False, umbrella=False) -> dict(root, arm, parts)
Coat = 'tights' helper torso+arms inflated + 'skirt' helper; hair = 'hair' helper. Pose = {bone: (axis, degrees) list} in armature space."""
import bpy, gzip, json, os, math, numpy as np
from mathutils import Matrix, Vector, Quaternion
DATA=os.environ.get('MB_HUMAN_DATA','')
_c={}
def _base():
    if 'v' in _c: return _c
    V=[];G={};g=None
    for ln in open(DATA+'/3dobjs/base.obj'):
        if ln.startswith('v '): V.append([float(x) for x in ln.split()[1:4]])
        elif ln.startswith('g '): g=ln.split()[1]; G.setdefault(g,[])
        elif ln.startswith('f '): G[g].append([int(p.split('/')[0])-1 for p in ln.split()[1:]])
    _c.update(v=np.array(V),g=G,rig=json.load(open(DATA+'/rigs/standard/rig.game_engine.json')),w=json.load(open(DATA+'/rigs/standard/weights.game_engine.json'))['weights'])
    return _c
def _target(v,name,k=1.):
    p=f'{DATA}/targets/macrodetails/{name}.target.gz'
    if not os.path.exists(p): raise FileNotFoundError(p)
    for ln in gzip.open(p,'rt'):
        if ln[0]=='#' or not ln.strip(): continue
        a=ln.split(); v[int(a[0])]+=k*np.array([float(x) for x in a[1:4]])
def _mat(name,rgb,rough=.7,sheen=0,coat=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*rgb,1); b.inputs['Roughness'].default_value=rough
    b.inputs['Sheen Weight'].default_value=sheen; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.15
    return m
def build(name,sex='male',age='young',race='caucasian',coat=(.02,.022,.03),legs=(.012,.013,.018),skin=(.42,.24,.17),hair=(.02,.013,.01),pose=None,hood=False,coat_len=1.,shiny=0.,scale=1.,puff=1.):
    B=_base(); v=B['v'].copy(); _target(v,f'universal-{sex}-{age}-averagemuscle-averageweight'); _target(v,f'{race}-{sex}-{age}')
    v=v*.1; v=np.stack([v[:,0],-v[:,2],v[:,1]],1)           # y-up dm -> z-up m
    cen=lambda g: v[sorted({i for f in B['g'][g] for i in f})].mean(0)
    zmin=v[[i for f in B['g']['body'] for i in f]][:,2].min(); v[:,2]-=zmin
    # armature
    ad=bpy.data.armatures.new(name); ao=bpy.data.objects.new(name+'_arm',ad); bpy.context.collection.objects.link(ao)
    bpy.context.view_layer.objects.active=ao; bpy.ops.object.mode_set(mode='EDIT'); eb={}
    for n,b in B['rig'].items():
        e=ad.edit_bones.new(n); eb[n]=e
        pos=lambda h: cen(h['cube_name']) if h['strategy']=='CUBE' else v[h['vertex_indices']].mean(0)
        e.head=pos(b['head']); e.tail=pos(b['tail']); e.roll=b.get('roll',0)
    for n,b in B['rig'].items():
        if b['parent']: eb[n].parent=eb[b['parent']]
    bpy.ops.object.mode_set(mode='OBJECT')
    W=np.zeros((len(v),len(B['rig']))); names=list(B['rig'])
    for j,n in enumerate(names):
        for i,w in B['w'].get(n,[]): W[i,j]=w
    s=lambda *n: W[:,[names.index(k) for k in n]].sum(1)
    legw=s('thigh_l','thigh_r','calf_l','calf_r','foot_l','foot_r','ball_l','ball_r')
    footw=s('foot_l','foot_r','ball_l','ball_r')
    parts=[]
    def part(pn,faces,mat,infl=0.,sub=1,solid=0.,warp=None):
        ids=sorted({i for f in faces for i in f}); mp={i:k for k,i in enumerate(ids)}; P=v[ids].copy()
        me=bpy.data.meshes.new(name+pn); me.from_pydata(P.tolist(),[],[[mp[i] for i in f] for f in faces]); me.update()
        if infl or warp:
            nr=np.array([x.normal[:] for x in me.vertices]); Q=P+nr*(infl(P,ids) if callable(infl) else infl)[:,None] if callable(infl) else P+nr*infl
            if warp: Q=warp(Q,P,ids)
            me.vertices.foreach_set('co',Q.ravel()); me.update()
        me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(mat)
        o=bpy.data.objects.new(name+pn,me); bpy.context.collection.objects.link(o); o.parent=ao
        for j,n in enumerate(names):
            w=W[ids,j]; nz=np.where(w>.001)[0]
            if len(nz):
                g=o.vertex_groups.new(name=n)
                for k in nz: g.add([int(k)],float(w[k]),'REPLACE')
        m=o.modifiers.new('a','ARMATURE'); m.object=ao
        if solid: m=o.modifiers.new('s','SOLIDIFY'); m.thickness=solid; m.offset=1
        if sub: m=o.modifiers.new('d','SUBSURF'); m.levels=sub; m.render_levels=sub
        parts.append(o); return o
    G=B['g']; zh=v[[i for f in G['helper-hair'] for i in f]][:,2].max(); hip=float(cen('joint-pelvis')[2])-zmin*0; hip=v[[i for f in G['joint-pelvis'] for i in f]][:,2].mean()
    fz=lambda f: v[f][:,2].mean()
    part('_skin',[f for f in G['body'] if fz(f)>hip*1.38 or abs(v[f][:,0]).mean()>.42],_mat(name+'skin',skin,.5))
    fold=lambda P: .0022*np.sin(P[:,2]*46+P[:,0]*31)+.0025*np.sin(P[:,2]*23-P[:,0]*52+P[:,1]*37)
    T=[f for f in G['helper-tights']]
    part('_legs',[f for f in T if legw[f].mean()>.5 or fz(f)<hip*1.02],_mat(name+'legs',legs,.8),lambda P,i:.012+.012*np.clip((hip*.9-P[:,2])/hip,0,1)+fold(P))
    part('_shoe',[f for f in G['body'] if fz(f)<.085*1 and footw[f].mean()>.5],_mat(name+'shoe',(.01,.01,.01),.35),.012)
    cm=_mat(name+'coat',coat,.55 if not shiny else .3,.25,shiny)
    part('_coat',[f for f in T if fz(f)>hip*.93 and legw[f].mean()<.8],cm,lambda P,i:(.026*puff+fold(P)*1.3),solid=.006)
    zlo=hip*(1-.62*coat_len)
    def flare(Q,P,ids):
        k=np.clip((hip*1.1-P[:,2])/(hip*.7),0,1); c=P.mean(0); Q[:,0]=c[0]+(Q[:,0]-c[0])*(1+.10*k); Q[:,1]=c[1]+(Q[:,1]-c[1])*(1+.18*k); return Q
    sk=part('_tail',[f for f in G['helper-skirt'] if fz(f)>zlo],cm,lambda P,i:.03*puff+fold(P)*2.2,solid=.008,warp=flare)
    hm=_mat(name+'hair',hair,.5)
    if hood:
        c=v[[i for f in G['helper-hair'] for i in f]]; top=c[:,2].max(); hc=Vector((0,float(np.median(v[[i for f in G['joint-head'] for i in f]][:,1])) if 'joint-head' in G else 0,top-.115))
        me=bpy.data.meshes.new(name+'_hood'); vs=[];fs=[]; nu,nv=28,16
        for j in range(nv+1):
            t=j/nv                                               # 0 = face rim, 1 = back of the head
            ang=math.radians(33)+t*math.radians(136)
            for i in range(nu):
                p=math.tau*i/nu; rr=.126*math.sin(ang)**.62*(1+.05*math.cos(3*p)*t); drop=max(0,-math.sin(p))
                y=-.128*math.cos(ang)*(1 if t<.5 else 1.3)
                vs.append((hc.x+rr*math.cos(p),hc.y+y+.012,hc.z+rr*1.16*math.sin(p)-(.085*drop*t**.5)+.028*max(0,math.sin(p))*(1-t)))
        for j in range(nv):
            for i in range(nu): q=j*nu+i; w2=j*nu+(i+1)%nu; fs.append((q,w2,w2+nu,q+nu))
        me.from_pydata(vs,[],fs); me.polygons.foreach_set('use_smooth',[True]*len(fs)); me.materials.append(cm)
        o=bpy.data.objects.new(name+'_hood',me); bpy.context.collection.objects.link(o); o.parent=ao; g=o.vertex_groups.new(name='head'); g.add(list(range(len(vs))),1,'REPLACE')
        for t_,k in (('ARMATURE',{'object':ao}),('SOLIDIFY',{'thickness':.012}),('SUBSURF',{'levels':1,'render_levels':1})):
            m=o.modifiers.new(t_,t_); [setattr(m,a_,b_) for a_,b_ in k.items()]
        parts.append(o)
    else:
        yf=np.median(v[[i for f in G['helper-hair'] for i in f]][:,1])
        part('_hair',[f for f in G['helper-hair'] if fz(f)>zh-(.34 if sex=='female' else .19) and (fz(f)>zh-.07 or v[f][:,1].mean()>yf-.035)],hm,.004)
    H=dict(arm=ao,parts=parts,hip=hip,names=names); ao.scale=(scale,)*3
    if pose: set_pose(H,pose)
    return H
def set_pose(H,pose):
    """pose: {bone:[(axis,deg),...]} world-aligned axes at the bone head; x=swing fwd(+ = limb goes forward/-y), y=side, z=twist; '_z': lift"""
    ao=H['arm']
    for pb in ao.pose.bones: pb.rotation_mode='QUATERNION'; pb.rotation_quaternion=(1,0,0,0); pb.location=(0,0,0)
    for n,rs in pose.items():
        if n[0]=='_': continue
        pb=ao.pose.bones[n]; R=pb.bone.matrix_local.to_quaternion(); q=Quaternion()
        for ax,d in rs: q=Quaternion({'x':(1,0,0),'y':(0,1,0),'z':(0,0,1)}[ax],math.radians(d))@q
        pb.rotation_quaternion=R.inverted()@q@R
    pb=ao.pose.bones['Root']; pb.location=pb.bone.matrix_local.to_3x3().inverted()@Vector(pose.get('_loc',(0,0,0)))
def arms_down(d=48): return {'upperarm_l':[('y',d)],'upperarm_r':[('y',-d)]}
def walk(ph,amp=1.,arms=1.,lean=3):
    """walk cycle, ph in turns; character faces -y"""
    s=math.sin; tau=math.tau; P={}
    for sd,o in (('l',0),('r',.5)):
        a=tau*(ph+o); th=26*amp*s(a); kn=max(0.,8+46*amp*max(0,s(a+1.25))**1.5)
        P['thigh_'+sd]=[('x',-th)]; P['calf_'+sd]=[('x',kn)]; P['foot_'+sd]=[('x',-10*amp*s(a+.4)-4)]
        k=1 if sd=='l' else -1
        P['upperarm_'+sd]=[('y',k*50),('x',22*arms*amp*s(a))]; P['lowerarm_'+sd]=[('y',k*8),('x',-(14+12*arms*max(0,-s(a))))]
    P['spine_01']=[('x',lean),('z',5*amp*s(tau*ph))]; P['spine_03']=[('z',-9*amp*s(tau*ph))]; P['head']=[('z',5*amp*s(tau*ph)),('x',-lean)]
    P['_loc']=(0,0,.022*amp*math.cos(2*tau*ph)-.012*amp)
    return P

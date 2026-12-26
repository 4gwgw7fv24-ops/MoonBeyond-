"""Procedural rainy tenement street for Cycles. Everything original geometry. Axis: street runs along +y, x in [-5,5], pavements to +-8.5.
All lights live in distance buckets so a shot can recolour or kill them as a wave: S.lights(fn) with fn(y)->(gain, rgb)."""
import bpy, math, random, numpy as np
from mathutils import Vector
col=lambda: bpy.context.collection
def link(o): col().objects.link(o); return o
def pbr(name,rgb,rough=.6,metal=0,**k):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*rgb,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m
class Geo:
    def __init__(s): s.v=[];s.f=[];s.m=[]
    def quad(s,a,b,c,d,m): i=len(s.v); s.v+=[a,b,c,d]; s.f.append((i,i+1,i+2,i+3)); s.m.append(m)
    def box(s,x0,x1,y0,y1,z0,z1,m):
        i=len(s.v); s.v+=[(x,y,z) for z in(z0,z1) for y in(y0,y1) for x in(x0,x1)]
        s.f+=[tuple(i+k for k in q) for q in((0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5))]; s.m+=[m]*6
    def cyl(s,x,y,z0,z1,r0,r1,m,n=12):
        i=len(s.v)
        for z,r in((z0,r0),(z1,r1)): s.v+=[(x+r*math.cos(math.tau*k/n),y+r*math.sin(math.tau*k/n),z) for k in range(n)]
        for k in range(n): s.f.append((i+k,i+(k+1)%n,i+n+(k+1)%n,i+n+k)); s.m.append(m)
        s.f.append(tuple(i+n+k for k in range(n))); s.m.append(m)
    def obj(s,name,mats,smooth=False):
        me=bpy.data.meshes.new(name); me.from_pydata(s.v,[],s.f); 
        for m in mats: me.materials.append(m)
        me.polygons.foreach_set('material_index',s.m); 
        if smooth: me.polygons.foreach_set('use_smooth',[True]*len(s.f))
        me.update(); return link(bpy.data.objects.new(name,me))
class Street:
    NB=14; BL=11.
    def __init__(S,seed=4,y0=-22,y1=132):
        S.r=random.Random(seed); S.em=[]; S.lamps=[]; S.y0,S.y1=y0,y1
        S.stone=S._stone(); S.trim=pbr('trim',(.17,.145,.12),.6); S.dark=pbr('dark',(.012,.012,.014),.35); S.slate=pbr('slate',(.03,.034,.042),.35); S.glass=pbr('glassoff',(.008,.01,.014),.04)
        S.win=[[S._emit(f'win{k}_{c}',rgb,g,k*S.BL) for c,(rgb,g) in enumerate((((1,.62,.28),2.6),((1,.74,.45),1.5),((1,.5,.2),1.1),((.62,.8,1),1.4)))] for k in range(-2,S.NB)]
        S.shop=[[S._emit(f'shop{k}_{c}',rgb,g,k*S.BL,False) for c,(rgb,g) in enumerate((((1,.72,.42),3.2),((.55,1,.86),2.2),((1,.36,.22),2.6)))] for k in range(-2,S.NB)]
        S.ground(); 
        for side in(-1,1):
            y=y0
            while y<y1: w=S.r.uniform(9,12.5); S.building(side,y,y+w); y+=w
        S.lampposts(); S.tower()
    def b(S,y): return max(0,min(S.NB+1,int(round(y/S.BL))+2))
    def _emit(S,name,rgb,g,y,noise=True):
        m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputMaterial'); e=t.nodes.new('ShaderNodeEmission'); t.links.new(e.outputs[0],o.inputs[0])
        if noise:
            tc=t.nodes.new('ShaderNodeTexCoord'); n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.3; n.inputs['Detail'].default_value=3; r=t.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value=.3; r.inputs[2].default_value=.7; r.inputs[3].default_value=.25; r.inputs[4].default_value=1.25
            mu=t.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; t.links.new(tc.outputs['Object'],n.inputs['Vector']); t.links.new(n.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],mu.inputs[0]); t.links.new(mu.outputs[0],e.inputs['Strength']); sock=mu.inputs[1]
        else: sock=e.inputs['Strength']
        m.cycles.emission_sampling='NONE' if noise else 'AUTO'
        S.em.append((e.inputs['Color'],sock,rgb,g,y)); return m
    def _stone(S):
        m=pbr('stone',(.2,.165,.13),.62); t=m.node_tree; b=t.nodes['Principled BSDF']; tc=t.nodes.new('ShaderNodeTexCoord'); mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(math.pi/2,0,math.pi/2)
        br=t.nodes.new('ShaderNodeTexBrick'); br.inputs['Scale'].default_value=1.; br.inputs['Brick Width'].default_value=.75; br.inputs['Row Height'].default_value=.32; br.inputs['Mortar Size'].default_value=.012
        br.inputs['Color1'].default_value=(.2,.16,.125,1); br.inputs['Color2'].default_value=(.13,.108,.09,1); br.inputs['Mortar'].default_value=(.05,.045,.04,1)
        n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.55; n.inputs['Detail'].default_value=6; mx=t.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.75
        bp=t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.6; bp.inputs['Distance'].default_value=.03; L=t.links.new
        L(tc.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],br.inputs[0]); L(tc.outputs['Object'],n.inputs['Vector']); L(br.outputs[0],mx.inputs[6]); L(n.outputs[0],mx.inputs[7]); L(mx.outputs[2],b.inputs['Base Color']); L(br.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); return m
    def ground(S):
        m=pbr('road',(.018,.019,.022),.3); t=m.node_tree; b=t.nodes['Principled BSDF']; L=t.links.new; tc=t.nodes.new('ShaderNodeTexCoord')
        n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.42; n.inputs['Detail'].default_value=5; r=t.nodes.new('ShaderNodeMapRange'); [setattr(r.inputs[i],'default_value',v) for i,v in((1,.44),(2,.60),(3,.02),(4,.34))]
        f=t.nodes.new('ShaderNodeTexNoise'); f.inputs['Scale'].default_value=95; f.inputs['Detail'].default_value=3; bp=t.nodes.new('ShaderNodeBump'); bp.inputs['Distance'].default_value=.012; mu=t.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=1.1
        L(tc.outputs['Object'],n.inputs['Vector']); L(n.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Roughness']); L(tc.outputs['Object'],f.inputs['Vector']); L(f.outputs[0],bp.inputs['Height']); L(r.outputs[0],mu.inputs[0]); L(mu.outputs[0],bp.inputs['Strength']); L(bp.outputs[0],b.inputs['Normal'])
        S.road=m; pv=pbr('pave',(.045,.045,.05),.22); line=pbr('line',(.42,.40,.33),.4)
        g=Geo(); g.box(-5,5,S.y0-10,S.y1+30,-.3,0,0)
        for s in(-1,1): g.box(*sorted((s*5,s*8.7)),S.y0-10,S.y1+30,-.3,.13,1); g.box(*sorted((s*4.93,s*5.12)),S.y0-10,S.y1+30,-.3,.14,2)
        for y in range(-24,130,5): g.box(-.06,.06,y,y+2.2,0,.004,3)
        for s in(-1,1):
            for d in(4.5,4.72): g.box(*sorted((s*d,s*(d-.09))),S.y0,S.y1,0,.004,4)
        g.obj('ground',[m,pv,S.trim,line,pbr('dyl',(.40,.25,.03),.4)])
    def building(S,sd,y0,y1):
        r=S.r; g=Geo(); X=8.7*sd; nf=r.choice((3,4,4,5)); fh=3.35; gh=3.9; H=gh+nf*fh+.5; k=S.b((y0+y1)/2); mats=[S.stone,S.trim,S.dark,S.slate,S.glass,*S.win[k],*S.shop[k]]
        def bx(d0,d1,*a): g.box(*sorted((X-sd*d0,X-sd*d1)),*a)     # d = distance out from wall plane, towards the road
        bx(-6,0,y0,y1,gh,H,0); bx(-6,-.4,y0,y1,0,gh,2)
        # shopfront
        lit=r.random()<.72; sm=5+4+r.choice((0,0,1,2)); n=max(2,int((y1-y0)//2.6)); w=(y1-y0)/n
        for i in range(n+1): bx(-.4,.06,y0+i*w-.13,y0+i*w+.13,0,gh-.7,1)
        bx(-.45,-.3,y0,y1,.55,gh-.75,sm if lit else 4); bx(-.4,-.02,y0,y1,0,.55,2); bx(-.4,.14,y0,y1,gh-.75,gh-.05,2); bx(-.1,.3,y0,y1,gh-.05,gh+.12,1)
        bay=r.random()<.55; nb=max(2,int((y1-y0)//3.1)); w=(y1-y0)/nb
        for fl in range(nf):
            z=gh+fl*fh+.75
            bx(-.1,.1,y0,y1,z+fh-1.0,z+fh-.88,1)
            for i in range(nb):
                c=y0+(i+.5)*w; lm=(5+r.choice((0,0,0,1,1,2,2,3))) if r.random()<.5 else 4
                isbay=bay and i%2==0; o=.85 if isbay else 0
                if isbay:
                    bx(0,.8,c-1.15,c+1.15,z-.9 if fl else gh+.1,z+fh-.9,0)
                    for q in(-1,1):   # angled bay cheeks simplified to side windows
                        bx(.2,.62,c+q*1.16-.01,c+q*1.16+.01,z+.05,z+1.95,lm)
                hw=.62
                bx(o-.02,o+.012,c-hw,c+hw,z,z+2.0,lm)
                bx(o-.02,o+.09,c-hw-.16,c-hw,z-.1,z+2.15,1); bx(o-.02,o+.09,c+hw,c+hw+.16,z-.1,z+2.15,1); bx(o-.02,o+.13,c-hw-.22,c+hw+.22,z+2.0,z+2.2,1); bx(o-.02,o+.17,c-hw-.2,c+hw+.2,z-.16,z,1)
                bx(o,o+.05,c-hw,c+hw,z+.96,z+1.03,2); bx(o,o+.035,c-.02,c+.02,z+1.03,z+2,2)
        bx(-.2,.38,y0,y1,H-.3,H,1); 
        a=(X+sd*6,);  # roof
        for q in range(5): bx(-6,-.15-q*.75,y0,y1,H+q*.5,H+(q+1)*.5,3)
        for cy in(y0+.5,):
            bx(-3.6,-1.3,cy-.45,cy+.45,H,H+4.3,0)
            for q in range(5): g.cyl(X+sd*(1.55+q*.45),cy,H+4.3,H+5.0,.13,.10,1,8)
        g.obj('bld',mats)
    def lampposts(S):
        g=Geo(); pool=[]
        for i,y in enumerate(range(-14,126,14)):
            for sd in(-1,1):
                x=sd*5.7; yy=y+(7 if sd>0 else 0); g.cyl(x,yy,.1,1.1,.12,.09,0); g.cyl(x,yy,1.1,5.3,.055,.045,0); g.box(x-.3,x+.3,yy-.02,yy+.02,4.8,4.84,0); g.cyl(x,yy,5.3,5.36,.2,.2,0); g.cyl(x,yy,5.95,6.2,.27,.03,0)
                e=S._emit(f'lamp{i}{sd}',(1,.60,.25),46,yy); 
                h=Geo(); h.cyl(x,yy,5.37,5.93,.13,.21,0); h.obj('lantern',[e])
                l=bpy.data.lights.new('lamp','POINT'); l.energy=1; l.shadow_soft_size=.18; o=link(bpy.data.objects.new('lamp',l)); o.location=(x-sd*.0,yy,5.0); o.visible_glossy=False; S.lamps.append((l,(1,.60,.25),330,yy))
        g.obj('posts',[S.dark],True)
    def tower(S,y=128,z=27.):
        S.cy,S.cz=y,z; g=Geo(); g.box(-4.4,4.4,y,y+9,0,z+4.6,0); g.box(-4.9,4.9,y-.4,y+9.4,z+4.6,z+5.4,1); g.box(-4.9,4.9,y-.4,y+9.4,z-5,z-4.5,1); 
        for sx in(-1,1):
            for q in(0,1): g.cyl(sx*4.2,y+.4+q*8,z+5.4,z+10,.8,.05,3,8)
            g.box(*sorted((sx*3.7,sx*4.7)),y-.3,y+.6,0,z+4.6,1)
        i=len(g.v); g.v+=[(-3.8,y+.4,z+5.4),(3.8,y+.4,z+5.4),(3.8,y+8.4,z+5.4),(-3.8,y+8.4,z+5.4),(0,y+4.4,z+22)]; g.f+=[(i,i+1,i+4),(i+1,i+2,i+4),(i+2,i+3,i+4),(i+3,i,i+4)]; g.m+=[3]*4
        g.obj('tower',[S.stone,S.trim,S.dark,S.slate]); fm=S._emit('clockface',(1,.80,.50),4.2,y,False)
        bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=3.1,depth=.1,location=(0,y-.12,z),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(fm)
        bpy.ops.mesh.primitive_torus_add(major_radius=3.15,minor_radius=.22,location=(0,y-.15,z),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(S.dark)
        t=Geo()
        for k in range(12):
            a=math.tau*k/12; c,s=math.cos(a),math.sin(a); L,wd=(.62,.13) if k%3==0 else(.4,.08); p=lambda u,v:(u*s+v*c,y-.2,z+u*c-v*s); t.quad(p(2.85-L,-wd),p(2.85-L,wd),p(2.85,wd),p(2.85,-wd),0)
        t.obj('ticks',[S.dark]); S.hands=[]
        for L,wd in((1.65,.17),(2.55,.11)):
            h=Geo(); h.box(-wd,wd,-.03,.03,-.45,L,0); o=h.obj('hand',[S.dark]); o.location=(0,y-.27-wd*.3,z); S.hands.append(o)
    def clock(S,minutes):
        S.hands[1].rotation_euler=(0,math.tau*(minutes%60)/60,0); S.hands[0].rotation_euler=(0,math.tau*(minutes/720%1),0)
    def lights(S,fn):
        for c,s,rgb,g,y in S.em:
            k,mix,tint=fn(y); c.default_value=(*[a*(1-mix)+b*mix*.75*(sum(rgb)/3+.35) for a,b in zip(rgb,tint)],1); s.default_value=g*k
        for l,rgb,p,y in S.lamps:
            k,mix,tint=fn(y); l.color=[a*(1-mix)+b*mix for a,b in zip(rgb,tint)]; l.energy=p*k
def sign(txt,side,y,z,mat,size=.55,depth=.03):
    c=bpy.data.curves.new('sign','FONT'); c.body=txt; c.size=size; c.extrude=depth; c.align_x='CENTER'; c.align_y='CENTER'; o=link(bpy.data.objects.new('sign',c)); o.location=(side*8.52,y,z); o.rotation_euler=(math.pi/2,0,-side*math.pi/2); c.materials.append(mat); return o
def bus(S,name='bus'):
    """double-decker, front towards -y, origin at front-bottom centre"""
    g=Geo(); W=1.25; Ln=10.8; H=4.35
    body=pbr('busbody',(.16,.012,.02),.18,Coat_Weight=1.); cream=pbr('buscream',(.55,.47,.34),.25); gl=pbr('busglass',(.01,.012,.016),.03)
    inn=S._emit('busin',(1,.86,.6),1.7,4000,False); hd=S._emit('bushead',(1,.93,.8),60,4000,False); ds=S._emit('busdest',(1,.55,.08),9,4000,False)
    g.box(-W,W,0,Ln,.32,1.15,0); g.box(-W,W,.0,Ln,2.12,2.75,1); g.box(-W,W,0,Ln,3.85,H,0)
    for x in(-W,W):
        for i in range(8): y=.12+i*1.36; g.box(x-.03,x+.03,y,y+.1,1.1,3.9,2)
    for z0,z1 in((1.15,2.12),(2.75,3.85)):
        g.box(-W+.04,-W+.05,.3,Ln-.1,z0,z1,3); g.box(W-.05,W-.04,.3,Ln-.1,z0,z1,3); g.box(-W+.1,W-.1,1.6,1.62,z0,z1,3)
        g.box(-W+.04,W-.04,.03,.05,z0,z1,4)
        for x in(-W,W): g.box(x-.05,x+.05,0,.12,z0,z1,0)
    g.box(-.05,.05,.0,.06,2.75,3.85,2); g.box(-.95,.95,-.03,.02,2.22,2.68,2)
    for x in(-1,1): g.box(x*.93-.17,x*.93+.17,-.03,.02,.62,.86,5); 
    g.box(-1.15,1.15,-.05,.03,.32,.5,2)
    o=g.obj(name,[body,cream,S.dark,inn,pbr('busws',(.01,.012,.016),.03,Transmission_Weight=.85),hd])
    for yy in(1.9,8.6):
        for x in(-1.0,1.0):
            bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=.48,depth=.48,location=(x,yy,.48),rotation=(0,math.pi/2,0)); q=bpy.context.object; q.data.materials.append(S.dark); q.parent=o
    c=bpy.data.curves.new('dest','FONT'); c.body='13  NEVER'; c.size=.36; c.align_x='CENTER'; c.align_y='CENTER'; t=link(bpy.data.objects.new('dest',c)); t.location=(0,-.045,2.45); t.rotation_euler=(math.pi/2,0,0); t.parent=o; c.materials.append(ds)
    for x in(-.93,.93):
        l=bpy.data.lights.new('hl','SPOT'); l.energy=900; l.spot_size=1.1; l.spot_blend=.6; l.shadow_soft_size=.1; l.color=(1,.93,.8); q=link(bpy.data.objects.new('hl',l)); q.location=(x,-.15,.74); q.rotation_euler=(math.pi/2-.08,0,math.pi); q.parent=o
    return o
def car(path,paint,name,lit=True):
    before=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=path); new=[o for o in bpy.data.objects if o not in before]
    e=link(bpy.data.objects.new(name,None)); mm={}
    for o in new:
        if o.parent is None: o.parent=e
        if o.type!='MESH': continue
        for i,s in enumerate(o.material_slots):
            m=s.material
            if not m: continue
            n=m.name.split('.')[0]
            if n.startswith('Paint 1') or n.startswith('Paint 2'):
                if n not in mm: mm[n]=pbr(name+n,paint if '1' in n else [c*.35 for c in paint],.22,.55,Coat_Weight=1.)
                s.material=mm[n]
    return e,new

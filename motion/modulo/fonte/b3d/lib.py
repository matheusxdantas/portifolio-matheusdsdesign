import bpy,math,random,sys,os
from mathutils import Vector
D=os.path.dirname(os.path.abspath(__file__)); IMG=os.path.abspath(D+'/../../../../img')+'/'
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; C=S.collection
HOOK=None;FR=range(15)
def lin(h):
    c=[int(h[i:i+2],16)/255 for i in(1,3,5)];return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c)+(1,)
BLUE,INK,PAPER='#2454FF','#0A0A0A','#F0F0ED'
def mat(col,rough=.5,metal=0,bump=None,emit=0,coat=0,sheen=0,var=0,tex=None,rmap=0):
    m=bpy.data.materials.new('m');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF']
    b.inputs['Base Color'].default_value=lin(col);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    b.inputs['Coat Weight'].default_value=coat;b.inputs['Sheen Weight'].default_value=sheen
    co=n.new('ShaderNodeTexCoord')
    if emit: b.inputs['Emission Color'].default_value=lin(col);b.inputs['Emission Strength'].default_value=emit
    if tex:
        t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(tex);l.new(co.outputs['UV'],t.inputs[0]);l.new(t.outputs[0],b.inputs['Base Color'])
        if emit: l.new(t.outputs[0],b.inputs['Emission Color'])
    if var:
        t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=.45;t.inputs['Detail'].default_value=10;l.new(co.outputs['Object'],t.inputs['Vector'])
        r=n.new('ShaderNodeMapRange');r.inputs[1].default_value=.3;r.inputs[2].default_value=.7;r.inputs[3].default_value=1-var;r.inputs[4].default_value=1+var*.4;l.new(t.outputs[0],r.inputs[0])
        h=n.new('ShaderNodeHueSaturation');h.inputs['Color'].default_value=lin(col);l.new(r.outputs[0],h.inputs['Value']);l.new(h.outputs[0],b.inputs['Base Color'])
    if bump:
        s,st,d=bump;t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=s;t.inputs['Detail'].default_value=8;l.new(co.outputs['Object'],t.inputs['Vector'])
        q=n.new('ShaderNodeBump');q.inputs['Strength'].default_value=st;q.inputs['Distance'].default_value=d;l.new(t.outputs[0],q.inputs['Height']);l.new(q.outputs[0],b.inputs['Normal'])
    return m
def add(o,m=None):
    if m:o.data.materials.append(m)
    return o
def smooth(o):
    for p in o.data.polygons:p.use_smooth=True
def box(x,y,z,w,h,d,m,bev=.03,rot=0,seg=4):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z),rotation=(0,0,rot));o=bpy.context.object;o.scale=(w,h,d);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bev:
        q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=seg;q.limit_method='ANGLE';smooth(o)
    return add(o,m)
def rr(w,h,r,n=12):
    P=[]
    for cx,cy,a in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(n+1):
            t=math.radians(a+90*i/n);P.append((cx+r*math.cos(t),cy+r*math.sin(t)))
    return P
def shape(loops,depth,m,x=0,y=0,z=0,bev=.01,rot=0,res=3):
    c=bpy.data.curves.new('c','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=max(depth/2-bev,0);c.bevel_depth=bev;c.bevel_resolution=res;c.offset=-bev
    for L in loops:
        s=c.splines.new('POLY');s.points.add(len(L)-1);s.use_cyclic_u=True
        for p,q in zip(s.points,L):p.co=(q[0],q[1],0,1)
    o=bpy.data.objects.new('s',c);C.objects.link(o);o.location=(x,y,z+depth/2);o.rotation_euler[2]=rot;return add(o,m)
U=.05  # 1 unidade do logo = 5px ; modulo 36x29 = 180x145px
def module(m,depth=.05,z=0,bev=.008,x=0,y=0,k=1,rot=0):
    u=U*k;return shape([rr(36*u,29*u,6*u),rr(26*u,19*u,1.5*u)[::-1]],depth,m,x,y,z,bev,rot)
def text(s,x,y,z,size,m,align='LEFT',depth=.002,rot=0):
    c=bpy.data.curves.new('t','FONT');c.body=s;c.size=size;c.font=bpy.data.fonts.load(D+'/sg.ttf',check_existing=True);c.align_x=align;c.align_y='CENTER';c.extrude=depth
    o=bpy.data.objects.new('t',c);C.objects.link(o);o.location=(x,y,z);o.rotation_euler[2]=rot;return add(o,m)
def plane(x,y,z,w,h,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_plane_add(size=1,location=(x,y,z),rotation=rot);o=bpy.context.object;o.scale=(w,h,1);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);return add(o,m)
def cyl(p,q,r,m,v=48):
    p,q=Vector(p),Vector(q);bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=(q-p).length,location=(p+q)/2,vertices=v);o=bpy.context.object;o.rotation_mode='QUATERNION';o.rotation_quaternion=(q-p).to_track_quat('Z','Y');b=o.modifiers.new('b','BEVEL');b.width=min(.02,r*.3);b.segments=3;b.limit_method='ANGLE';smooth(o);return add(o,m)
def area(loc,to,w,e,col='#FFFFFF',h=None):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=w;l.color=lin(col)[:3]
    if h:l.shape='RECTANGLE';l.size_y=h
    o=bpy.data.objects.new('a',l);C.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def sun(d,e,ang=1.2,col='#FFF1DE'):
    l=bpy.data.lights.new('s','SUN');l.energy=e;l.angle=math.radians(ang);l.color=lin(col)[:3];o=bpy.data.objects.new('s',l);C.objects.link(o);o.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler()
def hidecam(o): o.visible_camera=False;o.visible_diffuse=False;o.visible_glossy=False;return o
def leaves(d,dist,seed=3,n=70,cx=0,cy=0,sp=6):
    random.seed(seed);d=Vector(d).normalized();m=mat('#222222',1)
    for b in range(5):
        a=random.uniform(-.5,.9)+b*.3;bx,by=cx+random.uniform(-sp,sp),cy+random.uniform(-sp,sp)
        for i in range(n//5):
            t=i*.62;s=1 if i%2 else -1;x=bx+math.cos(a)*t;y=by+math.sin(a)*t;L=[]
            for k in range(24):
                q=k/24*2*math.pi;L.append((math.cos(q)*1.0,math.sin(q)*.26*(1-.35*math.cos(q))))
            o=shape([L],.002,m,0,0,0,0,0);o.location=Vector((x+math.cos(a+s*.9)*.9,y+math.sin(a+s*.9)*.9,0))-d*dist;o.rotation_euler[2]=a+s*.9;hidecam(o)
def window(d,dist,cx,cy,w,h,nx,ny,bar=.25,far=40):
    d=Vector(d).normalized();m=mat('#222222',1);z=-d*dist
    def b(x,y,ww,hh):hidecam(box(x+z.x,y+z.y,z.z,ww,hh,.05,m,0))
    b(cx-w/2-far/2,cy,far,far*2);b(cx+w/2+far/2,cy,far,far*2);b(cx,cy+h/2+far/2,w,far);b(cx,cy-h/2-far/2,w,far)
    for i in range(1,nx):b(cx-w/2+w*i/nx,cy,bar,h)
    for i in range(1,ny):b(cx,cy-h/2+h*i/ny,w,bar)
def world(c,e):
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=lin(c);b.inputs[1].default_value=e
def render(name,dist=40,dof=None,exp=0,samples=96,look='AgX - Medium High Contrast',vt='AgX',focus=0):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);C.objects.link(o);o.location=(0,0,dist);S.camera=o
    c.sensor_fit='HORIZONTAL';c.angle=2*math.atan(5.4/(dist-focus));c.clip_end=500
    if dof:c.dof.use_dof=True;c.dof.focus_distance=dist-focus;c.dof.aperture_fstop=dof
    k=float(os.environ.get('K','.5'));S.render.engine='CYCLES';S.cycles.samples=int(samples*(.7 if k==1 else .3));S.cycles.use_denoising=True;S.cycles.denoiser='OPENIMAGEDENOISE';S.cycles.max_bounces=8
    S.render.resolution_x=1080;S.render.resolution_y=1920;S.render.resolution_percentage=int(100*k);S.view_settings.view_transform=vt
    try:S.view_settings.look=look
    except Exception as e:print(e)
    S.view_settings.exposure=exp;S.render.threads_mode='FIXED';S.render.threads=int(os.environ.get('T','4'));S.render.filepath=f'{D}/out/{name}.png';
    if HOOK is None: bpy.ops.render.render(write_still=True);return
    S.render.resolution_percentage=80;S.cycles.samples=int(os.environ.get("SP","12"));S.render.use_persistent_data=True
    def cam(d): o.location[2]=d;c.angle=2*math.atan(5.4/(d-focus));c.dof.focus_distance=d-focus
    for i in FR:
        HOOK(i,1-(1-i/14)**3,cam);S.render.filepath=f'{D}/seq/{name}_{i:02d}.png';bpy.ops.render.render(write_still=True)

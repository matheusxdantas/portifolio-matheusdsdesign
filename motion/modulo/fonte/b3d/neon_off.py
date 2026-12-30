from lib import *
random.seed(2);mo=mat('#24262B',.95,bump=(9,.5,.05));bs=[mat(c,.82,bump=(6,.7,.06),var=.35) for c in('#3A3D45','#30333A','#454852','#2B2E35')]
plane(0,0,-.32,16,24,mo)
for r in range(-17,18):
    for c in range(-5,6):
        box(c*1.95+(.975 if r%2 else 0)+random.uniform(-.02,.02),r*.62,-.3+random.uniform(-.03,.03),1.86,.54,.4,random.choice(bs),.035,random.uniform(-.006,.006),2)
def tube(w,h,r,rad,m,z):
    c=bpy.data.curves.new('n','CURVE');c.dimensions='3D';c.bevel_depth=rad;c.bevel_resolution=8;s=c.splines.new('POLY');P=rr(w,h,r,7);s.points.add(len(P)-1);s.use_cyclic_u=True
    for p,q in zip(s.points,P):p.co=(*q,0,1)
    o=bpy.data.objects.new('n',c);C.objects.link(o);o.location=(0,0,z);add(o,m)
g=mat('#2E5BFF',.2,emit=0.02);n=g.node_tree;b=n.nodes['Principled BSDF'];lw=n.nodes.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.35;mx=n.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=lin('#5C84FF');mx.inputs[7].default_value=lin('#2454FF');n.links.new(lw.outputs['Facing'],mx.inputs[0]);n.links.new(mx.outputs[2],b.inputs['Emission Color'])
tube(31*U,24*U,3.7*U,.085,g,.36)
mt=mat('#9A9CA0',.3,1);bk=mat('#050505',.5)
for x,y in((-.5,.6),(.5,.6),(-.5,-.6),(.5,-.6)):cyl((x,y,-.1),(x,y,.36),.035,mt)
c=bpy.data.curves.new('w','CURVE');c.dimensions='3D';c.bevel_depth=.03;s=c.splines.new('BEZIER');s.bezier_points.add(2)
for p,q in zip(s.bezier_points,((.78,-.3,.3),(1.5,-3.6,.02),(1.15,-12,.02))):p.co=q;p.handle_left_type=p.handle_right_type='AUTO'
o=bpy.data.objects.new('w',c);C.objects.link(o);add(o,bk)
world('#2A3350',.35)
for yy in(.6,-.6):area((0,yy,1.5),(0,yy,-1),2.6,0.01,BLUE)
for o in S.objects:
    if o.type=='LIGHT':o.visible_camera=False;o.visible_glossy=False
area((9,-8,8),(0,-4,0),7,420,'#3D5BFF');area((-9,11,7),(0,3,0),5,900,'#FFC48F')
render('neon_off',exp=.5,look='None',vt='Standard',focus=.36)

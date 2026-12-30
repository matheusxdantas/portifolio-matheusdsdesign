from lib import *
F=-6.4
wall=mat('#D9D6CF',.92,bump=(1.4,.12,.12),var=.05);fl=mat('#8E8A83',.35,bump=(.8,.08,.05),var=.3)
def wood(c1,c2,s=1.6):
    m=mat(c1,.45);n=m.node_tree;N=n.nodes;co=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.35*s,5*s,5*s);t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=1.2;t.inputs['Detail'].default_value=12;t.inputs['Distortion'].default_value=.6;r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=lin(c1);r.color_ramp.elements[1].color=lin(c2);r.color_ramp.elements[0].position=.35;r.color_ramp.elements[1].position=.65
    n.links.new(co.outputs['Object'],mp.inputs[0]);n.links.new(mp.outputs[0],t.inputs[0]);n.links.new(t.outputs[0],r.inputs[0]);n.links.new(r.outputs[0],N['Principled BSDF'].inputs['Base Color']);return m
oak=wood('#8A5F3A','#B98A5C');wal=wood('#3A2417','#5E3D28');blk=mat('#0E0E0F',.4);met=mat('#1A1A1C',.35,.8);wht=mat('#F2F1ED',.5);alu=mat('#C9CBCE',.28,1)
plane(0,0,-.02,40,40,wall);plane(0,F,30,60,60,fl,(-math.pi/2,0,0));box(0,F+.17,.03,40,.34,.06,wht,.01)
module(blk,.16,.14,.012)
# mesa
Dk=F+2.15;box(2.6,Dk,2.1,9.4,.14,3.2,oak,.03)
for x in(-1.75,6.9):
    for z in(.8,3.4):cyl((x,F,z),(x,Dk,z),.055,met)
    cyl((x,Dk-.15,.8),(x,Dk-.15,3.4),.045,met)
# gaveteiro
for i in range(3):box(5.4,F+.35+i*.6,2.0,1.9,.56,2.4,wht,.03)
# monitor com o site real
box(2.5,Dk+1.62,1.5,3.75,2.32,.09,blk,.06);sc=plane(2.5,Dk+1.62,1.551,3.6,2.17*1.0,mat('#FFFFFF',.3,emit=.75,tex=D+'/../site_d.png'))
box(2.5,Dk+.35,1.35,.55,.75,.06,alu,.02);box(2.5,Dk+.09,1.6,1.25,.04,.9,alu,.015)
box(2.4,Dk+.1,2.75,1.5,.05,.5,wht,.02);box(3.6,Dk+.1,2.75,.24,.07,.38,wht,.03)
# luminaria articulada
cyl((-.9,Dk+.07,1.5),(-.9,Dk+.13,1.5),.32,blk);cyl((-.9,Dk+.1,1.5),(-1.35,Dk+1.5,1.5),.03,blk);cyl((-1.35,Dk+1.5,1.5),(-.1,Dk+2.15,1.6),.03,blk)
bpy.ops.mesh.primitive_cone_add(radius1=.36,radius2=.13,depth=.5,location=(.05,Dk+1.98,1.65),rotation=(-math.pi/2,0,0),vertices=64);o=bpy.context.object;o.rotation_euler=(-math.pi/2,.35,0);smooth(o);add(o,blk)
# livros e caneca
random.seed(5);x=4.75
for c,h in(('#2454FF',1.05),('#E9E6DD',.95),('#1B1B1D',1.12),('#C9C2B2',.9),('#D9D6CF',1.0),('#33363D',.86)):
    w=random.uniform(.11,.2);box(x+w/2,Dk+.07+h/2,1.4,w,h,.8,mat(c,.7),.012);x+=w+.012
cyl((.75,Dk+.07,2.4),(.75,Dk+.42,2.4),.15,wht)
# quadros encostados no chao: capas do portfolio
def frame(x,y,w,h,img,z=.5,t=.1):
    a=box(x,y,z,w+.18,h+.18,.08,blk,.01);b=plane(x,y,z+.045,w,h,mat('#FFFFFF',.5,tex=IMG+img))
    for q in(a,b):q.rotation_euler[0]=-t if False else 0
frame(-4.1,F+1.75,2.15,3.3,'daia-capa-v2.webp',.35);frame(-2.75,F+1.3,1.6,2.4,'fantasia-capa-v2.webp',.75)
# cadeira
cx,cz=1.6,5.2
sh=[(-.75,0),(-.7,.7),(-.45,1.25),(0,1.38),(.45,1.25),(.7,.7),(.75,0)]
box(cx,F+1.35,cz,1.45,.16,1.4,blk,.08);box(cx,F+2.35,cz+.68,1.4,1.1,.12,blk,.12)
for s in(-.45,.45):cyl((cx+s,F+1.4,cz+.7),(cx+s,F+2.0,cz+.72),.03,met)
cyl((cx,F+.35,cz),(cx,F+1.3,cz),.06,alu)
for i in range(5):
    a=i*1.257+.3;cyl((cx,F+.35,cz),(cx+.75*math.cos(a),F+.2,cz+.75*math.sin(a)),.045,alu);cyl((cx+.75*math.cos(a)-.05,F+.1,cz+.75*math.sin(a)),(cx+.75*math.cos(a)+.05,F+.1,cz+.75*math.sin(a)),.1,blk)
# pendente
cyl((-3.7,14,1.1),(-3.7,3.7,1.1),.014,blk);bpy.ops.mesh.primitive_uv_sphere_add(radius=.62,location=(-3.7,3.2,1.1),segments=64,ring_count=32);o=bpy.context.object;smooth(o);add(o,mat('#FFF3E2',.4,emit=1.3))
hidecam(box(0,2.5,30,120,25,.05,mat('#222222',1),0))
d=(.78,-.42,-.55);sun(d,4.2,.8);window(d,18,-.6,3.2,9,12,3,4,.28);world('#CBD8EE',.75)
render('studio',dist=26,exp=-.1,focus=.3)

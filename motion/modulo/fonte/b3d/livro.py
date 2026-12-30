from lib import *
plane(0,0,0,60,60,mat('#DDDAD3',.9,bump=(2.2,.3,.15),var=.12))
cl=mat('#1038F0',.85,bump=(1,.1,.01),sheen=.25);n=cl.node_tree;N=n.nodes;co=N.new('ShaderNodeTexCoord');h=None
ws=[]
for ax in('X','Y'):
    t=N.new('ShaderNodeTexWave');t.bands_direction=ax;t.inputs['Scale'].default_value=9;t.inputs['Distortion'].default_value=1.4;t.inputs['Detail'].default_value=3;t.inputs['Detail Scale'].default_value=3;n.links.new(co.outputs['Object'],t.inputs[0]);ws.append(t)
a=N.new('ShaderNodeMath');a.operation='MULTIPLY';n.links.new(ws[0].outputs[1],a.inputs[0]);n.links.new(ws[1].outputs[1],a.inputs[1]);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.55;b.inputs['Distance'].default_value=.03;n.links.new(a.outputs[0],b.inputs['Height']);n.links.new(b.outputs[0],N['Principled BSDF'].inputs['Normal'])
pg=mat('#F3EFE4',.9);wi=mat('#F6F6F3',.5);kk=mat('#121213',.8,bump=(120,.3,.01))
def book(x,y,z,r,m,W=9.6,H=13.2,T=1.0):
    c,s=math.cos(r),math.sin(r);f=lambda a,b:(x+a*c-b*s,y+a*s+b*c)
    box(*f(.1,0),z+T/2,W-.5,H-.5,T-.1,pg,.01,r);box(*f(0,0),z+.06,W,H,.12,m,.045,r);box(*f(.36,0),z+T,W-.72,H,.14,m,.05,r);box(*f(-W/2+.17,0),z+T/2+.02,.34,H,T+.1,m,.12,r);box(*f(-W/2+.52,0),z+T-.03,.5,H-.02,.08,m,.02,r)
    return z+T+.07
book(1.5,-1.6,0,-.17,kk);z=book(1.35,0,1.1,0,cl)
module(wi,.02,z-.006,.004)
text('Portfólio',-2.55,-5.55,z+.004,.62,wi);text('2026',5.0,-5.55,z+.004,.62,wi,'RIGHT');text('Matheus DS Design',-2.55,5.6,z+.004,.42,wi)
d=(.62,-.5,-.62);sun(d,5.5,1.0);window(d,16,.3,.6,13,19,2,2,.4);world('#C4D2EC',.6);render('livro',exp=0,focus=2.2)

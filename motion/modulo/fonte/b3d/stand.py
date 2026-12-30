from lib import *
F=-5.2
flr=mat('#4A4B4E',.22,bump=(.6,.05,.04),var=.2);ply=mat('#E9E7E1',.55);wht=mat('#F0EFEB',.6);blu=mat(BLUE,.5);blk=mat('#0D0D0E',.45);dark=mat('#15161A',.9);met=mat('#8A8C90',.3,1)
def led(x,y,z,w,h,d,e,c='#FFF4E6'):box(x,y,z,w,h,d,mat(c,.4,emit=e),0)
plane(0,F-.3,10,80,60,flr,(-math.pi/2,0,0));plane(0,0,-9,80,60,dark)
W=9.6;Dp=6.5;T=5.0
box(0,F-.15,Dp/2,W+.4,.3,Dp+.4,ply,.02);led(0,F-.27,Dp+.21,W+.3,.035,.02,9)
box(0,(F+T)/2,-.15,W,T-F,.3,wht,.01)            # parede do fundo
box(W/2-.12,(F+T)/2,Dp/2-.6,.24,T-F,Dp-1.2,blu,.01)   # lateral azul
# ripado de madeira a esquerda
import importlib
oak=mat('#A97B4E',.5,var=.35)
for i in range(13):box(-W/2+.16+i*.22,(F+T)/2,.06,.11,T-F,.14,oak,.01,seg=2)
module(blk,.22,.12,.015);
# halo atras do modulo
for (x,y,w,h) in((0,.6,1.5,.04),(0,-.6,1.5,.04),(-.78,0,.04,1.1),(.78,0,.04,1.1)):led(x,y,.05,w,h,.03,14)
# testeira
box(0,T+.55,Dp-.5,W+.24,1.1,.3,blk,.01);text('Matheus DS Design',-W/2+1.35,T+.55,Dp-.34,.62,mat('#F4F4F1',.4,emit=1.2));box(-W/2+.0,(F+T)/2+.0,Dp-.5,.24,T-F,.24,blk,.01)
box(0,T+.95,Dp/2,.12,.12,Dp,blk,0);box(-W/2+.1,T+.95,Dp/2,.12,.12,Dp,blk,0);box(W/2-.1,T+.95,Dp/2,.12,.12,Dp,blk,0)
# quadros no fundo
def frame(x,y,w,h,img):box(x,y,.06,w+.14,h+.14,.1,blk,.01);plane(x,y,.115,w,h,mat('#FFFFFF',.5,tex=IMG+img))
frame(2.75,.35,1.55,2.35,'daia-capa-v2.webp')
frame(2.75,-2.1,1.55,1.03,'minaspao-logo.webp')
# balcao, banqueta, tela
box(-1.9,F+1.35,3.2,3.4,2.7,1.2,blk,.03);box(-1.9,F+2.76,3.2,3.6,.12,1.4,wht,.02);led(-1.9,F+.06,3.82,3.3,.04,.02,7)
box(-2.8,F+3.3,3.1,.95,.68,.04,blk,.03);plane(-2.8,F+3.3,3.125,.89,.62,mat('#FFFFFF',.3,emit=1.0,tex=D+'/../site_d2.png'))
for x in(1.7,3.0):
    z=3.1;cyl((x,F+1.85,z),(x,F+1.98,z),.42,blu if x<2 else wht);cyl((x,F+.05,z),(x,F+1.85,z),.05,met);cyl((x,F,z),(x,F+.05,z),.4,met)
for x in(-3.2,0,3.2):
    cyl((x,T+.85,3.6),(x,T+.35,3.4),.13,blk)
    l=bpy.data.lights.new('s','SPOT');l.energy=900;l.spot_size=.95;l.spot_blend=.7;l.shadow_soft_size=.12;l.color=lin('#FFEBD2')[:3];o=bpy.data.objects.new('s',l);C.objects.link(o);o.location=(x,T+.3,3.4);o.rotation_euler=(Vector((x*.8,-1.0,0))-o.location).to_track_quat('-Z','Y').to_euler()
random.seed(9)
for i in range(26):led(random.uniform(-14,14),random.uniform(6.5,11),-random.uniform(6,8.5),random.uniform(.3,1.6),.05,.05,random.uniform(3,9),random.choice(('#FFF1DC','#DCE7FF')))
area((0,12,14),(0,0,2),10,700,'#DCE6FF');world('#4B587A',.3)
render('stand',dist=27,exp=.35,focus=.3,samples=128)

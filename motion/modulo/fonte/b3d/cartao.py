from lib import *
plane(0,0,0,60,60,mat('#C9C7C1',.85,bump=(3,.35,.12),var=.2))
e=mat(BLUE,.6);k=mat('#101011',.72,bump=(160,.12,.006));w=mat('#F1F0EC',.8,bump=(160,.12,.006));wi=mat('#F4F4F1',.45);ink=mat(INK,.6)
def card(x,y,z,r,m):
    box(x,y,z+.05,8.6,5.1,.1,e,.01,r,1);box(x,y,z+.107,8.6,5.1,.014,m,.004,r,1)
random.seed(4)
for i in range(5):card(random.uniform(-.05,.05),random.uniform(-.05,.05),i*.114,random.uniform(-.012,.012),k)
card(0,0,.57,0,k);z=.57+.114
module(wi,.012,z,.003)
def back(x,y,r):
    card(x,y,0,r,w);c,s=math.cos(r),math.sin(r);f=lambda a,b:(x+a*c-b*s,y+a*s+b*c)
    text('Matheus DS Design',*f(-3.7,1.75),.12,.5,ink,rot=r);text('matheusdsdesign@gmail.com',*f(-3.7,-1.4),.12,.34,ink,rot=r);text('Rio de Janeiro',*f(-3.7,-1.9),.12,.34,ink,rot=r);module(e,.004,.118,.001,*f(3.45,1.75),k=.4,rot=r)
back(2.6,-6.2,-.2);back(-3.4,6.6,.16)
d=(.55,-.62,-.62);sun(d,5.2,1.6);leaves(d,9,seed=8,n=90,sp=7);world('#C8D6EE',.62)
render('cartao',exp=-.05,focus=.69)

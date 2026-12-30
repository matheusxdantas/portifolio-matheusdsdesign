from lib import *
import numpy as np
W,H=13.5,22;nx,ny=420,700
X,Y=np.meshgrid(np.linspace(-W/2,W/2,nx),np.linspace(-H/2,H/2,ny))
rng=np.random.default_rng(11);Z=np.zeros_like(X)
# corpo: volume do peito + dobras diagonais que nascem nos ombros e na axila
Z+=-.022*X**2
def fold(x0,y0,a,L,w,h):
    dx,dy=X-x0,Y-y0;u=dx*math.cos(a)+dy*math.sin(a);v=-dx*math.sin(a)+dy*math.cos(a)+.05*np.sin(u*1.1+x0)*1.6
    ww=w*(1+.35*np.clip(u/L,-1,1));return h*np.exp(-(v/ww)**2)*np.exp(-(u/L)**4)
for x0,y0,a,L,w,h in[(-4.6,1.8,-.95,4.2,.42,.55),(-3.9,-1.2,-1.12,5,.5,.5),(4.7,2.2,-2.2,4.4,.45,.6),(4.0,-1.6,-2.0,5,.55,.5),(-1.7,-6.2,-1.35,4,.5,.42),(1.9,-6.8,-1.75,4,.55,.45),(.2,-8.4,-1.6,3.2,.45,.35),(-5.4,-4.5,-.8,3.5,.4,.45),(5.3,-5,-2.4,3.5,.4,.45),(-3.6,5.3,-.55,2.6,.4,.28),(3.7,5.0,-2.6,2.6,.4,.28)]:Z+=fold(x0,y0,a,L,w,h)
for i in range(16):
    x0,y0=rng.uniform(-6,6),rng.uniform(-11,8);
    if abs(x0)<2 and abs(y0)<2:continue
    Z+=fold(x0,y0,rng.uniform(-2.3,-.8),rng.uniform(1.2,3),rng.uniform(.25,.5),rng.uniform(.06,.16))
cx,cy,rx,ry=0,9.6,3.5,3.9
q=np.sqrt(((X-cx)/rx)**2+((Y-cy)/ry)**2);V=np.stack([X,Y,Z],-1).reshape(-1,3);F=[]
for j in range(ny-1):
    for i in range(nx-1):
        if q[j,i]>1.0:F.append((j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i))
me=bpy.data.meshes.new('t');me.from_pydata(V.tolist(),[],F);o=bpy.data.objects.new('t',me);C.objects.link(o);smooth(o)
def fabric(col,s=26):
    m=mat(col,1.0,sheen=.12);n=m.node_tree;N=n.nodes;b=N['Principled BSDF'];co=N.new('ShaderNodeTexCoord');h=[]
    for ax,sc in(('X',s),('Y',s*.8)):
        t=N.new('ShaderNodeTexWave');t.bands_direction=ax;t.inputs['Scale'].default_value=sc;t.inputs['Distortion'].default_value=1.2;t.inputs['Detail'].default_value=2;n.links.new(co.outputs['Object'],t.inputs[0]);h.append(t)
    a=N.new('ShaderNodeMath');a.operation='MULTIPLY';n.links.new(h[0].outputs[1],a.inputs[0]);n.links.new(h[1].outputs[1],a.inputs[1])
    bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.6;bp.inputs['Distance'].default_value=.03;n.links.new(a.outputs[0],bp.inputs['Height']);n.links.new(bp.outputs[0],b.inputs['Normal']);return m
bk=fabric('#E4E2DB');add(o,bk)
wh=mat('#0C0C0D',.75,bump=(45,.35,.01))
# estampa: mesma malha, so as faces dentro do modulo, elevada 0.012
from PIL import Image,ImageDraw
def inside(x,y):
    def r(w,h,rad):
        dx=np.maximum(np.abs(x)-(w/2-rad),0);dy=np.maximum(np.abs(y)-(h/2-rad),0);return (dx**2+dy**2<=rad**2)&(np.abs(x)<=w/2)&(np.abs(y)<=h/2)
    return r(36*U,29*U,6*U)&~r(26*U,19*U,1.5*U)
g=np.linspace(-1,1,520);GX,GY=np.meshgrid(g,g);from bisect import bisect
ix=(GX+W/2)/W*(nx-1);iy=(GY+H/2)/H*(ny-1);i0=ix.astype(int);j0=iy.astype(int);fx,fy=ix-i0,iy-j0
GZ=Z[j0,i0]*(1-fx)*(1-fy)+Z[j0,i0+1]*fx*(1-fy)+Z[j0+1,i0]*(1-fx)*fy+Z[j0+1,i0+1]*fx*fy+.012
M=inside(GX,GY);F2=[(j*520+i,j*520+i+1,(j+1)*520+i+1,(j+1)*520+i) for j in range(519) for i in range(519) if M[j,i]]
me=bpy.data.meshes.new('p');me.from_pydata(np.stack([GX,GY,GZ],-1).reshape(-1,3).tolist(),[],F2);p=bpy.data.objects.new('p',me);C.objects.link(p);smooth(p);add(p,wh)
# gola canelada
rb=mat('#E0DED6',1.0,sheen=.1);vs=[];fs=[];na,nb=900,14
for i in range(na):
    a=math.pi+math.pi*i/(na-1)
    for k in range(nb):
        t=k/(nb-1);r=1.0+.2*t-.02;rib=.022*math.sin(i*1.35)
        x=cx+rx*r*math.cos(a);y=cy+ry*r*math.sin(a);vs.append((x,y,-.022*x*x+.03+.1*min(1,6*t,6*(1-t))**.5+rib*.8))
for i in range(na-1):
    for k in range(nb-1):fs.append((i*nb+k,i*nb+k+1,(i+1)*nb+k+1,(i+1)*nb+k))
me=bpy.data.meshes.new('g');me.from_pydata(vs,[],fs);g=bpy.data.objects.new('g',me);C.objects.link(g);smooth(g);add(g,rb)
plane(0,9.5,-1.6,14,10,fabric('#D3D0C7'));bpy.context.object.rotation_euler[0]=.15

world('#C6D2EA',.42);area((-11,7,5.5),(0,0,0),2.6,1700,'#FFF1DF')
render('camiseta',dist=36,exp=-.1)

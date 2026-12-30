from lib import *
import bmesh
box(0,0,-1.6,40,40,1,mat('#1B1C1F',.45,.6,bump=(60,.1,.01)),0)
dk=mat('#26282C',.55,bump=(90,.16,.01));bl=mat(BLUE,.45,bump=(90,.14,.01));wh=mat('#F4F4F1',.5)
P=3.05
def key(x,y,m,w=1):
    bm=bmesh.new();g=[]
    bw,bh=(P*w-.12)/2,(P-.12)/2;tw,th=bw-.36,bh-.36;N=14;V=[]
    L=[rr(bw*2,bh*2,.22,6)]
    levels=[(bw,bh,.24,-1.1),(bw,bh,.26,-.95),(bw-.1,bh-.1,.34,-.45),(tw+.1,th+.1,.45,-.1),(tw+.04,th+.04,.47,-.03),(tw-.05,th-.05,.46,0),(tw-.3,th-.3,.4,-.035),(tw-.7,th-.7,.25,-.07)]
    for a,b,r,z in levels:V.append([bm.verts.new((x+p[0],y+p[1]+(.0),z)) for p in rr(a*2,b*2,r,8)])
    for A,B in zip(V,V[1:]):
        for i in range(len(A)):bm.faces.new((A[i],A[(i+1)%len(A)],B[(i+1)%len(A)],B[i]))
    bm.faces.new(V[-1]);me=bpy.data.meshes.new('k');bm.to_mesh(me);o=bpy.data.objects.new('k',me);C.objects.link(o);smooth(o);add(o,m)
rows=['QWERTYU','1ASPDS2','ZXCVBNM','FGHJKLÇ','OIUYTRE']
rows=['12345','QWERT','AFGHL','ZD SK','XCVBN','UIOPM','67890']
for j,r in enumerate(rows):
    off=[0,.4,-.5,0,.55,-.35,.2][j]*P*.55
    for i,ch in enumerate(r):
        x=(i-2)*P+off;y=(3-j)*P
        if j==3 and i==2:key(0,0,bl)
        else:
            key(x,y,dk);text(ch,x-.62,y+.6,-.0,.62,wh,'CENTER',.004)
module(wh,.05,-.055,.006)
world('#8FA0C0',.5);area((-9,9,9),(0,0,0),3,3400,'#FFE9D2');area((10,-5,6),(0,0,0),6,900,'#9DB4FF')
render('tecla',dist=34,dof=.12,exp=.35)

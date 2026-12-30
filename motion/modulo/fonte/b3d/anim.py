import sys,os,time;D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
import lib;from lib import *
n=sys.argv[1]; 
if len(sys.argv)>2: lib.FR=[int(x) for x in sys.argv[2].split(',')]
src=open(f'{D}/{n}.py').read()
g=dict(vars(lib));
def names():return set(S.objects)
if n=='tecla':
    src=src.replace("key(0,0,bl)","key(0,0,bl);BK=bpy.context.scene.objects[-1]").replace("module(wh,.03","MD=module(wh,.03").replace("module(wh,.05","MD=module(wh,.05")
    def h(i,e,cam):
        z=[0,-.04,-.16,-.32,-.42,-.44,-.42,-.33,-.2,-.09,-.03,.01,.01,0,0][i];g['BK'].location[2]=z;g['MD'].location[2]=g['z0']+z
elif n=='cartao':
    src=src.replace("back(2.6,-6.2,-.2)","_a=set(S.objects);back(2.6,-6.2,-.2);CA=set(S.objects)-_a").replace("leaves(d,","_b=set(S.objects);leaves(d,").replace(";world(",";LV=set(S.objects)-_b;world(")
    def h(i,e,cam):
        import mathutils
        if 'P0' not in g:g['P0']={o:o.location.copy() for o in g['CA']|g['LV']}
        for o in g['CA']:o.location=g['P0'][o]+Vector(((1-e)*.9,-(1-e)*3.0,0))
        for k,o in enumerate(sorted(g['LV'],key=lambda o:o.name)):p=g['P0'][o];o.location=p+Vector((.5*(i/14)+.05*math.sin(i*.35+p.x),.28*(i/14)+.08*math.sin(i*.4+p.y),0))
elif n=='livro':
    src=src.replace("book(1.5,-1.6,0,-.17,kk)","_a=set(S.objects);book(1.5,-1.6,0,-.17,kk);BB=set(S.objects)-_a").replace("window(d,","_b=set(S.objects);window(d,").replace(";world(",";WN=set(S.objects)-_b;world(")
    def h(i,e,cam):
        if 'P0' not in g:g['P0']={o:o.location.copy() for o in g['BB']|g['WN']}
        for o in g['BB']:o.location=g['P0'][o]+Vector((-(1-e)*1.0,-(1-e)*1.6,0))
        for o in g['WN']:o.location=g['P0'][o]+Vector((-.75+.75*i/14,.5-.5*i/14,0))
elif n=='camiseta':
    def h(i,e,cam):
        X,Y,W,H,np=g['X'],g['Y'],g['W'],g['H'],g['np'];t=(i-14)/14;damp=np.clip((4.6-Y)/2.5,0,1)
        if 'B0' not in g:
            g['B0']=g['Z'].copy();g['q0']=[g['o'],g['p']]
        a=.10*np.sin(X*1.1+Y*.55+t*2.4)*np.clip((np.abs(X)+np.abs(Y-.0)-1.2)/3,0,1)
        Z=g['B0']+damp*(a-.10*np.sin(X*1.1+Y*.55)*np.clip((np.abs(X)+np.abs(Y)-1.2)/3,0,1))
        m=g['SHIRT'].data;m.vertices.foreach_set('co',np.stack([X,Y,Z],-1).reshape(-1));m.update()
        L=g['LT'];p=Vector((-11+5*(1-i/14),7+2*(1-i/14),5.5));L.location=p;L.rotation_euler=(-p).to_track_quat('-Z','Y').to_euler()
    src=src.replace("smooth(o)\ndef fabric","smooth(o);SHIRT=o\ndef fabric").replace("area((-11","LT=area((-11")
elif n=='studio':
    src=src.replace("window(d,","_b=set(S.objects);window(d,").replace(";world(",";WN=set(S.objects)-_b;world(")
    def h(i,e,cam):
        if 'P0' not in g:g['P0']={o:o.location.copy() for o in g['WN']}
        for o in g['WN']:o.location=g['P0'][o]+Vector((-1.1+1.1*i/14,.55-.55*i/14,0))
        cam(38-12*e)
elif n=='stand':
    src=src.replace("render('stand'","SP=[o for o in S.objects if o.type=='LIGHT' and o.data.type=='SPOT']\nrender('stand'")
    def h(i,e,cam):
        cam(39-12*e)
        for k,o in enumerate(sorted(g['SP'],key=lambda o:o.location.x)):o.data.energy=900*min(1,max(.03,(i-1-k*2)/2.5))
lib.HOOK=h
src=src.replace("from lib import *","")
if n=='tecla':src=src.replace("render('tecla'","z0=MD.location[2]\nrender('tecla'")
t=time.time();exec(compile(src,n,'exec'),g);print('TEMPO',n,time.time()-t)

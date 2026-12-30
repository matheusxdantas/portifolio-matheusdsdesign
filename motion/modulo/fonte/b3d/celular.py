from lib import *
# icone DS: centro da tela em (163.7,318)/430x932 ; escala: 36u do simbolo = 36px css -> 1.8BU
k=1.8/36;W,H=430*k,932*k;ox=(215-61)*k;oy=-(466-114)*k
plane(0,0,-.9,80,80,mat('#B9BBC0',.6,bump=(2.5,.12,.08),var=.1))
ti=mat('#7F8186',.28,1);blk=mat('#030304',.12)
shape([rr(W+.95,H+.95,3.1,24)],.86,ti,ox,oy,-.86,.14,0,8)
shape([rr(W+.72,H+.72,2.98,24)],.03,blk,ox,oy,-.005,.012,0,3)
s=mat('#FFFFFF',.35,emit=1.0,tex=D+'/home.png');s.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0,0,0,1)
nt=s.node_tree
for l in list(nt.links):
    if l.to_socket.name=='Base Color':nt.links.remove(l)
# tela com cantos arredondados
P=rr(W,H,2.75,24);me=bpy.data.meshes.new('s');me.from_pydata([(x,y,0) for x,y in P],[],[list(range(len(P)))]);uv=me.uv_layers.new()
for i,l in enumerate(me.loops):x,y=P[l.vertex_index];uv.data[i].uv=(x/W+.5,y/H+.5)
o=bpy.data.objects.new('s',me);C.objects.link(o);o.location=(ox,oy,.03);add(o,s)
shape([rr(6.2,1.85,.92,20)],.004,mat('#000000',.3),ox,oy+H/2-1.5,.032,.001)
for y in(4,1.6):box(ox-W/2-.5,oy+y+3,-.42,.1,1.9,.34,ti,.05)
world('#D5DDF0',.55);sun((.6,-.5,-.62),2.6,2.5);window((.6,-.5,-.62),18,-2,2,15,22,2,3,.5)
render('celular',dist=38,exp=0,look='None',vt='Standard')

import os,sys,subprocess
from PIL import Image,ImageFilter,ImageChops
A='../b3d/';O=['arquivo','grade','tecla','site','celular','instagram','cartao','livro','camiseta','padrao','neon','tipografia','studio','stand','final']
D3={'tecla','cartao','livro','camiseta','studio','stand'}
on=Image.open(A+'hi/neon.png').convert('RGB');op=A+'hi/neon_off.png';off=Image.open(op if os.path.exists(op) else A+'hi/neon.png').convert('RGB')
R,G,B=on.split();t=B.point(lambda v:max(0,(v-205)*5));L=Image.composite(on,Image.new('RGB',on.size),t);on=Image.merge('RGB',(R,G.point(lambda v:v if v<120 else int(120+(v-120)*.45)),B))
for r,g in((18,.7),(60,.9),(170,1.3)):
    b=L.filter(ImageFilter.GaussianBlur(r)).split()[2];on=ImageChops.screen(on,Image.merge('RGB',[b.point(lambda v,q=q:min(255,int(v*g*q))) for q in(.1,.22,1)]))
NE=[0,.12,.55,.3,.75]+[1]*10
os.makedirs('out',exist_ok=True);k=0;falta=[]
for n in O:
    for f in range(60 if n=='final' else 15):
        if n=='neon':m=Image.blend(off,on,NE[f])
        else:
            p=(A+f'seq/{n}_{f:02d}.png') if n in D3 else f'seq/{n}_{f:02d}.png'
            if not os.path.exists(p):falta.append(p);p=A+(f'hi/{n}.png')
            m=Image.open(p).convert('RGB')
            if m.size!=(1080,1920):m=m.resize((1080,1920),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2,45,2))
        m.save(f'out/{k:04d}.png',compress_level=1);k+=1
print(k,'quadros; faltando',len(falta))
subprocess.run('ffmpeg -v error -y -framerate 30 -i out/%04d.png -f lavfi -i anullsrc=r=48000:cl=stereo -shortest -c:a aac -b:a 128k -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset slow -crf 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart ../../final/modulo-motion.mp4',shell=True,check=True)

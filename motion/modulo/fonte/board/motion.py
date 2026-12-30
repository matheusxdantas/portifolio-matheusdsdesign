import re
src=open('ui.py').read().split("css=f'''")[0]
exec(src)
CSS=f'''<meta charset=utf-8><style>@font-face{{font-family:SG;src:url({sg});font-weight:300 700}}@font-face{{font-family:IN;src:url({it});font-weight:100 900}}*{{box-sizing:border-box}}body{{margin:0}}[data-a]{{transform-box:fill-box;transform-origin:center}}
.d{{width:26px;height:26px;border-radius:50%}}.s{{width:190px;font:500 29px IN;color:#fff;text-align:center}}.s b{{display:block;width:176px;height:176px;border-radius:50%;margin:0 auto 14px;border:6px solid #0B0C0E;box-shadow:0 0 0 3px #45474d}}</style>'''
JS='''<script>const E=t=>{t=Math.min(1,Math.max(0,t));return t>=1?1:1-Math.pow(2,-9*t)};
// data-a="inicio duracao dx dy escala opacidade"
function setF(f){document.querySelectorAll('[data-a]').forEach(e=>{const[d,n,x,y,s,o]=e.dataset.a.split(' ').map(Number),p=E((f-d+1)/n),q=1-p;e.style.transform=`translate(${x*q}px,${y*q}px) scale(${s+(1-s)*p})`;e.style.opacity=o+(1-o)*Math.min(1,p*1.3)});if(window.custom)custom(f)}</script>'''
A=lambda s,a:f'<g data-a="{a}">{s}</g>'
def r(n,*ps):
    bg,h=F[n]
    for a,b in ps:
        assert a in h,(n,a[:60]);h=h.replace(a,b,1)
    F[n]=(bg,h)
OUT={}
# 1 arquivo
r('arquivo',(f'<path d="M0 887.5H',f'<path id="g" pathLength="1" d="M0 887.5H'),('<div style="position:absolute;left:838px','<div data-a="0 9 260 0 1 1" style="position:absolute;left:838px'),
 (f'<rect x="485" y="1056"',f'<g data-a="4 6 0 -16 .8 0"><rect x="485" y="1056"'),('36 × 29</text>','36 × 29</text></g><g data-a="0 9 170 240 1 1">'))
h=F['arquivo'][1];i=h.index('Matheus</text>')+len('Matheus</text>');h=h[:i]+'</g>'+h[i:]
h=re.sub(r'(<rect x="\d+" y="[\d.]+" width="18" height="18".*?/>)',lambda m:A(m[1],'2 6 0 0 0 0'),h)
F['arquivo']=(P,h);OUT['arquivo']="const L=document.getElementById('g');custom=f=>{L.setAttribute('stroke-dasharray','1 1');L.setAttribute('stroke-dashoffset',1-E((f+2)/8))}"
# 2 grade
s0=s=''.join(f'<path d="M{x} 0V1920" stroke="#fff" stroke-width="1.5" opacity=".16"/>' for x in range(0,1081,90))+''.join(f'<path d="M0 {y}H1080" stroke="#fff" stroke-width="1.5" opacity=".16"/>' for y in range(60,1921,90))
Z=lambda u,i:f'<g class="z" data-u="{u}" data-i="{i}" style="transform-origin:540px 960px">{M("#fff",u=u,o=.08)}{nodes(u)}</g>'
F['grade']=(B,sv(s0+Z(62,1)+Z(26,0)+'<path d="M0 960H1080M540 0V1920" stroke="#fff" stroke-width="1.5" opacity=".4"/>'+f'<rect x="425" y="860" width="230" height="200" fill="{B}"/>'+M('#fff')).replace('stroke="#fff"','stroke="#fff" vector-effect="non-scaling-stroke"').replace(f'<rect x="{CX-15.5*62}"','<rect class="nv" '+f'x="{CX-15.5*62}"'))
F['grade']=(B,re.sub(r'(<rect (?:class="nv" )?x="[-\d.]+" y="[-\d.]+" width="(?:806|1922|1922.0)"[^>]*?)vector-effect="non-scaling-stroke"',r'\1',F['grade'][1]))
OUT['grade']="custom=f=>document.querySelectorAll('.z').forEach(e=>{const u=+e.dataset.u,p=E((f+1-e.dataset.i*1.5)/11),s=(5+(u-5)*p)/u*(1+.004*f);e.style.transform=`scale(${s})`;e.style.opacity=Math.min(1,p*2)})"
# 4 site
r('site',('<div style="position:absolute;left:300px;top:178px','<div data-a="1 8 0 40 1 0" style="position:absolute;left:300px;top:178px'),('<div style="position:absolute;left:300px;top:610px','<div data-a="2 9 0 70 1 0" style="position:absolute;left:300px;top:610px'),('<div style="position:absolute;left:300px;top:850px','<div data-a="3 11 0 260 1 0" style="position:absolute;left:300px;top:850px'),('<text x="672"','<text data-a="0 8 60 0 1 0" x="672"'),('<div style="position:absolute;left:150px','<div data-a="0 7 0 60 1 1" style="position:absolute;left:150px'))
# 6 instagram
h=F['instagram'][1];k=[0]
def im(m):k[0]+=1;return f'<img data-a="{1+k[0]*.9:.1f} 8 0 60 .86 0"'+m[1]
h=re.sub(r'<img( src="[^"]*" style="width:300px)',im,h);k[0]=0
def sm(m):k[0]+=1;return f'<div data-a="{k[0]*1.5} 8 90 0 .8 0" class=s>'
h=re.sub(r'<div class=s>',sm,h);h=h.replace('<circle cx="540" cy="960" r="156"','<circle data-a="0 8 0 0 .82 0" cx="540" cy="960" r="156"').replace('<div style="position:absolute;left:48px;top:738px;width:390px','<div data-a="1 8 0 50 1 0" style="position:absolute;left:48px;top:738px;width:390px').replace('<div style="position:absolute;left:456px;top:738px','<div data-a="2 8 0 50 1 0" style="position:absolute;left:456px;top:738px')
F['instagram']=(F['instagram'][0],h)
# 5 celular
F['celular']=('#888',f'<img src="../b3d/hi/celular.png" style="position:absolute;width:1080px;height:1920px"><div style="position:absolute;left:235px;top:390px;width:430px;height:932px;transform:scale(5);transform-origin:0 0;border-radius:55px;overflow:hidden"><iframe id=fr src="home_a.html" style="border:0;width:430px;height:932px"></iframe></div>')
H=open('../b3d/home.html').read();open('home_a.html','w').write(H.replace("a.innerHTML+='<div class=dock>","a.innerHTML+='<div style=\"position:absolute;left:154px;top:11px;width:122px;height:36px;border-radius:18px;background:#000\"></div><div class=dock>"))
OUT['celular']="custom=f=>{const D=document.getElementById('fr').contentDocument;[...D.querySelectorAll('.i')].forEach((e,i)=>{if(e.innerText.includes('Matheus')){const k=e.querySelector('span');k.style.display='inline-block';k.style.opacity=E((f-1)/6);return}const x=parseFloat(e.style.left)-29,y=parseFloat(e.style.top)-82,p=E((f-Math.hypot(x,y)/75+.6)/8);e.style.transform=`translate(${x*.35*(1-p)}px,${y*.35*(1-p)}px) scale(${.55+.45*p})`;e.style.opacity=Math.min(1,p*1.5)})}"
# 10 padrao
s=''.join(f'<g class="m" data-c="{c}" data-r="{q}">{M(K,CX+c*216,CY+q*181)}</g>' for q in range(-6,7) for c in range(-3,4) if (q,c)!=(0,0))
F['padrao']=(P,sv(s+M(B)))
OUT['padrao']="custom=f=>document.querySelectorAll('.m').forEach(e=>{const c=+e.dataset.c,r=+e.dataset.r,d=Math.hypot(c*1.2,r),p=E((f+1-d*.75)/9);e.style.transform=`translate(${-c*216*(1-p)}px,${-r*181*(1-p)}px)`;e.style.opacity=p>.42?1:0})"
# 12 tipografia
h=F['tipografia'][1];k=[-1]
def tx(m):
    k[0]+=1;return f'<text class="r" data-k="{k[0]}" '
h=re.sub(r'<text ',tx,h);F['tipografia']=(K,h)
OUT['tipografia']="const Rr=[...document.querySelectorAll('.r')];custom=f=>Rr.forEach((e,i)=>{if(i==6||i==7){const p=E((f+1)/9),s=i==6?-1:1;e.style.transform=`translate(${s*150*(1-p)}px,0)`;e.style.opacity=Math.min(1,p*1.4);return}const j=i>7?i-1:i,s=j%2?1:-1;e.style.transform=`translate(${s*(170*(1-E((f+1)/13))-f*3)}px,0)`})"
# 15/16 final em vetor: o ponto recua ate o logo centralizado
d=open('logo.path').read()
F['final']=(P,sv(f'<g id="lg"><path d="{d}" fill="{K}" fill-rule="evenodd"/>{M(B,1993,357.5,1).replace("<rect","<rect id=md")}</g>'))
OUT['final']="""const G=document.getElementById('lg'),D=document.getElementById('md');const io=t=>t<=0?0:t>=1?1:t<.5?4*t**3:1-Math.pow(-2*t+2,3)/2;
custom=f=>{const p=io((f-6)/28),k0=5,k1=880/2400,k=k0*Math.pow(k1/k0,p),x1=540+(1993-1200)*k1,y1=960+(357.5-189)*k1,w=(k0-k)/(k0-k1),x=540+(x1-540)*w,y=960+(y1-960)*w;
let g=k;G.setAttribute('transform',`translate(${x-1993*g},${y-357.5*g}) scale(${g})`);const c=Math.min(1,Math.max(0,(f-29)/7)),m=(a,b)=>Math.round(a+(b-a)*c);D.setAttribute('stroke',`rgb(${m(36,10)},${m(84,10)},${m(255,10)})`)}"""
for n in['arquivo','grade','site','celular','instagram','padrao','tipografia','final']:
    bg,h=F[n];open(f'mo_{n}.html','w').write(CSS+JS+f'<div style="position:relative;width:1080px;height:1920px;overflow:hidden;background:{bg}">{h}</div><script>let custom;{OUT.get(n,"")};window.custom=custom</script>'.replace('let custom;','var custom;'))

import base64,glob,math
import os
I=os.path.abspath('../../../../img')+'/'
sg='../fontes/space-grotesk-latin-wght-normal.woff2';it='../fontes/inter-latin-wght-normal.woff2'
P,K,B='#F0F0ED','#0A0A0A','#2454FF';CX,CY=540,960
def M(c,cx=CX,cy=CY,u=5,o=1,sw=5): return f'<rect x="{cx-15.5*u}" y="{cy-12*u}" width="{31*u}" height="{24*u}" rx="{3.7*u}" fill="none" stroke="{c}" stroke-width="{sw*u}" opacity="{o}"/>'
def sv(s,e=''): return f'<svg style="position:absolute;inset:0;{e}" width="1080" height="1920" viewBox="0 0 1080 1920">{s}</svg>'
F={}
# --- arquivo
g=''.join(f'<circle cx="{x}" cy="{y}" r="2" fill="#C9C9C4"/>' for x in range(20,1080,40) for y in range(0,1920,40))
hd=''.join(f'<rect x="{x-9}" y="{y-9}" width="18" height="18" rx="2" fill="#fff" stroke="{B}" stroke-width="3"/>' for x in(450,630) for y in(887.5,1032.5))
F['arquivo']=(P,sv(g+f'<path d="M0 887.5H1080M0 1032.5H1080M450 0V1920M630 0V1920" stroke="{B}" stroke-width="1.5" opacity=".35"/>'+M(K)+f'<rect x="450" y="887.5" width="180" height="145" fill="none" stroke="{B}" stroke-width="3"/>'+hd+f'<rect x="485" y="1056" width="110" height="42" rx="7" fill="{B}"/><text x="540" y="1086" text-anchor="middle" font-family="IN" font-weight="600" font-size="25" fill="#fff">36 × 29</text><path d="M632 1128l5 62 17-16 26-3z" fill="{B}" stroke="#fff" stroke-width="4" stroke-linejoin="round"/><rect x="664" y="1182" width="142" height="46" rx="10" fill="{B}"/><text x="735" y="1214" text-anchor="middle" font-family="IN" font-weight="600" font-size="26" fill="#fff">Matheus</text>')+
'''<div style="position:absolute;left:838px;top:300px;width:420px;height:1010px;background:#fff;border-radius:28px;box-shadow:0 30px 80px #0002,0 0 0 1.5px #0001;font:500 27px IN;color:#0A0A0A;padding:38px 34px;box-sizing:border-box"><div style="font-weight:600">Desenho</div><div style="height:1.5px;background:#0001;margin:28px -34px"></div><div style="color:#777">Posição</div><div style="margin:16px 0 34px;background:#F3F3F1;border-radius:10px;padding:13px 18px">X&nbsp;&nbsp;540</div><div style="color:#777">Raio</div><div style="margin:16px 0 34px;background:#F3F3F1;border-radius:10px;padding:13px 18px">6</div><div style="color:#777">Traço</div><div style="margin:16px 0 34px;background:#F3F3F1;border-radius:10px;padding:13px 18px">5</div><div style="color:#777">Cor</div><div style="margin:16px 0;display:flex;gap:14px;align-items:center"><i style="width:44px;height:44px;border-radius:9px;background:#0A0A0A"></i>0A0A0A</div><div style="display:flex;gap:14px;align-items:center"><i style="width:44px;height:44px;border-radius:9px;background:#2454FF"></i>2454FF</div></div>''')
# --- grade: logo dentro do logo
s=''.join(f'<path d="M{x} 0V1920" stroke="#fff" stroke-width="1.5" opacity=".16"/>' for x in range(-0,1081,90))+''.join(f'<path d="M0 {y}H1080" stroke="#fff" stroke-width="1.5" opacity=".16"/>' for y in range(60,1921,90))
def nodes(u):
    o=''
    for w,h,r in((36,29,6),(26,19,1.5)):
        a,b,c=w*u/2,h*u/2,r*u
        o+=f'<rect x="{CX-a}" y="{CY-b}" width="{2*a}" height="{2*b}" rx="{c}" fill="none" stroke="#fff" stroke-width="2.5"/>'
        for sx in(-1,1):
            for sy in(-1,1):
                for px,py in((a-c,b),(a,b-c)):
                    o+=f'<rect x="{CX+sx*px-6}" y="{CY+sy*py-6}" width="12" height="12" fill="{B}" stroke="#fff" stroke-width="2.5"/>'
                o+=f'<circle cx="{CX+sx*(a-c)}" cy="{CY+sy*(b-c)}" r="{c}" fill="none" stroke="#fff" stroke-width="1.5" opacity=".5" stroke-dasharray="7 7"/>'
    return o
s+=M('#fff',u=26,o=.09)+nodes(26)+M('#fff',u=62,o=.07)+nodes(62)+'<path d="M0 960H1080M540 0V1920" stroke="#fff" stroke-width="1.5" opacity=".4"/>'+f'<rect x="425" y="860" width="230" height="200" fill="{B}"/>'+M('#fff')
F['grade']=(B,sv(s))
# --- site
F['site']=('#D9D9D5',f'''<div style="position:absolute;left:150px;top:520px;width:1500px;height:1700px;background:{P};border-radius:34px;box-shadow:0 60px 140px #0003,0 0 0 1.5px #0002;overflow:hidden;color:{K}">
<div style="height:118px;background:#fff;border-bottom:1.5px solid #0001;display:flex;align-items:center;gap:16px;padding-left:40px"><i class=d style="background:#FF5F57"></i><i class=d style="background:#FEBC2E"></i><i class=d style="background:#28C840"></i><div style="margin-left:96px;width:900px;height:62px;border-radius:31px;background:#F1F1EE;font:500 27px/62px IN;color:#555;padding-left:34px;box-sizing:border-box">matheusdsdesign</div></div>
<div style="position:absolute;left:300px;top:118px;right:0;height:250px"></div>
<div style="position:absolute;left:300px;top:178px;font:500 24px IN;letter-spacing:.08em;color:#5A5C5B">PORTFÓLIO · RIO DE JANEIRO · 2026</div>
<div style="position:absolute;left:300px;top:610px;font:500 82px/1.06 SG;letter-spacing:-.035em">Do briefing<br>ao arquivo final.</div>
<div style="position:absolute;left:300px;top:850px;display:flex;gap:28px"><img src="{I}minaspao-logo.webp" style="width:520px;height:400px;object-fit:cover;border-radius:24px"><img src="{I}fitplan-dieta-treino.webp" style="width:520px;height:400px;object-fit:cover;border-radius:24px"></div>
</div>'''+sv(M(K)+f'<text x="672" y="984" font-family="SG" font-weight="600" font-size="66" letter-spacing="-1.500" fill="{K}">Matheus DS</text>'))
# --- instagram
W=['daia-capa-v2.webp','minaspao-logo.webp','fitplan-dieta-treino.webp','kiru-c.webp','fantasia-capa-v2.webp','glowen-a.webp']
gr=''.join(f'<img src="{I}{w}" style="width:270px;height:338px;object-fit:cover;{"object-position:50% 20%" if "capa" in w else ""}">' for w in W[:6])
F['instagram']=('#1A1B1E',f'''<div style="position:absolute;left:306px;top:560px;width:960px;height:2000px;border-radius:150px;background:#050506;box-shadow:0 0 0 5px #54565c,0 0 0 9px #1c1d20,0 60px 160px #000a"></div>
<div style="position:absolute;left:332px;top:586px;width:908px;height:1948px;border-radius:126px;background:#0B0C0E;overflow:hidden;color:#fff">
<div style="position:absolute;left:78px;top:46px;font:600 42px IN">9:41</div>
<div style="position:absolute;left:356px;top:34px;width:240px;height:72px;border-radius:36px;background:#000"></div>
<div style="position:absolute;left:78px;top:150px;font:600 46px SG">Matheus DS Design</div>
<div style="position:absolute;left:48px;top:560px;font:600 36px IN">Matheus DS Design</div><div style="position:absolute;left:48px;top:614px;font:400 33px/1.35 IN;color:#D5D6DA">Do briefing ao arquivo final.<br>Rio de Janeiro</div>
<div style="position:absolute;left:48px;top:738px;width:390px;height:84px;border-radius:20px;background:{B};font:600 32px/84px IN;text-align:center">Seguir</div><div style="position:absolute;left:456px;top:738px;width:390px;height:84px;border-radius:20px;background:#26282C;font:600 32px/84px IN;text-align:center">Mensagem</div>
<div style="position:absolute;left:0;top:880px;width:908px;display:grid;grid-template-columns:repeat(3,300px);gap:4px">{gr.replace("width:270px;height:338px","width:300px;height:375px")}</div></div>'''+
sv(f'<defs><linearGradient id="ig" x1="0" y1="1" x2="1" y2="0"><stop stop-color="#FFC24B"/><stop offset=".5" stop-color="#F0356B"/><stop offset="1" stop-color="#A33BE0"/></linearGradient></defs><circle cx="540" cy="960" r="156" fill="none" stroke="url(#ig)" stroke-width="9"/><circle cx="540" cy="960" r="141" fill="{B}"/>'+M('#fff')+'<g fill="none" stroke="#fff" stroke-width="5"></g>')+
f'''<div style="position:absolute;left:748px;top:890px;display:flex;gap:34px"><div class=s><b style="background:url({I}daia-capa-v2.webp) 50% 25%/cover"></b>Capas</div><div class=s><b style="background:url({I}minaspao-logo.webp) 50% 40%/330%"></b>Marcas</div></div>''')
# --- padrao
s=''
for r in range(-6,7):
    for c in range(-3,4):
        if (r,c)!=(0,0): s+=M(K,CX+c*216,CY+r*181)
F['padrao']=(P,sv(s+M(B)))
# --- tipografia
rows=['Capas','Apps e telas','Campanhas','Identidade','Interfaces','Stands']
S=['Apps','Capas','Marcas','Campanhas','Stands','Interfaces','Ilustração']
s=''
for i in range(-6,7):
    y=CY+i*172
    if i==0: s+=f'<text x="{CX-128}" y="{y+47}" text-anchor="end" font-family="SG" font-weight="600" font-size="136" letter-spacing="-4" fill="{P}">Apps</text><text x="{CX+122}" y="{y+47}" font-family="SG" font-weight="600" font-size="136" letter-spacing="-4" fill="{P}">Capas</text>'
    else:
        w=[S[(i*2+j)%7] for j in range(4)];off=[-60,-320,-180,-420,-20,-250,0,-300,-90,-360,-210,-40,-280][i+6]
        s+=f'<text x="{off}" y="{y+47}" font-family="SG" font-weight="600" font-size="136" letter-spacing="-4" fill="{P}" opacity="{[0,.3,.24,.18,.13,.09,.06][abs(i)]}">{"  ".join(w)}</text>'
F['tipografia']=(K,sv(s+M(B),'white-space:pre'))
# --- logo
def logo(k,ox=0): # centraliza o logo inteiro na tela
    return f'<image href="{I}logo-preto-v2.webp" x="{CX-1200*k}" y="{CY-189*k}" width="{2400*k}" height="{378*k}"/>'
def zoom(k): return f'<image href="{I}logo-preto-v2.webp" x="{CX-1993*k}" y="{CY-357.5*k}" width="{2400*k}" height="{378*k}"/><rect x="{CX-21*k}" y="{CY-17.5*k}" width="{42*k}" height="{35*k}" fill="{P}"/>'+M(B,u=k)
F['ponto']=(P,sv(zoom(5)));F['assinatura']=(P,sv(logo(880/2400)))
css=f'''<meta charset=utf-8><style>@font-face{{font-family:SG;src:url({sg});font-weight:300 700}}@font-face{{font-family:IN;src:url({it});font-weight:100 900}}*{{box-sizing:border-box}}body{{margin:0}}
.d{{width:26px;height:26px;border-radius:50%}}.s{{width:190px;font:500 29px IN;color:#fff;text-align:center}}.s b{{display:block;width:176px;height:176px;border-radius:50%;margin:0 auto 14px;border:6px solid #0B0C0E;box-shadow:0 0 0 3px #45474d}}</style>'''
for n,(bg,h) in F.items(): open(f'ui_{n}.html','w').write(css+f'<div style="position:relative;width:1080px;height:1920px;overflow:hidden;background:{bg}">{h}</div>')

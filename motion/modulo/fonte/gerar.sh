#!/bin/bash
# Gera o video inteiro. Precisa de: python3.13, node com playwright, ffmpeg. Leva cerca de 1 hora em 4 nucleos.
set -e; cd "$(dirname "$0")"
python3 -m venv v; v/bin/pip -q install bpy==5.3.1 pillow numpy
cd b3d; mkdir -p out hi seq; node site.js; node home.js
for s in celular neon neon_off; do K=1 ../v/bin/python $s.py; cp out/$s.png hi/; done
for s in tecla cartao livro camiseta studio stand; do ../v/bin/python anim.py $s; done
cd ../board; mkdir -p seq; ../v/bin/python motion.py
node mo.js arquivo,grade,site,celular,instagram,padrao,tipografia,final
../v/bin/python compor.py

# Costruisce space-wars/index.html a partire da space-wars-terra.src.html
# (inserisce three.js r128, lo sfondo del menu e le immagini della Terra). Uso: python3 build-terra.py
# Immagini della Terra e della Luna: dagli esempi di three.js (texture NASA).
import base64, os
d = os.path.dirname(os.path.abspath(__file__))
b = lambda p: base64.b64encode(open(os.path.join(d, p), 'rb').read()).decode()
s = open(os.path.join(d, 'space-wars-terra.src.html'), encoding='utf-8').read()
for k, p in [('SFONDO','sfondo-menu.jpg'),('IMG_TERRA','terra/terra.jpg'),('IMG_MARE','terra/mare.png'),('IMG_NUVOLE','terra/nuvole.jpg'),('IMG_LUNA','terra/luna.jpg')]:
    s = s.replace(k, b(p))
s = s.replace('/*THREE_LIB*/', open(os.path.join(d, 'three.min.js'), encoding='utf-8').read())
open(os.path.join(d, '..', 'index.html'), 'w', encoding='utf-8').write(s)
print('ok')

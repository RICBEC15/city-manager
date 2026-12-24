# Costruisce space-wars/index.html a partire da space-wars-terra.src.html
# (inserisce three.js r128, lo sfondo del menu e le immagini della Terra). Uso: python3 build-terra.py
# Immagini della Terra e della Luna: dagli esempi di three.js (texture NASA).
import base64, os
d = os.path.dirname(os.path.abspath(__file__))
b = lambda p: base64.b64encode(open(os.path.join(d, p), 'rb').read()).decode()
s = open(os.path.join(d, 'space-wars-terra.src.html'), encoding='utf-8').read()
for k, p in [('SFONDO','sfondo-menu.jpg'),('IMG_TERRA','terra/terra.jpg'),('IMG_MARE','terra/mare.png'),('IMG_NUVOLE','terra/nuvole.jpg'),('IMG_LUNA','pianeti/luna.jpg')]:
    s = s.replace(k, b(p))
# (24 dic) immagini vere dei pianeti: Solar System Scope (CC BY 4.0), Plutone NASA New Horizons; luci e rilievo della Terra: NASA
for k, p in [('IMGX_MERCURIO','pianeti/mercurio.jpg'),('IMGX_VENERE_SUOLO','pianeti/venere.jpg'),('IMGX_VENERE_NUBI','pianeti/venere-nuvole.jpg'),
             ('IMGX_MARTE','pianeti/marte.jpg'),('IMGX_GIOVE','pianeti/giove.jpg'),('IMGX_SATURNO','pianeti/saturno.jpg'),('IMGX_URANO','pianeti/urano.jpg'),
             ('IMGX_NETTUNO','pianeti/nettuno.jpg'),('IMGX_PLUTONE','pianeti/plutone.jpg'),('IMGX_SOLE','pianeti/sole.jpg'),
             ('IMGX_LUCI','pianeti/terra-luci.jpg'),('IMGX_RILIEVO_TERRA','pianeti/terra-rilievo.jpg')]:
    s = s.replace("'" + k + "'", "'" + b(p) + "'")
s = s.replace('/*THREE_LIB*/', open(os.path.join(d, 'three.min.js'), encoding='utf-8').read())
open(os.path.join(d, '..', 'index.html'), 'w', encoding='utf-8').write(s)
print('ok')

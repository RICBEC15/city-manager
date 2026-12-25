# Space wars

Gioco nello spazio in 3D (un solo file HTML, funziona anche offline): Terra e sistema solare in misure vere, Via Lattea con stelle e pianeti da visitare, mappa della galassia (tasto G), tempo stimato di arrivo, atterraggi e passeggiate su pianeti e lune, da 6 a 12 pianeti per sistema con aspetti sempre diversi, grandezze uniche, teletrasporto (tasto T), 28 galassie vere da visitare (Andromeda, Nubi di Magellano, M87...) e 22 galassie inventate grandi come la Via Lattea o di più, con stelle, pianeti e nomi tutti loro, di 25 tipi diversi (spirali barrate, ad anello, a ruota di carro, in collisione, medusa, con un quasar, a gusci, superpiatte...), 100 navi spaziali guidabili con l'interno (tasti N e B), prima persona (tasto V).

Pianeti realistici: immagini vere dei pianeti del Sistema solare, atmosfera con cielo azzurro, tramonti e bagliore sui bordi, nuvole che si muovono con la loro ombra, giorno e notte con le luci delle città, rilievi, crateri e sassi disegnati sul suolo, ombre delle montagne.

Stelle doppie, triple e multiple: ogni sistema ha da 1 a 5 stelle, con le probabilità degli studi scientifici (Offner e altri 2023: stelle come il Sole 55% singole, 33% doppie, 8% triple, 3% quadruple, 1% quintuple; le nane rosse più spesso da sole, le stelle azzurre quasi sempre in gruppo). Le stelle girano su ellissi stabili, i pianeti stanno attorno a una stella sola o attorno alla coppia (limiti di Holman e Wiegert 1999), e le stelle famose sono come nella realtà: Alfa Centauri A e B, Sirio e Procione con la loro nana bianca, Castore con 6 stelle, Capella, Mizar e Alcor, Algol, Rigel, la Stella Polare e altre.

**Gioca:** https://ricbec15.github.io/city-manager/space-wars/

## File
- `index.html` – il gioco pronto
- `sorgenti/space-wars-terra.src.html` – il codice da modificare
- `sorgenti/build-terra.py` – rifà `index.html` dai sorgenti (`python3 sorgenti/build-terra.py`)
- `sorgenti/terra/`, `sorgenti/sfondo-menu.jpg`, `sorgenti/three.min.js` – immagini e libreria three.js r128
- `sorgenti/pianeti/` – immagini dei pianeti, della Luna e del Sole

## Crediti
Immagini dei pianeti, della Luna e del Sole: [Solar System Scope](https://www.solarsystemscope.com/textures/) (licenza CC BY 4.0). Plutone: NASA New Horizons. Terra, luci delle città e rilievo della Terra: NASA.

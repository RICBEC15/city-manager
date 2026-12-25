# Space wars

Gioco nello spazio in 3D (un solo file HTML, funziona anche offline): Terra e sistema solare in misure vere, Via Lattea con stelle e pianeti da visitare, mappa della galassia (tasto G), tempo stimato di arrivo, atterraggi e passeggiate su pianeti e lune, da 6 a 12 pianeti per sistema con aspetti sempre diversi, grandezze uniche, teletrasporto (tasto T), 28 galassie vere da visitare (Andromeda, Nubi di Magellano, M87...) e 22 galassie inventate grandi come la Via Lattea o di più, con stelle, pianeti e nomi tutti loro, di 25 tipi diversi (spirali barrate, ad anello, a ruota di carro, in collisione, medusa, con un quasar, a gusci, superpiatte...), 100 navi spaziali guidabili con l'interno (tasti N e B), prima persona (tasto V).

Pianeti realistici: immagini vere dei pianeti del Sistema solare, atmosfera con cielo azzurro, tramonti e bagliore sui bordi, nuvole che si muovono con la loro ombra, giorno e notte con le luci delle città, rilievi, crateri e sassi disegnati sul suolo, ombre delle montagne.

Stelle doppie, triple e multiple: ogni sistema ha da 1 a 5 stelle, con le probabilità degli studi scientifici (Offner e altri 2023: stelle come il Sole 55% singole, 33% doppie, 8% triple, 3% quadruple, 1% quintuple; le nane rosse più spesso da sole, le stelle azzurre quasi sempre in gruppo). Le stelle girano su ellissi stabili, i pianeti stanno attorno a una stella sola o attorno alla coppia (limiti di Holman e Wiegert 1999), e le stelle famose sono come nella realtà: Alfa Centauri A e B, Sirio e Procione con la loro nana bianca, Castore con 6 stelle, Capella, Mizar e Alcor, Algol, Rigel, la Stella Polare e altre.

Dieci Soli: in tutto l'universo del gioco c'è un solo sistema con 10 stelle (i più ricchi mai osservati davvero ne hanno 7, come Nu Scorpii e AR Cassiopeiae). Sta in una delle 8 galassie vere dove nascono più stelle, estratta a caso con probabilità proporzionale alle stelle che vi nascono ogni anno: è uscita la galassia Vortice (M51), che aveva il 13%. Le 10 stelle sono 5 coppie strette una dentro l'altra, come in Castore, dalla stella azzurra al centro alle nane rosse a 9000 UA, con 47 pianeti attorno.

Barra di ricerca nelle mappe M e G: scrivi un nome (stella, stella compagna, pianeta, luna, galassia, anche in inglese o scritto un po' male) e scegli il risultato per vederlo sulla mappa, o premi "Vai" per teletrasportarti. Scrivendo "3 stelle", "sistema doppio" o "5 stelle" trovi i sistemi più vicini con quel numero di stelle; "10 stelle" trova Dieci Soli.

Eventi nel cielo (tasto Z): eclissi vere di Sole e di Luna, calcolate dal moto vero di Terra e Luna (date, ore e posti come nella realtà: per esempio l'eclissi totale del 2 agosto 2027 sull'Egitto, con il cielo buio e la corona del Sole, o la Luna color rame del 31 dicembre 2028), ombre delle lune sui loro pianeti in tutti i sistemi, 13 comete vere con chioma e code che si accendono vicino al Sole (Halley, Hale-Bopp, Encke, 67P, NEOWISE...), 12 pulsar e resti di supernova veri con i fasci che girano e il lampo a ogni giro (Granchio, Vele, Geminga, la prima pulsar scoperta...), supernove che esplodono nella Via Lattea con la nube che si allarga. Dal pannello si sceglie un evento e "Vai a vederla" porta nel posto e nel momento giusti.

TON 618: il quasar con uno dei buchi neri più grandi che si conoscano (40,7 miliardi di Soli), dov'è davvero, a 10,8 miliardi di anni luce. Si raggiunge dalla mappa G (pulsante «TON 618», oppure scrivendo «ton 618» o «quasar» nella barra di ricerca) e col teletrasporto: buco nero con la sua ombra e l'anello di luce, disco di gas che gira con la luce piegata dalla gravità, due getti lunghi 120.000 anni luce, la galassia che lo ospita, scheda 3D con i dati veri. Direzione e lunghezza dei getti, larghezza del disco e galassia ospite non si conoscono: nel gioco sono una stima.

**Gioca:** https://ricbec15.github.io/city-manager/space-wars/

## File
- `index.html` – il gioco pronto
- `sorgenti/space-wars-terra.src.html` – il codice da modificare
- `sorgenti/build-terra.py` – rifà `index.html` dai sorgenti (`python3 sorgenti/build-terra.py`)
- `sorgenti/terra/`, `sorgenti/sfondo-menu.jpg`, `sorgenti/three.min.js` – immagini e libreria three.js r128
- `sorgenti/pianeti/` – immagini dei pianeti, della Luna e del Sole

## Crediti
Immagini dei pianeti, della Luna e del Sole: [Solar System Scope](https://www.solarsystemscope.com/textures/) (licenza CC BY 4.0). Plutone: NASA New Horizons. Terra, luci delle città e rilievo della Terra: NASA.

# Metodo Desia Lab · Miglioramenti tecnici di un tema Shopify

Formula nata dal lavoro su Guam (dicembre 2026), scritta per ripeterla su altri progetti Shopify.
Si adatta al caso compilando la scheda progetto (sezione 1). Le fasi restano sempre le stesse.

**La formula in una riga**
Sicurezza → Misura → Diagnosi → Correzione → Verifica → Registro, un problema alla volta, sempre sul tema in bozza.

---

## 1. Scheda progetto (si compila prima di tutto)

| Voce | Da compilare | Esempio Guam |
|---|---|---|
| Negozio | dominio .myshopify.com | guam2026.myshopify.com |
| Tema da modificare | nome e id, deve essere in bozza | "Eurus · Guam · In lavorazione", 198084034886 |
| Temi da non toccare | live e copie di sicurezza | live 199477068102, copia originale 197888377158 |
| Tema di confronto | copia del live fatta prima delle modifiche | 199477068102 (copiato il 07/12) |
| Palette | solo questi colori | #073330, #FF8300, #F5F6F2, #333333, bianco |
| Token del tema | variabili CSS da usare | --guam-arancio, --guam-verde, --guam-radius… |
| Regole CTA | colori, angoli, hover, mobile | arancione senza hover, contorno che diventa arancione, pieni su telefono |
| Larghezze di prova | telefono, tablet, computer | 390, 820, 1280 (+1920 per gli screenshot del cliente) |
| Pagine campione | una per template | home, 2 collezioni, prodotto, FAQ, carrello, ricerca, blog |
| File del cliente | dove stanno le personalizzazioni | assets/guam-epilogue.css, guam-navigation.js, theme.liquid |
| Cosa serve il sì del cliente | impostazioni negozio, app, copy | spedizioni, pagamenti, mercati, pixel delle app |

---

## 2. Sicurezza (vale per ogni singola modifica)

1. **Ruolo del tema**: prima della prima scrittura e prima di ogni salvataggio controllo con GraphQL che il tema sia `UNPUBLISHED`. Se è `MAIN` mi fermo e chiedo di metterlo in bozza.
2. **Mai pubblicare, mai cancellare.** Niente `theme_publish`, niente eliminazione di file. Le impostazioni del negozio cambiano solo con un sì esplicito.
3. **Leggere il live prima di modificare.** La copia di lavoro di `theme_bash` può essere più vecchia del file salvato. Per ogni file:
   - leggo `checksumMd5` del live con GraphQL;
   - confronto con `md5sum` della copia di lavoro;
   - se sono diversi, prima ricostruisco la copia uguale al live (body via GraphQL), poi modifico.
4. **Dopo ogni salvataggio** rileggo il checksum live e lo confronto con quello atteso. Se il salvataggio risponde `sync_pending`, aspetto un minuto e ricontrollo: di solito il file è salvato.
5. **Mai `templates/*.json` o `settings_data.json` dalla copia di lavoro**: se il cliente sta lavorando nell'editor li sovrascriverei.
6. Script brevi in `theme_bash` (limite 64 KB, circa un comando al minuto), nomi unici in /tmp, controllo della riga esatta prima di sostituirla (`grep -qF` sulla riga attesa, poi `awk` per riga).

---

## 3. Misura (prima di toccare qualcosa)

Misuro sul tema di confronto e sul tema in bozza, alle larghezze della scheda, sulle pagine campione:

- **Peso HTML** grezzo e compresso (gzip) per pagina.
- **CSS**: byte totali e byte usati (Chrome DevTools Protocol, `CSS.getStyleSheetText` per i totali).
- **LCP e CLS**: quale elemento è l'LCP, cosa si sposta durante il caricamento.
- **Errori JavaScript** (`pageerror`).
- **Contrasto** con axe-core (`color-contrast`).
- **Selettori costosi**: quanti `:has(` ci sono nei CSS e negli `<style>` delle sezioni.
- **PageSpeed** lo fa il cliente dal suo Chrome dopo la pubblicazione: varia di diversi punti da una prova all'altra.

Tutto va nel registro (sezione 7) come punto di partenza.

---

## 4. Diagnosi: le categorie da controllare sempre

| Categoria | Sintomo | Soluzione usata su Guam |
|---|---|---|
| Selettori `:has()` | stile lento da ricalcolare a ogni cambio della pagina | classe calcolata una volta: in Liquid dal layout (`content_for_layout`, template, handle) o in JS al caricamento; poi CSS con la stessa specificità |
| CLS della galleria | la foto prodotto salta al caricamento | il blocco `<style>` spostato prima del contenuto che stilizza |
| Peso HTML | JSON del prodotto intero dentro ogni card | solo i campi letti dal JS (id, titolo, handle, opzioni, varianti): home da 1,36 a 1,25 MB |
| JS che forza il layout | letture e scritture alternate (`innerText`, misure) | prima tutte le letture, poi tutte le scritture; saltare gli elementi che non possono cambiare |
| Contrasto | testo grigio su sfondo verde scuro | la regola generica del colore deve escludere gli schemi scuri (`.scheme3`, quiz, banner) |
| Bug di interfaccia | miniatura tagliata al caricamento | correzione nel file del cliente (guam-navigation.js); il file del tema era vecchio nella copia di lavoro |
| Stati dei pulsanti | hover o focus diversi tra blocchi simili | una regola sola per tutti i blocchi simili, focus da tastiera uguale all'hover |
| Non risolvibile dal tema | banner cookie come LCP, pixel delle app | si spiega al cliente cosa cambia e dove (impostazioni, app), serve il suo sì |

Regola: **ogni correzione vale per tutti i blocchi simili**, mai solo per quello segnalato.

---

## 5. Correzione

- **Un blocco commentato per ogni modifica**, con data, richiesta del cliente e motivo. Esempio: `/* 08/12 notte: Chi vuole tutti i CTA uguali al modello … */`.
- **Solo token e colori della palette.** Niente valori nuovi senza il sì del cliente.
- **Specificità**: se il tema usa catene `:not(#_)` e `!important`, le mantengo. Per battere una regola uso una catena più lunga (su Guam una regola aveva circa 70 id: la mia ne ha 80).
- **Copy**: non invento testi. Ogni frase ha una fonte.
- **Prima di salvare provo nel browser**: Playwright intercetta il file CSS o JS (`page.route`) e serve la versione modificata. Salvo solo quando la prova passa.

---

## 6. Verifica (prima di dire "fatto")

1. **Confronto con il tema di confronto**, pagina per pagina, a tutte le larghezze:
   - stili calcolati di tutti i pulsanti (colore, sfondo, bordo, angoli, altezza, font), raggruppati per nome della sezione (gli id delle sezioni cambiano tra temi);
   - devono cambiare **solo** gli elementi voluti.
2. **Hover e focus**: screenshot a riposo e in hover; per i pulsanti che non devono cambiare il confronto al pixel deve dare zero. Focus col tasto Tab sempre visibile.
3. **Touch reale sul telefono**: `Input.dispatchTouchEvent` via CDP con molti piccoli passi (un `tap` o un gesto sintetico non bastano a Splide).
4. **Computer**: trascinamento col mouse, rotella verticale (la pagina deve scorrere come prima), trackpad orizzontale.
5. **Funzioni toccate**: per esempio bundle → «click» su Aggiungi, scelta taglia, conferma, prodotto nel bundle.
6. **Zero errori JS** sulle pagine campione.
7. Dopo il salvataggio rifaccio le prove sul tema salvato, senza intercettazioni.

---

## 7. Registro e comunicazione

- **perf-log.md** in git: cosa ho cambiato, perché, misure prima e dopo, checksum live di ogni file. Commit e push dopo ogni blocco.
- **Al cliente (o a Chi)**, sempre in italiano semplice:
  - lista Fatto ✅ / Da fare ⏳;
  - cosa non si può sistemare dal tema e perché;
  - stati da provare a mano (hover, focus, telefono, carrello);
  - immagini prima e dopo, o opzioni a confronto quando serve una scelta.
- **Le scelte di design le fa il cliente.** Se non esiste una regola scritta (angoli, colore del testo sul pulsante), preparo un'immagine con le opzioni e aspetto il sì.

---

## 8. Ricette pronte (dal caso Guam)

**Uniformare i CTA**
1. Inventario di tutti i pulsanti su tutte le pagine e larghezze, raggruppati per stile: su Guam erano 15 stili diversi.
2. Il cliente indica il modello (Guam: "Mostrami i trattamenti", angoli 12 px, 44 px, Epilogue 14/500, testo verde).
3. Un blocco CSS con l'elenco dei selettori; i pulsanti con bordo hanno 1 px di padding in meno per restare a 44 px.
4. Esclusi di proposito: chip e filtri, link testuali, banner cookie di Shopify.
5. Verifica: nessun pulsante fuori modello, cambiano solo quelli voluti, hover uguale al riposo sugli arancioni.

**Caroselli che scorrono ovunque**
1. Prima verifico cosa manca: su Guam dito e trascinamento funzionavano già, mancava il trackpad.
2. Listener `wheel` agganciato al carosello solo al passaggio del mouse (`mouseover` passivo), così lo scroll della pagina non rallenta.
3. Si muove solo se il gesto è più orizzontale che verticale; un gesto = una slide; `stopPropagation` per non far scorrere la pagina; esclusi gli slider foto dentro le card.

**Togliere un hover**
Regola che riporta in hover gli stessi valori del riposo, per ogni larghezza in cui il riposo cambia (su Guam il pulsante "Fai il quiz" è verde da 768 px e trasparente sotto).

**Contrasto di una voce di menu**
Si misura e si mostrano le opzioni in palette (testo scuro con dettaglio colorato, etichetta piena); il cliente può tenere la scelta attuale sapendo che PageSpeed la segnalerà.

---

## 9. Strumenti

Gli script usati su Guam sono in `metodo/strumenti/` (Python con Playwright). Prima di usarli su un altro progetto cambio in cima a ogni file il dominio del negozio, gli id dei temi e le pagine campione. Elenco e uso in `metodo/strumenti/README.md`.

---

## 10. Per il preventivo

Blocchi di lavoro tipici, da stimare caso per caso:
1. Audit e misura iniziale (sezione 3).
2. Correzioni di velocità (selettori, peso HTML, JS, CLS).
3. Accessibilità e contrasto.
4. Coerenza del design (CTA, hover, stati).
5. Funzioni (caroselli, bundle, galleria).
6. Verifica finale, registro e consegna con istruzioni per il cliente.

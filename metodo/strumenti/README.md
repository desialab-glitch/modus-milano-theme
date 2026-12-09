# Strumenti per il metodo "Miglioramenti tecnici di un tema Shopify"

Script Python con Playwright usati su Guam. Lavorano sull'anteprima pubblica del tema (`?preview_theme_id=`), quindi non serve la connessione Shopify e non modificano niente.

## Prima di usarli

Imposto le variabili del progetto (oppure cambio i valori in cima a ogni file):

```bash
export STORE=negozio.myshopify.com
export CONFRONTO=111111111111   # copia del live fatta prima delle modifiche
export BOZZA=222222222222       # tema in bozza su cui lavoro
export CSS_FILE=cliente.css     # file CSS del cliente da intercettare
```

Poi controllo nello script le pagine campione e i selettori delle sezioni (su Guam finiscono in `__guam_hero`, `__guam_bundle`…): vanno adattati al tema del nuovo progetto.

Python: un venv con `pip install playwright pillow`. Nel cloud di Claude il browser è già installato in `/opt/pw-browsers/chromium`.

## Script

| File | A cosa serve | Uso |
|---|---|---|
| `confronta_pulsanti.py` | stili di tutti i pulsanti, tema di confronto contro bozza con il CSS di prova; mostra solo quello che cambia | `python confronta_pulsanti.py` |
| `cta_fuori_modello.py` | elenca i CTA che non rispettano il modello (angoli 12, alti 44, 14/500, testo verde sugli arancioni) | `python cta_fuori_modello.py 1280 / /collections/x` (con `INJ=1` prova il CSS di `CSS_PROVA`) |
| `hover_uguale.py` | screenshot a riposo e in hover, dice se sono identici al pixel | `python hover_uguale.py` (con CSS di prova) o `python hover_uguale.py senza` |
| `swipe_telefono.py` | swipe col dito vero (CDP touch) sui caroselli, confronto e bozza | `python swipe_telefono.py` |
| `trackpad_caroselli.py` | trackpad orizzontale, Maiusc + rotella, rotella verticale sui caroselli | `python trackpad_caroselli.py 0` (tema salvato) o `1` (con `JS_PROVA`) |
| `confronta_json_bundle.py` | verifica che il JSON ridotto delle card bundle abbia gli stessi campi del live e misura il peso HTML | `python confronta_json_bundle.py` |

## Esempi di codice

| File | Cosa contiene |
|---|---|
| `caroselli_trackpad.js` | scorrimento orizzontale del trackpad per i caroselli Splide (un gesto = una slide) |
| `esempio_cta_uniformi.css` | blocco CSS che porta tutti i CTA al modello |
| `esempio_togli_hover.css` | hover uguale al riposo, con le due varianti per larghezza |

Il modello dei CTA e i selettori sono quelli di Guam: per un altro cliente si cambiano i valori del modello nello script `cta_fuori_modello.py` (riga con `ok=`) e i selettori nel CSS.

Altri strumenti più vecchi del lavoro Guam (confronto degli stili calcolati di tutti gli elementi, misure di performance) sono in `guam-perf-tools/`.

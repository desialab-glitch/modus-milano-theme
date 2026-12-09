# Guam perf: stato lavori (pausa 2026-12-07)

Tema: Eurus · Guam · In lavorazione, gid://shopify/OnlineStoreTheme/198084034886 (UNPUBLISHED). Live = 199477068102 (non toccare).
Chi ha detto: niente backup, lavora diretto su 198084034886, ma verifica dopo ogni passo.

## Fatto
- Prompt 0: ruolo ok, baseline e checksum in perf-log.md (baseline recalc 9781 ms).
- Prompt 1, categoria 3: 42 `.shopify-section:has(.guam-study-results)` -> `.shopify-section.shopify-section` (stessa specificita). `:has(` 110 -> 68.
  Commit tema cbe1fba4. Checksum live guam-epilogue.css b48b9aa96bb8d8de851b9527777f693d. Stili calcolati identici (30 elementi, 3 larghezze).

## Attenzione
- Copia di lavoro theme_bash VECCHIA rispetto al live per: layout/theme.liquid, snippets/guam-gtm.liquid, sections/guam-guida-extra.liquid,
  assets/guam-bundle-ux.js, snippets/cart-drawer.liquid, sections/main-cart-items.liquid, snippets/product-template.liquid, snippets/guam-pdp-chips.liquid.
  Mai modificarli senza prima portare dentro il body live. In sync: guam-epilogue.css, card-product.liquid, products-bundle.liquid, main-cart-footer.liquid, guam-badge.liquid.
- Il CSS servito e minificato (164 KB) e diverso dal sorgente (202 KB). Test sul servito; dopo il commit il servito deve essere uguale al trasformato testato.

## Strumenti (guam-perf-tools/)
- guam_perf_measure.py: copia dello script di Chi con executable_path /opt/pw-browsers/chromium. Python: venv con playwright (pip install playwright, NON playwright install).
- eq.py <transform.py> [larghezze] [filtro]: confronta gli stili calcolati di TUTTI gli elementi con CSS servito vs transform(servito), su ~12 pagine
  + stati (carrello laterale, ricerca, menu mobile, sottomenu, mega menu). Prossimo passo: prova a vuoto (t_identity: def transform(css): return css) deve dare 0 differenze.
- probe.py: elenca gli elementi trovati da un selettore e la loro struttura.

## Prossimo: categoria 2 (la piu costosa), piano
- discount `:has(>.grow>input[id*=discount])` -> selettore sull'attributo Alpine della riga, es. `div.flex[\:class*=discountFaild]` (stessa specificita 0,2,1). Verificare in carrello laterale, /cart e footer carrello.
- `:has(>.group-close-btn)>.text-medium.h6`: i <p> sono gia presi dal ramo `[class*=cart-drawer] .text-medium.h6`. Togliere il ramo solo se la specificita (catene :not) e >= : verificare con eq.py.
- riga 1159 `:has(>.group-close-btn)~*,:has(>.group-close-btn)` dentro :is(): :is vale gia come ID, togliere se eq.py da 0.
- badge: aggiungere classe `guam-badge-host` al genitore di `render 'guam-badge'` in card-product.liquid e products-bundle.liquid (5 punti), CSS `.card-product .guam-badge-host`.
- `#MainContent :has(>.x-block-product-title)>*` -> solo CSS con :where per tenere specificita (1,1,2), es. `#MainContent :where([id^=ProductInfo-]) > .gap-x-2\.5:where(.flex.flex-wrap) > *`. Verificare su tutti i template prodotto.
- `.guam-pdp-chips-wrap :has(>.guam-chip)` -> `.guam-pdp-chips-wrap .guam-pdp-chips>:where(li)`.
- hero `*:has(>a.button)` -> genitore dei bottoni `div.pointer-events-auto` nell'hero, verificare con probe.
- `.shopify-section-group-header-group :has(#x-header-container)`: non trova elementi, togliere il ramo.
Poi: categoria 1 (page flag), 4, 5. Dopo ogni categoria: commit tema, checksum live, eq.py, perf 3 run, aggiornare perf-log.md.

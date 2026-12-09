# Guam perf log

Theme: Eurus · Guam · In lavorazione (gid://shopify/OnlineStoreTheme/198084034886), role UNPUBLISHED on 2026-12-07.

## baseline (2026-12-07)

Label: baseline. URL: https://guam2026.myshopify.com/?preview_theme_id=198084034886, mobile 412x823, CPU 4x, 3 runs.

| run | dom | recalc_ms | recalc_n | layout_ms | script_ms | task_ms |
|---|---|---|---|---|---|---|
| 1 | 4440 | 9781 | 148 | 241 | 2134 | 17231 |
| 2 | 4442 | 10242 | 137 | 234 | 2300 | 16892 |
| 3 | 4441 | 8491 | 132 | 214 | 1720 | 14723 |
| **median** | 4441 | **9781** | 137 | **234** | **2134** | **16892** |

Target for prompt 1: recalc_ms median under about 4890.
Note: the script was run from a copy with executable_path set to the preinstalled Chromium (logic unchanged).

## Live checksums (MD5, size in bytes), 2026-12-07

| File | checksumMd5 | size |
|---|---|---|
| assets/guam-epilogue.css | e9993d1449d83beb62adbe7573a34c48 | 202148 |
| assets/guam-navigation.js | 8a14a9738e34bc168d4ffd90174c0637 | 34425 |
| assets/guam-bundle-ux.js | a2fdc21538c2bd62bd064bbd54f72792 | 9802 |
| assets/search-prompts.js | d1530af0deb2b2fdd9d163162fe51cd4 | 3617 |
| assets/vendors.js | c338f80bd517337d3a38f051b4cf048a | 42279 |
| snippets/guam-gtm.liquid | c08aec021dd5768e049fcfff222c20f8 | 2240 |
| layout/theme.liquid | 252c7496804f6edc0909a7b9a22c3f4e | 17414 |
| sections/guam-guida-extra.liquid | e69ce9923e176e6f8805c4e1c9d79833 | 11817 |

## Backup

backup-2026-12-07: NOT CREATED yet (see notes in chat).

## Prompt 1, category 3 (2026-12-07)

42 `.shopify-section:has(.guam-study-results)` replaced with `.shopify-section.shopify-section` (same specificity, no Liquid change). `:has(` count 110 -> 68.
Live checksum guam-epilogue.css after commit: b48b9aa96bb8d8de851b9527777f693d (201770 bytes).
Check: computed styles of all 30 elements in .guam-study-results identical with old vs new CSS at 390/820/1280 (0 diffs).
Perf medians: recalc_ms 10686, layout_ms 257, script_ms 2345, task_ms 17510 (within the ~2 s noise of baseline 9781).

## Prompt 1, category 2 (2026-12-08)

21 `:has()` replaced, CSS only, same specificity (commit tema 5b9239c9). `:has(` 68 -> 47.
- discount row -> `div.flex.border-solid:where(.pt-1.pb-1.pl-1.pr-1.border)`
- drawer titles -> `:where(#update-cart) .mb-5:where(.w-full.flex.items-center.justify-between)>.text-medium.h6`
- inputs `:has(>.group-close-btn)~*,:has(>.group-close-btn)` -> `#CartDrawer,#ProductFilter`
- PDP title row -> `:where([id^=ProductInfo-])>.gap-x-2\.5:where(.flex.flex-wrap)`
- chips -> `.guam-pdp-chips>:where(li)`; hero buttons -> `div.pointer-events-auto:where(.inline-flex)` (+`:not(a)` for the type count)
- header-group `:has(#x-header-container)` branch removed (matched no element)
Live checksum: 06437d8ba791bf0ba86a15c9b362cab1 (201960 bytes). Served CSS identical to the tested transform (only sourcemap comment differs).
Equivalence: computed styles of all elements, 16 pages/states x 390/820/1280 = 48 states, 0 differences.
Perf medians: recalc 10052, layout 238, script 2055, task 17416 (no change: these were not the costly ones).
Diagnosis: current CSS recalc 8852 ms vs same CSS with ALL remaining :has removed 2715 ms -> the remaining 47 hold the cost. Bisecting by group.
Badge (`.card-product :has(>.guam-badge)`, `.x-container-products-bundle :has(>.guam-badge)`): parent is set by guam-navigation.js (moves the badge) -> fix in JS, pending.

## Prompt 1, category 1 (2026-12-08)

layout/theme.liquid: new `guam_html_flags` (Liquid, from content_for_layout) adds `guam-has-page-hero` / `guam-has-page-content` on <html>. Live checksum 68caf13e9496da74b204005df69a74c0.
Flags checked against the old :has on 38 URLs (all pages, products of several templates, collections, blog, article, cart, search, 404, policy): 0 mismatches.
guam-epilogue.css: 6 `html:has(...)` -> `html.guam-has-page-hero:not(#_)` / `html.guam-has-page-content:not(#_)` (same specificity 1,1,1). `:has(` 47 -> 41. Commit dd4f6d57, live checksum 7652afb82281f96809b29bd5646cb859.
Equivalence: 0 diffs in all states x 3 widths. Served CSS identical to tested.
Perf medians: recalc_ms 5314 (baseline 9781, -46%), layout_ms 174, script_ms 1740, task_ms 10919 (baseline 16892). Note: DOM 4485 vs 4441, recalc_n 174 vs 137 (content changed in the meantime?).

## Prompt 1, category 2 follow-up (2026-12-08)

Discount-row selector `div.flex.border-solid:where(.pt-1.pb-1.pl-1.pr-1.border)` also matched the share-cart rows (same class combo). Narrowed to `div.flex.border-solid:where(label[for=x-cart-discount-field]+*,[x-show*=discount_field]>*)` (11 occurrences, same specificity). Commit fbc531e3, live checksum 84e46e9c0a540899c4fd9d8d23c464ef. Served CSS contains the new selector 11x, old combo 0x, `:has(` 41.
Quick view (390/1280, xQuickView.load and showChooseOption): inputs rule 4/4 and h6 rule 3/3 identical old vs new.

## Prompt 1, badge (2026-12-08)

guam-navigation.js now adds `guam-badge-host` to the element that holds the Best seller badge (card media box and bundle image link, plus the bundle list when a badge cannot be moved). guam-epilogue.css: `.card-product :has(>.guam-badge)` -> `.card-product .guam-badge-host`, `.x-container-products-bundle :has(>.guam-badge)` -> `.x-container-products-bundle .guam-badge-host`. `:has(` 41 -> 39.
Theme commit 7b24385f. Live checksums: guam-epilogue.css e6a084b0fd80480ab6d50ce82e97854e, guam-navigation.js ad31ebbc3ce6b48ea7ad1ae6497215d1. Served JS has the class 3x, served CSS 2x.
Checks: node sets old vs new identical on 13 pages x 390/1280 plus cart drawer, AJAX filter, load more, quick view (34 states). Computed-style diff at 390: 0 differences on the 12 states reached. Without the script (before it runs) the badge positions are unchanged; only the bundle list loses position:relative in that instant, which moves nothing.
Note: the class is not removed when a badge leaves a parent; today a badge only moves away from a parent that is already relative.

## Prompt 1, step A of the last :has (2026-12-08): marker classes only, no visual change

Theme commit 0c440093 (returned sync_pending, then landed; live checksums = workspace). Classes added, CSS not yet changed:
- sections/products-bundle.liquid: p before the goal picker gets `guam-goal-prev` (same condition as snippets/guam-goal-picker.liquid).
- sections/faq.liquid: `.faq-item` gets `:class="{ 'guam-faq-open': isOpen(n) }"`, same Alpine state as the button aria-expanded.
- sections/slideshow.liquid (2 places): the div that holds the img directly gets `guam-slide-imgbox` (same Liquid condition that prints that img).
- sections/product-recommendations.liquid (2), sections/recently-viewed.liquid: slides that wrap a product card get `guam-card-slide`.
- snippets/mobile-main-menu.liquid + sections/mobile-navigation.liquid: the lists that contain the quiz card get `guam-has-quiz` (same conditions as the quiz li).
- sections/main-search.liquid: grid gets `guam-card-grid` when the results include a product.
- snippets/guam-article-product.liquid: info box gets `guam-soldout-host` when the product is sold out.
- assets/guam-layout.js: bottom CTA box left without link gets `guam-mc-empty` (the script moves the link next to the title from 768px).
- assets/guam-navigation.js: new markHosts() (runs at start, on load and after every DOM change the script already watches): `guam-soldout-host`, `guam-esaurito-host`, `guam-footer-copy`, `guam-atc-row`.
Not edited because their workspace copy is older than live: footer, image-with-text, main-collection-product-grid, product-template (handled with JS or an exact CSS selector instead).
Check: old :has vs new class, element by element, 17 pages x 390/1280: 12/12 identical. Also identical after FAQ clicks, AJAX filter, load more, mobile menu open.
Live checksums: guam-layout.js dea0a0a4…, guam-navigation.js ff51ec32…, faq 2ee05dc2…, main-search d39cf58d…, mobile-navigation 5599f179…, products-bundle a9eab9fe…, mobile-main-menu d7de74ad…, product-recommendations 112c23fb…, recently-viewed 265d7554…, slideshow 6f77154d…, guam-article-product 32c28a4e….
Batch 1 CSS-only (12 rules) computed-style test at 390: 17 states, 0 differences (run stopped there to test both batches together).

## Prompt 1, step B (2026-12-08): CSS swap of the last 34 :has

Theme commit f01f0b92, live checksum guam-epilogue.css f20a252d236135d3b819403721b58ce4. `:has(` 39 -> 5. Served CSS identical to the tested transform (only sourcemap comment differs).
Replacements (same specificity each): active filter buttons `button:not(.guam-clear-all)`; card media box `div.relative.disable-effect:not(.bottom_atc):not(.x-highlight-icon)`; load more `div.flex.justify-center.items-center[id^=btn-pagination-]`; bundle card-info `div.card-info.pt-5` and `> div:is(.text-left,.price):not(p)`; thumbnails `:where([id^=x-product-thumbnail-])>div.flex`; cart totals `.flex[class=flex]`; breadcrumb `[role=navigation]:is(.x-block-breadcrumb,.block)`; cart header link `div.justify-end.items-center`; pagination li `li:nth-child(n):not([data-guam-none]):not(a)` (value is order:0, the default: computed styles unchanged); blog tags `div.flex-wrap.mt-7:not(a)`; sort bar `div.rounded-full[id=FacetsWrapperDesktop]` (x4); plus the classes of step A: guam-goal-prev, guam-atc-row, `.iwt-portrait .iwt-image`, guam-mc-empty, guam-card-slide, guam-faq-open, guam-footer-copy, guam-has-quiz (x4), grid `[id=items-grid]:is([class*=__product-grid],.guam-card-grid)`, guam-esaurito-host, guam-soldout-host, guam-slide-imgbox.
Removed (could never match): branch `:is(ul,div):has(> li > .x-thumbnail)` (media-gallery has no li around thumbnails); rule `.card-product:has([class*="label-template"]:not(:empty)) .guam-badge{top:40px}` (class label-template exists nowhere in the theme).
Equivalence: computed styles of all elements, 20 states x 1280 + 20 x 390 = 40 states, 0 differences.

Exceptions kept (5):
1. `.x-block-badges:not(:has(.x-badge-container))`: Eurus loads the badges later (x-intersect fetch), no stable hook for a class.
2-3. `:is(div,span):has(> :is(.x-subheading,[class*=sub-heading-]):only-child)` (2 rules): generic across many Eurus sections.
4-5. `#menu-level-1 > li:has(.menu-drawer.menu-opening) .icon-caret-mobile` (2 identical selectors; the 180deg one wins): state set by Alpine on click, mobile menu only.

Perf, interleaved, same page today (recalc_ms, 1 run each, 5 pairs): CSS after cat3 (68 :has) 8323 / 8579 / 8014 / 8121 / 7729, median 8121; final CSS (5 :has) 2436 / 3529 / 2918 / 2708 / 2672, median 2708 (-67%).
Official 3 runs: recalc_ms 2631 (baseline 9781, -73%, target < 4890 met), layout_ms 145, script_ms 1917, task_ms 8615 (baseline 16892, -49%).

## Prompt 1, final check (2026-12-08)
Computed styles of every element, ORIGINAL CSS (110 :has, read from the live theme) vs final CSS (5 :has), on the current DOM of the working theme, after scrolling to the bottom (lazy sections loaded). 58 URLs at 390, 820 and 1280 (218 states): home plus cart drawer, search, mobile menu, submenu and megamenu; all 17 page handles plus 3 page demo views; product templates default, fanghi, fanghi-fir, leggings-girovita, tourmaline and 12 demo views via ?view=; 2 products with 0 inventory; 20 collections plus the 4 filter layouts via ?view= (above, aside, drawer, dynamic grid); list-collections; cart; search; blog; article; 404.
Not covered: /password (store not locked, it renders home), /account/* (new customer accounts, not theme), gift_card.
Result: 0 differences except 4 product demo views (back-in-stock-alert-form, pre-order-product, product-pickup-option, product-with-cross-sell-options): the PDP gap rule `:where([id^=ProductInfo-])>.gap-x-2\.5:where(.flex.flex-wrap)>*` now applies also when the product has no title block (old `:has(>.x-block-product-title)`). Verified as the only cause (restoring the old selector gives 0). No product uses those 4 templates (all 200 products checked). Chi: leave it.
Hover/focus: only 2 changed selectors carry :hover/:focus (home "Vedi lo studio completo" link; cart discount "Applica" button). Tested hover and focus old vs new at 390/820/1280: identical. Note: the discount button has outline:none on focus (pre-existing), for prompt 6.
CLS old vs new, 390 mobile, 4x CPU, 3 runs: home 0/0, collection 0.0023/0.0023, products: the gallery jumps 0.3-0.42 in 3 of 6 runs with BOTH CSS (pre-existing, timing dependent), for prompt 2.

## Prompt 3 (2026-12-08): LCP image preload
Cause: the hero image was already eager + fetchpriority high, but the browser found it late (about 426 KB into the HTML on home; request started together with or after the first stylesheet).
Change (theme commits a36d08eb + 32801bbd): the first section writes `<!--guam-lcp:<link rel=preload as=image ...>:guam-lcp-->`; layout/theme.liquid copies the first one into <head> right after the viewport meta (byte ~22.8 KB). Same URLs, widths and sizes as the picture; art direction kept with media (max-width:767px)/(min-width:768px). Skipped in the theme editor.
Files: layout/theme.liquid, sections/slideshow.liquid (first slide when show_hero), sections/guam-page-hero.liquid, sections/guam-guida-apertura.liquid, sections/main-article.liquid (featured image also lazy -> eager + fetchpriority high). Product already had a Shopify preload (media.liquid), unchanged. Collections have no hero image: their LCP is the Shopify cookie banner text (~9 s on slow mobile), not theme.
Verified: one download of the hero per width (390, 820, 1280), no unused-preload warnings, CLS 0.
Mobile 412 px, DPR 2.625, 4x CPU, medians of 3 (reqStart = LCP image request start, ms):
| page | reqStart fast before/after | reqStart slow-4G before/after | LCP slow-4G before/after |
|---|---|---|---|
| home | 765 / 616 | 1401 / 710 | 6548 / 4884 |
| la-storia | 807 / 498 | 1350 / 712 | 7060 / 5728 |
| guida-bagno-alga | 847 / 524 | 1311 / 702 | 4544 / 2488 |
| article | 1253 / 676 | 1971 / 778 | 5084 / 2228 |
| product (unchanged) | 571 / 711 | 1445 / 1336 | 3852 / 3828 |
Sizes: mobile hero downloads 900w at DPR 2.6-3 (no larger file exists in srcset); fine.

## Prompt 4 (2026-12-08): GTM delayed
Live snippets/guam-gtm.liquid (c08aec02, loaded gtm.js immediately) differed from the theme_bash workspace copy (f1893371, an uncommitted 07/12 delayed version): rebuilt from LIVE, consent block untouched, loader IIFE replaced with the prompt's exact IIFE plus a Liquid comment (delay 0 = immediate). Theme commit d8fae9b1, live checksum a5b201b0972c571c00175ab96eecc516.
Home, 412 mobile, 4x CPU, no network throttle:
- before: gtm.js starts at ~0.7 s (before load). Blocking time (long tasks > 50 ms, up to load) 5004 / 5698 / 6632, median 5698.
- after, no interaction: gtm.js at load + 3.92-3.95 s (3/3). Blocking to load 5130 / 3292 / 3624, median 3624 (noisy, load varies 7-10 s).
- after, scroll 1 s after load: gtm.js at load + 1.04 s, i.e. right at the scroll.
dataLayer keeps consent default first; gtm.js, gtm.dom, gtm.load replayed after the load.
Cookie banner: Accept before GTM loads, Accept after GTM loads, Decline: banner closes, consent update reaches GTM (google_tag_data.ics analytics/ad = granted, granted, denied).
For Teresa: visitors who leave before the first interaction or the 4 seconds are not counted in GTM based analytics.

## Prompt 2 (2026-12-08): forced reflow in our scripts
Trace (devtools.timeline + stack), home, 412 mobile, 4x CPU. Forced style/layout by script, before: guam-navigation.js 858 ms in 53 forced recalcs (markSoldOut ~700 ms x41, fixBundleBadges ~115 ms x6, alignPrices ~36 ms), Shopify Web Pixels sandbox (/cdn/wpm/b517...js) ~530 ms, guam-bundle-ux.js 158 ms (1 recalc that the browser would do anyway: not changed).
Change, assets/guam-navigation.js (theme commit 14a48656, live d27d8258304c1126a3dc624128cdfd89):
- markSoldOut: innerText (forces style) was read on EVERY button, interleaved with writes. Now buttons whose textContent does not contain "esaurito" and that are not already marked are skipped without measuring (result could not change), then all reads, then all writes. Same result.
- fixBundleBadges: getComputedStyle per badge interleaved with DOM moves -> all reads first, then all writes.
- window resize -> measureHeader now passive + once per animation frame.
Same behaviour verified: .guam-soldout buttons (with dot), the -host classes and the moved bundle badges are identical before/after on 11 pages x 2 widths (22 snapshots, 0 differences). Mega menu, mobile menu open/close, cart drawer, search overlay, sticky header checked with screenshots at 390/820/1280, no JS errors.
After (3 traces): guam-navigation.js forced 471 / 361 / 362 ms (x14-18; what remains is one recalc per call, which the browser needs anyway). Total forced script reflow 1630 -> 1148 / 1012 / 1542 ms (the rest is mostly the Shopify Web Pixels sandbox, not theme).
Long tasks with guam-navigation.js: before 275, 306, 260 (inside 696) ms; after 116-189 ms.
Official measure (3 runs, median; also includes prompt 3 and 4): recalc 2631 -> 2333 ms, layout 145 -> 132, script 1917 -> 1751, task 8615 -> 7801 (baseline at start of the day: recalc 9781, task 16892).
Not ours and left as is: the longest task on home (1.5-2 s) is Shopify's Web Pixels Manager sandbox (/cdn/wpm/), i.e. the pixels installed in Settings > Customer events / apps; vendors.js (Eurus/Alpine) ~300-370 ms.

## Galleria prodotto: salto delle miniature (08/12)
- Causa: in snippets/media-gallery.liquid il blocco `<style>` che mette le miniature sotto la foto su mobile stava dopo tutto il markup della galleria (circa 33 KB più in basso nell'HTML). Con rete lenta il browser disegnava prima la galleria con il layout desktop (miniature in colonna, foto spostata a destra), poi arrivava lo stile e tutto saltava.
- Fix: blocco `{% if is_product_page and quick_view != true %}<style>…</style>{% endif %}` spostato, identico, subito prima di `<div id="product-media-…">`. Nessun selettore cambiato.
- Checksum live 97a93bfc… → 48d4c1c727aec117d23091e69b87ec04 (uguale al file salvato).
- CLS (Moto G4, 4x CPU, 412 px): fango-braccia circa 0.46 → 0.0163 (4 run uguali); formula-tradizionale 0.0072 (3 run).
- Geometria dopo il caricamento identica al tema live a 390 e 1280 (rail mobile y522 h64; rail desktop y170 h516 scrollTop 120, già così prima). Screenshot 390/820/1280 controllati.

## Prompt 5: misure di partenza (08/12), nessuna modifica al tema
- Rete 4G lenta (150 ms, 1.6 Mbps), Moto G4, CPU 4x, 3 run, mediane. FCP / fine dell'ultimo CSS bloccante / KB bloccanti (compressi):
  - home 1820 / 1628 / 54; collezione 1776 / 1628 / 54; prodotto 1888 / 1750 / 54; pagina la-storia 1840 / 1700 / 58; articolo guide/braccia 1956 / 1757 / 54; carrello 1592 / 1456 / 54.
  - CSS bloccanti: theme.css 22k, guam-epilogue.css 16k, guam-design-system.css 11k, guam-navigation.css 3k, accelerated-checkout (Shopify) 2k. guam-guide.css in più sulle pagine.
- Copertura (byte usati / totali, testo non compresso): guam-epilogue 26–80k su 164k a seconda della pagina; guam-design-system 2–25k su 82k. Misura fatta senza interazioni (menu, drawer, hover): i "non usati" includono regole che servono dopo.
- Limite massimo del guadagno sul ricalcolo stili togliendo TUTTO guam-epilogue.css: home 2492 → 1288 ms, articolo 1234 → 1194 ms (nessun guadagno). Lo split per template toglierebbe solo una parte delle regole, quindi meno di così.
- Guadagno di rete stimato dallo split: 5–8 KB compressi in meno, circa 30–40 ms a 1.6 Mbps.
- Ostacoli trovati: tra guam-design-system.css e guam-epilogue.css ci sono 4 blocchi <style> inline e uno script, quindi unirli cambia l'ordine delle regole. Le copie di lavoro di guam-design-system.css, guam-navigation.css e guam-guide.css sono più vecchie di quelle live.

## Prompt 5: chiuso senza divisione del CSS (08/12)
- Chi ha scelto l'opzione A ("Continua si"): nessuna divisione di guam-epilogue.css. Restano solo le misure di partenza scritte sopra.

## Prompt 6: contrasti (08/12)
- axe-core 4 (solo color-contrast) a 412 e 1280 su home, collezione corpo, prodotto leggings, articolo guide/braccia, blog guide, pagina la-storia, carrello.
- Prima: (1) "Offerte" nel menu #FF8300 su #F5F6F2, 2.28:1, su tutte le pagine da desktop e anche nel menu del telefono. (2) Testo del riquadro "Non sai quale scegliere?" (sezione guam_quiz, pagine collezione) #333333 su #073330, 1.09:1, quasi invisibile. Era già così sul tema live. (3) Un nav-link nel mega menu chiuso della home (visibility hidden): falso positivo. Le chip degli articoli e .guam-vantaggi passano già.
- Fatto (2): in guam-epilogue.css, regola "tutti i testi delle pagine #333333", aggiunto [id$="__guam_quiz"] alle eccezioni dei blocchi verdi. Ora il testo è #F5F6F2 su #073330, 12.68:1. Checksum live f20a252d… → b417e58908c67612c5672684b4e5acf6.
- In attesa della scelta di Chi: "Offerte" A (testo #073330 con sottolineatura arancione, 12.68:1) o C (etichetta arancione con testo #073330, 5.57:1). Pulsante "Applica" del codice sconto: oggi nessun contorno quando ci si arriva con la tastiera; proposta contorno 2px #073330 staccato di 3px.
- Scelta di Chi per "Offerte": resta arancione (#FF8300 su #F5F6F2, 2.28:1, sotto il minimo 4.5:1: PageSpeed continuerà a segnalarlo). Sottolineato in hover/focus da tastiera (c'era già) e ora anche quando si è nella pagina /collections/offerte: classe guam-on-offerte sul tag html (layout/theme.liquid, template collection con handle offerte) e una regola in guam-epilogue.css. Verificato a 1280 (header) e 390 (menu telefono). Checksum live: guam-epilogue.css 92c9ee8b8c1e9350b71d66a86aa7d549, layout/theme.liquid ef4af2894ff08b5c36005cbd351faa94.
- "Applica" (codice sconto): Chi non vuole il contorno verde. Nessuna modifica.

## FINAL CHECK (08/12)
guam perf measure, home, mobile 412, CPU 4x, 3 lanci da 3 run (mediane dei lanci): 3115/2250/2290 recalc, 205/140/160 layout, 2446/1768/1765 script, 9880/7925/8034 task.
Mediana finale: recalc_ms 2290, layout_ms 160, script_ms 1768, task_ms 8034.
Baseline 07/12: recalc 9781, layout 234, script 2134, task 16892 → recalc -77%, layout -32%, script -17%, task -52%.

Effetto per prompt:
- Prompt 0: baseline e controllo sicurezza (tema 198084034886 UNPUBLISHED a ogni scrittura).
- Prompt 1 (:has): recalc 9781 → 2631 ms, task 16892 → 8615. 218 stati identici al CSS originale.
- Prompt 2 (reflow guam-navigation.js): reflow forzato circa 858 → 360 ms; con prompt 3 e 4 recalc 2631 → 2333, task 8615 → 7801.
- Prompt 3 (immagine LCP): richiesta dell'immagine circa 1.3–2.0 s → 0.7–0.8 s; LCP home 6548 → 4884, la-storia 7060 → 5728, guida 4544 → 2488, articolo 5084 → 2228 (4G lenta).
- Prompt 4 (GTM ritardato): gtm.js a load+3.9 s o al primo scroll; tempo bloccante fino al load 5698 → 3624 (rumoroso). Consent Mode invariato.
- Galleria prodotto: CLS circa 0.46 → 0.016 (fango-braccia), 0.007 (formula tradizionale).
- Prompt 5: solo misure, nessuna divisione del CSS (guadagno stimato 30–40 ms, rischio alto; scelta di Chi).
- Prompt 6: testo quiz collezioni 1.09 → 12.68:1; "Offerte" resta arancione per scelta di Chi (2.28:1, PageSpeed lo segnalerà ancora); "Applica" invariato.

File cambiati l'08/12 (checksum live):
- layout/theme.liquid ef4af2894ff08b5c36005cbd351faa94
- assets/guam-epilogue.css 92c9ee8b8c1e9350b71d66a86aa7d549
- assets/guam-navigation.js d27d8258304c1126a3dc624128cdfd89
- assets/guam-layout.js dea0a0a41f66af11641bca264de4c2d2
- sections/faq.liquid 2ee05dc22d32fc902d497618a8595e0d
- sections/guam-guida-apertura.liquid b548f9776cb6665f8ba8d2aaca7d58ae
- sections/guam-page-hero.liquid 7a0dc6f54b9ded4e0a10294a797adb49
- sections/main-article.liquid 0fe5a92e8b631b750c8e2d975334ae62
- sections/main-search.liquid d39cf58d9042144aecf222e3342e2f22
- sections/mobile-navigation.liquid 5599f179033f6a691d4adf488889cbba
- sections/product-recommendations.liquid 112c23fb414f6f41207ea5f34ca0fc63
- sections/products-bundle.liquid a9eab9fe9fd42f35eaf99962ff0080fc
- sections/recently-viewed.liquid 265d7554017cf665f991961e6defd8af
- sections/slideshow.liquid e86383661020ad8f78f44525997909a4
- snippets/guam-article-product.liquid 32c28a4e9bb2c3f7caaf33b6be21739a
- snippets/guam-gtm.liquid a5b201b0972c571c00175ab96eecc516
- snippets/media-gallery.liquid 48d4c1c727aec117d23091e69b87ec04
- snippets/mobile-main-menu.liquid d7de74ad6962e14be525d6211ed6ab0d

Da provare a mano nell'anteprima: hover e focus da tastiera dei pulsanti; "Offerte" (hover e pagina Offerte); menu telefono (apertura, sottomenu, card arancione in fondo); carrello laterale (aggiungi, cambia quantità, codice sconto); banner cookie (Accetta e Declina, poi controllare che GTM parta); galleria prodotto su telefono; editor del tema (sezioni modificabili come prima).
Il punteggio PageSpeed va rifatto da Chi nel suo Chrome dopo la pubblicazione; varia di diversi punti tra un lancio e l'altro.

## Controllo finale, aggiunte (08/12 sera)
- axe allargato (390/820/1280, 12 URL tra cui faq, best-seller, ricerca-e-risultati, search) sul tema salvato: trovato lo stesso difetto del quiz nel blocco verde "La nostra storia" di /pages/faq (#333333 su #073330, 1.08:1). Causa comune: la regola del grigio dei paragrafi non escludeva lo schema colore verde. Correzione generale: aggiunto .scheme3 alle eccezioni (oltre a [id$="__guam_quiz"]). Prova con CSS intercettato su 11 pagine a 1280: cambia solo quel blocco (3 elementi, da #333333 a #F5F6F2); nella home c'è uno .scheme3 trasparente e non cambia nulla. Checksum live guam-epilogue.css ee2fd28e0313189c95d6aa44d7f090dc.
- Lista dei file cambiati verificata leggendo tutti i file del tema (updatedAt dal 07/12): sono esattamente i 18 file elencati sopra, tutti dell'08/12. Quelli delle 11:38 sono del prompt 1 (classi al posto dei :has, vedi sezione cat4/5). guam-epilogue.css ora ha checksum ee2fd28e0313189c95d6aa44d7f090dc.
- Prompt 5: ho letto "Continua si" come scelta A; Chi non ha obiettato.
- "Applica": Chi non vuole il contorno verde; il focus da tastiera resta invisibile (aperto).

## "Fix whats left" (08/12 notte)
- Applica: focus da tastiera arancione come l'hover (niente contorno verde, come chiesto da Chi). Regola fuori da @media (hover:hover) in guam-epilogue.css.
- Offerte: arancione fisso; sottolineato su hover e quando sei nella pagina Offerte (flag html guam-on-offerte in theme.liquid).
- Galleria desktop e tablet: la prima miniatura usciva tagliata al caricamento (scrollTop 120 invece di 0) perché theme.js leggeva l'altezza della colonna quando era ancora 0. Correzione in guam-navigation.js (setter scrollTop che ricalcola con le misure vere); theme.js non toccato perché la copia di lavoro è vecchia. Provato: 1280 e 820 carica a 0, i «click» sulle miniature si comportano come prima, telefono invariato.
- guam-page-hero.liquid: 11 `#MainContent:has(.guam-page-hero)` sostituiti con `html.guam-has-page-hero #MainContent`. Confronto con il tema live su 7 pagine: nessuna differenza (a parte il colore FAQ già corretto).
- Home troppo pesante: ogni card del bundle stampava tutto il prodotto in JSON (descrizione, foto, ecc). Ora solo id, titolo, handle, disponibilità, opzioni e varianti, cioè i soli campi letti da guam-bundle-ux.js. Confronto col tema live: campi identici su home, prodotto e collezione. JSON 138 → 16 KB. HTML home 1.362 → 1.249 MB; /collections/corpo 1.670 → 1.549 MB; prodotto leggings 884 → 854 KB. Provato «Aggiungi» nel bundle: si apre "Scegli la taglia", scelta S/M, conferma, il prodotto entra nel bundle; uguale al live, nessun errore JS. Il workspace era vecchio: ricostruito identico al live (5f89bc…) prima della modifica.

Checksum live aggiornati:
- assets/guam-epilogue.css 2b3c2ee904280259e3c16ffb7c156d15
- layout/theme.liquid ef4af2894ff08b5c36005cbd351faa94
- assets/guam-navigation.js 46c5059ce4adb9fc81ee045a5ef8bd74
- sections/guam-page-hero.liquid 98ffd51c954421f9a795780522f7199e
- snippets/card-product-bundle.liquid 1042666ca09954178f9abbd76c0ae798 (nuovo nella lista)

Non risolvibile dal tema: banner cookie come LCP sulle collezioni (è il banner di Shopify, impostazione del negozio); costo dei Web Pixels (app del negozio, serve il sì di Chi); copie vecchie nel workspace (non si possono aggiornare né cancellare, innocue finché si legge prima il live).

## Hover hero e caroselli (08/12 notte)
- CTA: Chi segnalava un "pasticcio". Confronto tema bozza contro live (199477068102, copiato il 07/12 prima delle modifiche): 6 pagine a 1280/390/1920, a riposo e in hover, identici al pixel. Il problema è che ci sono 15 stili diversi di CTA (angoli 0/8/12, testo #073330 o #333333, altezza 44/46/50). Modello indicato da Chi: "Mostrami i trattamenti" (guam_soluzione), angoli 12px (--guam-radius), #FF8300, testo #073330, 44px, padding 12/24, Epilogue 14/500. Uniformare tutti: in attesa del sì di Chi.
- Hero: tolto l'hover di "Scopri i Fanghi d'Alga" e "Fai il quiz" (restano come a riposo; Chi darà i nuovi hover). Riga 467 di guam-epilogue.css sostituita con un blocco commentato. Verificato rest = hover a 1920/820/600, focus da tastiera invariato. guam-epilogue.css e3d83539cad7615b1e8b8932c710ef83.
- Caroselli: lo swipe col dito (390, touch reale via CDP) e il trascinamento col mouse funzionavano già, su bozza e live. Mancava lo scorrimento orizzontale del trackpad (anche sul live). Aggiunto in guam-navigation.js: un gesto = una slide, rotella verticale invariata, la pagina non scorre durante il gesto, slider foto nelle card esclusi, listener agganciato solo al passaggio del mouse. guam-navigation.js 53e2fe4aafbef726b27627a15a54a031.

## CTA uniformi (08/12 notte, sì di Chi)
- Modello: "Mostrami i trattamenti" (guam_soluzione). Blocco commentato in fondo a guam-epilogue.css: CTA arancioni con angoli 12px (--guam-radius), 44px, Epilogue 14/500, testo #073330, senza bordo, nessun cambio in hover (esclusi i disabilitati). Pulsanti chiari/contorno: solo forma (12px, 44px). Pulsante verde della scheda prodotto: 46 → 44px (regola con 80 id, perché il tema ne ha una da ~70).
- Cambiati: hero "Scopri i Fanghi", "Leggi la nostra storia" (storia e gg__btn), "Fai il quiz GUAM", "Vedi tutti gli articoli", "Vedi tutti i prodotti corpo", "Aggiungi al carrello" delle card (griglie, ricerca, I più amati), "Aggiungi"/"Scegli la taglia" di bundle e routine, "Scopri" sotto "Da dove partiamo?", "Contattaci" FAQ, "Scopri come lavoriamo" su telefono.
- Esclusi: chip obiettivi del bundle e chip/filtri, link testuali del carrello vuoto, banner cookie di Shopify, link "salta al contenuto".
- Verifiche sul tema salvato: confronto con il live a 1280 e 390 su 6 pagine, cambiano solo i pulsanti voluti; nessun CTA fuori modello a 1280/820/390; hover = riposo sui CTA arancioni. Noto e già sul live: "Aggiungi tutto al carrello" (routine) va su due righe tra 768 e circa 1000px perché la colonna è stretta.
- guam-epilogue.css 52c7cb9a0a7190bb95634c966a26266f.

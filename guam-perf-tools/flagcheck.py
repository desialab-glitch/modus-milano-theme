import sys
from playwright.sync_api import sync_playwright
pages="contatti trova-la-tua-routine mondo-guam la-storia ricerca-e-risultati alghe-per-il-futuro il-mare-sulla-pelle spedizioni consulenza faq resi pagamenti lavora-con-noi erboristerie cookie-policy guida-bagno-alga guida-massaggio-alga guida-day-spa-a-casa routine-anticellulite routine-leggings newsletter newsletter-grazie".split()
urls=['/pages/'+p for p in pages]+['/','/blogs/guide','/blogs/guide/braccia','/blogs/guide/cellulite-trattamenti','/collections/best-seller','/collections/corpo','/collections/all','/products/fanghi-dalga-guam-formula-tradizionale','/products/fanghi-dalga-guam-f-i-r','/products/tourmaline-crema-liporiducente','/products/leggings-snellente-girovita','/products/fango-braccia','/cart','/search?q=fango','/pagina-che-non-esiste','/policies/privacy-policy']
JS="""()=>{const h=document.documentElement.classList;return [h.contains('guam-has-page-hero'),!!document.querySelector('#MainContent .guam-page-hero'),h.contains('guam-has-page-content'),!!document.querySelector('#MainContent :is(.x-section-page,.gg,.guam-page-hero)')]}"""
bad=0
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox'])
    pg=b.new_page()
    for u in urls:
        pg.goto('https://guam2026.myshopify.com'+u+('&' if '?' in u else '?')+'preview_theme_id=198084034886',wait_until='domcontentloaded',timeout=90000)
        assert pg.evaluate('Shopify.theme.id')==198084034886
        r=pg.evaluate(JS); ok=r[0]==r[1] and r[2]==r[3]; bad+=not ok
        print('OK ' if ok else 'BAD',u,'hero flag/has',r[0],r[1],'content flag/has',r[2],r[3])
    b.close()
print('MISMATCHES',bad)

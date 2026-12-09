import os
# Da cambiare per ogni progetto (oppure passarli come variabili d'ambiente):
STORE=os.environ.get('STORE','guam2026.myshopify.com')        # dominio .myshopify.com
CONFRONTO=int(os.environ.get('CONFRONTO','199477068102'))     # tema di confronto (copia del live prima delle modifiche)
BOZZA=int(os.environ.get('BOZZA','198084034886'))             # tema in bozza su cui si lavora
CSS_FILE=os.environ.get('CSS_FILE','guam-epilogue.css')       # file CSS del cliente da intercettare
import io,sys
from playwright.sync_api import sync_playwright
from PIL import Image, ImageChops
ADD=open(os.environ.get('CSS_PROVA','esempio_cta_uniformi.css')).read() if len(sys.argv)<2 else ''
def h(route):
    r=route.fetch();route.fulfill(response=r,body=r.text()+ADD)
cases=[('/','[id$=__guam_hero] .hero-text a.button.button-solid',None),('/','[id$=__guam_storia] a.button.button-solid',None),('/','a.guam-blog-all',None),('/','[id$=__guam_piu_amati] button.button-solid:not(.button--quickview)',None),
 ('/','span.guam-card-cta','a.collection-card'),('/collections/corpo','[id$=__guam_quiz] a.button.button-solid',None),('/collections/corpo','[id$=__product-grid] button.button--quickview',None),('/collections/corpo','[id$=__guam_bundle] .x-atb-button',None),('/pages/faq','a.guam-page-hero__button',None),
 ('/','[id$=__guam_piu_amati] button.button--quickview',None),('/products/leggings-snellente-girovita','[id$=__main] button.add_to_cart_button.button-outline',None)]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox'])
    cur=None
    for path,sel,hov in cases:
        if path!=cur:
            if cur: pg.close()
            pg=b.new_page(viewport={'width':1280,'height':900})
            if ADD: pg.route(f'**/{CSS_FILE}*',h)
            pg.goto(f'https://{STORE}{path}?preview_theme_id={BOZZA}',wait_until='load',timeout=120000);pg.wait_for_timeout(2000)
            for yy in range(0,9000,700): pg.evaluate(f'scrollTo(0,{yy})');pg.wait_for_timeout(100)
            pg.evaluate("document.querySelectorAll('#shopify-pc__banner,#preview-bar-iframe,[id*=PBarNext]').forEach(e=>e.remove())");cur=path
        el=pg.locator(sel).locator('visible=true').first
        try: el.scroll_into_view_if_needed(timeout=5000)
        except Exception as e: print('skip',sel,str(e)[:60]);continue
        pg.wait_for_timeout(500);bb=el.bounding_box();clip={'x':bb['x']-2,'y':bb['y']-2,'width':bb['width']+4,'height':bb['height']+4}
        pg.mouse.move(2,890);pg.wait_for_timeout(700);a=Image.open(io.BytesIO(pg.screenshot(clip=clip))).convert('RGB')
        (el.locator('xpath=ancestor::a[1]') if hov else el).hover();pg.wait_for_timeout(900);c=Image.open(io.BytesIO(pg.screenshot(clip=clip))).convert('RGB')
        d=ImageChops.difference(a,c).getbbox()
        print(('CON ' if ADD else 'SENZA ')+path,sel[:60],'| hover uguale:',d is None,'' if d is None else d)
    b.close()

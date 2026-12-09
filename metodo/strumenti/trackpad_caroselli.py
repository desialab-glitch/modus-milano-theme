import os
# Da cambiare per ogni progetto (oppure passarli come variabili d'ambiente):
STORE=os.environ.get('STORE','guam2026.myshopify.com')        # dominio .myshopify.com
CONFRONTO=int(os.environ.get('CONFRONTO','199477068102'))     # tema di confronto (copia del live prima delle modifiche)
BOZZA=int(os.environ.get('BOZZA','198084034886'))             # tema in bozza su cui si lavora
CSS_FILE=os.environ.get('CSS_FILE','guam-epilogue.css')       # file CSS del cliente da intercettare
import sys
from playwright.sync_api import sync_playwright
add=open(os.environ.get('JS_PROVA','caroselli_trackpad.js')).read()
inject=sys.argv[1]=='1'
def mk():
    def h(route):
        r=route.fetch();route.fulfill(response=r,body=r.text()+add)
    return h
def st(pg,sel):return pg.evaluate(f"()=>{{const e=document.querySelector('{sel}');return [e.splide.index,scrollY]}}")
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox'])
    for path,sel in (('/','[id$=__guam_obiettivi] .splide.is-initialized'),('/products/leggings-snellente-girovita','[id$=__main] .splide.is-initialized'),('/collections/corpo','[id$=__guam_bundle] .splide.is-initialized')):
        pg=b.new_page(viewport={'width':1280,'height':900});errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:120]))
        if inject: pg.route(f"**/{os.environ.get('JS_FILE','guam-navigation.js')}*",mk())
        pg.goto(f'https://{STORE}{path}?preview_theme_id={BOZZA}',wait_until='load',timeout=120000);pg.wait_for_timeout(2000)
        for yy in range(0,9000,600): pg.evaluate(f'scrollTo(0,{yy})');pg.wait_for_timeout(150)
        if not pg.evaluate(f"()=>!!document.querySelector('{sel}')"): print(path,'no carousel');continue
        pg.evaluate(f"document.querySelector('{sel}').scrollIntoView({{block:'center',behavior:'instant'}})");pg.wait_for_timeout(1000)
        x,y=pg.evaluate(f"()=>{{const r=document.querySelector('{sel}').getBoundingClientRect();return [r.x+r.width/2,r.y+r.height*0.4]}}")
        pg.mouse.move(x,y);pg.wait_for_timeout(300);pg.evaluate("window.__wl=[];addEventListener('wheel',e=>__wl.push([e.deltaX,e.deltaY,e.cancelable,e.defaultPrevented].join()),{passive:true})");a=st(pg,sel)
        for k in range(25): pg.mouse.wheel(12,1);pg.wait_for_timeout(12)   # trackpad stream ~300ms
        pg.wait_for_timeout(900);b1=st(pg,sel)
        for k in range(25): pg.mouse.wheel(-12,0);pg.wait_for_timeout(12)
        pg.wait_for_timeout(900);b2=st(pg,sel)
        pg.keyboard.down('Shift');pg.mouse.wheel(0,100);pg.keyboard.up('Shift');pg.wait_for_timeout(900);b3=st(pg,sel)
        pg.mouse.wheel(0,400);pg.wait_for_timeout(900);b4=st(pg,sel)
        print(('CON' if inject else 'SENZA'),path,'riposo',a,'| trackpad dx',b1,'| trackpad sx',b2,'| maiusc+rotella',b3,'| rotella giù',b4,'| errori',errs,'| eventi',pg.evaluate('__wl.slice(0,3).concat(__wl.slice(-2))'),flush=True)
        pg.close()
    b.close()

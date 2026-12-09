import os
# Da cambiare per ogni progetto (oppure passarli come variabili d'ambiente):
STORE=os.environ.get('STORE','guam2026.myshopify.com')        # dominio .myshopify.com
CONFRONTO=int(os.environ.get('CONFRONTO','199477068102'))     # tema di confronto (copia del live prima delle modifiche)
BOZZA=int(os.environ.get('BOZZA','198084034886'))             # tema in bozza su cui si lavora
CSS_FILE=os.environ.get('CSS_FILE','guam-epilogue.css')       # file CSS del cliente da intercettare
from playwright.sync_api import sync_playwright
def tx(pg,sec):
    return pg.evaluate(f"""()=>{{const e=document.querySelector('[id$=__{sec}] .splide.is-initialized');if(!e)return null;const l=e.querySelector('.splide__list');return [e.splide.index,Math.round(new DOMMatrix(getComputedStyle(l).transform).m41),scrollY]}}""")
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox'])
    for tid,tag in ((CONFRONTO,'live'),(BOZZA,'bozza')):
        ctx=b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True)
        pg=ctx.new_page();pg.goto(f'https://{STORE}/?preview_theme_id={tid}',wait_until='load',timeout=120000);pg.wait_for_timeout(2000)
        for yy in range(0,14000,500): pg.evaluate(f'scrollTo(0,{yy})');pg.wait_for_timeout(200)
        cdp=ctx.new_cdp_session(pg)
        for sec in ('guam_obiettivi','guam_piu_amati','guam_blog'):
            r=pg.evaluate(f"()=>{{const e=document.querySelector('[id$=__{sec}] .splide.is-initialized .splide__track');e.scrollIntoView({{block:'center',behavior:'instant'}});return 1}}")
            pg.wait_for_timeout(1200)
            x0,y0,w,h=pg.evaluate(f"()=>{{const r=document.querySelector('[id$=__{sec}] .splide.is-initialized .splide__track').getBoundingClientRect();return [r.x,r.y,r.width,r.height]}}");y=y0+h*0.3;before=tx(pg,sec)
            el=pg.evaluate(f"()=>{{const t=document.elementFromPoint(300,{y});return !t?'none':t.tagName+'.'+String(t.className).slice(0,50)}}")
            # use CDP synthesize gesture
            cdp.send('Input.synthesizeScrollGesture',{'x':300,'y':int(y),'xDistance':-200,'yDistance':0,'gestureSourceType':'touch','speed':800})
            pg.wait_for_timeout(1000);a1=tx(pg,sec)
            cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':320,'y':y,'id':1}]})
            for k in range(1,25): cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':320-k*10,'y':y,'id':1}]});pg.wait_for_timeout(10)
            cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});pg.wait_for_timeout(1000);a2=tx(pg,sec)
            print(tag,sec,'target',el,'| prima',before,'| gesto',a1,'| touch',a2,flush=True)
        ctx.close()
    b.close()

import os
# Da cambiare per ogni progetto (oppure passarli come variabili d'ambiente):
STORE=os.environ.get('STORE','guam2026.myshopify.com')        # dominio .myshopify.com
CONFRONTO=int(os.environ.get('CONFRONTO','199477068102'))     # tema di confronto (copia del live prima delle modifiche)
BOZZA=int(os.environ.get('BOZZA','198084034886'))             # tema in bozza su cui si lavora
CSS_FILE=os.environ.get('CSS_FILE','guam-epilogue.css')       # file CSS del cliente da intercettare
import json,collections,sys,os
ADD=open(os.environ.get('CSS_PROVA','esempio_cta_uniformi.css')).read() if os.environ.get('INJ') else ''
def mk():
    def h(route):
        r=route.fetch();route.fulfill(response=r,body=r.text()+ADD)
    return h
from playwright.sync_api import sync_playwright
JS=r"""()=>{const out=[];const O='rgb(255, 131, 0)';
 const cands=new Set([...document.querySelectorAll('a,button,input[type=submit],span,div')]);
 for(const e of cands){
  if(!e.offsetParent)continue;const r=e.getBoundingClientRect();if(r.width<60||r.height<28||r.height>80)continue;
  if(e.closest('header,#x-header-container,footer,[id*=__footer],[id*=mobile-navigation],[id*=announcement],#shopify-pc__banner,.splide__pagination,[id*=Facet],[class*=facet],.guam-pdp-chips'))continue;
  const s=getComputedStyle(e);const bg=s.backgroundColor;const bw=parseFloat(s.borderTopWidth);
  const isBtn=e.matches('a,button,input')||(bg===O);
  if(!isBtn)continue;
  if(bg==='rgba(0, 0, 0, 0)'&&(bw===0||s.borderTopColor==='rgba(0, 0, 0, 0)'))continue;
  if(e.querySelector('img,svg:not(:only-child)')&&!e.innerText.trim())continue;
  if(e.tagName!=='A'&&e.tagName!=='BUTTON'&&e.closest('a,button')&&getComputedStyle(e.closest('a,button')).backgroundColor!=='rgba(0, 0, 0, 0)')continue;
  const t=(e.innerText||e.value||'').trim().replace(/\s+/g,' ').slice(0,30);if(!t||t.length<2)continue;
  if(r.width>700)continue;
  const sid=((e.closest('[id^=shopify-section]')||{}).id||'').split('__').pop()||(e.closest('[id]')||{}).id;
  const rad=s.borderTopLeftRadius+'/'+s.borderTopRightRadius+'/'+s.borderBottomLeftRadius;
  const ok= rad==='12px/12px/12px' && Math.round(r.height)===44 && s.fontSize==='14px' && s.fontWeight==='500' && (bg!==O || (s.color==='rgb(7, 51, 48)'&&bw===0));
  if(ok)continue;
  const par=e.parentElement;
  out.push({t,sid,tag:e.tagName,cls:String(e.className).slice(0,110),pcls:String(par.className).slice(0,70),bg,c:s.color,b:bw+' '+s.borderTopColor,rad,h:Math.round(r.height),f:s.fontSize+'/'+s.fontWeight,pad:s.padding});}
 return out}"""
pages=sys.argv[2:]
vw=int(sys.argv[1])
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox'])
    G=collections.OrderedDict()
    for path in pages:
        pg=b.new_page(viewport={'width':vw,'height':900})
        if ADD: pg.route(f'**/{CSS_FILE}*',mk())
        try:
            pg.goto(f'https://{STORE}{path}{"&" if "?" in path else "?"}preview_theme_id={BOZZA}',wait_until='load',timeout=120000);pg.wait_for_timeout(2000)
            for yy in range(0,14000,700): pg.evaluate(f'scrollTo(0,{yy})');pg.wait_for_timeout(120)
            pg.wait_for_timeout(800)
            for x in pg.evaluate(JS):
                k=(x['sid'],x['tag'],x['cls'][:60],x['bg'],x['c'],x['rad'],x['h'],x['f'])
                G.setdefault(k,[x,set()])[1].add(x['t']+' @'+path)
        except Exception as e: print('fail',path,str(e)[:80])
        pg.close()
    for k,(x,ts) in G.items():
        print(f"[{x['sid']}] {x['tag']} .{x['cls']}\n   parent .{x['pcls']}\n   bg {x['bg']} c {x['c']} b {x['b']} rad {x['rad']} h {x['h']} f {x['f']} pad {x['pad']}\n   es: {sorted(ts)[:3]}")
    b.close()

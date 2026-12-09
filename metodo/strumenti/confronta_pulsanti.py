import os
# Da cambiare per ogni progetto (oppure passarli come variabili d'ambiente):
STORE=os.environ.get('STORE','guam2026.myshopify.com')        # dominio .myshopify.com
CONFRONTO=int(os.environ.get('CONFRONTO','199477068102'))     # tema di confronto (copia del live prima delle modifiche)
BOZZA=int(os.environ.get('BOZZA','198084034886'))             # tema in bozza su cui si lavora
CSS_FILE=os.environ.get('CSS_FILE','guam-epilogue.css')       # file CSS del cliente da intercettare
import json,sys,os
ADD=open(os.environ.get('CSS_PROVA','esempio_cta_uniformi.css')).read()
def h(route):
    r=route.fetch();route.fulfill(response=r,body=r.text()+ADD)
from playwright.sync_api import sync_playwright
JS=r"""()=>{const out=[];const seen=new Map();
 for(const e of document.querySelectorAll('a,button,input[type=submit]')){
  if(!e.offsetParent)continue;const r=e.getBoundingClientRect();if(r.width<40||r.height<24)continue;
  const s=getComputedStyle(e);const bg=s.backgroundColor;const bw=s.borderTopWidth;
  if(bg==='rgba(0, 0, 0, 0)'&&bw==='0px')continue;
  const t=(e.innerText||e.value||'').trim().replace(/\s+/g,' ').slice(0,30);
  const sid=((e.closest('[id^=shopify-section]')||{}).id||'').split('__').pop();const k=t+'|'+sid;const n=(seen.get(k)||0)+1;seen.set(k,n);
  out.push({k:k+'#'+n,bg,c:s.color,rad:[s.borderTopLeftRadius,s.borderTopRightRadius,s.borderBottomRightRadius,s.borderBottomLeftRadius].join(' '),b:bw+' '+s.borderTopColor,h:Math.round(r.height),w:Math.round(r.width),fs:s.fontSize,fw:s.fontWeight});}
 return out}"""
pages=['/','/collections/corpo','/collections/offerte','/products/leggings-snellente-girovita','/pages/faq','/cart']
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox'])
    for vw in (1280,390):
        for path in pages:
            res={}
            for tid in (CONFRONTO,BOZZA):
                pg=b.new_page(viewport={'width':vw,'height':900})
                if tid==BOZZA: pg.route(f'**/{CSS_FILE}*',h)
                pg.goto(f'https://{STORE}{path}?preview_theme_id={tid}',wait_until='load',timeout=120000);pg.wait_for_timeout(2500)
                pg.evaluate("window.scrollTo(0,document.body.scrollHeight)");pg.wait_for_timeout(1500);pg.evaluate("window.scrollTo(0,0)");pg.wait_for_timeout(500)
                res[tid]={x['k']:x for x in pg.evaluate(JS)};pg.close()
            L,D=res[CONFRONTO],res[BOZZA];nd=0
            for k in sorted(set(L)|set(D)):
                a,c=L.get(k),D.get(k)
                if a!=c:
                    nd+=1
                    ch=[f'{kk}:{a[kk]}->{c[kk]}' for kk in a if kk!='k' and a and c and a[kk]!=c[kk]] if a and c else ['missing']
                    print(f'  {vw} {path} {k}  '+'; '.join(ch))
            print(vw,path,'buttons',len(L),len(D),'diffs',nd,flush=True)
    b.close()

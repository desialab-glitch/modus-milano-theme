import os
# Da cambiare per ogni progetto (oppure passarli come variabili d'ambiente):
STORE=os.environ.get('STORE','guam2026.myshopify.com')        # dominio .myshopify.com
CONFRONTO=int(os.environ.get('CONFRONTO','199477068102'))     # tema di confronto (copia del live prima delle modifiche)
BOZZA=int(os.environ.get('BOZZA','198084034886'))             # tema in bozza su cui si lavora
CSS_FILE=os.environ.get('CSS_FILE','guam-epilogue.css')       # file CSS del cliente da intercettare
import json,re
from playwright.sync_api import sync_playwright
def grab(pg):
    return pg.evaluate("[...document.querySelectorAll('.guam-bundle-variant-data')].map(s=>s.textContent)")
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox'])
    for path in ('/','/products/leggings-snellente-girovita','/collections/corpo'):
        out={}
        for tid in (CONFRONTO,BOZZA):
            pg=b.new_page(); r=pg.goto(f'https://{STORE}{path}?preview_theme_id={tid}',wait_until='load',timeout=120000); html=r.text()
            out[tid]=(len(html),grab(pg)); pg.close()
        o,n=out[CONFRONTO],out[BOZZA]
        ok=True
        for a,c in zip(o[1],n[1]):
            A=json.loads(a); C=json.loads(c)
            for k in ('id','title','handle','options','available'):
                if A.get(k)!=C.get(k): ok=False; print('  diff',k,A.get(k),C.get(k))
            if A['variants']!=C['variants']:
                ok=False; va,vc=A['variants'][0],C['variants'][0]; print('  variant keys diff',set(va)^set(vc),[k for k in va if k in vc and va[k]!=vc[k]][:5])
        print(path,'html',o[0],'->',n[0],'json n',len(o[1]),len(n[1]),'json bytes',sum(map(len,o[1])),'->',sum(map(len,n[1])),'identical fields',ok)
    b.close()

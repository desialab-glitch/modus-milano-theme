import sys,json
from playwright.sync_api import sync_playwright
PAIRS=[x.split('=>') for x in open(sys.argv[1]).read().strip().split('\n') if x.strip()]
PAGES=sys.argv[2].split(',')
JS="""(pairs)=>pairs.map(([o,n])=>{const A=[...document.querySelectorAll(o)],B=[...document.querySelectorAll(n)];const eq=A.length===B.length&&A.every((e,i)=>e===B[i]);return [A.length,B.length,eq]})"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox'])
    ctx=b.new_context(viewport={'width':1280,'height':900}); pg=ctx.new_page()
    def go(u):
        pg.goto('https://guam2026.myshopify.com'+u+('&' if '?' in u else '?')+'preview_theme_id=198084034886',wait_until='load',timeout=90000); pg.wait_for_timeout(1500)
        assert pg.evaluate('Shopify.theme.id')==198084034886
    go('/')
    pg.evaluate("async()=>{const j=await (await fetch('/products/leggings-snellente-girovita.js')).json();await fetch('/cart/add.js',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({items:[{id:j.variants[0].id,quantity:1}]})})}")
    tot={}
    for u in PAGES:
        go(u)
        for st in ['load','drawer'] if u=='/' else ['load']:
            if st=='drawer': pg.evaluate("()=>{const e=[...document.querySelectorAll('#cart-icon')].find(x=>x.offsetParent)||document.querySelector('#cart-icon');e.click()}"); pg.wait_for_timeout(2000)
            r=pg.evaluate(JS,PAIRS)
            for (o,n),(a,bb,eq) in zip(PAIRS,r):
                k=o[:70]; t=tot.setdefault(k,[0,0,True]); t[0]+=a;t[1]+=bb;t[2]=t[2] and eq
                if not eq: print('DIFF',u,st,k,'old',a,'new',bb)
    for k,v in tot.items(): print(v,k)
    b.close()

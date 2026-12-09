import json
from spec import rules, split_top
from playwright.sync_api import sync_playwright
css=open('v_cat1.css').read()
BR=[]
for st,pre,s,e,body in rules(css):
    for b in split_top(pre):
        if ':has(' in b and b not in BR: BR.append(b)
JS="""(brs)=>brs.map(b=>{let els;try{els=[...document.querySelectorAll(b)]}catch(e){return ['ERR']}
 const sig=e=>e.tagName.toLowerCase()+'.'+[...e.classList].filter(c=>!/^(md:|lg:|xl:|rtl:)/.test(c)).slice(0,8).join('.');
 return [...new Set(els.map(e=>sig(e.parentElement)+' > '+sig(e)))]})"""
agg=[dict() for _ in BR]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox'])
    for w in (390,1280):
        pg=b.new_page(viewport={'width':w,'height':900})
        def go(u):
            pg.goto('https://guam2026.myshopify.com'+u+('&' if '?' in u else '?')+'preview_theme_id=198084034886',wait_until='load',timeout=90000); pg.wait_for_timeout(1500)
        go('/'); pg.evaluate("async()=>{const j=await (await fetch('/products/leggings-snellente-girovita.js')).json();await fetch('/cart/add.js',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({items:[{id:j.variants[0].id,quantity:1}]})})}")
        for u in ['/','/products/leggings-snellente-girovita','/products/fanghi-dalga-guam-f-i-r','/products/tourmaline-crema-liporiducente','/products/fango-braccia','/collections/best-seller','/collections/corpo?filter.v.price.gte=10','/cart','/pages/faq','/pages/la-storia','/pages/guida-bagno-alga','/pages/routine-leggings','/blogs/guide','/blogs/guide/braccia','/search?q=fango','/collections/all?page=2']:
            go(u)
            states=['load']
            if u=='/' and w==390: states=['load','menu']
            for stt in states:
                if stt=='menu':
                    pg.evaluate("()=>{const e=[...document.querySelectorAll('#mobile-navigation-toggle')].find(x=>x.offsetParent)||document.querySelector('#mobile-navigation-toggle');e.click()}");pg.wait_for_timeout(1000)
                    pg.evaluate("()=>{const e=[...document.querySelectorAll('*')].find(x=>[...x.attributes].some(a=>a.name.startsWith('@click')&&a.value.includes(\"setActiveLink('-1'\")));e&&e.click()}");pg.wait_for_timeout(1000)
                for i,r in enumerate(pg.evaluate(JS,BR)):
                    for s in r: agg[i].setdefault(s,set()).add(u if stt=='load' else u+'#menu')
        pg.close()
    b.close()
import re
for b,a in zip(BR,agg):
    print('###',re.sub(r':not\(#(_#)*_\)','',b)[:200])
    for s,us in a.items(): print('     ',s[:170],'|',len(us),'pages e.g.',sorted(us)[0])

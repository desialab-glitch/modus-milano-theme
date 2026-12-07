import re, sys, json
from playwright.sync_api import sync_playwright
L = open('/root/.claude/uploads/94588a10-6bcf-5da6-afb5-4a666c362a24/f4836325-Guam_has_selectors_list.txt').read().splitlines()
OLD = '.shopify-section:has(.guam-study-results)'
sels = sorted({l for l in L if OLD in l})
BASE = 'https://guam2026.myshopify.com'
PV = '?preview_theme_id=198084034886'
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium', args=['--no-sandbox'])
    pg = b.new_context(viewport={'width':1280,'height':900}).new_page()
    def go(path):
        pg.goto(BASE+path+('&' if '?' in path else '?')+PV[1:], wait_until='load', timeout=60000)
        pg.wait_for_timeout(1500)
        return pg.evaluate('Shopify.theme.id')
    print('home theme id', go('/'))
    links = pg.evaluate("[...new Set([...document.querySelectorAll('a[href*=\"/products/\"]')].map(a=>new URL(a.href).pathname))].slice(0,4)")
    print('products', links)
    tot_old=tot_new=0
    for path in links+['/']:
        tid = go(path)
        has = pg.evaluate("document.querySelectorAll('.guam-study-results').length")
        res = pg.evaluate("""([sels,OLD])=>{let bad=0,n=0,no=0;for(const s of sels){const o=document.querySelectorAll(s);const nw=document.querySelectorAll(s.replace(OLD,'.shopify-section.shopify-section'));n+=nw.length;no+=o.length;if(o.length!==nw.length||[...o].some((e,i)=>e!==nw[i]))bad++;}return {bad,old:no,new:n}}""",[sels,OLD])
        print(path, 'theme',tid,'study-results els',has,res)
    b.close()
print(len(sels),'distinct selectors tested')

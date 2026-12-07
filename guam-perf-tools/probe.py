import sys, json
from playwright.sync_api import sync_playwright
SELS = sys.argv[1].split('||'); PATHS = sys.argv[2].split(',')
JS = """(sels)=>sels.map(s=>{let els;try{els=[...document.querySelectorAll(s)]}catch(e){return [s,'ERR '+e.message]}
 return [s,els.length,els.slice(0,4).map(e=>{const tag=x=>x? '<'+x.tagName.toLowerCase()+(x.id?'#'+x.id:'')+(x.className&&typeof x.className=='string'?'.'+x.className.trim().split(/\\s+/).slice(0,6).join('.'):'')+'>':'';return tag(e.parentElement)+' > '+tag(e)+' | kids: '+[...e.children].slice(0,4).map(tag).join(' ')})]})"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox'])
    pg=b.new_context(viewport={'width':1280,'height':900}).new_page()
    for path in PATHS:
        sep='&' if '?' in path else '?'
        pg.goto('https://guam2026.myshopify.com'+path+sep+'preview_theme_id=198084034886',wait_until='load',timeout=60000)
        assert pg.evaluate('Shopify.theme.id')==198084034886
        pg.wait_for_timeout(1500)
        print('#####',path)
        for r in pg.evaluate(JS,SELS): print(json.dumps(r)[:900])
    b.close()

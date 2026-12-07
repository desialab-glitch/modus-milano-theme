import sys
from playwright.sync_api import sync_playwright
tag=sys.argv[1]; paths=sys.argv[2:]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox'])
    for w in (390,820,1280):
        ctx=b.new_context(viewport={'width':w,'height':900},reduced_motion='reduce')
        pg=ctx.new_page()
        for path in paths:
            sep='&' if '?' in path else '?'
            pg.goto('https://guam2026.myshopify.com'+path+sep+'preview_theme_id=198084034886',wait_until='load',timeout=60000)
            assert pg.evaluate('Shopify.theme.id')==198084034886
            pg.add_style_tag(content='*,*:before,*:after{animation:none!important;transition:none!important;caret-color:transparent!important}')
            pg.evaluate("document.querySelector('.guam-study-results')&&document.querySelector('.guam-study-results').scrollIntoView()")
            pg.wait_for_timeout(2500)
            el=pg.query_selector('.guam-study-results')
            name=f"{tag}_{w}_{path.strip('/').replace('/','_') or 'home'}.png"
            (el or pg).screenshot(path='shots/'+name)
        ctx.close()
    b.close()

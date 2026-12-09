import sys
from playwright.sync_api import sync_playwright
NEW, OLD = sys.argv[1], sys.argv[2]   # new text in file, old text to restore
ROOT = sys.argv[3]; PATH = sys.argv[4] if len(sys.argv)>4 else '/'
JS_SNAP = """(root)=>{const out=[];for(const r of document.querySelectorAll(root)){for(const e of [r,...r.querySelectorAll('*')]){const c=getComputedStyle(e);const o={};for(let i=0;i<c.length;i++){o[c[i]]=c.getPropertyValue(c[i])};out.push(o)}}return out}"""
JS_SWAP = """async ([NEW,OLD])=>{const l=[...document.querySelectorAll('link[rel=stylesheet]')].find(x=>x.href.includes('guam-epilogue'));const t=await (await fetch(l.href)).text();const s=document.createElement('style');s.textContent=t.split(NEW).join(OLD);l.after(s);l.remove();await new Promise(r=>setTimeout(r,800));return [t.split(NEW).length-1, l.href]}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox'])
    for w in (390,820,1280):
        pg=b.new_context(viewport={'width':w,'height':900},reduced_motion='reduce').new_page()
        sep='&' if '?' in PATH else '?'
        pg.goto('https://guam2026.myshopify.com'+PATH+sep+'preview_theme_id=198084034886',wait_until='load',timeout=60000)
        assert pg.evaluate('Shopify.theme.id')==198084034886
        pg.wait_for_timeout(1500)
        # put both versions as inline <style> so only the swap differs
        pg.evaluate(JS_SWAP,[ 'Z_NO_MATCH_Z','Z_NO_MATCH_Z'])
        a=pg.evaluate(JS_SNAP,ROOT)
        info=pg.evaluate("""async ([NEW,OLD])=>{const s=[...document.querySelectorAll('style')].find(x=>x.textContent.includes(NEW));const n=s.textContent.split(NEW).length-1;s.textContent=s.textContent.split(NEW).join(OLD);await new Promise(r=>setTimeout(r,800));return n}""",[NEW,OLD])
        bb=pg.evaluate(JS_SNAP,ROOT)
        diffs=[(i,k,a[i][k],bb[i][k]) for i in range(min(len(a),len(bb))) for k in a[i] if a[i][k]!=bb[i].get(k)]
        print(w,'elements',len(a),len(bb),'swapped',info,'diffs',len(diffs),diffs[:5])
    b.close()

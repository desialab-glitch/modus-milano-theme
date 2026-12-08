"""Full-page computed-style equivalence: served guam-epilogue.css vs transform(served).
usage: eq.py transform_module [widths] [pages-filter]"""
import sys, json, importlib.util, re
from playwright.sync_api import sync_playwright
spec=importlib.util.spec_from_file_location('t',sys.argv[1]); T=importlib.util.module_from_spec(spec); spec.loader.exec_module(T)
WIDTHS=[int(x) for x in (sys.argv[2] if len(sys.argv)>2 else '390,820,1280').split(',')]
FILT=sys.argv[3] if len(sys.argv)>3 else ''
BASE='https://guam2026.myshopify.com'; TID=198084034886
SNAP="""(k)=>{if(k==='A')window.__els=[...document.querySelectorAll('*')];const out=[];for(const e of window.__els){if(!e.isConnected){out.push('X');continue}const c=getComputedStyle(e);let s='';for(let i=0;i<c.length;i++){s+=c[i]+':'+c.getPropertyValue(c[i])+';'}
 for(const ps of ['::before','::after']){const p=getComputedStyle(e,ps);s+=ps+p.content+'|'+p.display+'|'+p.width+'|'+p.backgroundColor+'|'+p.transform+';'}out.push(s)}window['__'+k]=out;return out.length}"""
CMP="""()=>{const A=window.__A,B=window.__B,C=window.__C;let n=0,noisy=0,ex=[];for(let i=0;i<A.length;i++){if(A[i]===B[i])continue;const a=A[i].split(';'),b=B[i].split(';'),c=C[i].split(';');if(a.length!==b.length||a.length!==c.length){noisy++;continue}const d=[];for(let j=0;j<a.length;j++){if(a[j]!==b[j]&&a[j]===c[j])d.push(a[j]+' -> '+b[j])}if(d.length){n++;if(ex.length<4){const e=window.__els[i];ex.push((e.tagName+'.'+(e.className.baseVal??e.className)).slice(0,70)+' '+d.slice(0,3).join(' , '))}}else noisy++}return {n,noisy,ex,total:A.length}}"""
old=None
def run_state(pg,label,new):
    pg.evaluate("t=>{let s=document.getElementById('gx');if(!s){const l=[...document.querySelectorAll('link[rel=stylesheet]')].find(x=>x.href.includes('guam-epilogue'));s=document.createElement('style');s.id='gx';l.after(s);l.remove()}s.textContent=t}",old)
    pg.wait_for_timeout(800)
    pg.evaluate(SNAP,'A')
    pg.evaluate("t=>{document.getElementById('gx').textContent=t}",new); pg.wait_for_timeout(500)
    pg.evaluate(SNAP,'B')
    pg.evaluate("t=>{document.getElementById('gx').textContent=t}",old); pg.wait_for_timeout(500)
    pg.evaluate(SNAP,'C')
    r=pg.evaluate(CMP)
    print(label,json.dumps(r)[:700],flush=True); return r
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox'])
    ctx=b.new_context(viewport={'width':1280,'height':900},reduced_motion='reduce')
    ctx.add_init_script("document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='*,*::before,*::after{animation-play-state:paused!important;transition:none!important}';document.head.appendChild(s)})")
    pg=ctx.new_page()
    def jsclick(sel):
        pg.evaluate("s=>{const e=[...document.querySelectorAll(s)].find(x=>x.offsetParent!==null)||document.querySelector(s);e&&e.click()}",sel)
    def go(path):
        sep='&' if '?' in path else '?'
        pg.goto(BASE+path+sep+'preview_theme_id=%d'%TID,wait_until='load',timeout=90000)
        assert pg.evaluate('Shopify.theme.id')==TID; pg.wait_for_timeout(1200)
    go('/')
    href=pg.evaluate("[...document.querySelectorAll('link[rel=stylesheet]')].find(x=>x.href.includes('guam-epilogue')).href")
    old=pg.evaluate("async h=>await (await fetch(h)).text()",href)
    new=T.transform(old); print('changed chars',sum(1 for a,b2 in zip(old,new) if a!=b2), 'len',len(old),len(new), ':has count', old.count(':has('), '->', new.count(':has('))
    links=pg.evaluate("""()=>{const h=[...document.querySelectorAll('a[href]')].map(a=>new URL(a.href,location.href)).filter(u=>u.host===location.host).map(u=>u.pathname);const pick=re=>h.find(x=>re.test(x));return [pick(/^\\/blogs\\/[^/]+$/),pick(/^\\/blogs\\/[^/]+\\/[^/]+$/),pick(/^\\/pages\\/guida/),pick(/^\\/pages\\/faq/)].filter(Boolean)}""")
    vid=pg.evaluate("async()=>{const r=await fetch('/products/leggings-snellente-girovita.js');const j=await r.json();await fetch('/cart/add.js',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({items:[{id:j.variants[0].id,quantity:1}]})});return j.variants[0].id}")
    pages=['/','/products/leggings-snellente-girovita','/products/tourmaline-crema-liporiducente','/collections/best-seller','/collections/corpo','/cart','/pages/la-storia','/pages/ricerca-e-risultati','/search?q=fango']+links
    pages=[x for x in pages if FILT in x]
    bad=0
    for w in WIDTHS:
        pg.set_viewport_size({'width':w,'height':900})
        for path in pages:
            go(path); r=run_state(pg,f'{w} {path}',new); bad+=r.get('n',1)!=0
            if path=='/':
                jsclick('#cart-icon'); pg.wait_for_timeout(1500); r=run_state(pg,f'{w} / cart-drawer',new); bad+=r.get('n',1)!=0
                go('/'); jsclick('#SearchOpen'); pg.wait_for_timeout(1200); r=run_state(pg,f'{w} / search',new); bad+=r.get('n',1)!=0
                if w<1024:
                    go('/'); jsclick('#mobile-navigation-toggle'); pg.wait_for_timeout(1200); r=run_state(pg,f'{w} / mobile-menu',new); bad+=r.get('n',1)!=0
                    pg.evaluate("()=>{const e=[...document.querySelectorAll('*')].find(x=>[...x.attributes].some(a=>a.name.startsWith('@click')&&a.value.includes(\"setActiveLink('-1'\")));e&&e.click()}"); pg.wait_for_timeout(1200)
                    r=run_state(pg,f'{w} / mobile-submenu',new); bad+=r.get('n',1)!=0
                else:
                    go('/'); n=pg.query_selector('.x-container-header-nav li'); 
                    if n: n.hover(); pg.wait_for_timeout(1200)
                    r=run_state(pg,f'{w} / megamenu-hover',new); bad+=r.get('n',1)!=0
    print('STATES WITH DIFFS:',bad)
    b.close()

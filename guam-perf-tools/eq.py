"""Full-page computed-style equivalence: served guam-epilogue.css vs transform(served).
usage: eq.py transform_module [widths] [pages-filter]"""
import sys, json, importlib.util, re
from playwright.sync_api import sync_playwright
spec=importlib.util.spec_from_file_location('t',sys.argv[1]); T=importlib.util.module_from_spec(spec); spec.loader.exec_module(T)
WIDTHS=[int(x) for x in (sys.argv[2] if len(sys.argv)>2 else '390,820,1280').split(',')]
FILT=sys.argv[3] if len(sys.argv)>3 else ''
BASE='https://guam2026.myshopify.com'; TID=198084034886
SNAP="""()=>{const out=[];const all=document.querySelectorAll('*');for(const e of all){const c=getComputedStyle(e);let s='';for(let i=0;i<c.length;i++){s+=c[i]+':'+c.getPropertyValue(c[i])+';'}
 for(const ps of ['::before','::after']){const p=getComputedStyle(e,ps);s+=ps+p.content+'|'+p.display+'|'+p.width+'|'+p.backgroundColor+'|'+p.transform+';'}out.push(s)}return out}"""
CMP=SNAP.replace('()=>{','(A)=>{')[:-len('return out}')]+"""let n=0,ex=[];if(out.length!==A.length)return {len:[A.length,out.length]};for(let i=0;i<out.length;i++){if(out[i]!==A[i]){n++;if(ex.length<4){const e=all[i];const a=A[i].split(';'),b=out[i].split(';');const d=a.filter((x,j)=>x!==b[j]).slice(0,3).map((x,j)=>x+' -> '+b[a.indexOf(x)]);ex.push((e.tagName+'.'+(e.className.baseVal??e.className)).slice(0,80)+' '+d.join(' , '))}}}return {n,ex,total:out.length}}"""
old=None
def run_state(pg,label,new):
    pg.evaluate("t=>{let s=document.getElementById('gx');if(!s){const l=[...document.querySelectorAll('link[rel=stylesheet]')].find(x=>x.href.includes('guam-epilogue'));s=document.createElement('style');s.id='gx';l.after(s);l.remove()}s.textContent=t}",old)
    pg.wait_for_timeout(600)
    A=pg.evaluate(SNAP)
    pg.evaluate("t=>{document.getElementById('gx').textContent=t}",new); pg.wait_for_timeout(600)
    r=pg.evaluate(CMP,A)
    pg.evaluate("t=>{document.getElementById('gx').textContent=t}",old)
    print(label,json.dumps(r)[:700],flush=True); return r
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox'])
    ctx=b.new_context(viewport={'width':1280,'height':900},reduced_motion='reduce')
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

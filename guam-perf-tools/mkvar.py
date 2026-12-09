import re,sys
from spec import rules, split_top
css=open('live2.css').read()
G={'A_htmlhas':lambda b:b.startswith('html:has('),
 'B_mobilenav':lambda b:'.section-mobile-navigation' in b and ':has(' in b,
 'C_cards':lambda b:':has(' in b and any(k in b for k in ['guam-badge','Esaurito','guam-soldout','card-info','label-template','p.price','add_to_cart_button']),
 'D_subheading':lambda b:'x-subheading' in b and ':has(' in b,
 'E_thumb_grid':lambda b:':has(' in b and any(k in b for k in ['x-thumbnail','.grid:has','splide__slide:has']),
}
def drop(pred):
    out=[];i=0;res=''
    for st,pre,s,e,body in rules(css):
        brs=split_top(pre)
        if not any(':has(' in x and pred(x) for x in brs): continue
        keep=[x for x in brs if not (':has(' in x and pred(x))]
        res+=css[i:s]+((','.join(keep)+'{'+body+'}') if keep else ''); i=e
    return res+css[i:]
for k,f in G.items():
    v=drop(f); open(f'v_{k}.css','w').write(v); print(k,'has',css.count(':has('),'->',v.count(':has('))

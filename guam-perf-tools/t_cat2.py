import re
BADGE=False
R=[ # (old, new, expected count) on served (minified) CSS
 (':has(>.grow>input[id*=discount])','div.flex.border-solid:where(.pt-1.pb-1.pl-1.pr-1.border)',None),
 (':has(>.group-close-btn)>.text-medium.h6',':where(#update-cart) .mb-5:where(.w-full.flex.items-center.justify-between)>.text-medium.h6',3),
 (',:has(>.group-close-btn)~*,:has(>.group-close-btn))',',#CartDrawer,#ProductFilter)',1),
 (':has(>.x-block-product-title)',':where([id^=ProductInfo-])>.gap-x-2\\.5:where(.flex.flex-wrap)',1),
 ('.guam-pdp-chips-wrap :has(>.guam-chip)','.guam-pdp-chips-wrap .guam-pdp-chips>:where(li)',1),
 ('.hero-text *:has(>a.button)','.hero-text div.pointer-events-auto:where(.inline-flex)',1),
 ('.animate_transition_slide__box>div:has(>a.button)','.animate_transition_slide__box>div.pointer-events-auto:where(.inline-flex):not(a)',1),
]
RB=[('.card-product :has(>.guam-badge)','.card-product .guam-badge-host',1),
    ('.x-container-products-bundle :has(>.guam-badge)','.x-container-products-bundle .guam-badge-host',1)]
def transform(css):
    for o,n,c in R+(RB if BADGE else []):
        k=css.count(o); assert k and (c is None or k==c),(o,k); css=css.replace(o,n)
    css,k=re.subn(r',html\.guam-menu-open body:not\(#(?:_#)*_\) \.shopify-section-group-header-group :has\(#x-header-container\)','',css); assert k==1,k
    return css

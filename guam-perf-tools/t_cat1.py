R=[('html:has(#MainContent .guam-page-hero)','html.guam-has-page-hero:not(#_)',4),
   ('html:has(#MainContent :is(.x-section-page,.gg,.guam-page-hero))','html.guam-has-page-content:not(#_)',2)]
def transform(css):
    for o,n,c in R:
        k=css.count(o); assert k==c,(o,k); css=css.replace(o,n)
    return css

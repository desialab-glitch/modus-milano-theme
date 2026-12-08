import sys,re
from spec import *
css=open(sys.argv[1]).read(); pat=sys.argv[2] if len(sys.argv)>2 else ':has('
def short(s): return re.sub(r':not\(#(_#)*_\)',lambda m:':not(#x%d)'%m.group(0).count('#'),s)
for st,pre,s,e,body in rules(css):
    if pat not in pre: continue
    print('@',' '.join(st)[:40],'| body:',body[:90])
    for br in split_top(pre):
        print('   ',spec(br),'HAS' if ':has(' in br else '   ',short(br)[:260])

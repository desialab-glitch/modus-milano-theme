import re
def split_top(s, sep=','):
    out=[];d=0;cur='';q=None
    for ch in s:
        if q:
            cur+=ch
            if ch==q:q=None
            continue
        if ch in '"\'':q=ch;cur+=ch;continue
        if ch in '([':d+=1
        elif ch in ')]':d-=1
        if ch==sep and d==0: out.append(cur);cur=''
        else: cur+=ch
    out.append(cur);return [x.strip() for x in out]
def spec(sel):
    a=b=c=0;i=0;s=sel
    while i<len(s):
        ch=s[i]
        if ch=='#':
            m=re.match(r'#[\w-]+',s[i:]);a+=1;i+=len(m.group(0)) if m else 1;continue
        if ch=='.':
            m=re.match(r'\.(\\.|[\w-])+',s[i:]);b+=1;i+=len(m.group(0));continue
        if ch=='[':
            d=0;j=i
            while True:
                if s[j]=='[':d+=1
                elif s[j]==']':
                    d-=1
                    if d==0:break
                j+=1
            b+=1;i=j+1;continue
        if ch==':':
            m=re.match(r'::?([\w-]+)',s[i:]);name=m.group(1);dbl=s[i+1]==':';i+=len(m.group(0))
            if i<len(s) and s[i]=='(':
                d=0;j=i
                while True:
                    if s[j]=='(':d+=1
                    elif s[j]==')':
                        d-=1
                        if d==0:break
                    j+=1
                inner=s[i+1:j];i=j+1
                if name in('is','not','has','matches'):
                    best=max((spec(x) for x in split_top(inner)),default=(0,0,0));a+=best[0];b+=best[1];c+=best[2]
                elif name=='where':pass
                else: b+=1
                continue
            if dbl or name in('before','after','first-line','first-letter'): c+=1
            else: b+=1
            continue
        if re.match(r'[a-zA-Z]',ch):
            m=re.match(r'[\w-]+',s[i:]);c+=1;i+=len(m.group(0));continue
        if ch=='*':i+=1;continue
        i+=1
    return (a,b,c)
def rules(css):
    """yield (prelude_stack, selector, start, end) for style rules"""
    i=0;stack=[];out=[];start=0;n=len(css)
    while i<n:
        j=css.find('{',i);k=css.find('}',i)
        if j==-1 and k==-1:break
        if k!=-1 and (j==-1 or k<j):
            if stack:stack.pop()
            i=k+1;continue
        pre=css[i:j].strip()
        if pre.startswith('@'):
            stack.append(pre);i=j+1;continue
        e=css.find('}',j)
        out.append((tuple(stack),pre,i,e+1,css[j+1:e]));i=e+1
    return out

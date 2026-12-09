from PIL import Image, ImageChops
import sys
for w in (390,820,1280):
    out=[]
    for a in ('before2','after'):
        A=Image.open(f'shots/before_{w}_home.png').convert('RGB'); B=Image.open(f'shots/{a}_{w}_home.png').convert('RGB')
        if A.size!=B.size: out.append(f'{a}: size {A.size} vs {B.size}'); continue
        d=ImageChops.difference(A,B).convert('L').point(lambda v:255 if v>16 else 0)
        n=sum(1 for v in d.getdata() if v); out.append(f'{a}: {100*n/(A.size[0]*A.size[1]):.3f}%')
    print(w, out)

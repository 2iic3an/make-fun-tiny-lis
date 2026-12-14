import os
from bisect import*
f=os.listdir('/input')[0]
a=map(int,open('/input/'+f).read().split());next(a);o=[]
for n in a:
 t=[]
 for x in[next(a)for _ in range(n)]:
  i=bisect_left(t,x);t[i:i+1]=[x]
 o+=len(t),
open('/output/'+f[:-2]+'out','w').write('\n'.join(map(str,o)))

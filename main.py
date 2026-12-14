from os import scandir
from collections import deque
f,=scandir('/input')
a=open(f).read().split()[1:];z=a.pop
o=open('/output/'+f.name[:-2]+'out','w')
while a:
 r=int(z(0));z(0);w=len(a[0])+1;g='#'*w+'#'.join(map(z,[0]*r))+'#'*w
 q=deque([g.index('E')]);d=[0]*len(g)
 while q:
  p=q.popleft()
  for x in p-1,p+1,p-w,p+w:
   if d[x]<1 and g[x]!='#':d[x]=d[p]+1;q.append(x)
 print(d[g.index('S')]or-1,file=o)

import sys,os
def f(d):
 a=d.split();i=1;r=[]
 for _ in range(int(a[0])):
  R,C=map(int,a[i:i+2]);g=a[i+2:i+2+R];i+=R+2
  s=[(x,y)for x in range(R)for y in range(C)if g[x][y]=='S'][0];v={s};q=[s];n=0;z=-1
  while q:
   if any(g[x][y]=='E'for x,y in q):z=n;break
   q=[p for x,y in q for p in[(x+1,y),(x-1,y),(x,y+1),(x,y-1)]if 0<=p[0]<R and 0<=p[1]<C and g[p[0]][p[1]]!='#'and p not in v and not v.add(p)]
   n+=1
  r+=[str(z)]
 return'\n'.join(r)
if os.path.isdir('/input')and os.listdir('/input'):
 os.makedirs('/output',exist_ok=1)
 for n in os.listdir('/input'):
  if n.endswith('.in'):open('/output/'+n[:-3]+'.out','w').write(f(open('/input/'+n).read()))
else:print(f(sys.stdin.read()))

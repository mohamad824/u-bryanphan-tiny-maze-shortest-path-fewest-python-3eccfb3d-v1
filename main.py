import os
g=os.getenv
i=g('MAKEFUN_INPUT_DIR','/input')
o=g('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(i)[0]
n=open(i+'/'+f).read().split()[::-1].pop
z=''
for _ in range(int(n())):
 r=int(n());w=int(n())+1
 m='#'*w+'#'.join(n()for _ in range(r))+'#'*w
 d={m.index('S'):0};q=[*d]
 for p in q:
  for y in p+1,p-1,p+w,p-w:
   if m[y]!='#'and y not in d:d[y]=d[p]+1;q+=y,
 z+=f"{d.get(m.index('E'),-1)}\n"
open(o+'/'+f[:-2]+'out','w').write(z)

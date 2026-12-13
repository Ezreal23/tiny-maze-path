import os
f,=os.listdir('/input')
P=open('/input/'+f).read().split()[::-1].pop;o=''
for _ in[0]*int(P()):
 R,W=int(P()),int(P())+1;g='#'.join(P()for _ in[0]*R)+'#'*W;F=g.find;q={F('S')};e=F('E');v=q;d=0
 while q and e not in q:q={x for p in q for x in(p-1,p+1,p-W,p+W)if g[x]!='#'and x not in v};v|=q;d+=1
 o+=f'{d*(e in q)or-1}\n'
open('/output/'+f[:-2]+'out','w').write(o)
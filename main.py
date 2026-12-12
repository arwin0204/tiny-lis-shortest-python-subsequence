import os,bisect
f=os.listdir('/input')[0]
i=map(int,open('/input/'+f).read().split())
o=open('/output/'+f[:-2]+'out','w')
for _ in range(next(i)):
 d=[]
 for _ in range(next(i)):
  x=next(i);j=bisect.bisect_left(d,x);d[j:j+1]=[x]
 print(len(d),file=o)

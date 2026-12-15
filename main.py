from bisect import*
import os
n=os.listdir('/input')[0];a=map(int,open('/input/'+n).read().split());o=open('/output/'+n[:-2]+'out','w')
for _ in range(next(a)):
 d=[]
 for x in[next(a)for _ in range(next(a))]:i=bisect_left(d,x);d[i:i+1]=[x]
 print(len(d),file=o)
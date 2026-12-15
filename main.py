from bisect import*
from glob import*
n=glob('/input/*')[0];a=map(int,open(n).read().split());o=open('/output/'+n[7:-2]+'out','w')
for t in[0]*next(a):
 d=[]
 for x in[0]*next(a):x=next(a);i=bisect_left(d,x);d[i:i+1]=[x]
 print(len(d),file=o)

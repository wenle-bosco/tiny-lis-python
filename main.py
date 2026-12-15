import bisect,glob;p,=glob.glob('/input/*');d=map(int,open(p).read().split()[1:]);o=open(f'/output/{p[7:-2]}out','w')
for n in d:
 s=[]
 while n:n-=1;x=next(d);i=bisect.bisect(s,x-1);s[i:i+1]=x,
 print(len(s),file=o)

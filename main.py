import bisect,glob;f,=glob.glob('/input/*');a=map(int,open(f).read().split()[1:]);f=open(f'/output/{f[7:-2]}out','w')
for n in a:
 t=[]
 while n:n-=1;x=next(a);i=bisect.bisect(t,x-1);t[i:i+1]=x,
 print(len(t),file=f)

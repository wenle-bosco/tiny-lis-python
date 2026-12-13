from bisect import*;import glob;f,=glob.glob('/input/*');a=map(int,open(f).read().split());next(a);w=open('/output/'+f[7:-2]+'out','w').write
for n in a:
 t=[]
 for x in map(next,[a]*n):i=bisect_left(t,x);t[i:i+1]=[x]
 w(f'{len(t)}\n')

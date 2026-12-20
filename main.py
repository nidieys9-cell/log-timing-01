import glob,re;p,=glob.glob('/input/*')
a=map(int,re.findall('took=([0-9]{1,30})ms',
open(p).read()))
o=open(f'/out{p[3:-2]}out','w')
o.write(str(sum(a)))
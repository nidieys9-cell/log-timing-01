import glob,re
i,=glob.glob('/input/*')
open(f'/output/{i[7:-2]}out','w').write(str(sum(map(int,re.findall("took=(\d{1,30})ms",open(i).read())))))
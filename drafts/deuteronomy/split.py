# split.py REPORT KIND : splits "# NN" sections into NN.KIND.md
import re,sys
s=open(sys.argv[1],encoding='utf8').read(); b=re.split(r'^\s*# (\d\d)\s*$',s,flags=re.M)
for n,t in zip(b[1::2],b[2::2]): open(f"{n}.{sys.argv[2]}.md",'w',encoding='utf8').write(t); print(n,len(t))

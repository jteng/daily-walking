import re,glob,sys,os
pats=sys.argv[1:]
W='/tmp/claude-0/-home-user-daily-walking/38093b44-4b56-5411-91f8-c4acda45b760/scratchpad/deuteronomy/'
fs=glob.glob('/home/user/daily-walking/plans/books/*/[0-9]*.md')+glob.glob(W+'0[0-8].md')
for p in pats:
  print('==',p)
  for f in sorted(fs):
    t=open(f).read(); z=t.split('::en')[0]; i=z.rfind('## 默想'); m=z[i:]
    for x in re.finditer(p,m):
      if f[-5:-3]!='09' or 'deut' not in f: print(f[-22:],m[max(0,x.start()-25):x.end()+25].replace('\n','|'))

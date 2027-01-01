import re
t=open('09.v2.md',encoding='utf8').read();o=t;out=[];n=0;spans=[]
L=open('09.zhwork.txt',encoding='utf8').read().split('\n');p=None
for l in L:
    if not l: continue
    if re.match(r'(should-fix|consider)\|',l):
        n+=1;a=l.split('|');out.append(f'\n### {n}. {a[0]}: {a[1]}\n{a[2]}')
    else:
        k,s=l[0],l[1:].strip()
        if k in 'ze':
            p=s
            if o.count(s)!=1: print('COUNT',n,o.count(s),s)
            i=o.find(s);spans.append((i,i+len(s),n))
        else:
            t=t.replace(p,s)
        lang='zh' if k in 'zZ' else 'en'
        out.append(f"- {lang} {'old' if k in 'ze' else 'new'}: `{s}`")
spans.sort()
for a,b in zip(spans,spans[1:]):
    if a[1]>b[0]: print('OVER',a,b)
open('09.zhtest.md','w',encoding='utf8').write(t)
open('09.zhout.txt','w',encoding='utf8').write('\n'.join(out))

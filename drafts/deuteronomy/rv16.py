import re,sys
B={}
for l,f in(('zh','ChineseSimplifiedBible.xml'),('en','EnglishESVBible.xml')):
    b=c=None
    t=open('/home/user/daily-walking/'+f,encoding='utf8').read()
    for m in re.finditer(r'<book number="(\d+)"|<chapter number="(\d+)"|<verse number="(\d+)"[^>]*>(.*?)</verse>',t,re.S):
        if m[1]:b=int(m[1])
        elif m[2]:c=int(m[2])
        else:B[l,b,c,int(m[3])]=m[4]
for a in sys.argv[1:]:
    b,c,v=a.split(':');r=v.split('-')
    for x in range(int(r[0]),int(r[-1])+1):
        print(b,c,x,B.get(('zh',int(b),int(c),x)),'|',B.get(('en',int(b),int(c),x)))

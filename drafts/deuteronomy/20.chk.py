import sys,re,subprocess
sys.path.insert(0,'/home/user/daily-walking/scripts'); sys.path.insert(0,'/home/user/daily-walking')
from verse_refs import add_book_to_refs as f
t=open('/tmp/claude-0/-home-user-daily-walking/38093b44-4b56-5411-91f8-c4acda45b760/scratchpad/deuteronomy/20.md').read()
z,e=t.split('::en')
for s,b,l in((z,'申命记','zh'),(e,'Deuteronomy','en')):
    for line in s.split('\n'):
        o=f(line,b,l)
        if o!=line: print(re.findall(r'[^\s（(，、；;,]{0,6} ?\d+:\d+[-–、,\d ]*',o))

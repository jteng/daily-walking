import sys
sys.path.insert(0,'/home/user/daily-walking/scripts')
from verse_refs import add_book_to_refs as a
t=open(sys.argv[1]).read().split('::en')[0]
import re
for l in t.split('\n'):
    o=a(l,'申命记','zh')
    if '11:17' in l or '11:23' in l or '11:22' in l or '5:19' in l: print(o,'\n')

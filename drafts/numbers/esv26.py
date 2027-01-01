import re,subprocess
t=open('26.md').read().split('::en')[1]
q=set(re.findall(r'"([^"]{12,})"',t))
v="4:1:2 4:14:29 1:46:12 6:14:1 5:2:14 20:16:33 3:25:23 4:33:54 40:1:5 58:3:17 46:15:20 43:6:39 43:6:40 58:4:8 51:1:12 51:1:14 48:3:29 46:10:5 46:10:12 58:3:12 19:22:15 19:22:22 19:22:30 19:22:31".split()+["4:26:%d"%i for i in range(1,66)]
o=subprocess.run(["python3","scripts/bible_lookup.py"]+v,cwd="/home/user/daily-walking",capture_output=True,text=True).stdout
for x in q:
    if x.rstrip('.,') not in o: print("?",x)

import re,subprocess
t=open('34.md',encoding='utf8').read(); z,e=t.split('::en')
v="1:15:18 11:4:21 6:13:1 7:3:3 11:8:65 6:21:43 6:21:45 5:2:5 5:2:9 5:19:14 23:5:8 44:17:26 44:17:27 20:23:11 6:19:49 6:19:51 58:11:16 26:47:22 49:2:12 49:2:13 49:2:14 58:13:12 19:16:5 19:16:6 19:16:11 44:2:31 18:14:5 50:4:11 44:1:8 23:40:12 4:13:2".split()+["4:34:%d"%i for i in range(1,30)]
o=subprocess.run(["python3","scripts/bible_lookup.py"]+v,cwd="/home/user/daily-walking",capture_output=True,text=True).stdout
for n,x in [(n,x) for n,x in enumerate(re.findall(r'"([^"]+)"',e))]:
    if x.rstrip('.,') not in o: print("EN?",x)
for x in re.findall(r'「([^」]+)」',z):
    if x.rstrip('。，') not in o: print("ZH?",x)

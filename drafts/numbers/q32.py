import re,subprocess,json
t=open("32.md",encoding="utf8").read().split("::en")[1]
import xml.etree.ElementTree as ET
raw=open("/home/user/daily-walking/EnglishESVBible.xml",encoding="utf8").read(); n=lambda s:re.sub(r"[^a-z ]","",re.sub(r"\s+"," ",re.sub("<[^>]+>"," ",s)).lower()); n2=lambda s:re.sub(r"\s+"," ",n(s)).strip()
R=n2(raw)
for q in re.findall(r'"([^"]+)"',t):
    if n2(q) not in R: print("not ESV:",q)

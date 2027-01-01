import xml.etree.ElementTree as ET,re
N="{http://www.bibletechnologies.net/2003/OSIS/namespace}"
r=ET.parse("heb/Num.xml").getroot()
d=e=0
for v in r.iter(N+"verse"):
    i=v.get("osisID") or ""
    if i.startswith("Num.33."):
        k=int(i.split(".")[2]); 
        if 5<=k<=49:
            L=[re.findall(r"\d+",w.get("lemma") or "") for w in v.iter(N+"w")]
            a=sum("5265" in x for x in L); b=sum("2583" in x for x in L); d+=a;e+=b
            print(k,"depart",a,"camp",b)
print(d,e)

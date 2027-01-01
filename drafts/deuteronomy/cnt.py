import sys,re,xml.etree.ElementTree as ET
N="{http://www.bibletechnologies.net/2003/OSIS/namespace}"
for b in ("Gen","Exod","Lev","Num","Deut"):
    r=ET.parse(f"heb/{b}.xml").getroot(); o={}
    for v in r.iter(N+"verse"):
        if not v.get("osisID"): continue
        for w in v.iter(N+"w"):
            for n in re.findall(r"\d+",w.get("lemma") or ""):
                if n in sys.argv[1:]: o.setdefault(n,[]).append(v.get("osisID").split(".",1)[1].replace(".",":"))
    for n in sys.argv[1:]: print(b,n,len(o.get(n,[])),",".join(dict.fromkeys(o.get(n,[])))[:330])

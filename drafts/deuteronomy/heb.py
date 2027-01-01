"""heb.py 43:9 [44:32 ...]: Hebrew words of Deuteronomy verses with Strong's numbers; heb.py -s NUMBER: verses that use it"""
import sys,xml.etree.ElementTree as ET,os
N="{http://www.bibletechnologies.net/2003/OSIS/namespace}"
r=ET.parse(os.path.join(os.path.dirname(os.path.abspath(__file__)),"heb/Deut.xml")).getroot()
V={v.get("osisID")[5:].replace(".",":"):[(w.text or "",w.get("lemma"),w.get("morph")) for w in v.iter(N+"w")] for v in r.iter(N+"verse") if v.get("osisID")}
a=sys.argv[1:]
if a[0]=="-s":
    import re
    for n in a[1:]: print(n,[k for k,ws in V.items() for w in ws if n in re.findall(r"\d+",w[1] or "")])
else:
    for x in a: print(x," | ".join("%s %s %s"%w for w in V[x]))

P={'11':[("夜里四更天，也在里面。","夜里也在里面。"),("That includes the fourth watch of the night.","That includes the nights."),("But in the fourth watch he went out to them himself","But in the fourth watch of the night he went out to them himself"),("Israel did not do what follows these ifs, and neither have we.","Israel did not do this, and neither have we.")],
'12':[("主耶稣站在殿里说：","主耶稣在殿里说："),("The Lord Jesus stood in the temple and said, ","In the temple the Lord Jesus said, "),("可是神没有站在远处，等我自己找到路。","可是神没有在远处等我自己找到路。"),("But God did not stand far off until I found the way for myself.","But God did not wait far off until I found the way for myself.")]}
for k,v in P.items():
  s=open(k+'.v3.md').read()
  for o,n in v: print(k,s.count(o),len(n.encode())-len(o.encode()),o[:20])

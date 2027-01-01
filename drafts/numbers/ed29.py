t=open('29.md').read()
R=[('心里发沉：可不是吗，果然是越来越少的。','心里发沉：果然是越来越少的。'),
('一天将近三十只牲畜，','连早晚的羊羔算在内，一天少则二十六只，多则三十二只，'),
('Nearly thirty animals a day had to be','Counting the daily lambs, between twenty-six and thirty-two animals had to be'),
('carried up to the altar, and the next day it began again','carried up to the altar each day, and the next day it began again'),
('we are told ten times that something is "besides the regular burnt offering".','we are told ten times that these things are offered besides the regular burnt offering.'),
('「按数照例」这几个字，就是从这一章来的说法。','「按数照例」这几个字，原文和这一章反复说的那句几乎一样。'),
('In Isaiah\'s time some people fasted, and on the same day would "oppress all your workers" (Isa 58:3). God did not want a fast like that.','In Isaiah\'s time there were people who fasted, and God said to them, "in the day of your fast you seek your own pleasure, and oppress all your workers" (Isa 58:3). He did not want a fast like that.'),
]
for a,b in R:
    assert t.count(a)==1,a; t=t.replace(a,b)
open('29.md','w').write(t); open('29.draft1.md','w').write(t)

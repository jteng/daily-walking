p="32.md";t=open(p,encoding="utf8").read()
R=[("「增添罪人的数目」，直译是「一窝罪人」，这个词旧约里只在这里用过。","「增添……数目」这个词，旧约里只在这里用过，也可以译作「一窝」，就是一代罪人又生出一代罪人来。"),
("再后来，他们是先被亚述人掳去的（代上5:26）。","再后来，最早被亚述人掳去的人里，就有他们（代上5:26）。"),
("他往十字架去的时候，真的没有一个人陪他到底。有人坐在那里看守他，有人站着看热闹。他一个人担当了","他上十字架的时候，门徒多半逃散了；站在旁边流泪的人，也帮不了他；底下还有人坐着，看守他。他一个人担当了"),
("他得胜回来，还叫他们弟兄。","他得胜回来，还叫他们弟兄。如今他也这样叫我。"),
('The word for "brood" is found nowhere else in the Old Testament.','The word for "brood" is found nowhere else in the Old Testament. One generation of sinners, he says, has produced another.'),
("When he went to the cross there was truly no one who went with him to the end. Some sat there and kept watch over him, and some stood and stared. Alone he bore","When he was nailed to the cross most of his disciples had scattered. Those who stood near and wept could do nothing to help him. And there were others who sat down there, and kept watch over him. Alone he bore"),
("and he still called them brothers.\n","and he still called them brothers. He calls me that too.\n")]
for a,b in R:
    assert t.count(a)==1,a; t=t.replace(a,b)
open(p,"w",encoding="utf8").write(t)

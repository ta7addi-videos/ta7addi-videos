# -*- coding: utf-8 -*-
# يختار فيديو اليوم حسب التاريخ (بلا حفظ حالة). يوم 0 = 2027-01-01 (Short_02).
import json, os, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
START = datetime.date(2026, 12, 31)            # Short_02 ليوم 0 (أُرسل يدويا)، Short_03 ليوم 1، ...
TZ = datetime.timezone(datetime.timedelta(hours=3))   # إسطنبول

posts = json.load(open(os.path.join(HERE, "posts.json"), encoding="utf-8"))
today = datetime.datetime.now(TZ).date()
idx = (today - START).days

if idx < 0 or idx >= len(posts):
    print("DONE")
else:
    p = posts[idx]
    f = os.path.join(HERE, p["file"])
    print("INDEX=%d/%d" % (idx + 1, len(posts)))
    print("FILE=%s" % f)
    print("EXISTS=%s" % os.path.exists(f))
    print("---TEXT---")
    print(p["text"])

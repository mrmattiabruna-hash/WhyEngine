import sys, json
from whyengine import ideas, scripts
c = sys.argv[1:] or ["queue"]
if c[0]=="seed": ideas.seed()
if c[0] in ("seed","queue"):
    for i in ideas.queue(): print(f'{i["score"]:5} [{i["series"]}] {i["hook_line"]}')
if c[0]=="lint":
    sp,e,d = scripts.load(c[1]); print(d,"s", e or "OK")

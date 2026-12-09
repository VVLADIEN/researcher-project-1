import json,re
m=json.load(open("corpus/manifest.json",encoding="utf-8"))
by={p["url"].lower():p for p in m["papers"]}; n=lambda s:re.sub(r"\s+"," ",s)
allf=[];bad=0
for w in sorted(m["partition"]):
    d=json.load(open(f"workers/{w}_findings.json",encoding="utf-8"))
    for f in d["findings"]:
        p=by[f["paper_url"].lower()]; assert p["key"] in m["partition"][w]; f["paper_title"]=p["title"]
        t=n(open(f"corpus/{p['key']}.txt",encoding="utf-8").read())
        for q in f["quotes"]:
            if n(q["text"]) not in t: bad+=1; print("NOT VERBATIM",p["key"],q["text"][:90])
        allf.append(dict(f,worker_id=w,evidence=p["evidence"]))
json.dump({"findings":allf},open("findings.json","w",encoding="utf-8"),ensure_ascii=False,indent=2)
print(len(allf),"papers; bad quotes:",bad)

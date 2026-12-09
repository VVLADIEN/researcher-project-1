import json,random,re,os
inp=json.load(open("input.json",encoding="utf-8")); ps=inp["papers"]
keys=["orazem2006","hirschorn2010","boukamp1995","orazem2013","lasia2022","brug1984"]
os.makedirs("corpus",exist_ok=True); os.makedirs("workers",exist_ok=True)
lig=lambda s:s.replace("ﬁ","fi").replace("ﬂ","fl").replace("ﬀ","ff").replace("͘","")
def hal(k): return json.load(open(f"sources/{k}/hal.json",encoding="utf-8"))["response"]["docs"][0]["abstract_s"][0]
bk=json.load(open("sources/boukamp1995/core.json",encoding="utf-8"))["results"][0]["abstract"]
texts={"orazem2006":open("sources/orazem2006/p.txt",encoding="utf-8",errors="replace").read(),
"brug1984":open("sources/brug1984/p.txt",encoding="utf-8",errors="replace").read(),
"hirschorn2010":hal("hirschorn2010"),"orazem2013":hal("orazem2013"),"boukamp1995":bk,
"lasia2022":re.search(r"The constant phase element \(CPE\).*?discussed\.",open("sources/lasia2022/pubmed.txt",encoding="utf-8").read(),re.S).group(0)}
man=[]
for p,k in zip(ps,keys):
    ev="full_text" if k in("orazem2006","brug1984") else "abstract_only"
    open(f"corpus/{k}.txt","w",encoding="utf-8").write(lig(texts[k]))
    man.append(dict(key=k,title=p["title"],url=p["url"],authors=p["authors"],year=p["year"],evidence=ev))
n=min(4,len(ps)); o=list(range(len(ps))); random.Random(int(inp["query_hash"][:8],16)).shuffle(o)
part={f"w{i+1:02d}":[keys[j] for j in o[i::n]] for i in range(n)}
json.dump(dict(papers=man,partition=part),open("corpus/manifest.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(part)

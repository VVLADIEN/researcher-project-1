import json,datetime
rd=lambda p:json.load(open(p,encoding="utf-8"))
t=open("related_work.md",encoding="utf-8").read()
t=t.replace("constant relative noise this is the geometric mean","constant relative noise the pivot is the geometric mean")
open("related_work.md","w",encoding="utf-8",newline="\n").write(t)
inp=rd("input.json");man=rd("corpus/manifest.json");F={f["paper_title"]:f for f in rd("findings.json")["findings"]}
M={p["key"]:p for p in man["papers"]};sim=rd("similarity.json");crit=rd("rw_critique.json")
CL=[dict(key="distribution-based-capacitance",label="Capacitance from a time-constant distribution",
 description="These papers interpret Q and α through an assumed physical distribution of properties, along the surface or through a film. The choice of distribution determines the result, and Q itself is not treated as a capacitance.",
 similarity_basis="A distribution model links Q and α (and, where the formula requires them, resistances) to a physical quantity such as capacitance or film thickness.",ks=["hirschorn2010","orazem2013","brug1984"]),
dict(key="graphical-extraction",label="Graphical extraction of α and Q_eff",
 description="α is read from a slope and Q_eff is then calculated from the imaginary impedance, before any circuit is fitted. Conversion to a capacitance is left to a separate distribution model.",
 similarity_basis="Sequential, model-light estimation of CPE parameters from the imaginary impedance (single paper).",ks=["orazem2006"]),
dict(key="data-validation",label="Kronig–Kramers validation of the data",
 description="The measured spectrum is tested for consistency. This does not interpret the CPE or resolve the Q–α correlation, but inconsistent data make any fitted parameters unreliable.",
 similarity_basis="Linear fit with predetermined relaxation times, judged by residuals (single paper).",ks=["boukamp1995"]),
dict(key="cpe-origin",label="Origin of the CPE",
 description="A Viewpoint on the theory, properties and origin of the CPE. Only a short abstract without conclusions was accessible, so this paper is placed by its stated scope.",
 similarity_basis="Discussion of the CPE's origin; no method is visible in the abstract (single paper).",ks=["lasia2022"])]
TL={"hirschorn2010":"Matches each of two effective-capacitance formulas to a surface or a normal time-constant distribution.",
"orazem2013":"Compares four interpretations of CPE parameters with independent measurements and favours the power-law model for normal distributions.",
"brug1984":"Derives a double-layer capacitance from Q, α and the resistances for a surface distribution, and shows that errors in R_Ω and α compensate.",
"orazem2006":"Reads α from the slope of log|Z_j| and then calculates Q_eff from Z_j, without needing the ohmic resistance.",
"boukamp1995":"Tests impedance data for Kronig–Kramers compliance with a linear fit that needs no starting values.",
"lasia2022":"Reviews the theory, properties and origin of the CPE; the abstract gives no method."}
A={"hirschorn2010":({"distribution-based-capacitance":.9},"Two similar votes with Brug et al., mean confidence 0.80."),
"orazem2013":({"distribution-based-capacitance":.75},"Two similar votes with Brug et al., mean confidence 0.53. The link to Hirschorn et al. was not voted on (same worker); the orchestrator made it from the abstract, which uses the power-law model of Hirschorn et al."),
"brug1984":({"distribution-based-capacitance":.9},"Linked to both other papers of the cluster by similar votes from two workers."),
"orazem2006":({"graphical-extraction":.9,"distribution-based-capacitance":.35,"data-validation":.3},"No similar votes. Secondary links set by the orchestrator: it defers conversion to Brug et al. and uses a Kramers–Kronig check."),
"boukamp1995":({"data-validation":.95},"Judged dissimilar to all other papers, mean confidence 0.70–0.90."),
"lasia2022":({"cpe-origin":.6},"No similar votes; low certainty because the abstract is uninformative.")}
EV={"full_text":"full text","abstract_only":"abstract only"}
def pobj(k,ck):
    p=M[k];f=F[p["title"]];s,r=A[k]
    return dict(title=p["title"],url=p["url"],authors=p["authors"],year=p["year"],evidence=p["evidence"],tldr=TL[k],solution_summary=f["solution_summary"],query_answer=f["answer"],quotes=f["quotes"],cluster_key=ck,primary_cluster_key=ck,cluster_keys=list(s),membership_scores=s,rationale=r)
now=datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
papers=[];clusters=[]
for c in CL:
    ps=[pobj(k,c["key"]) for k in c["ks"]];papers+=ps
    clusters.append({**{k:v for k,v in c.items() if k!="ks"},"paper_titles":[p["title"] for p in ps],"papers":ps})
o=[f"# {inp['question']}","",f"- Query hash: `{inp['query_hash']}`",f"- Run: `{inp['run_id']}`",f"- Date: {now}","- Workers: 4",f"- Papers: {len(papers)} (2 full texts, 4 abstracts only)",f"- RW critic score: {crit['final_score']}/100 (round 2, pass); minor edits made afterwards were not re-scored","",
"> **Limits of the evidence.** Full texts were accessible only for Brug et al. (1984) and Orazem et al. (2006). The other four papers were read as abstracts, because their full texts were closed or the repositories refused automated download. No accessible text explains the Q–α correlation directly. That explanation, the numerical example and the covariance-based advice are our own and are labelled as such; the calculation is in `tools/q_alpha_check.py`, with output in `q_alpha_check.txt`.","","## Clusters",""]
for c in clusters:
    o+=[f"### {c['label']}","",c["description"],""]
    for p in c["papers"]:
        o+=[f"#### {p['title']}",f"{p['year']} · {p['authors']} · {p['url']} · {EV[p['evidence']]}","",f"**TLDR.** {p['tldr']}","",f"**Ответ на вопрос.** {p['query_answer']}","","**Цитаты.**",""]
        for q in p["quotes"]: o+=[f"> {q['text']}",">",f"> — {q['why']}",""]
lab={c["key"]:c["label"] for c in clusters}
o+=["## Paper assignments","","| Paper | Primary cluster | Other options | Basis |","|---|---|---|---|"]
for p in papers:
    oth="; ".join(f"{lab[k]} ({v})" for k,v in p["membership_scores"].items() if k!=p["cluster_key"]) or "none"
    o.append(f"| {p['title']} | {lab[p['cluster_key']]} ({p['membership_scores'][p['cluster_key']]}) | {oth} | {p['rationale']} |")
o+=["","Membership scores are the orchestrator's judgement, not a computed statistic.","","## Related Work","",t.strip(),"","## Similarity evidence","","| Paper A | Paper B | Similar votes | Dissimilar votes | Mean confidence |","|---|---|---|---|---|"]
for e in sim["edges"]:
    if e["similar_votes"] or e["mean_confidence"]>=.8: o.append(f"| {e['a']} | {e['b']} | {e['similar_votes']} | {e['dissimilar_votes']} | {e['mean_confidence']:.2f} |")
o+=["","The table shows all pairs with a similar vote and dissimilar pairs with mean confidence of at least 0.80; the rest are in `similarity.json`. Two pairs received no vote because one worker read both papers: Hirschorn et al. with Orazem et al. (2013), and Orazem et al. (2006) with Brug et al.","","## RW critique","","Round 1 scored 78/100 and did not pass. The critic found that the advice on comparing |Y_CPE| was wrong away from the pivot frequency, and that the covariance example showed only the favourable case. Round 2, by a new critic, scored 87/100 and passed. Its six minor comments were then applied without another scoring round.",""]
open("report.md","w",encoding="utf-8",newline="\n").write("\n".join(o))
json.dump(dict(run_id=inp["run_id"],query_hash=inp["query_hash"],question=inp["question"],created_at=inp["created_at"],completed_at=now,status="completed",count=len(papers),n_workers=4,cluster_backend="multi_agent",partition=man["partition"],clusters=clusters,papers=papers,
 paper_assignments=[dict(paper_title=p["title"],**{k:p[k] for k in("primary_cluster_key","cluster_keys","membership_scores","rationale")}) for p in papers],
 related_work_markdown=t,rw_critic=dict(score=crit["final_score"],**{"pass":True},rounds=2),report_markdown="report.md"),open("index.json","w",encoding="utf-8"),ensure_ascii=False,indent=2)
assert {p["title"] for p in papers}=={p["title"] for p in inp["papers"]}

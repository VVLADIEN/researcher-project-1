Use the skill `literature-cluster-orchestrator` (.cursor/skills/literature-cluster-orchestrator/SKILL.md).

Run the full multi-agent protocol (partition → worker findings → cross-judgments → orchestrator clusters + Related Work) for this staged literature job.

## Research question
What approaches exist for interpreting CPE parameters and estimating effective capacitance? Why are the parameters Q and α strongly correlated during fitting, and how can this be taken into account when assessing the reliability of equivalent circuit parameters?

## Staged inputs (already selected by the user)
- Papers JSON: `C:\Users\vvL89\Documents\tree\researcher-project-1\koi-structure\literature\65194eb50e9fc5eb_20261208T234355\input.json`
- Output directory: `C:\Users\vvL89\Documents\tree\researcher-project-1\koi-structure\literature\65194eb50e9fc5eb_20261208T234355/`
- run_id: `65194eb50e9fc5eb_20261208T234355`
- query_hash: `65194eb50e9fc5eb` (question fingerprint only — not the directory name)

## Selected papers (6)
1. Enhanced Graphical Representation of Electrochemical Impedance Data
   2006 · Mark E. Orazem, Nadine Pébère, Bernard Tribollet
   https://doi.org/10.1149/1.2168377
2. Determination of effective capacitance and film thickness from constant-phase-element parameters
   2010 · Bryan Hirschorn, Mark E. Orazem, Bernard Tribollet, Vincent Vivier, Isabelle Frateur, Marco Musiani
   https://doi.org/10.1016/j.electacta.2009.10.065
3. A Linear Kronig‐Kramers Transform Test for Immittance Data Validation
   1995 · Bernard A. Boukamp
   https://doi.org/10.1149/1.2044210
4. Dielectric Properties of Materials Showing Constant-Phase-Element (CPE) Impedance Response
   2013 · Mark E. Orazem, Isabelle Frateur, Bernard Tribollet, Vincent Vivier, Sabrina Marcelin, Nadine Pébère, Annette L. Bunge, Erick A. White, Douglas P. Riemer, Marco Musiani
   https://doi.org/10.1149/2.033306jes
5. The Origin of the Constant Phase Element
   2022 · Andrzej Lasia
   https://doi.org/10.1021/acs.jpclett.1c03782
6. The analysis of electrode impedances complicated by the presence of a constant phase element
   1984 · G.J. Brug, A.L.G. Van Den Eeden, M. Sluyters-Rehbach, J.H. Sluyters
   https://doi.org/10.1016/S0022-0728(84)80324-1

## Required outputs (write under the output directory)
Follow the skill storage contract exactly:
- `input.json` is already written — read papers + abstracts from it (fetch PDF/HTML text when useful)
- `workers/wXX_findings.json`, `workers/wXX_judgments.json`
- `findings.json`, `similarity.json`
- `related_work.draft.md`, then critic→revise → `related_work.md`, `rw_critique.json`, `report.md`
- In `report.md` / cluster UI: each paper under a cluster must show **TLDR**, **answer to the question**, and **quotes** (from findings)
- `index.json` (machine-readable manifest for the UI; include both `run_id` and `query_hash`)
- Upsert this run into `../index.json` keyed by **`run_id` only** (never replace other history rows that share the same question / query_hash)

Do not invent paper titles. Every selected paper must land in a primary cluster.
Related Work must be continuous survey prose with contrast across groups
(`[1, 2, 3]` vs `[4, 5]`), never one paragraph/heading per cluster.
After the draft Related Work, run the RW Critic (does it answer the research question?)
and revise from the comments (up to 2 rounds) before finalizing `report.md`.
When finished, leave `report.md` ready for the Literature page to poll and render.

# What approaches exist for interpreting CPE parameters and estimating effective capacitance? Why are the parameters Q and α strongly correlated during fitting, and how can this be taken into account when assessing the reliability of equivalent circuit parameters?

- Query hash: `65194eb50e9fc5eb`
- Run: `65194eb50e9fc5eb_20261208T234355`
- Date: 2026-12-08T23:59:48Z
- Workers: 4
- Papers: 6 (2 full texts, 4 abstracts only)
- RW critic score: 87/100 (round 2, pass); minor edits made afterwards were not re-scored

> **Limits of the evidence.** Full texts were accessible only for Brug et al. (1984) and Orazem et al. (2006). The other four papers were read as abstracts, because their full texts were closed or the repositories refused automated download. No accessible text explains the Q–α correlation directly. That explanation, the numerical example and the covariance-based advice are our own and are labelled as such; the calculation is in `tools/q_alpha_check.py`, with output in `q_alpha_check.txt`.

## Clusters

### Capacitance from a time-constant distribution

These papers interpret Q and α through an assumed physical distribution of properties, along the surface or through a film. The choice of distribution determines the result, and Q itself is not treated as a capacitance.

#### Determination of effective capacitance and film thickness from constant-phase-element parameters
2010 · Bryan Hirschorn, Mark E. Orazem, Bernard Tribollet, Vincent Vivier, Isabelle Frateur, Marco Musiani · https://doi.org/10.1016/j.electacta.2009.10.065 · abstract only

**TLDR.** Matches each of two effective-capacitance formulas to a surface or a normal time-constant distribution.

**Ответ на вопрос.** The abstract associates two literature formulas for estimating effective capacitance from CPE parameters with either surface or normal time-constant distributions, so the formula must match the distribution type. For a normal distribution, the effective capacitance yields correct film thickness when local resistivity does not vary significantly, but considerable variation over the film thickness may lead to underprediction because the experimental frequency range may hide part of the film's capacitance contribution. The provided text (abstract only) does not give the formulas themselves, explain why Q and α are correlated during fitting, or say how to account for that correlation when assessing the reliability of equivalent circuit parameters.

**Цитаты.**

> Two different mathematical formulas for estimating effective capacitance from Constant-Phase-Element (CPE) parameters, taken from the literature, are associated unambiguously with either surface or normal time-constant distributions.
>
> — Identifies the two approaches to estimating effective capacitance and the distribution types that distinguish them.

> Application to different systems are used to illustrate the importance of using the correct formula that corresponds to a given type of distribution.
>
> — Supports the requirement to match the formula to the distribution type.

> Experiments and simulations are used to show that the effective capacitance obtained for a normal distribution yields correct values for the film thickness under conditions where the local resistivity does not vary significantly.
>
> — States the condition under which the normal-distribution estimate gives correct film thickness, and the type of evidence used.

> When the local resistivity varies considerably over the thickness of a film, the experimental frequency range may preclude observation of the capacitance contribution of a portion of the film, resulting in under prediction of the film thickness.
>
> — Describes a limitation and the direction of the film-thickness error; it concerns physical interpretation, not parameter correlation.

#### Dielectric Properties of Materials Showing Constant-Phase-Element (CPE) Impedance Response
2013 · Mark E. Orazem, Isabelle Frateur, Bernard Tribollet, Vincent Vivier, Sabrina Marcelin, Nadine Pébère, Annette L. Bunge, Erick A. White, Douglas P. Riemer, Marco Musiani · https://doi.org/10.1149/2.033306jes · abstract only

**TLDR.** Compares four interpretations of CPE parameters with independent measurements and favours the power-law model for normal distributions.

**Ответ на вопрос.** The abstract reports comparing four approaches to interpreting CPE parameters (for human skin and two metal oxides) against independent measurements; the power-law model was the most reliable for systems with a normal distribution of properties. It warns that Q is not an accurate capacitance value, even when α is greater than 0.9. The provided text (abstract only) does not name the other three approaches, give any formulas, explain why Q and α are correlated during fitting, or say how to account for that correlation when assessing the reliability of equivalent circuit parameters.

**Цитаты.**

> Four approaches were used to interpret CPE parameters associated with the impedance response of human skin and two metal oxides in terms of characteristic frequencies and film thickness.
>
> — Shows that several interpretation approaches exist, and identifies the systems studied and the quantities derived.

> The values obtained with each approach were compared against independent measurements.
>
> — Shows that the approaches were assessed by external comparison; this concerns the interpretation of CPE parameters, not the statistics of the fit.

> The power-law model developed recently by Hirschorn et al.1,2 provided the most reliable interpretation for systems with a normal distribution of properties.
>
> — Identifies the best-performing approach and limits that conclusion to normal distributions.

> Readers are cautioned that the CPE parameter Q does not provide an accurate value for capacitance, even when the CPE exponent α is greater than 0.9.
>
> — Directly supports the warning against reading Q as capacitance, even at α above 0.9.

#### The analysis of electrode impedances complicated by the presence of a constant phase element
1984 · G.J. Brug, A.L.G. Van Den Eeden, M. Sluyters-Rehbach, J.H. Sluyters · https://doi.org/10.1016/S0022-0728(84)80324-1 · full text

**TLDR.** Derives a double-layer capacitance from Q, α and the resistances for a surface distribution, and shows that errors in R_Ω and α compensate.

**Ответ на вопрос.** The paper contrasts two interpretations of the CPE: a surface distribution of double-layer capacity, for which a capacitance C0 can be calculated from Q, α and the resistances, and an intrinsic double-layer property, for which Q does not depend on the solution resistance. The text does not state a Q-α correlation during fitting; the compensation it describes is between the ohmic resistance RΩ and α, where a misestimated RΩ almost inevitably leads to an erroneous α. It recommends determining RΩ and α independently where possible, readjusting them iteratively, and checking the internal consistency of the results.

**Цитаты.**

> In this concept there would be no reason for the solution resistance to influence the CPE and consequently the parameter Q in eqns. (1)-(3) is a property of the electrical double-layer only
>
> — States the intrinsic double-layer interpretation, in which Q is independent of RΩ, in contrast to the distribution model of Eq. 5.

> it clearly shows in conjunction with eqns. (15) and (20) that the CPE is coupled not only to the solution resistance but also to the charge-transfer resistance
>
> — Basis of the Brug capacitance relation with a faradaic process: under surface heterogeneity, converting Q to C0 requires both resistances. This is a physical-model coupling, not a fitting correlation.

> will be found to depend on the applied frequency, and are therefore of limited significance.
>
> — Criticizes 'double-layer capacities' taken as Y''/ω at some frequency; the authors prefer C0 if the distribution model is adopted.

> most inevitably a also will be adjusted to an erroneous value in order to obtain a reasonable frequency dependence of
>
> — Key statement on compensating errors: the sentence opens with 'after a misestimation of' the ohmic resistance. The pair is RΩ-α, not Q-α. The 'a' is the OCR rendering of α.

> this kind of "compensating" adjustment helps us to find a reliable value for
>
> — The authors add that the charge-transfer term (Rct^-1, OCR-damaged after this excerpt) can still be reliable as a starting value for further fitting and readjustment, even when RΩ and α are individually wrong.

> it will be favourable if a is known from independent measurements, e.g. outside the faradaic region, or performed in the absence of the electroactive species.
>
> — Practical way to constrain α independently before fitting the faradaic parameters. The 'a' is the OCR rendering of α. The paper's own data show α varying with potential, so transferring α between potentials needs care.

### Graphical extraction of α and Q_eff

α is read from a slope and Q_eff is then calculated from the imaginary impedance, before any circuit is fitted. Conversion to a capacitance is left to a separate distribution model.

#### Enhanced Graphical Representation of Electrochemical Impedance Data
2006 · Mark E. Orazem, Nadine Pébère, Bernard Tribollet · https://doi.org/10.1149/1.2168377 · full text

**TLDR.** Reads α from the slope of log|Z_j| and then calculates Q_eff from Z_j, without needing the ohmic resistance.

**Ответ на вопрос.** The paper treats Q and α graphically: α is read from the high-frequency slope (-α) of log|Zj| versus log f, then inserted in Eq. 7 to give an effective CPE coefficient Qeff from Zj; Qeff is a true capacitance only when α = 1, and for α < 1 the text refers to Brug et al. for conversion to a film capacitance through a distributed-time-constant model. The text does not state or explain a Q-α correlation during fitting, and it reports no covariance, correlation matrix or joint confidence region. Its reliability guidance covers independent assessment of the ohmic resistance, use of Zj (which does not depend on that resistance), checking for a high-frequency plateau in Qeff at several frequencies, and excluding data affected by instrumental artifacts.

**Цитаты.**

> The imaginary part of the impedance is independent of electrolyte resistance, so correction for ohmic resistance is not needed.
>
> — Explains why α and Qeff are estimated from Zj: the estimate avoids error in the ohmic resistance.

> Incorrect estimates for Re,est can give the appearance of an additional high-frequency relaxation process. When possible, an assessment of Re,est should be made independently of the regression.
>
> — Reliability warning about the ohmic resistance. It concerns a spurious relaxation process and does not state an Re-α or Q-α correlation.

> Measurement at several different frequencies should be used to ensure that the CPE coefficient is obtained at a frequency sufficiently larger than the largest characteristic relaxation frequency for the system.
>
> — Gives the frequency-range condition for a trustworthy Qeff in a reactive system.

> to obtain an apparent CPE coefficient Qeff. The resulting values of Qeff are presented in Fig. 12. The absence of a clearly identifiable asymptote may be attributed to high-frequency instrumental artifacts. The values for the CPE coefficient provided in Table II represent the average over the values for the 10 highest frequencies.
>
> — Shows the second step of the sequential procedure (the sentence begins by using α in Eq. 7) and its practical limit: no clear plateau in real data, so an average was reported.

> A feature found at high frequencies was attributed to instrumental artifacts; thus, the experimental frequency ranged used for this study was truncated to 0.076 Hz to 15.5 kHz.
>
> — Documents removal of artifact-affected data before CPE parameters were extracted. The wording 'ranged' is as in the corpus.

> yield an effective CPE coefficient Qeff which can be related to the film capacitance through a model of the distributed time constants following Brug et al.8
>
> — Shows that for α < 1 Qeff is not itself a capacitance and needs a physical distribution model. The trailing 8 is the reference number.

### Kronig–Kramers validation of the data

The measured spectrum is tested for consistency. This does not interpret the CPE or resolve the Q–α correlation, but inconsistent data make any fitted parameters unreliable.

#### A Linear Kronig‐Kramers Transform Test for Immittance Data Validation
1995 · Bernard A. Boukamp · https://doi.org/10.1149/1.2044210 · abstract only

**TLDR.** Tests impedance data for Kronig–Kramers compliance with a linear fit that needs no starting values.

**Ответ на вопрос.** The abstract (the only text available) bears on the question only indirectly: it describes a linear test of whether immittance data comply with the Kronig-Kramers relations, with non-compliance visible in the residuals plot. Applying this test before judging equivalent circuit parameters is an inference from its data-validation purpose, not a claim in the abstract. The abstract does not address CPE interpretation, effective capacitance, the Q–α correlation or its cause, or parameter uncertainties, covariance or confidence intervals in equivalent circuit fitting.

**Цитаты.**

> A method is described with which immittance data can be tested for Kronig‐Kramers compliance.
>
> — States the paper's scope: testing the data, not interpreting CPE parameters.

> this method is linear in nature and is based on a predetermined set of relaxation times
>
> — Identifies the basis of the test: a linear model with relaxation times fixed in advance.

> the first two are based on a linear fit of the model function to the imaginary part or to the real part of the data set
>
> — Describes the first two modes of operation.

> With the fit parameters the corresponding real or imaginary dispersion can be calculated and compared with the actual measurement.
>
> — Shows how the single-part fits provide a consistency check against the other part of the measurement.

> In the third mode a complex model function is fitted to the complete data set.
>
> — Describes the third mode, a fit to the complete complex data set.

> it will not be able to reproduce the data set satisfactory in the case of nonK‐K behavior, as can be observed from the residuals plot
>
> — Gives the diagnostic criterion: non-compliant data are poorly reproduced, which shows in the residuals.

> Due to its linear nature, no starting values are needed for the data validation.
>
> — Supports the statement that no starting values are needed and confirms that the purpose is data validation.

> The main limitation of this procedure is the size of the matrix and the accuracy of the matrix inversion
>
> — States the main limitation of the procedure.

### Origin of the CPE

A Viewpoint on the theory, properties and origin of the CPE. Only a short abstract without conclusions was accessible, so this paper is placed by its stated scope.

#### The Origin of the Constant Phase Element
2022 · Andrzej Lasia · https://doi.org/10.1021/acs.jpclett.1c03782 · abstract only

**TLDR.** Reviews the theory, properties and origin of the CPE; the abstract gives no method.

**Ответ на вопрос.** Only the abstract is available. It states that the CPE is usually observed at solid electrodes, calls it a source of controversies and misunderstandings, and says that the CPE's theory, properties, experimental results and origin are discussed, without reporting any conclusions. It does not address specific approaches to interpreting CPE parameters, effective-capacitance estimation, the correlation between Q and α during fitting, or the reliability of equivalent circuit parameters.

**Цитаты.**

> The constant phase element (CPE) is usually observed at solid electrodes.
>
> — Supports the statement about where CPE behaviour is usually observed.

> a source of controversies and misunderstandings
>
> — Supports the statement that the CPE is contested and misunderstood; the abstract does not say which aspects are disputed.

> properties, experimental results, and the origin of the CPE are presented and
>
> — Shows the declared scope of the paper (the quote stays within one line of the corpus file); it names topics but gives no findings on effective capacitance, Q–α correlation or parameter reliability.

## Paper assignments

| Paper | Primary cluster | Other options | Basis |
|---|---|---|---|
| Determination of effective capacitance and film thickness from constant-phase-element parameters | Capacitance from a time-constant distribution (0.9) | none | Two similar votes with Brug et al., mean confidence 0.80. |
| Dielectric Properties of Materials Showing Constant-Phase-Element (CPE) Impedance Response | Capacitance from a time-constant distribution (0.75) | none | Two similar votes with Brug et al., mean confidence 0.53. The link to Hirschorn et al. was not voted on (same worker); the orchestrator made it from the abstract, which uses the power-law model of Hirschorn et al. |
| The analysis of electrode impedances complicated by the presence of a constant phase element | Capacitance from a time-constant distribution (0.9) | none | Linked to both other papers of the cluster by similar votes from two workers. |
| Enhanced Graphical Representation of Electrochemical Impedance Data | Graphical extraction of α and Q_eff (0.9) | Capacitance from a time-constant distribution (0.35); Kronig–Kramers validation of the data (0.3) | No similar votes. Secondary links set by the orchestrator: it defers conversion to Brug et al. and uses a Kramers–Kronig check. |
| A Linear Kronig‐Kramers Transform Test for Immittance Data Validation | Kronig–Kramers validation of the data (0.95) | none | Judged dissimilar to all other papers, mean confidence 0.70–0.90. |
| The Origin of the Constant Phase Element | Origin of the CPE (0.6) | none | No similar votes; low certainty because the abstract is uninformative. |

Membership scores are the orchestrator's judgement, not a computed statistic.

## Related Work

The notation below is Y_CPE = Q(jω)^α, so α = 1 is an ideal capacitor. Brug et al. [3] use the opposite convention: their α is 1 − α here, and their Q is 1/Q here. Full texts were available for [3] and [4]; [1, 2, 5, 6] are cited from their abstracts only.

Papers [1, 3] obtain a capacitance from CPE parameters by assuming a physical distribution of time constants, and the assumed distribution decides the formula. For a distribution along the electrode surface, [3] derives a relation equivalent to C = Q^(1/α)·(1/R_Ω + 1/R_ct)^((α−1)/α), which reduces to C = Q^(1/α)·R_Ω^((1−α)/α) for a blocking electrode. The same paper considers an alternative in which the CPE is an intrinsic property of the double layer; Q then does not depend on R_Ω. Its experiments could not decide between the two, because that requires a faradaic admittance that is substantial compared with 1/R_Ω. [1] assigns two literature formulas to surface and normal (through-film) distributions respectively, and reports that the normal formula gives the correct film thickness when the local resistivity does not vary significantly. Where resistivity varies considerably, the measured frequency range can hide part of the film and the thickness is underestimated. [2] tests four ways of interpreting CPE parameters, judged by characteristic frequencies and film thickness against independent measurements on skin and two oxides. It finds the power-law model the most reliable for normal distributions and warns that Q is not an accurate capacitance even at α > 0.9; its abstract does not name the other three approaches. In contrast, [4] stays closer to the data: it reads α from the high-frequency slope of log|Z_j| against log f, computes an effective coefficient Q_eff from Z_j with that α, and leaves the conversion to capacitance to a distribution model such as that of [3]. The CPE is still described as a source of "controversies and misunderstandings" [6]. Since [3] could not separate its two models and [2] relied on independent measurements, we infer that the choice of distribution needs evidence from outside the fit. [4] mentions an example: on an AZ91 disk the global impedance showed a CPE while the local impedance near the centre was ideally RC, so the CPE was attributed to a radial distribution of the charge-transfer resistance.

None of the accessible texts explains the Q–α correlation directly, but the logarithmic plots used in [3] and [4] show where it comes from. Since ln|Y_CPE| = ln Q + α ln ω, α is a slope and ln Q is the intercept at ω = 1 rad/s (0.16 Hz). When most of the data lie above that frequency, a small increase in slope must be offset by a lower intercept to keep the same admittance in the measured range. Our own calculation for an isolated CPE, with 1% noise in modulus and 0.01 rad in phase, gives a correlation between ln Q and α of −0.82 for 0.1 Hz–10 kHz and −0.95 for 10 Hz–10 kHz; it vanishes when the window is centred on 1 rad/s. These values are illustrative, because in a full circuit the correlation also involves R_Ω and R_ct and must be read from the fitted covariance matrix. They do show that the correlation can arise from the parameterisation and the frequency window alone, without a physical link between Q and α.

The data in [4] illustrate the consequence, although there α is inserted into the equation for Q_eff and not fitted jointly with it. Between 0.5 h and 6 h of immersion α rises from 0.856 to 0.877 while Q_eff falls by 19%, from 22.7 to 18.5 MΩ⁻¹ cm⁻² s^α. By our estimate, the change in α alone, at constant admittance in the 5–15.5 kHz region near the top of the measured range, would lower Q_eff by about 20%. Applying the blocking formula of [3] to the same table, again as our own calculation, gives C of 5.6, 5.5 and 5.6 µF cm⁻² at 0.5, 3 and 6 h. This neglects 1/R_ct against 1/R_Ω and uses the tabulated resistance, which [4] obtained with the same α. If the surface model holds, the capacitance is therefore constant within about 3%, and the trend in Q_eff alone is not evidence that it changed. The reported uncertainty of ±0.007 in α at 0.5 h corresponds to 6–8% in Q when the admittance is held at 1–10 kHz, yet the paper gives no uncertainty for Q_eff.

Compensation also extends to the resistances. [3] shows that an error in R_Ω almost inevitably leads to an erroneous α: ±0.03 Ω cm² in R_Ω and ±0.003 in α produced equal errors at 1200 Hz in the faradaic quantity derived from the interfacial admittance of its oxalate system. It therefore prefers α from independent measurements, for example outside the faradaic region, followed by re-adjustment of R_Ω and α and a check of internal consistency. [4] recommends an independent R_Ω for a different reason, namely that a wrong value can look like an additional high-frequency relaxation. It also uses Z_j because Z_j does not contain R_Ω, and advises evaluating Q_eff at several frequencies. The data need checking before any of this: [5] provides a linear Kronig–Kramers test that needs no starting values and shows inconsistent data in the residuals. Passing such a test is not sufficient, since the spectra in [4] were consistent with the Kramers–Kronig relations and their high-frequency part was still removed as an instrumental artifact.

For reliability assessment, it follows (our inference, not a procedure from these papers) that separate error bars on Q and α are not enough. The full covariance matrix should be reported and propagated to C through ln C = [ln Q + (1 − α) ln R]/α, where R is the resistance required by the chosen formula: R_Ω for a blocking surface, or R_Ω and R_ct in parallel with a faradaic reaction. In our example (Q = 2·10⁻⁵ Ω⁻¹ cm⁻² s^α, α = 0.88, 10 Hz–10 kHz, the same noise, R treated as exact), ignoring the covariance changes the standard deviation of C from 0.2% to 0.8% for R = 10 Ω cm², but only from 0.4% to 0.5% for R = 10⁴ Ω cm². The first value is typical of a solution resistance and the second of a much larger film resistance. C is better determined in the first case because 1/(2πRC) lies inside the measured window (about 2.5 kHz), whereas in the second it lies below it (about 1 Hz). In a real fit the variance of R and its covariances with Q and α must be included. Spectra can be compared through C, or through |Y_CPE| at the pivot frequency given by ln ω_p = −cov(ln Q, α)/var(α), where it is uncorrelated with α. One common frequency close to the individual pivots should be used for all spectra. For evenly log-spaced data with constant relative noise the pivot is the geometric mean of the window, 316 Hz in our example; towards the ends of the window the correlation returns to about ±0.8. Comparing Q directly is less safe, because its units change with α. These steps describe statistical uncertainty only. The choice between surface and normal formulas is a separate, systematic uncertainty. [1] shows that the formula must match the distribution, and [2] judges the approaches against independent measurements; we infer that this choice cannot be settled by the quality of the fit alone.

**References**

[1] Determination of effective capacitance and film thickness from constant-phase-element parameters. https://doi.org/10.1016/j.electacta.2009.10.065

[2] Dielectric Properties of Materials Showing Constant-Phase-Element (CPE) Impedance Response. https://doi.org/10.1149/2.033306jes

[3] The analysis of electrode impedances complicated by the presence of a constant phase element. https://doi.org/10.1016/S0022-0728(84)80324-1

[4] Enhanced Graphical Representation of Electrochemical Impedance Data. https://doi.org/10.1149/1.2168377

[5] A Linear Kronig‐Kramers Transform Test for Immittance Data Validation. https://doi.org/10.1149/1.2044210

[6] The Origin of the Constant Phase Element. https://doi.org/10.1021/acs.jpclett.1c03782

## Similarity evidence

| Paper A | Paper B | Similar votes | Dissimilar votes | Mean confidence |
|---|---|---|---|---|
| Determination of effective capacitance and film thickness from constant-phase-element parameters | The analysis of electrode impedances complicated by the presence of a constant phase element | 2 | 0 | 0.80 |
| Dielectric Properties of Materials Showing Constant-Phase-Element (CPE) Impedance Response | The analysis of electrode impedances complicated by the presence of a constant phase element | 2 | 0 | 0.53 |
| A Linear Kronig‐Kramers Transform Test for Immittance Data Validation | Dielectric Properties of Materials Showing Constant-Phase-Element (CPE) Impedance Response | 0 | 2 | 0.90 |
| A Linear Kronig‐Kramers Transform Test for Immittance Data Validation | Determination of effective capacitance and film thickness from constant-phase-element parameters | 0 | 2 | 0.89 |
| A Linear Kronig‐Kramers Transform Test for Immittance Data Validation | The analysis of electrode impedances complicated by the presence of a constant phase element | 0 | 2 | 0.89 |
| A Linear Kronig‐Kramers Transform Test for Immittance Data Validation | Enhanced Graphical Representation of Electrochemical Impedance Data | 0 | 2 | 0.80 |

The table shows all pairs with a similar vote and dissimilar pairs with mean confidence of at least 0.80; the rest are in `similarity.json`. Two pairs received no vote because one worker read both papers: Hirschorn et al. with Orazem et al. (2013), and Orazem et al. (2006) with Brug et al.

## RW critique

Round 1 scored 78/100 and did not pass. The critic found that the advice on comparing |Y_CPE| was wrong away from the pivot frequency, and that the covariance example showed only the favourable case. Round 2, by a new critic, scored 87/100 and passed. Its six minor comments were then applied without another scoring round.

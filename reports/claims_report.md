# Healthcare Data - claims pipeline report

Generated 2026-11-28 19:59 UTC. All data is synthetic - no real member, patient or plan information.

**7400 claims** in store. Billed $18,223,844, paid $10,350,874, denied 974 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

| Month | Claims | Billed | Allowed | Paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2025-11 | 18 | $5,840 | $4,755 | $4,019 | 11.1% |
| 2025-12 | 44 | $45,779 | $36,033 | $31,423 | 9.1% |
| 2026-01 | 31 | $69,438 | $54,037 | $43,702 | 0.0% |
| 2026-02 | 32 | $69,848 | $53,159 | $26,265 | 12.5% |
| 2026-03 | 45 | $144,754 | $103,258 | $90,177 | 11.1% |
| 2026-04 | 48 | $109,782 | $90,132 | $76,083 | 8.3% |
| 2026-05 | 43 | $161,609 | $121,321 | $113,180 | 11.6% |
| 2026-06 | 46 | $186,994 | $150,110 | $122,054 | 15.2% |
| 2026-07 | 47 | $107,464 | $88,764 | $71,460 | 8.5% |
| 2026-08 | 645 | $1,663,399 | $1,275,819 | $940,801 | 11.9% |
| 2026-09 | 2354 | $5,714,007 | $4,388,111 | $3,336,851 | 13.0% |
| 2026-10 | 2361 | $5,500,311 | $4,146,529 | $3,045,513 | 14.1% |
| 2026-11 | 1686 | $4,444,617 | $3,412,098 | $2,449,346 | 13.3% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.2% |
| 2025-12 | 44 | 0.6% |
| 2026-01 | 31 | 0.4% |
| 2026-02 | 32 | 0.4% |
| 2026-03 | 45 | 0.6% |
| 2026-04 | 48 | 0.7% |
| 2026-05 | 43 | 0.6% |
| 2026-06 | 46 | 0.6% |
| 2026-07 | 47 | 0.6% |
| 2026-08 | 645 | 8.7% |
| 2026-09 | 2354 | 31.8% |
| 2026-10 (largest) | 2361 | 31.9% |
| 2026-11 | 1686 | 22.8% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1304 | $2,532 | $1,913,896 | 12.3% |
| R51 | Headache | 1323 | $2,520 | $1,783,205 | 13.3% |
| Z00.00 | General adult medical exam | 955 | $3,037 | $1,722,602 | 13.7% |
| J06.9 | Acute upper respiratory infection | 1289 | $2,345 | $1,685,467 | 13.3% |
| E11.9 | Type 2 diabetes without complications | 1257 | $2,297 | $1,636,351 | 13.4% |
| M54.5 | Low back pain | 1272 | $2,183 | $1,609,353 | 13.0% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 160 | 12.5% | $7,409 |
| J06.9 | 93000 | 157 | 14.0% | $9,062 |
| R51 | 93000 | 155 | 8.4% | $9,309 |
| M54.5 | 80053 | 150 | 11.3% | $6,699 |
| R51 | 43239 | 147 | 17.0% | $166,645 |
| I10 | 99214 | 145 | 9.0% | $14,476 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 5710 | 77.2% | $13,806,757 | $9,053,438 |
| adjusted | 716 | 9.7% | $2,032,912 | $1,297,436 |
| denied | 974 | 13.2% | $2,384,174 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 306 | missing prior authorization | 26.1% |
| 2026-10 | 332 | missing prior authorization | 28.3% |
| 2026-11 | 224 | not medically necessary | 24.1% |

## Denial reasons

- missing prior authorization (234)
- out-of-network provider (228)
- not medically necessary (228)
- timely filing exceeded (220)
- duplicate claim (64)

## Plan mix

- EPO: 1896
- HMO: 1850
- HDHP: 1841
- PPO: 1813

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 1896 | 13.5% | 55.4% |
| HMO | 1850 | 13.5% | 57.0% |
| HDHP | 1841 | 13.4% | 59.9% |
| PPO | 1813 | 12.3% | 54.4% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 1590 | 23.5% | 15.9% |
| HMO | 1601 | 22.9% | 15.3% |
| EPO | 1641 | 23.8% | 15.2% |
| HDHP | 1594 | 21.8% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $2,384,174.22 | 13.1% |
| Network discount | $3,630,166.72 | 19.9% |
| Member share | $1,858,628.35 | 10.2% |
| Plan paid | $10,350,874.22 | 56.8% |
| Total billed | $18,223,843.51 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 7400 claims: chi2 = 1.563, df = 3, p = 0.6678. Plan is a synthetic label drawn independently of denial status, so a small p-value would point to a generator or data problem, not real plan behavior. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Claims per member: dispersion

Across 1939 members with claims: mean 3.816, variance 3.55, variance-to-mean ratio 0.93. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61120-B11-000031 | 80053 | 119.76 | 77.97 | 1.54x |
| CLM-61125-B09-000034 | 80053 | 119.92 | 77.97 | 1.54x |
| CLM-00007-000110 | 80053 | 119.06 | 77.97 | 1.53x |
| CLM-61120-B08-000041 | 80053 | 119.15 | 77.97 | 1.53x |
| CLM-61120-B09-000001 | 80053 | 119.59 | 77.97 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| PPO | 1813 | 12.3% | 700,718.40 | 15.4% |
| EPO | 1896 | 13.5% | 632,330.08 | 14.2% |
| HDHP | 1841 | 13.4% | 528,255.20 | 10.3% |
| HMO | 1850 | 13.5% | 522,870.54 | 12.7% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 454 | 46.6% | 1,184,279.13 |
| clinical review | 228 | 23.4% | 536,169.87 |
| network / coverage | 228 | 23.4% | 519,875.78 |
| billing error | 64 | 6.6% | 143,849.44 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 5710 | 5710 | 84.9% | 77.5% |
| adjusted | 716 | 716 | 84.5% | 77.8% |
| denied | 974 | 911 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 234 | $627,379 | 26.3% | $2,681 |
| timely filing exceeded | 220 | $556,901 | 23.4% | $2,531 |
| not medically necessary | 228 | $536,170 | 22.5% | $2,352 |
| out-of-network provider | 228 | $519,876 | 21.8% | $2,280 |
| duplicate claim | 64 | $143,849 | 6.0% | $2,248 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 175 (185 later claims)
- Later claims denied as duplicate: 64
- Later claims still paid: 111 ($215,836 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 188 | 9.7% | $250,649 | 2.4% |
| 2 claims | 346 | 17.8% | $759,239 | 7.3% |
| 3 claims | 388 | 20.0% | $1,621,690 | 15.7% |
| 4+ claims | 1017 | 52.4% | $7,719,296 | 74.6% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2177 | 29.4% | $85,094 | 0.8% | 13.0% |
| $100-$999 | 3433 | 46.4% | $623,872 | 6.0% | 13.1% |
| $1,000-$9,999 | 1190 | 16.1% | $1,186,216 | 11.5% | 13.8% |
| $10,000+ | 600 | 8.1% | $8,455,692 | 81.7% | 13.0% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 7,400 | 7,400 | yes |
| claims: plan mix | 7,400 | 7,400 | yes |
| claims: plan performance | 7,400 | 7,400 | yes |
| claims: age bands | 7,400 | 7,400 | yes |
| claims: cost per member | 7,400 | 7,400 | yes |
| paid $: monthly view | 10,350,874.22 | 10,350,874.22 | yes |
| paid $: age bands | 10,350,893.48 | 10,350,874.22 | yes |
| denied claims: reasons | 974 | 974 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 2263 |
| regenerated-2026-11-21 | 553 |
| regenerated-2026-11-21+2026-11-22 | 12 |
| regenerated-2026-11-21+2026-11-22+2026-11-23 | 71 |
| regenerated-2026-11-21+2026-11-23 | 2667 |
| regenerated-2026-11-22 | 1 |
| regenerated-2026-11-22+2026-11-23 | 33 |
| regenerated-2026-11-23 | 1800 |

## Cost per member by plan

Distinct synthetic members, claims and paid dollars per member in the store. Not a true PMPM: there is no enrollment data. Illustrative only.

| Plan | Members | Claims | Claims / member | Paid / member |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 462 | 1841 | 3.98 | $6,629 |
| PPO | 488 | 1813 | 3.72 | $5,074 |
| EPO | 496 | 1896 | 3.82 | $4,960 |
| HMO | 493 | 1850 | 3.75 | $4,770 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-1168 | 5 | 4 | 80.0% |
| MBR-0203 | 7 | 4 | 57.1% |
| MBR-0961 | 9 | 4 | 44.4% |
| MBR-1067 | 9 | 4 | 44.4% |
| MBR-1709 | 9 | 4 | 44.4% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 522 | $12,943,645 | $9,968,115 | 77.0% |
| 43239 | 658 | $1,355,612 | $1,046,069 | 77.2% |
| 85025 | 643 | $34,141 | $26,388 | 77.3% |
| 97110 | 610 | $73,408 | $56,833 | 77.4% |
| 99214 | 647 | $108,279 | $83,849 | 77.4% |
| 99213 | 659 | $79,173 | $61,349 | 77.5% |

## Paid-amount concentration

Share of total paid (7400 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 74 | 17.4% |
| top 5% | 370 | 65.5% |
| top 10% | 740 | 85.5% |

Gini coefficient of paid per claim: **0.873** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 234 | 97110 (12%), 70450 (12%), 43239 (11%) |
| not medically necessary | 228 | 43239 (15%), 99285 (13%), 93000 (13%) |
| out-of-network provider | 228 | 80053 (14%), 93000 (14%), 99285 (13%) |

## Data quality gates

12 of 12 checks passed on this run.

| Check | Issues | Result |
| --- | ---: | --- |
| amount consistency | 0 | pass |
| denial reasons | 0 | pass |
| one member per claim | 0 | pass |
| billed within procedure range | 0 | pass |
| known diagnosis codes | 0 | pass |
| service dates | 0 | pass |
| member consistency | 0 | pass |
| age plausibility | 0 | pass |
| duplicate denials supported | 0 | pass |
| service month concentration | 0 | pass |
| status vocabulary and ids | 0 | pass |
| data origin tags | 0 | pass |

## Top procedures by paid amount

| Code | Claims | Avg billed | Paid | Denial rate |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 600 | $24,812 | $8,455,692 | 13.0% |
| 43239 | 769 | $2,048 | $882,583 | 14.4% |
| 99285 | 762 | $1,057 | $459,002 | 13.7% |
| 70450 | 728 | $651 | $277,582 | 11.7% |
| 99214 | 740 | $168 | $71,253 | 12.6% |

## Member utilization

1405 of 1939 synthetic members have 3+ claims and account for 90.2% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1200 | 12 | $1,453 |
| MBR-0297 | 11 | $4,897 |
| MBR-0187 | 10 | $38,802 |
| MBR-1497 | 10 | $16,804 |
| MBR-0124 | 10 | $16,536 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 255 | not medically necessary | 65 |
| HDHP | 247 | missing prior authorization | 65 |
| HMO | 249 | not medically necessary | 61 |
| PPO | 223 | missing prior authorization | 57 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 1896 | 13.5% | 12.0% to 15.1% | no |
| HMO | 1850 | 13.5% | 12.0% to 15.1% | no |
| HDHP | 1841 | 13.4% | 11.9% to 15.0% | no |
| PPO | 1813 | 12.3% | 10.9% to 13.9% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $227 | $1,278 | $1,405 | $1,655 | $1,561 | $1,735 |
| HDHP | $329 | $1,927 | $1,638 | $1,571 | $1,988 | $2,560 |
| HMO | $260 | $1,784 | $1,665 | $1,468 | $1,326 | $1,361 |
| PPO | $261 | $1,407 | $1,670 | $1,357 | $1,669 | $1,717 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.2%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1405). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 768 | 54.7% |
| 1 denial | 455 | 32.4% |
| 2+ denials | 182 | 13.0% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1274 | 141 | 11.1% | missing prior authorization |
| 18-29 | 1133 | 143 | 12.6% | timely filing exceeded |
| 30-44 | 1238 | 171 | 13.8% | not medically necessary |
| 45-59 | 1222 | 159 | 13.0% | out-of-network provider |
| 60-74 | 1285 | 168 | 13.1% | not medically necessary |
| 75+ | 1248 | 192 | 15.4% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-05 | -10.4% | +48.8% | +3.30 pp |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1272.3% | +1216.5% | +3.43 pp |
| 2026-09 | +265.0% | +254.7% | +1.06 pp |
| 2026-10 | +0.3% | -8.7% | +1.06 pp |

## Potential duplicate services

175 groups share a member, procedure and service date (review queue, not a quality failure).

| Member | Procedure | Date | Claims | Paid |
| --- | --- | --- | ---: | ---: |
| MBR-1973 | 27447 | 2026-10-13 | 3 | $55,302 |
| MBR-0743 | 27447 | 2026-08-29 | 2 | $54,807 |
| MBR-0076 | 27447 | 2026-10-19 | 2 | $35,616 |
| MBR-0200 | 27447 | 2026-11-02 | 2 | $35,600 |
| MBR-1150 | 27447 | 2026-08-30 | 2 | $33,395 |

## Cost by age band

![Average paid by age band](age_band_costs.png)

![Monthly billed vs paid](monthly_financials.png)

![Denial reasons](denial_reasons.png)

Synthetic data generated by `healthdata.claims.ClaimGenerator`. Codes, plan types and payment rules are illustrative examples, not authoritative coding or adjudication logic. Not medical, financial or insurance advice.

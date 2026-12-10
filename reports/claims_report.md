# Healthcare Data - claims pipeline report

Generated 2026-12-10 17:36 UTC. All data is synthetic - no real member, patient or plan information.

**10940 claims** in store. Billed $26,796,586, paid $15,120,597, denied 1476 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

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
| 2026-08 | 646 | $1,663,812 | $1,276,210 | $941,182 | 11.9% |
| 2026-09 | 3314 | $7,974,000 | $6,123,617 | $4,631,504 | 13.4% |
| 2026-10 | 3578 | $8,506,717 | $6,481,025 | $4,652,708 | 14.2% |
| 2026-11 | 2895 | $7,383,390 | $5,664,438 | $4,150,824 | 13.4% |
| 2026-12 | 153 | $367,158 | $281,871 | $166,014 | 15.7% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.2% |
| 2025-12 | 44 | 0.4% |
| 2026-01 | 31 | 0.3% |
| 2026-02 | 32 | 0.3% |
| 2026-03 | 45 | 0.4% |
| 2026-04 | 48 | 0.4% |
| 2026-05 | 43 | 0.4% |
| 2026-06 | 46 | 0.4% |
| 2026-07 | 47 | 0.4% |
| 2026-08 | 646 | 5.9% |
| 2026-09 | 3314 | 30.3% |
| 2026-10 (largest) | 3578 | 32.7% |
| 2026-11 | 2895 | 26.5% |
| 2026-12 | 153 | 1.4% |

## Service months by data origin

Claims and denial rate per month split by data-origin family (months under 30 claims omitted). Origins differ in base rate, so a change in a monthly rate can come from the mix of batches rather than from time. The mix shifts a lot across these months. Historical rows are preserved as ingested.

| Month | Origin family | Claims | Share of month | Denial rate |
| --- | --- | ---: | ---: | ---: |
| 2025-12 | generated | 1 | 2.4% | 0.0% |
| 2025-12 | regenerated | 41 | 97.6% | 4.9% |
| 2026-01 | regenerated | 31 | 100.0% | 0.0% |
| 2026-02 | regenerated | 32 | 100.0% | 12.5% |
| 2026-03 | generated | 1 | 2.3% | 0.0% |
| 2026-03 | regenerated | 43 | 97.7% | 9.3% |
| 2026-04 | generated | 2 | 4.3% | 0.0% |
| 2026-04 | regenerated | 45 | 95.7% | 6.7% |
| 2026-05 | generated | 2 | 4.8% | 50.0% |
| 2026-05 | regenerated | 40 | 95.2% | 7.5% |
| 2026-06 | regenerated | 45 | 100.0% | 13.3% |
| 2026-07 | generated | 1 | 2.2% | 100.0% |
| 2026-07 | regenerated | 45 | 97.8% | 4.4% |
| 2026-08 | generated | 100 | 15.8% | 10.0% |
| 2026-08 | regenerated | 535 | 84.2% | 10.5% |
| 2026-09 | generated | 1716 | 52.5% | 12.8% |
| 2026-09 | regenerated | 1553 | 47.5% | 11.5% |
| 2026-10 | generated | 1973 | 55.7% | 14.6% |
| 2026-10 | regenerated | 1571 | 44.3% | 12.0% |
| 2026-11 | generated | 1854 | 64.5% | 14.0% |
| 2026-11 | regenerated | 1022 | 35.5% | 10.6% |
| 2026-12 | generated | 153 | 100.0% | 15.7% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1933 | $2,500 | $2,781,573 | 12.5% |
| J06.9 | Acute upper respiratory infection | 1891 | $2,410 | $2,527,316 | 14.4% |
| M54.5 | Low back pain | 1931 | $2,228 | $2,516,275 | 13.2% |
| R51 | Headache | 1917 | $2,388 | $2,489,750 | 13.9% |
| Z00.00 | General adult medical exam | 1432 | $2,998 | $2,455,219 | 13.8% |
| E11.9 | Type 2 diabetes without complications | 1836 | $2,305 | $2,350,463 | 13.3% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 230 | 12.6% | $10,623 |
| R51 | 93000 | 225 | 12.0% | $12,910 |
| R51 | 43239 | 220 | 16.4% | $254,086 |
| M54.5 | 85025 | 214 | 13.1% | $6,556 |
| J06.9 | 99285 | 213 | 13.2% | $127,957 |
| M54.5 | 43239 | 211 | 14.7% | $236,088 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 8397 | 76.8% | $20,483,202 | $13,435,481 |
| adjusted | 1067 | 9.8% | $2,625,140 | $1,685,115 |
| denied | 1476 | 13.5% | $3,688,244 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 443 | missing prior authorization | 26.6% |
| 2026-10 | 510 | missing prior authorization | 26.5% |
| 2026-11 | 387 | out-of-network provider | 24.8% |
| 2026-12 | 24 | not medically necessary | 25.0% |

## Denial reasons

- out-of-network provider (349)
- missing prior authorization (339)
- not medically necessary (336)
- timely filing exceeded (319)
- duplicate claim (133)

## Plan mix

- EPO: 2799
- HMO: 2791
- PPO: 2706
- HDHP: 2644

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2799 | 13.8% | 54.7% |
| HMO | 2791 | 13.6% | 56.2% |
| PPO | 2706 | 13.0% | 55.3% |
| HDHP | 2644 | 13.6% | 59.2% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2355 | 22.5% | 16.3% |
| HMO | 2412 | 22.6% | 15.6% |
| EPO | 2412 | 23.5% | 15.1% |
| HDHP | 2285 | 22.3% | 14.4% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $3,688,243.66 | 13.8% |
| Network discount | $5,250,122.58 | 19.6% |
| Member share | $2,737,623.03 | 10.2% |
| Plan paid | $15,120,596.51 | 56.4% |
| Total billed | $26,796,585.78 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HMO | 2791 | $149.63 | $2,630.09 | $32,387.50 |
| HDHP | 2644 | $150.98 | $2,675.19 | $32,358.93 |
| PPO | 2706 | $149.03 | $2,540.02 | $32,199.49 |
| EPO | 2799 | $145.81 | $2,529.73 | $31,468.00 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 10940 claims: chi2 = 0.932, df = 3, p = 0.8177. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 10940 claims: chi2 = 12.917, df = 5, p = 0.0242. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1993 members with claims: mean 5.489, variance 5.646, variance-to-mean ratio 1.028. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61120-B11-000031 | 80053 | 119.76 | 78.45 | 1.53x |
| CLM-61125-B09-000034 | 80053 | 119.92 | 78.45 | 1.53x |
| CLM-61203-B07-000026 | 80053 | 119.68 | 78.45 | 1.53x |
| CLM-61205-B03-000009 | 80053 | 119.73 | 78.45 | 1.53x |
| CLM-61210-B03-000038 | 80053 | 119.69 | 78.45 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 2799 | 13.8% | 1,006,535.69 | 15.7% |
| PPO | 2706 | 13.0% | 965,223.78 | 14.8% |
| HMO | 2791 | 13.6% | 955,593.51 | 13.9% |
| HDHP | 2644 | 13.6% | 760,890.68 | 10.9% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 658 | 44.6% | 1,847,051.88 |
| network / coverage | 349 | 23.6% | 819,069.17 |
| clinical review | 336 | 22.8% | 801,628.93 |
| billing error | 133 | 9.0% | 220,493.68 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 8397 | 8397 | 84.9% | 77.5% |
| adjusted | 1067 | 1067 | 84.7% | 78.1% |
| denied | 1476 | 1344 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 319 | $941,621 | 25.5% | $2,952 |
| missing prior authorization | 339 | $905,431 | 24.6% | $2,671 |
| out-of-network provider | 349 | $819,069 | 22.2% | $2,347 |
| not medically necessary | 336 | $801,629 | 21.7% | $2,386 |
| duplicate claim | 133 | $220,494 | 6.0% | $1,658 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 294 (315 later claims)
- Later claims denied as duplicate: 133
- Later claims still paid: 167 ($307,962 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 50 | 2.5% | $82,480 | 0.5% |
| 2 claims | 136 | 6.8% | $374,270 | 2.5% |
| 3 claims | 237 | 11.9% | $862,746 | 5.7% |
| 4+ claims | 1570 | 78.8% | $13,801,100 | 91.3% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3192 | 29.2% | $124,221 | 0.8% | 13.2% |
| $100-$999 | 5087 | 46.5% | $926,832 | 6.1% | 13.6% |
| $1,000-$9,999 | 1786 | 16.3% | $1,800,038 | 11.9% | 13.6% |
| $10,000+ | 875 | 8.0% | $12,269,505 | 81.1% | 13.7% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 10,940 | 10,940 | yes |
| claims: plan mix | 10,940 | 10,940 | yes |
| claims: plan performance | 10,940 | 10,940 | yes |
| claims: age bands | 10,940 | 10,940 | yes |
| claims: cost per member | 10,940 | 10,940 | yes |
| paid $: monthly view | 15,120,596.51 | 15,120,596.51 | yes |
| paid $: age bands | 15,120,596.92 | 15,120,596.51 | yes |
| denied claims: reasons | 1,476 | 1,476 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 5803 |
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
| HDHP | 470 | 2644 | 5.63 | $8,790 |
| HMO | 507 | 2791 | 5.50 | $7,602 |
| PPO | 503 | 2706 | 5.38 | $7,188 |
| EPO | 513 | 2799 | 5.46 | $6,861 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0150 | 9 | 5 | 55.6% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-1168 | 6 | 4 | 66.7% |
| MBR-0093 | 8 | 4 | 50.0% |
| MBR-0296 | 8 | 4 | 50.0% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 755 | $18,760,744 | $14,489,608 | 77.2% |
| 43239 | 992 | $2,053,723 | $1,588,763 | 77.4% |
| 99214 | 942 | $158,121 | $122,368 | 77.4% |
| 70450 | 945 | $621,155 | $481,016 | 77.4% |
| 99213 | 963 | $115,468 | $89,491 | 77.5% |
| 93000 | 1015 | $101,429 | $78,615 | 77.5% |

## Paid-amount concentration

Share of total paid (10940 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 110 | 17.5% |
| top 5% | 547 | 66.0% |
| top 10% | 1094 | 85.2% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 349 | 99285 (13%), 93000 (12%), 80053 (11%) |
| missing prior authorization | 339 | 70450 (12%), 85025 (12%), 97110 (11%) |
| not medically necessary | 336 | 43239 (13%), 99285 (12%), 99213 (11%) |

## Data quality gates

14 of 14 checks passed on this run.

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
| plan and age vocabulary | 0 | pass |
| data origin tags | 0 | pass |
| repair tag provenance | 0 | pass |

## Top procedures by paid amount

| Code | Claims | Avg billed | Paid | Denial rate |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 875 | $24,883 | $12,269,505 | 13.7% |
| 43239 | 1159 | $2,065 | $1,341,248 | 14.4% |
| 99285 | 1148 | $1,057 | $697,519 | 13.3% |
| 70450 | 1082 | $654 | $407,795 | 12.7% |
| 99214 | 1093 | $168 | $103,925 | 13.8% |

## Member utilization

1807 of 1993 synthetic members have 3+ claims and account for 97.0% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-0297 | 15 | $5,095 |
| MBR-0963 | 13 | $48,128 |
| MBR-1693 | 13 | $43,506 |
| MBR-0187 | 13 | $40,104 |
| MBR-0220 | 13 | $26,164 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 387 | not medically necessary | 95 |
| HDHP | 359 | missing prior authorization | 89 |
| HMO | 379 | timely filing exceeded | 89 |
| PPO | 351 | out-of-network provider | 84 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2799 | 13.8% | 12.6% to 15.2% | no |
| HMO | 2791 | 13.6% | 12.4% to 14.9% | no |
| PPO | 2706 | 13.0% | 11.8% to 14.3% | no |
| HDHP | 2644 | 13.6% | 12.3% to 14.9% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $243 | $1,460 | $1,393 | $1,579 | $1,410 | $1,569 |
| HDHP | $324 | $1,910 | $1,871 | $1,629 | $1,711 | $2,002 |
| HMO | $267 | $1,903 | $1,790 | $1,513 | $1,545 | $1,517 |
| PPO | $252 | $1,349 | $1,683 | $1,279 | $1,713 | $1,664 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.5%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1807). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 826 | 45.7% |
| 1 denial | 632 | 35.0% |
| 2+ denials | 349 | 19.3% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1931 | 239 | 12.4% | out-of-network provider |
| 18-29 | 1707 | 209 | 12.2% | out-of-network provider |
| 30-44 | 1792 | 232 | 13.0% | out-of-network provider |
| 45-59 | 1785 | 246 | 13.8% | out-of-network provider |
| 60-74 | 1866 | 258 | 13.8% | not medically necessary |
| 75+ | 1859 | 292 | 15.7% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +413.0% | +392.1% | +1.45 pp |
| 2026-10 | +8.0% | +0.5% | +0.88 pp |
| 2026-11 | -19.1% | -10.8% | -0.88 pp |

## Potential duplicate services

294 groups share a member, procedure and service date (review queue, not a quality failure).

| Member | Procedure | Date | Claims | Paid |
| --- | --- | --- | ---: | ---: |
| MBR-1973 | 27447 | 2026-10-13 | 3 | $55,302 |
| MBR-0743 | 27447 | 2026-08-29 | 2 | $54,807 |
| MBR-0327 | 27447 | 2026-11-03 | 2 | $40,452 |
| MBR-0076 | 27447 | 2026-10-19 | 2 | $35,616 |
| MBR-0200 | 27447 | 2026-11-02 | 2 | $35,600 |

## Cost by age band

![Average paid by age band](age_band_costs.png)

![Monthly billed vs paid](monthly_financials.png)

![Denial reasons](denial_reasons.png)

Synthetic data generated by `healthdata.claims.ClaimGenerator`. Codes, plan types and payment rules are illustrative examples, not authoritative coding or adjudication logic. Not medical, financial or insurance advice.

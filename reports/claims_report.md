# Healthcare Data - claims pipeline report

Generated 2026-12-16 04:06 UTC. All data is synthetic - no real member, patient or plan information.

**12500 claims** in store. Billed $31,218,570, paid $17,407,884, denied 1694 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table). 2026-12 is month to date (latest stored service date: 2026-12-15). Do not compare that total with a full month.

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
| 2026-09 | 3618 | $8,703,324 | $6,681,150 | $5,039,338 | 13.2% |
| 2026-10 | 4094 | $10,199,232 | $7,776,739 | $5,498,717 | 14.5% |
| 2026-11 | 3441 | $8,826,929 | $6,750,130 | $4,944,580 | 13.4% |
| 2026-12 | 347 | $923,762 | $662,690 | $405,703 | 14.4% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.1% |
| 2025-12 | 44 | 0.4% |
| 2026-01 | 31 | 0.2% |
| 2026-02 | 32 | 0.3% |
| 2026-03 | 45 | 0.4% |
| 2026-04 | 48 | 0.4% |
| 2026-05 | 43 | 0.3% |
| 2026-06 | 46 | 0.4% |
| 2026-07 | 47 | 0.4% |
| 2026-08 | 646 | 5.2% |
| 2026-09 | 3618 | 28.9% |
| 2026-10 (largest) | 4094 | 32.8% |
| 2026-11 | 3441 | 27.5% |
| 2026-12 | 347 | 2.8% |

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
| 2026-09 | generated | 2020 | 56.5% | 12.6% |
| 2026-09 | regenerated | 1553 | 43.5% | 11.5% |
| 2026-10 | generated | 2489 | 61.3% | 14.9% |
| 2026-10 | regenerated | 1571 | 38.7% | 12.0% |
| 2026-11 | generated | 2400 | 70.1% | 14.0% |
| 2026-11 | regenerated | 1022 | 29.9% | 10.6% |
| 2026-12 | generated | 347 | 100.0% | 14.4% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2190 | $2,556 | $3,224,390 | 12.6% |
| M54.5 | Low back pain | 2210 | $2,343 | $2,982,403 | 13.4% |
| Z00.00 | General adult medical exam | 1663 | $3,045 | $2,878,876 | 13.8% |
| J06.9 | Acute upper respiratory infection | 2152 | $2,417 | $2,860,737 | 13.9% |
| R51 | Headache | 2184 | $2,369 | $2,736,938 | 14.1% |
| E11.9 | Type 2 diabetes without complications | 2101 | $2,382 | $2,724,541 | 13.5% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 2210 | 13.4% | 12.0% to 14.9% | no |
| I10 | 2190 | 12.6% | 11.3% to 14.1% | no |
| R51 | 2184 | 14.1% | 12.8% to 15.7% | no |
| J06.9 | 2152 | 13.9% | 12.5% to 15.5% | no |
| E11.9 | 2101 | 13.5% | 12.1% to 15.0% | no |
| Z00.00 | 1663 | 13.8% | 12.2% to 15.5% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 254 | 12.6% | $11,791 |
| R51 | 93000 | 251 | 12.3% | $14,369 |
| R51 | 43239 | 245 | 16.3% | $283,549 |
| M54.5 | 43239 | 240 | 14.6% | $271,996 |
| M54.5 | 85025 | 240 | 13.3% | $7,250 |
| J06.9 | 93000 | 239 | 11.7% | $13,929 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 9593 | 76.7% | $23,663,904 | $15,477,106 |
| adjusted | 1213 | 9.7% | $2,989,309 | $1,930,779 |
| denied | 1694 | 13.6% | $4,565,356 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 477 | missing prior authorization | 26.2% |
| 2026-10 | 593 | missing prior authorization | 26.6% |
| 2026-11 | 462 | timely filing exceeded | 23.8% |
| 2026-12 | 50 | not medically necessary | 26.0% |

## Denial reasons

- out-of-network provider (395)
- not medically necessary (391)
- missing prior authorization (384)
- timely filing exceeded (357)
- duplicate claim (167)

## Plan mix

- EPO: 3217
- HMO: 3170
- PPO: 3107
- HDHP: 3006

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3217 | 13.8% | 54.1% |
| HMO | 3170 | 13.6% | 55.0% |
| PPO | 3107 | 13.0% | 55.1% |
| HDHP | 3006 | 13.7% | 58.8% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2702 | 22.7% | 16.4% |
| HMO | 2738 | 23.0% | 15.4% |
| EPO | 2773 | 23.2% | 15.2% |
| HDHP | 2593 | 22.3% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $4,565,356.28 | 14.6% |
| Network discount | $6,070,015.55 | 19.4% |
| Member share | $3,175,313.24 | 10.2% |
| Plan paid | $17,407,884.46 | 55.8% |
| Total billed | $31,218,569.53 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 3107 | $148.91 | $2,541.73 | $32,463.02 |
| HMO | 3170 | $148.52 | $2,648.32 | $32,453.21 |
| HDHP | 3006 | $151.37 | $2,721.22 | $32,227.89 |
| EPO | 3217 | $147.04 | $2,562.61 | $31,571.89 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 12500 claims: chi2 = 0.985, df = 3, p = 0.8048. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 12500 claims: chi2 = 12.168, df = 5, p = 0.0326. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1996 members with claims: mean 6.263, variance 6.51, variance-to-mean ratio 1.04. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.37 | 1.53x |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.37 | 1.52x |
| CLM-61118-B03-000014 | 85025 | 79.58 | 52.37 | 1.52x |
| CLM-61120-B09-000001 | 80053 | 119.59 | 78.93 | 1.52x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 78.93 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 3217 | 13.8% | 1,287,853.21 | 17.0% |
| HMO | 3170 | 13.6% | 1,229,339.26 | 15.6% |
| PPO | 3107 | 13.0% | 1,141,287.19 | 14.7% |
| HDHP | 3006 | 13.7% | 906,876.62 | 11.4% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 741 | 43.7% | 2,246,822.77 |
| network / coverage | 395 | 23.3% | 1,050,619.04 |
| clinical review | 391 | 23.1% | 981,275.53 |
| billing error | 167 | 9.9% | 286,638.94 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 9593 | 9593 | 84.8% | 77.5% |
| adjusted | 1213 | 1213 | 84.7% | 78.1% |
| denied | 1694 | 1528 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 357 | $1,157,544 | 25.4% | $3,242 |
| missing prior authorization | 384 | $1,089,279 | 23.9% | $2,837 |
| out-of-network provider | 395 | $1,050,619 | 23.0% | $2,660 |
| not medically necessary | 391 | $981,276 | 21.5% | $2,510 |
| duplicate claim | 167 | $286,639 | 6.3% | $1,716 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 348 (369 later claims)
- Later claims denied as duplicate: 167
- Later claims still paid: 186 ($376,823 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 23 | 1.1% | $23,247 | 0.1% |
| 2 claims | 80 | 4.0% | $314,432 | 1.8% |
| 3 claims | 163 | 8.2% | $531,710 | 3.0% |
| 4+ claims | 1730 | 86.7% | $16,538,495 | 95.0% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3643 | 29.1% | $141,860 | 0.8% | 13.3% |
| $100-$999 | 5804 | 46.4% | $1,057,011 | 6.1% | 13.5% |
| $1,000-$9,999 | 2030 | 16.2% | $2,046,487 | 11.8% | 13.7% |
| $10,000+ | 1023 | 8.2% | $14,162,526 | 81.4% | 14.7% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 12,500 | 12,500 | yes |
| claims: plan mix | 12,500 | 12,500 | yes |
| claims: plan performance | 12,500 | 12,500 | yes |
| claims: age bands | 12,500 | 12,500 | yes |
| claims: cost per member | 12,500 | 12,500 | yes |
| billed $: monthly view | 31,218,569.53 | 31,218,569.53 | yes |
| allowed $: monthly view | 23,848,490.1 | 23,848,490.1 | yes |
| paid $: monthly view | 17,407,884.46 | 17,407,884.46 | yes |
| paid $: age bands | 17,407,884.46 | 17,407,884.46 | yes |
| billed $: waterfall components | 31,218,569.53 | 31,218,569.53 | yes |
| paid $: waterfall | 17,407,884.46 | 17,407,884.46 | yes |
| denied claims: monthly view | 1,694 | 1,694 | yes |
| denied claims: reasons | 1,694 | 1,694 | yes |
| claims by status: adjusted | 1,213 | 1,213 | yes |
| claims by status: denied | 1,694 | 1,694 | yes |
| claims by status: paid | 9,593 | 9,593 | yes |
| paid $ by status: adjusted | 1,930,778.64 | 1,930,778.64 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 15,477,105.82 | 15,477,105.82 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 7363 |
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
| HDHP | 470 | 3006 | 6.40 | $9,986 |
| HMO | 508 | 3170 | 6.24 | $8,564 |
| PPO | 504 | 3107 | 6.16 | $8,465 |
| EPO | 514 | 3217 | 6.26 | $7,973 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-1168 | 7 | 5 | 71.4% |
| MBR-0150 | 10 | 5 | 50.0% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-0752 | 8 | 4 | 50.0% |
| MBR-0786 | 8 | 4 | 50.0% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 873 | $21,710,325 | $16,751,014 | 77.2% |
| 70450 | 1086 | $713,432 | $551,710 | 77.3% |
| 99213 | 1108 | $132,831 | $102,763 | 77.4% |
| 43239 | 1125 | $2,330,059 | $1,806,620 | 77.5% |
| 93000 | 1165 | $116,195 | $90,115 | 77.5% |
| 99214 | 1077 | $180,853 | $140,327 | 77.6% |

## Paid-amount concentration

Share of total paid (12500 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 125 | 17.3% |
| top 5% | 625 | 65.6% |
| top 10% | 1250 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 395 | 99285 (12%), 93000 (12%), 80053 (11%) |
| not medically necessary | 391 | 43239 (13%), 99285 (12%), 99213 (11%) |
| missing prior authorization | 384 | 70450 (11%), 85025 (11%), 43239 (10%) |

## Data quality gates

15 of 15 checks passed on this run.

| Check | Issues | Result |
| --- | ---: | --- |
| amount consistency | 0 | pass |
| denial reasons | 0 | pass |
| status and payment consistency | 0 | pass |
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
| 27447 | 1023 | $24,930 | $14,162,526 | 14.7% |
| 43239 | 1313 | $2,066 | $1,526,885 | 14.3% |
| 99285 | 1307 | $1,054 | $787,940 | 13.6% |
| 70450 | 1243 | $654 | $468,522 | 12.6% |
| 99214 | 1247 | $168 | $119,160 | 13.6% |

## Member utilization

1893 of 1996 synthetic members have 3+ claims and account for 98.1% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1583 | 17 | $50,008 |
| MBR-1200 | 15 | $20,251 |
| MBR-0297 | 15 | $5,095 |
| MBR-0963 | 14 | $60,406 |
| MBR-0675 | 14 | $37,792 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 444 | not medically necessary | 109 |
| HDHP | 413 | missing prior authorization | 99 |
| HMO | 432 | out-of-network provider | 103 |
| PPO | 405 | not medically necessary | 98 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3217 | 13.8% | 12.7% to 15.0% | no |
| HMO | 3170 | 13.6% | 12.5% to 14.9% | no |
| PPO | 3107 | 13.0% | 11.9% to 14.3% | no |
| HDHP | 3006 | 13.7% | 12.6% to 15.0% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $248 | $1,587 | $1,323 | $1,675 | $1,378 | $1,555 |
| HDHP | $322 | $2,000 | $1,883 | $1,691 | $1,673 | $1,934 |
| HMO | $273 | $1,793 | $1,709 | $1,554 | $1,613 | $1,511 |
| PPO | $242 | $1,423 | $1,600 | $1,268 | $1,752 | $1,867 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.6%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1341 | 13.1% | 11.4% to 15.0% | no |
| 43239 | 1313 | 14.3% | 12.5% to 16.3% | no |
| 99285 | 1307 | 13.6% | 11.9% to 15.6% | no |
| 99213 | 1279 | 13.4% | 11.6% to 15.3% | no |
| 80053 | 1257 | 13.1% | 11.3% to 15.0% | no |
| 85025 | 1255 | 13.5% | 11.7% to 15.5% | no |
| 99214 | 1247 | 13.6% | 11.8% to 15.7% | no |
| 70450 | 1243 | 12.6% | 10.9% to 14.6% | no |
| 97110 | 1235 | 13.9% | 12.0% to 15.9% | no |
| 27447 | 1023 | 14.7% | 12.6% to 17.0% | no |

## Denial-reason mix by procedure

Among 1694 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 33.11, df = 36, p = 0.6068, Cramer's V = 0.0699. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1125 | 22.5% | 15.5% | $1,606 |
| 27447 | 873 | 22.8% | 15.4% | $19,188 |
| 93000 | 1165 | 22.4% | 15.3% | $77 |
| 99213 | 1108 | 22.6% | 15.3% | $93 |
| 99285 | 1129 | 22.4% | 15.2% | $823 |
| 97110 | 1064 | 22.4% | 15.2% | $93 |
| 85025 | 1086 | 22.3% | 15.1% | $41 |
| 70450 | 1086 | 22.7% | 15.1% | $508 |
| 99214 | 1077 | 22.4% | 15.1% | $130 |
| 80053 | 1093 | 21.9% | 15.0% | $62 |

## Member denial experience

Members with 3+ claims (1893). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 787 | 41.6% |
| 1 denial | 683 | 36.1% |
| 2+ denials | 423 | 22.4% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2232 | 281 | 12.6% | out-of-network provider |
| 18-29 | 1957 | 245 | 12.5% | not medically necessary |
| 30-44 | 2027 | 263 | 13.0% | out-of-network provider |
| 45-59 | 2039 | 280 | 13.7% | out-of-network provider |
| 60-74 | 2142 | 296 | 13.8% | not medically necessary |
| 75+ | 2103 | 329 | 15.6% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +460.1% | +435.4% | +1.26 pp |
| 2026-10 | +13.2% | +9.1% | +1.30 pp |
| 2026-11 | -16.0% | -10.1% | -1.06 pp |

## Potential duplicate services

348 groups share a member, procedure and service date (review queue, not a quality failure).

| Member | Procedure | Date | Claims | Paid |
| --- | --- | --- | ---: | ---: |
| MBR-1973 | 27447 | 2026-10-13 | 3 | $55,302 |
| MBR-0743 | 27447 | 2026-08-29 | 2 | $54,807 |
| MBR-0327 | 27447 | 2026-11-03 | 2 | $40,452 |
| MBR-0257 | 27447 | 2026-11-30 | 2 | $40,181 |
| MBR-1833 | 27447 | 2026-10-10 | 2 | $38,295 |

## Cost by age band

![Average paid by age band](age_band_costs.png)

![Monthly billed vs paid](monthly_financials.png)

![Denial reasons](denial_reasons.png)

Synthetic data generated by `healthdata.claims.ClaimGenerator`. Codes, plan types and payment rules are illustrative examples, not authoritative coding or adjudication logic. Not medical, financial or insurance advice.

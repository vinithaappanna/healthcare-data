# Healthcare Data - claims pipeline report

Generated 2026-12-08 15:40 UTC. All data is synthetic - no real member, patient or plan information.

**10340 claims** in store. Billed $24,961,790, paid $14,125,186, denied 1388 overall.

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
| 2026-09 | 3196 | $7,536,766 | $5,770,453 | $4,362,651 | 13.4% |
| 2026-10 | 3343 | $7,691,543 | $5,856,794 | $4,195,490 | 14.1% |
| 2026-11 | 2686 | $6,963,353 | $5,342,476 | $3,941,694 | 13.2% |
| 2026-12 | 115 | $204,806 | $156,751 | $105,805 | 17.4% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.2% |
| 2025-12 | 44 | 0.4% |
| 2026-01 | 31 | 0.3% |
| 2026-02 | 32 | 0.3% |
| 2026-03 | 45 | 0.4% |
| 2026-04 | 48 | 0.5% |
| 2026-05 | 43 | 0.4% |
| 2026-06 | 46 | 0.4% |
| 2026-07 | 47 | 0.4% |
| 2026-08 | 646 | 6.2% |
| 2026-09 | 3196 | 30.9% |
| 2026-10 (largest) | 3343 | 32.3% |
| 2026-11 | 2686 | 26.0% |
| 2026-12 | 115 | 1.1% |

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
| 2026-09 | generated | 1598 | 50.7% | 12.8% |
| 2026-09 | regenerated | 1553 | 49.3% | 11.5% |
| 2026-10 | generated | 1738 | 52.5% | 14.4% |
| 2026-10 | regenerated | 1571 | 47.5% | 12.0% |
| 2026-11 | generated | 1645 | 61.7% | 13.9% |
| 2026-11 | regenerated | 1022 | 38.3% | 10.6% |
| 2026-12 | generated | 115 | 100.0% | 17.4% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1827 | $2,448 | $2,576,813 | 12.1% |
| J06.9 | Acute upper respiratory infection | 1812 | $2,390 | $2,422,970 | 14.4% |
| R51 | Headache | 1814 | $2,415 | $2,364,281 | 14.0% |
| Z00.00 | General adult medical exam | 1352 | $2,955 | $2,289,558 | 13.7% |
| M54.5 | Low back pain | 1810 | $2,158 | $2,261,081 | 13.2% |
| E11.9 | Type 2 diabetes without complications | 1725 | $2,248 | $2,210,483 | 13.3% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 218 | 12.4% | $10,069 |
| R51 | 93000 | 216 | 12.0% | $12,382 |
| J06.9 | 93000 | 205 | 12.7% | $12,000 |
| M54.5 | 85025 | 204 | 13.7% | $6,185 |
| R51 | 43239 | 203 | 16.3% | $238,457 |
| J06.9 | 99285 | 201 | 12.4% | $121,253 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 7937 | 76.8% | $19,022,162 | $12,470,756 |
| adjusted | 1015 | 9.8% | $2,573,842 | $1,654,430 |
| denied | 1388 | 13.4% | $3,365,786 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 428 | missing prior authorization | 26.4% |
| 2026-10 | 473 | missing prior authorization | 26.6% |
| 2026-11 | 355 | timely filing exceeded | 25.1% |
| 2026-12 | 20 | duplicate claim | 25.0% |

## Denial reasons

- out-of-network provider (325)
- missing prior authorization (319)
- not medically necessary (316)
- timely filing exceeded (305)
- duplicate claim (123)

## Plan mix

- EPO: 2640
- HMO: 2634
- PPO: 2542
- HDHP: 2524

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2640 | 14.0% | 54.6% |
| HMO | 2634 | 13.6% | 56.8% |
| PPO | 2542 | 12.7% | 55.2% |
| HDHP | 2524 | 13.5% | 59.5% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2220 | 22.7% | 16.2% |
| HMO | 2277 | 22.6% | 15.5% |
| EPO | 2271 | 23.6% | 15.3% |
| HDHP | 2184 | 22.3% | 14.4% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $3,365,786.12 | 13.5% |
| Network discount | $4,911,569.70 | 19.7% |
| Member share | $2,559,248.49 | 10.2% |
| Plan paid | $14,125,185.75 | 56.6% |
| Total billed | $24,961,790.06 | 100.0% |

Unreconciled difference: $-0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2524 | $149.63 | $2,671.48 | $32,546.19 |
| PPO | 2542 | $148.94 | $2,538.34 | $32,291.21 |
| HMO | 2634 | $148.97 | $2,614.92 | $32,026.71 |
| EPO | 2640 | $145.24 | $2,500.62 | $31,209.03 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 10340 claims: chi2 = 1.991, df = 3, p = 0.5743. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 10340 claims: chi2 = 11.075, df = 5, p = 0.0499. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1988 members with claims: mean 5.201, variance 5.323, variance-to-mean ratio 1.023. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.34 | 1.53x |
| CLM-61120-B09-000001 | 80053 | 119.59 | 78.16 | 1.53x |
| CLM-61120-B10-000020 | 80053 | 119.28 | 78.16 | 1.53x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 78.16 | 1.53x |
| CLM-61123-B06-000045 | 80053 | 119.45 | 78.16 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 2640 | 14.0% | 926,627.46 | 15.6% |
| PPO | 2542 | 12.7% | 907,164.50 | 14.8% |
| HMO | 2634 | 13.6% | 829,647.03 | 13.2% |
| HDHP | 2524 | 13.5% | 702,347.13 | 10.6% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 624 | 45.0% | 1,714,338.64 |
| network / coverage | 325 | 23.4% | 768,403.74 |
| clinical review | 316 | 22.8% | 674,653.10 |
| billing error | 123 | 8.9% | 208,390.64 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 7937 | 7937 | 84.9% | 77.5% |
| adjusted | 1015 | 1015 | 84.6% | 78.0% |
| denied | 1388 | 1266 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 305 | $885,755 | 26.3% | $2,904 |
| missing prior authorization | 319 | $828,584 | 24.6% | $2,597 |
| out-of-network provider | 325 | $768,404 | 22.8% | $2,364 |
| not medically necessary | 316 | $674,653 | 20.0% | $2,135 |
| duplicate claim | 123 | $208,391 | 6.2% | $1,694 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 273 (292 later claims)
- Later claims denied as duplicate: 123
- Later claims still paid: 155 ($290,853 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 62 | 3.1% | $89,556 | 0.6% |
| 2 claims | 170 | 8.6% | $444,438 | 3.1% |
| 3 claims | 265 | 13.3% | $990,773 | 7.0% |
| 4+ claims | 1491 | 75.0% | $12,600,418 | 89.2% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3051 | 29.5% | $118,604 | 0.8% | 13.4% |
| $100-$999 | 4800 | 46.4% | $875,864 | 6.2% | 13.5% |
| $1,000-$9,999 | 1674 | 16.2% | $1,701,149 | 12.0% | 13.2% |
| $10,000+ | 815 | 7.9% | $11,429,568 | 80.9% | 13.5% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 10,340 | 10,340 | yes |
| claims: plan mix | 10,340 | 10,340 | yes |
| claims: plan performance | 10,340 | 10,340 | yes |
| claims: age bands | 10,340 | 10,340 | yes |
| claims: cost per member | 10,340 | 10,340 | yes |
| paid $: monthly view | 14,125,185.75 | 14,125,185.75 | yes |
| paid $: age bands | 14,125,176.11 | 14,125,185.75 | yes |
| denied claims: reasons | 1,388 | 1,388 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 5203 |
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
| HDHP | 469 | 2524 | 5.38 | $8,419 |
| HMO | 506 | 2634 | 5.21 | $7,030 |
| PPO | 502 | 2542 | 5.06 | $6,730 |
| EPO | 511 | 2640 | 5.17 | $6,343 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0150 | 8 | 5 | 62.5% |
| MBR-1168 | 6 | 4 | 66.7% |
| MBR-0093 | 7 | 4 | 57.1% |
| MBR-0296 | 8 | 4 | 50.0% |
| MBR-0203 | 9 | 4 | 44.4% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 705 | $17,487,585 | $13,499,384 | 77.2% |
| 99214 | 889 | $149,421 | $115,574 | 77.3% |
| 43239 | 939 | $1,948,422 | $1,508,287 | 77.4% |
| 99213 | 917 | $110,024 | $85,280 | 77.5% |
| 70450 | 888 | $584,789 | $453,316 | 77.5% |
| 93000 | 974 | $96,998 | $75,220 | 77.5% |

## Paid-amount concentration

Share of total paid (10340 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 104 | 17.7% |
| top 5% | 517 | 66.5% |
| top 10% | 1034 | 85.1% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 325 | 93000 (13%), 99285 (13%), 80053 (12%) |
| missing prior authorization | 319 | 85025 (12%), 70450 (12%), 43239 (11%) |
| not medically necessary | 316 | 43239 (14%), 85025 (11%), 93000 (11%) |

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
| 27447 | 815 | $24,822 | $11,429,568 | 13.5% |
| 43239 | 1093 | $2,067 | $1,273,127 | 14.1% |
| 99285 | 1074 | $1,055 | $654,593 | 13.0% |
| 70450 | 1016 | $654 | $384,064 | 12.6% |
| 99214 | 1029 | $168 | $98,231 | 13.6% |

## Member utilization

1756 of 1988 synthetic members have 3+ claims and account for 96.2% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-0297 | 14 | $4,998 |
| MBR-1200 | 13 | $20,128 |
| MBR-0407 | 13 | $3,540 |
| MBR-1276 | 13 | $2,601 |
| MBR-0187 | 12 | $38,857 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 369 | not medically necessary | 89 |
| HDHP | 340 | missing prior authorization | 84 |
| HMO | 357 | timely filing exceeded | 86 |
| PPO | 322 | out-of-network provider | 78 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2640 | 14.0% | 12.7% to 15.3% | no |
| HMO | 2634 | 13.6% | 12.3% to 14.9% | no |
| PPO | 2542 | 12.7% | 11.4% to 14.0% | no |
| HDHP | 2524 | 13.5% | 12.2% to 14.9% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $234 | $1,372 | $1,182 | $1,616 | $1,471 | $1,588 |
| HDHP | $314 | $1,886 | $1,898 | $1,568 | $1,753 | $2,015 |
| HMO | $268 | $1,807 | $1,728 | $1,576 | $1,501 | $1,462 |
| PPO | $255 | $1,321 | $1,663 | $1,341 | $1,713 | $1,595 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.4%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1756). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 833 | 47.4% |
| 1 denial | 604 | 34.4% |
| 2+ denials | 319 | 18.2% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1811 | 223 | 12.3% | missing prior authorization |
| 18-29 | 1606 | 198 | 12.3% | out-of-network provider |
| 30-44 | 1699 | 222 | 13.1% | out-of-network provider |
| 45-59 | 1699 | 227 | 13.4% | out-of-network provider |
| 60-74 | 1774 | 245 | 13.8% | not medically necessary |
| 75+ | 1751 | 273 | 15.6% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +394.7% | +363.5% | +1.47 pp |
| 2026-10 | +4.6% | -3.8% | +0.76 pp |
| 2026-11 | -19.7% | -6.0% | -0.93 pp |

## Potential duplicate services

273 groups share a member, procedure and service date (review queue, not a quality failure).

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

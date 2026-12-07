# Healthcare Data - claims pipeline report

Generated 2026-12-07 14:25 UTC. All data is synthetic - no real member, patient or plan information.

**10040 claims** in store. Billed $24,172,331, paid $13,716,211, denied 1340 overall.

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
| 2026-09 | 3130 | $7,456,451 | $5,711,711 | $4,343,363 | 13.4% |
| 2026-10 | 3234 | $7,503,654 | $5,706,628 | $4,117,782 | 14.1% |
| 2026-11 | 2585 | $6,501,684 | $5,007,549 | $3,662,445 | 13.1% |
| 2026-12 | 91 | $145,220 | $111,132 | $73,075 | 16.5% |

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
| 2026-06 | 46 | 0.5% |
| 2026-07 | 47 | 0.5% |
| 2026-08 | 646 | 6.4% |
| 2026-09 | 3130 | 31.2% |
| 2026-10 (largest) | 3234 | 32.2% |
| 2026-11 | 2585 | 25.8% |
| 2026-12 | 91 | 0.9% |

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
| 2026-09 | generated | 1532 | 49.7% | 12.8% |
| 2026-09 | regenerated | 1553 | 50.3% | 11.5% |
| 2026-10 | generated | 1629 | 50.9% | 14.4% |
| 2026-10 | regenerated | 1571 | 49.1% | 12.0% |
| 2026-11 | generated | 1544 | 60.2% | 13.7% |
| 2026-11 | regenerated | 1022 | 39.8% | 10.6% |
| 2026-12 | generated | 91 | 100.0% | 16.5% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1760 | $2,463 | $2,487,974 | 12.2% |
| J06.9 | Acute upper respiratory infection | 1761 | $2,394 | $2,366,809 | 14.2% |
| R51 | Headache | 1769 | $2,355 | $2,270,982 | 13.9% |
| Z00.00 | General adult medical exam | 1309 | $2,976 | $2,243,277 | 13.6% |
| M54.5 | Low back pain | 1765 | $2,155 | $2,218,491 | 13.1% |
| E11.9 | Type 2 diabetes without complications | 1676 | $2,241 | $2,128,678 | 13.2% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 93000 | 215 | 12.1% | $12,328 |
| R51 | 80053 | 213 | 11.7% | $9,851 |
| J06.9 | 93000 | 205 | 12.7% | $12,000 |
| M54.5 | 85025 | 202 | 13.9% | $6,109 |
| R51 | 43239 | 198 | 16.7% | $229,784 |
| J06.9 | 99285 | 197 | 12.2% | $118,937 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 7717 | 76.9% | $18,448,352 | $12,095,152 |
| adjusted | 982 | 9.8% | $2,513,030 | $1,621,059 |
| denied | 1341 | 13.4% | $3,210,948 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 419 | missing prior authorization | 26.5% |
| 2026-10 | 456 | missing prior authorization | 26.8% |
| 2026-11 | 339 | timely filing exceeded | 24.8% |
| 2026-12 | 15 | timely filing exceeded | 26.7% |

## Denial reasons

- missing prior authorization (311)
- out-of-network provider (311)
- not medically necessary (307)
- timely filing exceeded (295)
- duplicate claim (117)

## Plan mix

- EPO: 2561
- HMO: 2546
- PPO: 2475
- HDHP: 2458

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2561 | 13.7% | 55.0% |
| HMO | 2546 | 13.6% | 56.8% |
| PPO | 2475 | 12.8% | 55.3% |
| HDHP | 2458 | 13.3% | 59.6% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2159 | 22.8% | 16.3% |
| HMO | 2200 | 22.5% | 15.3% |
| EPO | 2209 | 23.6% | 15.2% |
| HDHP | 2131 | 22.2% | 14.4% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $3,210,947.86 | 13.3% |
| Network discount | $4,769,409.33 | 19.7% |
| Member share | $2,475,762.56 | 10.2% |
| Plan paid | $13,716,210.86 | 56.7% |
| Total billed | $24,172,330.61 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2458 | $149.59 | $2,670.54 | $32,607.68 |
| PPO | 2475 | $149.13 | $2,541.88 | $32,240.21 |
| HMO | 2546 | $148.61 | $2,573.12 | $32,119.24 |
| EPO | 2561 | $145.02 | $2,500.16 | $31,196.38 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 10040 claims: chi2 = 1.201, df = 3, p = 0.7528. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 10040 claims: chi2 = 11.951, df = 5, p = 0.0355. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1986 members with claims: mean 5.055, variance 5.182, variance-to-mean ratio 1.025. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61120-B09-000001 | 80053 | 119.59 | 77.28 | 1.55x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 77.28 | 1.55x |
| CLM-61123-B06-000045 | 80053 | 119.45 | 77.28 | 1.55x |
| CLM-61123-B10-000003 | 80053 | 119.47 | 77.28 | 1.55x |
| CLM-61125-B09-000034 | 80053 | 119.92 | 77.28 | 1.55x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 2561 | 13.7% | 871,386.25 | 15.1% |
| PPO | 2475 | 12.8% | 869,581.98 | 14.5% |
| HMO | 2546 | 13.6% | 795,224.42 | 13.5% |
| HDHP | 2458 | 13.3% | 674,755.21 | 10.4% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 606 | 45.2% | 1,608,369.89 |
| network / coverage | 311 | 23.2% | 758,934.20 |
| clinical review | 307 | 22.9% | 656,606.21 |
| billing error | 117 | 8.7% | 187,037.56 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 7717 | 7717 | 84.9% | 77.5% |
| adjusted | 982 | 982 | 84.6% | 78.0% |
| denied | 1341 | 1225 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 295 | $818,851 | 25.5% | $2,776 |
| missing prior authorization | 311 | $789,519 | 24.6% | $2,539 |
| out-of-network provider | 311 | $758,934 | 23.6% | $2,440 |
| not medically necessary | 307 | $656,606 | 20.4% | $2,139 |
| duplicate claim | 117 | $187,038 | 5.8% | $1,599 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 262 (279 later claims)
- Later claims denied as duplicate: 117
- Later claims still paid: 150 ($251,801 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 71 | 3.6% | $90,238 | 0.7% |
| 2 claims | 187 | 9.4% | $513,369 | 3.7% |
| 3 claims | 276 | 13.9% | $950,048 | 6.9% |
| 4+ claims | 1452 | 73.1% | $12,162,556 | 88.7% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2965 | 29.5% | $115,370 | 0.8% | 13.2% |
| $100-$999 | 4661 | 46.4% | $848,638 | 6.2% | 13.5% |
| $1,000-$9,999 | 1626 | 16.2% | $1,649,431 | 12.0% | 13.2% |
| $10,000+ | 788 | 7.8% | $11,102,772 | 81.0% | 13.3% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 10,040 | 10,040 | yes |
| claims: plan mix | 10,040 | 10,040 | yes |
| claims: plan performance | 10,040 | 10,040 | yes |
| claims: age bands | 10,040 | 10,040 | yes |
| claims: cost per member | 10,040 | 10,040 | yes |
| paid $: monthly view | 13,716,210.86 | 13,716,210.86 | yes |
| paid $: age bands | 13,716,215.78 | 13,716,210.86 | yes |
| denied claims: reasons | 1,341 | 1,341 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 4903 |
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
| HDHP | 469 | 2458 | 5.24 | $8,244 |
| HMO | 505 | 2546 | 5.04 | $6,648 |
| PPO | 502 | 2475 | 4.93 | $6,603 |
| EPO | 510 | 2561 | 5.02 | $6,231 |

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
| 27447 | 683 | $16,976,391 | $13,103,569 | 77.2% |
| 99214 | 867 | $145,738 | $112,644 | 77.3% |
| 43239 | 909 | $1,884,314 | $1,458,208 | 77.4% |
| 99213 | 888 | $106,638 | $82,635 | 77.5% |
| 70450 | 860 | $565,772 | $438,682 | 77.5% |
| 93000 | 956 | $95,218 | $73,873 | 77.6% |

## Paid-amount concentration

Share of total paid (10040 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 101 | 17.8% |
| top 5% | 502 | 66.6% |
| top 10% | 1004 | 85.2% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 311 | 85025 (13%), 70450 (12%), 97110 (11%) |
| out-of-network provider | 311 | 93000 (13%), 99285 (13%), 80053 (12%) |
| not medically necessary | 307 | 43239 (14%), 85025 (11%), 93000 (11%) |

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
| 27447 | 788 | $24,854 | $11,102,772 | 13.3% |
| 43239 | 1057 | $2,065 | $1,230,372 | 14.0% |
| 99285 | 1043 | $1,059 | $638,324 | 12.8% |
| 70450 | 987 | $654 | $371,732 | 12.9% |
| 99214 | 1003 | $168 | $95,731 | 13.6% |

## Member utilization

1728 of 1986 synthetic members have 3+ claims and account for 95.6% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1200 | 13 | $20,128 |
| MBR-0297 | 13 | $4,937 |
| MBR-0407 | 13 | $3,540 |
| MBR-0187 | 12 | $38,857 |
| MBR-0220 | 12 | $26,131 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 352 | not medically necessary | 86 |
| HDHP | 327 | missing prior authorization | 83 |
| HMO | 346 | not medically necessary | 83 |
| PPO | 316 | out-of-network provider | 77 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2561 | 13.7% | 12.5% to 15.1% | no |
| HMO | 2546 | 13.6% | 12.3% to 15.0% | no |
| PPO | 2475 | 12.8% | 11.5% to 14.1% | no |
| HDHP | 2458 | 13.3% | 12.0% to 14.7% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $232 | $1,392 | $1,166 | $1,645 | $1,483 | $1,627 |
| HDHP | $316 | $1,909 | $1,886 | $1,529 | $1,774 | $2,068 |
| HMO | $271 | $1,819 | $1,600 | $1,578 | $1,467 | $1,406 |
| PPO | $257 | $1,339 | $1,646 | $1,361 | $1,697 | $1,640 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.4%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1728). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 835 | 48.3% |
| 1 denial | 592 | 34.3% |
| 2+ denials | 301 | 17.4% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1752 | 211 | 12.0% | missing prior authorization |
| 18-29 | 1568 | 192 | 12.2% | out-of-network provider |
| 30-44 | 1650 | 217 | 13.2% | out-of-network provider |
| 45-59 | 1650 | 216 | 13.1% | out-of-network provider |
| 60-74 | 1725 | 242 | 14.0% | not medically necessary |
| 75+ | 1695 | 263 | 15.5% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +384.5% | +361.5% | +1.47 pp |
| 2026-10 | +3.3% | -5.2% | +0.71 pp |
| 2026-11 | -20.1% | -11.1% | -0.99 pp |

## Potential duplicate services

262 groups share a member, procedure and service date (review queue, not a quality failure).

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

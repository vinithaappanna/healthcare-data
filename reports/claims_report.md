# Healthcare Data - claims pipeline report

Generated 2026-12-07 09:25 UTC. All data is synthetic - no real member, patient or plan information.

**9980 claims** in store. Billed $23,996,125, paid $13,612,009, denied 1332 overall.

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
| 2026-09 | 3112 | $7,433,931 | $5,697,301 | $4,330,871 | 13.3% |
| 2026-10 | 3214 | $7,414,813 | $5,636,864 | $4,061,914 | 14.1% |
| 2026-11 | 2567 | $6,459,064 | $4,974,476 | $3,638,826 | 13.1% |
| 2026-12 | 87 | $122,994 | $96,735 | $60,853 | 17.2% |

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
| 2026-08 | 646 | 6.5% |
| 2026-09 | 3112 | 31.2% |
| 2026-10 (largest) | 3214 | 32.2% |
| 2026-11 | 2567 | 25.7% |
| 2026-12 | 87 | 0.9% |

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
| 2026-09 | generated | 1514 | 49.4% | 12.6% |
| 2026-09 | regenerated | 1553 | 50.6% | 11.5% |
| 2026-10 | generated | 1609 | 50.6% | 14.4% |
| 2026-10 | regenerated | 1571 | 49.4% | 12.0% |
| 2026-11 | generated | 1526 | 59.9% | 13.8% |
| 2026-11 | regenerated | 1022 | 40.1% | 10.6% |
| 2026-12 | generated | 87 | 100.0% | 17.2% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1749 | $2,465 | $2,474,948 | 12.2% |
| J06.9 | Acute upper respiratory infection | 1753 | $2,366 | $2,329,647 | 14.3% |
| R51 | Headache | 1754 | $2,361 | $2,255,957 | 13.9% |
| M54.5 | Low back pain | 1756 | $2,164 | $2,216,160 | 13.2% |
| Z00.00 | General adult medical exam | 1297 | $2,964 | $2,207,899 | 13.5% |
| E11.9 | Type 2 diabetes without complications | 1671 | $2,245 | $2,127,398 | 13.2% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 213 | 11.7% | $9,851 |
| R51 | 93000 | 210 | 11.4% | $12,124 |
| J06.9 | 93000 | 204 | 12.8% | $11,901 |
| M54.5 | 85025 | 200 | 14.0% | $6,077 |
| J06.9 | 99285 | 196 | 12.2% | $118,247 |
| R51 | 43239 | 196 | 16.8% | $227,061 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 7672 | 76.9% | $18,299,327 | $12,003,434 |
| adjusted | 976 | 9.8% | $2,491,121 | $1,608,575 |
| denied | 1332 | 13.4% | $3,205,676 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 414 | missing prior authorization | 26.8% |
| 2026-10 | 454 | missing prior authorization | 26.9% |
| 2026-11 | 337 | timely filing exceeded | 24.9% |
| 2026-12 | 15 | timely filing exceeded | 26.7% |

## Denial reasons

- missing prior authorization (310)
- out-of-network provider (309)
- not medically necessary (305)
- timely filing exceeded (293)
- duplicate claim (115)

## Plan mix

- EPO: 2547
- HMO: 2526
- PPO: 2463
- HDHP: 2444

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2547 | 13.7% | 55.0% |
| HMO | 2526 | 13.6% | 56.8% |
| PPO | 2463 | 12.8% | 55.3% |
| HDHP | 2444 | 13.3% | 59.6% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2149 | 22.7% | 16.3% |
| EPO | 2198 | 23.5% | 15.2% |
| HMO | 2182 | 22.6% | 15.2% |
| HDHP | 2119 | 22.2% | 14.4% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $3,205,676.50 | 13.4% |
| Network discount | $4,725,687.63 | 19.7% |
| Member share | $2,452,751.71 | 10.2% |
| Plan paid | $13,612,008.89 | 56.7% |
| Total billed | $23,996,124.73 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2444 | $149.59 | $2,642.13 | $32,618.95 |
| PPO | 2463 | $149.43 | $2,542.02 | $32,258.76 |
| HMO | 2526 | $148.76 | $2,577.92 | $32,148.53 |
| EPO | 2547 | $145.21 | $2,500.16 | $31,204.81 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 9980 claims: chi2 = 1.206, df = 3, p = 0.7515. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 9980 claims: chi2 = 11.24, df = 5, p = 0.0468. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1986 members with claims: mean 5.025, variance 5.148, variance-to-mean ratio 1.024. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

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
| EPO | 2547 | 13.7% | 871,081.45 | 15.1% |
| PPO | 2463 | 12.8% | 869,420.71 | 14.5% |
| HMO | 2526 | 13.6% | 795,019.60 | 13.5% |
| HDHP | 2444 | 13.3% | 670,154.74 | 10.5% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 603 | 45.3% | 1,603,666.08 |
| network / coverage | 309 | 23.2% | 758,756.27 |
| clinical review | 305 | 22.9% | 656,382.15 |
| billing error | 115 | 8.6% | 186,872.00 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 7672 | 7672 | 84.9% | 77.5% |
| adjusted | 976 | 976 | 84.6% | 78.0% |
| denied | 1332 | 1218 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 293 | $816,851 | 25.5% | $2,788 |
| missing prior authorization | 310 | $786,815 | 24.5% | $2,538 |
| out-of-network provider | 309 | $758,756 | 23.7% | $2,456 |
| not medically necessary | 305 | $656,382 | 20.5% | $2,152 |
| duplicate claim | 115 | $186,872 | 5.8% | $1,625 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 260 (277 later claims)
- Later claims denied as duplicate: 115
- Later claims still paid: 150 ($251,801 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 75 | 3.8% | $90,727 | 0.7% |
| 2 claims | 191 | 9.6% | $504,472 | 3.7% |
| 3 claims | 275 | 13.9% | $970,843 | 7.1% |
| 4+ claims | 1445 | 72.8% | $12,045,967 | 88.5% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2946 | 29.5% | $114,736 | 0.8% | 13.2% |
| $100-$999 | 4636 | 46.5% | $845,001 | 6.2% | 13.5% |
| $1,000-$9,999 | 1616 | 16.2% | $1,641,043 | 12.1% | 13.1% |
| $10,000+ | 782 | 7.8% | $11,011,229 | 80.9% | 13.4% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 9,980 | 9,980 | yes |
| claims: plan mix | 9,980 | 9,980 | yes |
| claims: plan performance | 9,980 | 9,980 | yes |
| claims: age bands | 9,980 | 9,980 | yes |
| claims: cost per member | 9,980 | 9,980 | yes |
| paid $: monthly view | 13,612,008.89 | 13,612,008.89 | yes |
| paid $: age bands | 13,612,010.62 | 13,612,008.89 | yes |
| denied claims: reasons | 1,332 | 1,332 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 4843 |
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
| HDHP | 469 | 2444 | 5.21 | $8,131 |
| HMO | 505 | 2526 | 5.00 | $6,601 |
| PPO | 502 | 2463 | 4.91 | $6,578 |
| EPO | 510 | 2547 | 4.99 | $6,202 |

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
| 27447 | 677 | $16,825,031 | $12,991,261 | 77.2% |
| 99214 | 864 | $145,214 | $112,258 | 77.3% |
| 43239 | 904 | $1,874,897 | $1,450,705 | 77.4% |
| 99213 | 883 | $106,013 | $82,191 | 77.5% |
| 70450 | 856 | $563,230 | $436,704 | 77.5% |
| 93000 | 947 | $94,298 | $73,161 | 77.6% |

## Paid-amount concentration

Share of total paid (9980 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 100 | 17.8% |
| top 5% | 499 | 66.7% |
| top 10% | 998 | 85.1% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 310 | 85025 (13%), 70450 (12%), 97110 (11%) |
| out-of-network provider | 309 | 93000 (13%), 99285 (13%), 80053 (12%) |
| not medically necessary | 305 | 43239 (14%), 85025 (11%), 93000 (11%) |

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
| 27447 | 782 | $24,851 | $11,011,229 | 13.4% |
| 43239 | 1050 | $2,065 | $1,223,975 | 13.9% |
| 99285 | 1039 | $1,058 | $635,730 | 12.9% |
| 70450 | 983 | $654 | $370,025 | 12.9% |
| 99214 | 999 | $168 | $95,418 | 13.5% |

## Member utilization

1720 of 1986 synthetic members have 3+ claims and account for 95.6% of paid dollars.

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
| EPO | 349 | not medically necessary | 85 |
| HDHP | 325 | missing prior authorization | 82 |
| HMO | 344 | not medically necessary | 83 |
| PPO | 314 | out-of-network provider | 76 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2547 | 13.7% | 12.4% to 15.1% | no |
| HMO | 2526 | 13.6% | 12.3% to 15.0% | no |
| PPO | 2463 | 12.8% | 11.5% to 14.1% | no |
| HDHP | 2444 | 13.3% | 12.0% to 14.7% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $232 | $1,397 | $1,170 | $1,628 | $1,483 | $1,643 |
| HDHP | $317 | $1,881 | $1,886 | $1,456 | $1,782 | $2,078 |
| HMO | $272 | $1,785 | $1,623 | $1,586 | $1,476 | $1,410 |
| PPO | $258 | $1,342 | $1,654 | $1,361 | $1,705 | $1,627 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.4%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1720). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 833 | 48.4% |
| 1 denial | 588 | 34.2% |
| 2+ denials | 299 | 17.4% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1742 | 210 | 12.1% | missing prior authorization |
| 18-29 | 1558 | 192 | 12.3% | out-of-network provider |
| 30-44 | 1639 | 214 | 13.1% | out-of-network provider |
| 45-59 | 1640 | 215 | 13.1% | out-of-network provider |
| 60-74 | 1718 | 241 | 14.0% | not medically necessary |
| 75+ | 1683 | 260 | 15.4% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +381.7% | +360.2% | +1.38 pp |
| 2026-10 | +3.3% | -6.2% | +0.83 pp |
| 2026-11 | -20.1% | -10.4% | -1.00 pp |

## Potential duplicate services

260 groups share a member, procedure and service date (review queue, not a quality failure).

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

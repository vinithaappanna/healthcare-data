# Healthcare Data - claims pipeline report

Generated 2026-12-04 06:15 UTC. All data is synthetic - no real member, patient or plan information.

**9080 claims** in store. Billed $22,162,491, paid $12,537,942, denied 1210 overall.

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
| 2026-09 | 2895 | $6,761,444 | $5,189,660 | $3,932,695 | 13.3% |
| 2026-10 | 2903 | $7,012,109 | $5,332,057 | $3,807,001 | 14.4% |
| 2026-11 | 2256 | $5,791,465 | $4,452,803 | $3,257,462 | 12.8% |
| 2026-12 | 26 | $32,152 | $26,494 | $21,239 | 23.1% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.2% |
| 2025-12 | 44 | 0.5% |
| 2026-01 | 31 | 0.3% |
| 2026-02 | 32 | 0.4% |
| 2026-03 | 45 | 0.5% |
| 2026-04 | 48 | 0.5% |
| 2026-05 | 43 | 0.5% |
| 2026-06 | 46 | 0.5% |
| 2026-07 | 47 | 0.5% |
| 2026-08 | 646 | 7.1% |
| 2026-09 | 2895 | 31.9% |
| 2026-10 (largest) | 2903 | 32.0% |
| 2026-11 | 2256 | 24.9% |
| 2026-12 | 26 | 0.3% |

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
| 2026-09 | generated | 1297 | 45.5% | 12.4% |
| 2026-09 | regenerated | 1553 | 54.5% | 11.5% |
| 2026-10 | generated | 1298 | 45.2% | 15.2% |
| 2026-10 | regenerated | 1571 | 54.8% | 12.0% |
| 2026-11 | generated | 1215 | 54.3% | 13.4% |
| 2026-11 | regenerated | 1022 | 45.7% | 10.6% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1594 | $2,546 | $2,321,005 | 12.4% |
| R51 | Headache | 1604 | $2,470 | $2,140,174 | 13.8% |
| J06.9 | Acute upper respiratory infection | 1596 | $2,348 | $2,101,906 | 14.0% |
| Z00.00 | General adult medical exam | 1185 | $3,042 | $2,082,004 | 13.7% |
| M54.5 | Low back pain | 1585 | $2,175 | $2,023,147 | 12.9% |
| E11.9 | Type 2 diabetes without complications | 1516 | $2,205 | $1,869,706 | 13.3% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 198 | 13.1% | $11,398 |
| R51 | 80053 | 192 | 12.5% | $8,829 |
| R51 | 93000 | 190 | 10.0% | $11,049 |
| R51 | 43239 | 182 | 17.6% | $208,546 |
| M54.5 | 85025 | 179 | 14.0% | $5,478 |
| J06.9 | 99285 | 177 | 12.4% | $105,002 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 6981 | 76.9% | $16,717,807 | $10,983,405 |
| adjusted | 888 | 9.8% | $2,399,909 | $1,554,537 |
| denied | 1211 | 13.3% | $3,044,775 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 384 | missing prior authorization | 26.8% |
| 2026-10 | 419 | missing prior authorization | 27.2% |
| 2026-11 | 290 | out-of-network provider | 24.8% |

## Denial reasons

- missing prior authorization (287)
- out-of-network provider (285)
- not medically necessary (281)
- timely filing exceeded (267)
- duplicate claim (91)

## Plan mix

- EPO: 2315
- HMO: 2268
- HDHP: 2252
- PPO: 2245

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2315 | 13.7% | 54.4% |
| HMO | 2268 | 13.4% | 56.5% |
| HDHP | 2252 | 13.3% | 60.1% |
| PPO | 2245 | 12.9% | 55.0% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 1956 | 22.6% | 16.1% |
| EPO | 1997 | 23.5% | 15.2% |
| HMO | 1964 | 22.8% | 15.2% |
| HDHP | 1952 | 21.8% | 14.4% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $3,044,774.70 | 13.7% |
| Network discount | $4,329,185.65 | 19.5% |
| Member share | $2,250,588.74 | 10.2% |
| Plan paid | $12,537,942.12 | 56.6% |
| Total billed | $22,162,491.21 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2252 | $148.63 | $2,686.71 | $32,676.73 |
| PPO | 2245 | $150.57 | $2,604.99 | $32,665.97 |
| HMO | 2268 | $148.46 | $2,577.06 | $31,995.60 |
| EPO | 2315 | $145.32 | $2,543.91 | $31,233.82 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 9080 claims: chi2 = 0.747, df = 3, p = 0.8621. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 9080 claims: chi2 = 10.573, df = 5, p = 0.0605. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1975 members with claims: mean 4.597, variance 4.562, variance-to-mean ratio 0.992. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.38 | 1.53x |
| CLM-61120-B09-000001 | 80053 | 119.59 | 78.29 | 1.53x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 78.29 | 1.53x |
| CLM-61123-B06-000045 | 80053 | 119.45 | 78.29 | 1.53x |
| CLM-61123-B10-000003 | 80053 | 119.47 | 78.29 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 2315 | 13.7% | 862,678.60 | 16.1% |
| PPO | 2245 | 12.9% | 851,996.04 | 15.3% |
| HMO | 2268 | 13.4% | 715,544.38 | 13.7% |
| HDHP | 2252 | 13.3% | 614,555.68 | 10.2% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 554 | 45.8% | 1,508,250.97 |
| network / coverage | 285 | 23.5% | 709,895.41 |
| clinical review | 281 | 23.2% | 647,031.71 |
| billing error | 91 | 7.5% | 179,596.61 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 6981 | 6981 | 84.9% | 77.5% |
| adjusted | 888 | 888 | 84.5% | 78.1% |
| denied | 1211 | 1121 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 287 | $757,190 | 24.9% | $2,638 |
| timely filing exceeded | 267 | $751,061 | 24.7% | $2,813 |
| out-of-network provider | 285 | $709,895 | 23.3% | $2,491 |
| not medically necessary | 281 | $647,032 | 21.2% | $2,303 |
| duplicate claim | 91 | $179,597 | 5.9% | $1,974 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 223 (235 later claims)
- Later claims denied as duplicate: 91
- Later claims still paid: 132 ($249,117 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 110 | 5.6% | $123,137 | 1.0% |
| 2 claims | 226 | 11.4% | $516,600 | 4.1% |
| 3 claims | 314 | 15.9% | $1,212,247 | 9.7% |
| 4+ claims | 1325 | 67.1% | $10,685,958 | 85.2% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2668 | 29.4% | $103,629 | 0.8% | 13.1% |
| $100-$999 | 4222 | 46.5% | $773,514 | 6.2% | 13.3% |
| $1,000-$9,999 | 1464 | 16.1% | $1,477,797 | 11.8% | 13.7% |
| $10,000+ | 726 | 8.0% | $10,183,002 | 81.2% | 13.8% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 9,080 | 9,080 | yes |
| claims: plan mix | 9,080 | 9,080 | yes |
| claims: plan performance | 9,080 | 9,080 | yes |
| claims: age bands | 9,080 | 9,080 | yes |
| claims: cost per member | 9,080 | 9,080 | yes |
| paid $: monthly view | 12,537,942.12 | 12,537,942.12 | yes |
| paid $: age bands | 12,537,928.77 | 12,537,942.12 | yes |
| denied claims: reasons | 1,211 | 1,211 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 3943 |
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
| HDHP | 468 | 2252 | 4.81 | $7,698 |
| PPO | 500 | 2245 | 4.49 | $6,126 |
| HMO | 501 | 2268 | 4.53 | $5,899 |
| EPO | 506 | 2315 | 4.58 | $5,765 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0093 | 6 | 4 | 66.7% |
| MBR-1168 | 6 | 4 | 66.7% |
| MBR-0203 | 8 | 4 | 50.0% |
| MBR-0296 | 8 | 4 | 50.0% |
| MBR-1416 | 8 | 4 | 50.0% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 817 | $1,696,117 | $1,311,162 | 77.3% |
| 99214 | 796 | $133,726 | $103,380 | 77.3% |
| 27447 | 626 | $15,525,325 | $12,005,771 | 77.3% |
| 93000 | 863 | $85,787 | $66,342 | 77.3% |
| 85025 | 796 | $42,007 | $32,529 | 77.4% |
| 99213 | 798 | $95,861 | $74,248 | 77.5% |

## Paid-amount concentration

Share of total paid (9080 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 91 | 17.6% |
| top 5% | 454 | 66.2% |
| top 10% | 908 | 85.3% |

Gini coefficient of paid per claim: **0.873** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 287 | 70450 (13%), 85025 (12%), 97110 (12%) |
| out-of-network provider | 285 | 80053 (13%), 99285 (13%), 93000 (12%) |
| not medically necessary | 281 | 43239 (15%), 99285 (12%), 93000 (12%) |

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
| 27447 | 726 | $24,822 | $10,183,002 | 13.8% |
| 43239 | 953 | $2,065 | $1,106,994 | 14.3% |
| 99285 | 947 | $1,055 | $571,570 | 13.4% |
| 70450 | 893 | $654 | $338,925 | 12.7% |
| 99214 | 913 | $168 | $87,887 | 12.8% |

## Member utilization

1639 of 1975 synthetic members have 3+ claims and account for 94.9% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1200 | 13 | $20,128 |
| MBR-0297 | 13 | $4,937 |
| MBR-0407 | 13 | $3,540 |
| MBR-0187 | 12 | $38,857 |
| MBR-1067 | 11 | $13,850 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 318 | not medically necessary | 79 |
| HDHP | 300 | missing prior authorization | 78 |
| HMO | 304 | not medically necessary | 75 |
| PPO | 289 | out-of-network provider | 70 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2315 | 13.7% | 12.4% to 15.2% | no |
| HMO | 2268 | 13.4% | 12.1% to 14.9% | no |
| HDHP | 2252 | 13.3% | 12.0% to 14.8% | no |
| PPO | 2245 | 12.9% | 11.6% to 14.3% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $232 | $1,359 | $1,216 | $1,617 | $1,561 | $1,666 |
| HDHP | $334 | $1,963 | $1,814 | $1,494 | $1,872 | $2,171 |
| HMO | $266 | $1,765 | $1,486 | $1,641 | $1,502 | $1,397 |
| PPO | $252 | $1,402 | $1,707 | $1,425 | $1,641 | $1,647 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.3%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1639). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 829 | 50.6% |
| 1 denial | 551 | 33.6% |
| 2+ denials | 259 | 15.8% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1584 | 187 | 11.8% | missing prior authorization |
| 18-29 | 1394 | 175 | 12.6% | out-of-network provider |
| 30-44 | 1508 | 202 | 13.4% | out-of-network provider |
| 45-59 | 1491 | 197 | 13.2% | out-of-network provider |
| 60-74 | 1574 | 212 | 13.5% | not medically necessary |
| 75+ | 1529 | 238 | 15.6% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +348.1% | +317.9% | +1.34 pp |
| 2026-10 | +0.3% | -3.2% | +1.17 pp |
| 2026-11 | -22.3% | -14.4% | -1.58 pp |

## Potential duplicate services

223 groups share a member, procedure and service date (review queue, not a quality failure).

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

# Healthcare Data - claims pipeline report

Generated 2026-12-12 14:49 UTC. All data is synthetic - no real member, patient or plan information.

**11480 claims** in store. Billed $28,252,994, paid $15,829,295, denied 1560 overall.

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
| 2026-09 | 3421 | $8,171,034 | $6,276,589 | $4,757,326 | 13.2% |
| 2026-10 | 3746 | $9,069,278 | $6,914,265 | $4,930,976 | 14.4% |
| 2026-11 | 3097 | $7,884,671 | $6,033,525 | $4,364,108 | 13.6% |
| 2026-12 | 216 | $562,689 | $418,666 | $257,339 | 16.7% |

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
| 2026-08 | 646 | 5.6% |
| 2026-09 | 3421 | 29.8% |
| 2026-10 (largest) | 3746 | 32.6% |
| 2026-11 | 3097 | 27.0% |
| 2026-12 | 216 | 1.9% |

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
| 2026-09 | generated | 1823 | 54.0% | 12.5% |
| 2026-09 | regenerated | 1553 | 46.0% | 11.5% |
| 2026-10 | generated | 2141 | 57.7% | 14.9% |
| 2026-10 | regenerated | 1571 | 42.3% | 12.0% |
| 2026-11 | generated | 2056 | 66.8% | 14.2% |
| 2026-11 | regenerated | 1022 | 33.2% | 10.6% |
| 2026-12 | generated | 216 | 100.0% | 16.7% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2024 | $2,492 | $2,895,698 | 12.6% |
| J06.9 | Acute upper respiratory infection | 1981 | $2,438 | $2,662,840 | 14.3% |
| M54.5 | Low back pain | 2031 | $2,252 | $2,660,533 | 13.3% |
| Z00.00 | General adult medical exam | 1520 | $2,978 | $2,588,996 | 13.9% |
| R51 | Headache | 2016 | $2,399 | $2,576,204 | 14.2% |
| E11.9 | Type 2 diabetes without complications | 1908 | $2,330 | $2,445,024 | 13.3% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 2031 | 13.3% | 11.9% to 14.8% | no |
| I10 | 2024 | 12.6% | 11.2% to 14.1% | no |
| R51 | 2016 | 14.2% | 12.8% to 15.8% | no |
| J06.9 | 1981 | 14.3% | 12.9% to 16.0% | no |
| E11.9 | 1908 | 13.3% | 11.9% to 14.9% | no |
| Z00.00 | 1520 | 13.9% | 12.2% to 15.7% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 241 | 12.9% | $11,095 |
| R51 | 93000 | 235 | 11.9% | $13,565 |
| R51 | 43239 | 227 | 15.9% | $265,319 |
| M54.5 | 85025 | 225 | 13.3% | $6,843 |
| M54.5 | 43239 | 222 | 14.4% | $251,627 |
| J06.9 | 99285 | 220 | 13.2% | $132,592 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 8797 | 76.6% | $21,501,825 | $14,082,310 |
| adjusted | 1123 | 9.8% | $2,720,071 | $1,746,985 |
| denied | 1560 | 13.6% | $4,031,097 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 451 | missing prior authorization | 26.2% |
| 2026-10 | 541 | missing prior authorization | 26.6% |
| 2026-11 | 420 | out-of-network provider | 24.5% |
| 2026-12 | 36 | not medically necessary | 30.6% |

## Denial reasons

- out-of-network provider (365)
- not medically necessary (363)
- missing prior authorization (356)
- timely filing exceeded (330)
- duplicate claim (146)

## Plan mix

- EPO: 2947
- HMO: 2920
- PPO: 2851
- HDHP: 2762

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2947 | 13.8% | 54.6% |
| HMO | 2920 | 13.6% | 56.0% |
| PPO | 2851 | 13.2% | 54.3% |
| HDHP | 2762 | 13.8% | 59.0% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2476 | 22.8% | 16.4% |
| HMO | 2523 | 22.7% | 15.6% |
| EPO | 2539 | 23.3% | 15.2% |
| HDHP | 2382 | 22.2% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $4,031,097.37 | 14.3% |
| Network discount | $5,508,711.51 | 19.5% |
| Member share | $2,883,889.74 | 10.2% |
| Plan paid | $15,829,295.16 | 56.0% |
| Total billed | $28,252,993.78 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 2851 | $148.95 | $2,541.28 | $32,504.95 |
| HMO | 2920 | $149.07 | $2,631.38 | $32,415.03 |
| HDHP | 2762 | $151.95 | $2,691.72 | $32,318.24 |
| EPO | 2947 | $146.41 | $2,528.81 | $31,424.18 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 11480 claims: chi2 = 0.692, df = 3, p = 0.875. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 11480 claims: chi2 = 12.533, df = 5, p = 0.0282. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1995 members with claims: mean 5.754, variance 5.882, variance-to-mean ratio 1.022. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.36 | 1.53x |
| CLM-61208-B04-000046 | 85025 | 79.86 | 52.36 | 1.53x |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.36 | 1.52x |
| CLM-61118-B03-000014 | 85025 | 79.58 | 52.36 | 1.52x |
| CLM-61120-B09-000001 | 80053 | 119.59 | 78.88 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| PPO | 2851 | 13.2% | 1,104,377.99 | 15.8% |
| EPO | 2947 | 13.8% | 1,078,735.75 | 16.0% |
| HMO | 2920 | 13.6% | 1,023,866.67 | 14.2% |
| HDHP | 2762 | 13.8% | 824,116.96 | 11.2% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 686 | 44.0% | 1,990,411.92 |
| network / coverage | 365 | 23.4% | 911,344.86 |
| clinical review | 363 | 23.3% | 882,767.44 |
| billing error | 146 | 9.4% | 246,573.15 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 8797 | 8797 | 84.9% | 77.5% |
| adjusted | 1123 | 1123 | 84.6% | 78.0% |
| denied | 1560 | 1415 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 330 | $1,020,429 | 25.3% | $3,092 |
| missing prior authorization | 356 | $969,983 | 24.1% | $2,725 |
| out-of-network provider | 365 | $911,345 | 22.6% | $2,497 |
| not medically necessary | 363 | $882,767 | 21.9% | $2,432 |
| duplicate claim | 146 | $246,573 | 6.1% | $1,689 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 313 (334 later claims)
- Later claims denied as duplicate: 146
- Later claims still paid: 172 ($317,818 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 39 | 1.9% | $79,315 | 0.5% |
| 2 claims | 113 | 5.7% | $334,309 | 2.1% |
| 3 claims | 205 | 10.3% | $780,975 | 4.9% |
| 4+ claims | 1638 | 82.1% | $14,634,696 | 92.5% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3348 | 29.2% | $130,043 | 0.8% | 13.4% |
| $100-$999 | 5339 | 46.5% | $977,202 | 6.2% | 13.7% |
| $1,000-$9,999 | 1872 | 16.3% | $1,896,727 | 12.0% | 13.4% |
| $10,000+ | 921 | 8.0% | $12,825,323 | 81.0% | 14.3% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 11,480 | 11,480 | yes |
| claims: plan mix | 11,480 | 11,480 | yes |
| claims: plan performance | 11,480 | 11,480 | yes |
| claims: age bands | 11,480 | 11,480 | yes |
| claims: cost per member | 11,480 | 11,480 | yes |
| paid $: monthly view | 15,829,295.16 | 15,829,295.16 | yes |
| paid $: age bands | 15,829,297.05 | 15,829,295.16 | yes |
| denied claims: monthly view | 1,560 | 1,560 | yes |
| denied claims: reasons | 1,560 | 1,560 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 6343 |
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
| HDHP | 470 | 2762 | 5.88 | $9,215 |
| HMO | 508 | 2920 | 5.75 | $7,920 |
| PPO | 504 | 2851 | 5.66 | $7,535 |
| EPO | 513 | 2947 | 5.74 | $7,168 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0150 | 9 | 5 | 55.6% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-1168 | 6 | 4 | 66.7% |
| MBR-0752 | 7 | 4 | 57.1% |
| MBR-0093 | 8 | 4 | 50.0% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 789 | $19,647,016 | $15,166,748 | 77.2% |
| 70450 | 1005 | $660,578 | $511,447 | 77.4% |
| 99214 | 988 | $165,706 | $128,292 | 77.4% |
| 93000 | 1063 | $105,981 | $82,093 | 77.5% |
| 43239 | 1042 | $2,163,100 | $1,676,120 | 77.5% |
| 99213 | 999 | $119,899 | $92,968 | 77.5% |

## Paid-amount concentration

Share of total paid (11480 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 115 | 17.4% |
| top 5% | 574 | 66.1% |
| top 10% | 1148 | 85.1% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 365 | 99285 (13%), 93000 (12%), 80053 (11%) |
| not medically necessary | 363 | 43239 (13%), 99285 (12%), 99213 (11%) |
| missing prior authorization | 356 | 70450 (12%), 85025 (12%), 97110 (11%) |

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
| 27447 | 921 | $24,943 | $12,825,323 | 14.3% |
| 43239 | 1214 | $2,070 | $1,415,972 | 14.2% |
| 99285 | 1204 | $1,056 | $730,700 | 13.4% |
| 70450 | 1148 | $655 | $434,355 | 12.5% |
| 99214 | 1145 | $168 | $108,987 | 13.7% |

## Member utilization

1843 of 1995 synthetic members have 3+ claims and account for 97.4% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-0297 | 15 | $5,095 |
| MBR-0963 | 14 | $60,406 |
| MBR-1200 | 14 | $20,199 |
| MBR-1693 | 13 | $43,506 |
| MBR-0187 | 13 | $40,104 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 408 | not medically necessary | 101 |
| HDHP | 380 | missing prior authorization | 94 |
| HMO | 397 | not medically necessary | 94 |
| PPO | 375 | not medically necessary | 91 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2947 | 13.8% | 12.6% to 15.1% | no |
| HMO | 2920 | 13.6% | 12.4% to 14.9% | no |
| PPO | 2851 | 13.2% | 12.0% to 14.4% | no |
| HDHP | 2762 | 13.8% | 12.5% to 15.1% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $250 | $1,583 | $1,384 | $1,535 | $1,336 | $1,515 |
| HDHP | $329 | $1,919 | $1,916 | $1,643 | $1,703 | $1,983 |
| HMO | $268 | $1,842 | $1,773 | $1,490 | $1,663 | $1,472 |
| PPO | $248 | $1,420 | $1,666 | $1,285 | $1,693 | $1,634 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.6%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1225 | 13.2% | 11.4% to 15.2% | no |
| 43239 | 1214 | 14.2% | 12.3% to 16.2% | no |
| 99285 | 1204 | 13.4% | 11.6% to 15.4% | no |
| 80053 | 1170 | 13.6% | 11.7% to 15.7% | no |
| 85025 | 1163 | 13.7% | 11.8% to 15.8% | no |
| 99213 | 1160 | 13.9% | 12.0% to 16.0% | no |
| 70450 | 1148 | 12.5% | 10.7% to 14.5% | no |
| 99214 | 1145 | 13.7% | 11.8% to 15.8% | no |
| 97110 | 1130 | 13.6% | 11.8% to 15.8% | no |
| 27447 | 921 | 14.3% | 12.2% to 16.7% | no |

## Denial-reason mix by procedure

Among 1560 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 31.396, df = 36, p = 0.6873, Cramer's V = 0.0709. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1042 | 22.5% | 15.5% | $1,609 |
| 27447 | 789 | 22.8% | 15.4% | $19,223 |
| 99213 | 999 | 22.5% | 15.3% | $93 |
| 93000 | 1063 | 22.5% | 15.3% | $77 |
| 97110 | 976 | 22.4% | 15.2% | $94 |
| 70450 | 1005 | 22.6% | 15.1% | $509 |
| 99285 | 1043 | 22.4% | 15.1% | $825 |
| 99214 | 988 | 22.6% | 15.0% | $130 |
| 85025 | 1004 | 22.3% | 15.0% | $41 |
| 80053 | 1011 | 21.8% | 14.9% | $62 |

## Member denial experience

Members with 3+ claims (1843). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 810 | 44.0% |
| 1 denial | 652 | 35.4% |
| 2+ denials | 381 | 20.7% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2040 | 256 | 12.6% | out-of-network provider |
| 18-29 | 1791 | 221 | 12.3% | not medically necessary |
| 30-44 | 1876 | 244 | 13.0% | out-of-network provider |
| 45-59 | 1865 | 260 | 13.9% | out-of-network provider |
| 60-74 | 1971 | 275 | 14.0% | not medically necessary |
| 75+ | 1937 | 304 | 15.7% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +429.6% | +405.5% | +1.26 pp |
| 2026-10 | +9.5% | +3.6% | +1.26 pp |
| 2026-11 | -17.3% | -11.5% | -0.88 pp |

## Potential duplicate services

313 groups share a member, procedure and service date (review queue, not a quality failure).

| Member | Procedure | Date | Claims | Paid |
| --- | --- | --- | ---: | ---: |
| MBR-1973 | 27447 | 2026-10-13 | 3 | $55,302 |
| MBR-0743 | 27447 | 2026-08-29 | 2 | $54,807 |
| MBR-0327 | 27447 | 2026-11-03 | 2 | $40,452 |
| MBR-1833 | 27447 | 2026-10-10 | 2 | $38,295 |
| MBR-0076 | 27447 | 2026-10-19 | 2 | $35,616 |

## Cost by age band

![Average paid by age band](age_band_costs.png)

![Monthly billed vs paid](monthly_financials.png)

![Denial reasons](denial_reasons.png)

Synthetic data generated by `healthdata.claims.ClaimGenerator`. Codes, plan types and payment rules are illustrative examples, not authoritative coding or adjudication logic. Not medical, financial or insurance advice.

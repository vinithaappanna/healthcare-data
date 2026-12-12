# Healthcare Data - claims pipeline report

Generated 2026-12-12 19:50 UTC. All data is synthetic - no real member, patient or plan information.

**11540 claims** in store. Billed $28,382,183, paid $15,885,039, denied 1567 overall.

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
| 2026-09 | 3430 | $8,198,244 | $6,293,814 | $4,771,863 | 13.2% |
| 2026-10 | 3771 | $9,112,241 | $6,944,534 | $4,936,779 | 14.4% |
| 2026-11 | 3116 | $7,940,895 | $6,073,304 | $4,397,714 | 13.6% |
| 2026-12 | 223 | $565,481 | $420,899 | $259,137 | 16.1% |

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
| 2026-09 | 3430 | 29.7% |
| 2026-10 (largest) | 3771 | 32.7% |
| 2026-11 | 3116 | 27.0% |
| 2026-12 | 223 | 1.9% |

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
| 2026-09 | generated | 1832 | 54.1% | 12.5% |
| 2026-09 | regenerated | 1553 | 45.9% | 11.5% |
| 2026-10 | generated | 2166 | 58.0% | 14.9% |
| 2026-10 | regenerated | 1571 | 42.0% | 12.0% |
| 2026-11 | generated | 2075 | 67.0% | 14.3% |
| 2026-11 | regenerated | 1022 | 33.0% | 10.6% |
| 2026-12 | generated | 223 | 100.0% | 16.1% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2030 | $2,486 | $2,898,248 | 12.5% |
| J06.9 | Acute upper respiratory infection | 1992 | $2,437 | $2,676,204 | 14.3% |
| M54.5 | Low back pain | 2046 | $2,241 | $2,664,662 | 13.4% |
| Z00.00 | General adult medical exam | 1530 | $2,983 | $2,592,730 | 13.9% |
| R51 | Headache | 2026 | $2,388 | $2,577,387 | 14.2% |
| E11.9 | Type 2 diabetes without complications | 1916 | $2,346 | $2,475,807 | 13.3% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 2046 | 13.4% | 12.0% to 14.9% | no |
| I10 | 2030 | 12.5% | 11.1% to 14.0% | no |
| R51 | 2026 | 14.2% | 12.8% to 15.8% | no |
| J06.9 | 1992 | 14.3% | 12.8% to 15.9% | no |
| E11.9 | 1916 | 13.3% | 11.8% to 14.8% | no |
| Z00.00 | 1530 | 13.9% | 12.3% to 15.8% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 242 | 12.8% | $11,131 |
| R51 | 93000 | 235 | 11.9% | $13,565 |
| M54.5 | 85025 | 227 | 13.2% | $6,906 |
| R51 | 43239 | 227 | 15.9% | $265,319 |
| M54.5 | 43239 | 225 | 14.7% | $253,544 |
| M54.5 | 93000 | 222 | 12.6% | $12,679 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 8848 | 76.7% | $21,593,678 | $14,137,376 |
| adjusted | 1125 | 9.8% | $2,720,956 | $1,747,663 |
| denied | 1567 | 13.6% | $4,067,549 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 452 | missing prior authorization | 26.3% |
| 2026-10 | 544 | missing prior authorization | 26.7% |
| 2026-11 | 423 | out-of-network provider | 24.3% |
| 2026-12 | 36 | not medically necessary | 30.6% |

## Denial reasons

- out-of-network provider (365)
- not medically necessary (363)
- missing prior authorization (359)
- timely filing exceeded (332)
- duplicate claim (148)

## Plan mix

- EPO: 2956
- HMO: 2942
- PPO: 2865
- HDHP: 2777

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2956 | 13.9% | 54.6% |
| HMO | 2942 | 13.6% | 56.0% |
| PPO | 2865 | 13.1% | 54.3% |
| HDHP | 2777 | 13.7% | 58.7% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2489 | 22.8% | 16.4% |
| HMO | 2543 | 22.7% | 15.5% |
| EPO | 2545 | 23.4% | 15.2% |
| HDHP | 2396 | 22.2% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $4,067,548.81 | 14.3% |
| Network discount | $5,535,803.08 | 19.5% |
| Member share | $2,893,792.73 | 10.2% |
| Plan paid | $15,885,038.78 | 56.0% |
| Total billed | $28,382,183.40 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2777 | $151.98 | $2,696.93 | $32,484.19 |
| PPO | 2865 | $148.95 | $2,538.14 | $32,462.85 |
| HMO | 2942 | $148.91 | $2,628.62 | $32,406.50 |
| EPO | 2956 | $146.39 | $2,528.82 | $31,415.68 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 11540 claims: chi2 = 0.819, df = 3, p = 0.8449. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 11540 claims: chi2 = 12.662, df = 5, p = 0.0268. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1995 members with claims: mean 5.784, variance 5.924, variance-to-mean ratio 1.024. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.36 | 1.53x |
| CLM-61208-B04-000046 | 85025 | 79.86 | 52.36 | 1.53x |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.36 | 1.52x |
| CLM-61118-B03-000014 | 85025 | 79.58 | 52.36 | 1.52x |
| CLM-61120-B09-000001 | 80053 | 119.59 | 78.83 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| PPO | 2865 | 13.1% | 1,105,913.77 | 15.8% |
| EPO | 2956 | 13.9% | 1,080,580.79 | 16.0% |
| HMO | 2942 | 13.6% | 1,024,044.91 | 14.2% |
| HDHP | 2777 | 13.7% | 857,009.34 | 11.6% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 691 | 44.1% | 2,025,227.54 |
| network / coverage | 365 | 23.3% | 911,344.86 |
| clinical review | 363 | 23.2% | 882,767.44 |
| billing error | 148 | 9.4% | 248,208.97 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 8848 | 8848 | 84.9% | 77.5% |
| adjusted | 1125 | 1125 | 84.6% | 78.1% |
| denied | 1567 | 1420 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 332 | $1,054,034 | 25.9% | $3,175 |
| missing prior authorization | 359 | $971,194 | 23.9% | $2,705 |
| out-of-network provider | 365 | $911,345 | 22.4% | $2,497 |
| not medically necessary | 363 | $882,767 | 21.7% | $2,432 |
| duplicate claim | 148 | $248,209 | 6.1% | $1,677 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 315 (336 later claims)
- Later claims denied as duplicate: 148
- Later claims still paid: 172 ($317,818 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 39 | 1.9% | $79,315 | 0.5% |
| 2 claims | 107 | 5.4% | $333,457 | 2.1% |
| 3 claims | 208 | 10.4% | $749,262 | 4.7% |
| 4+ claims | 1641 | 82.3% | $14,723,005 | 92.7% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3370 | 29.2% | $130,942 | 0.8% | 13.4% |
| $100-$999 | 5361 | 46.5% | $980,367 | 6.2% | 13.6% |
| $1,000-$9,999 | 1884 | 16.3% | $1,906,668 | 12.0% | 13.4% |
| $10,000+ | 925 | 8.0% | $12,867,062 | 81.0% | 14.4% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 11,540 | 11,540 | yes |
| claims: plan mix | 11,540 | 11,540 | yes |
| claims: plan performance | 11,540 | 11,540 | yes |
| claims: age bands | 11,540 | 11,540 | yes |
| claims: cost per member | 11,540 | 11,540 | yes |
| paid $: monthly view | 15,885,038.78 | 15,885,038.78 | yes |
| paid $: age bands | 15,885,032.92 | 15,885,038.78 | yes |
| denied claims: monthly view | 1,567 | 1,567 | yes |
| denied claims: reasons | 1,567 | 1,567 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 6403 |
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
| HDHP | 470 | 2777 | 5.91 | $9,269 |
| HMO | 508 | 2942 | 5.79 | $7,945 |
| PPO | 504 | 2865 | 5.68 | $7,544 |
| EPO | 513 | 2956 | 5.76 | $7,193 |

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
| 27447 | 792 | $19,717,926 | $15,215,126 | 77.2% |
| 93000 | 1070 | $106,756 | $82,619 | 77.4% |
| 99214 | 992 | $166,404 | $128,791 | 77.4% |
| 70450 | 1009 | $663,284 | $513,538 | 77.4% |
| 43239 | 1048 | $2,173,252 | $1,684,439 | 77.5% |
| 99213 | 1005 | $120,546 | $93,434 | 77.5% |

## Paid-amount concentration

Share of total paid (11540 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 116 | 17.5% |
| top 5% | 577 | 66.1% |
| top 10% | 1154 | 85.1% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 365 | 99285 (13%), 93000 (12%), 80053 (11%) |
| not medically necessary | 363 | 43239 (13%), 99285 (12%), 99213 (11%) |
| missing prior authorization | 359 | 70450 (11%), 85025 (11%), 97110 (11%) |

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
| 27447 | 925 | $24,947 | $12,867,062 | 14.4% |
| 43239 | 1221 | $2,068 | $1,422,712 | 14.2% |
| 99285 | 1209 | $1,057 | $733,902 | 13.4% |
| 70450 | 1153 | $655 | $436,080 | 12.5% |
| 99214 | 1149 | $168 | $109,430 | 13.7% |

## Member utilization

1849 of 1995 synthetic members have 3+ claims and account for 97.4% of paid dollars.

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
| EPO | 411 | not medically necessary | 101 |
| HDHP | 381 | missing prior authorization | 94 |
| HMO | 399 | not medically necessary | 94 |
| PPO | 376 | not medically necessary | 91 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2956 | 13.9% | 12.7% to 15.2% | no |
| HMO | 2942 | 13.6% | 12.4% to 14.8% | no |
| PPO | 2865 | 13.1% | 11.9% to 14.4% | no |
| HDHP | 2777 | 13.7% | 12.5% to 15.0% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $248 | $1,580 | $1,384 | $1,557 | $1,331 | $1,509 |
| HDHP | $329 | $1,950 | $1,916 | $1,634 | $1,700 | $1,977 |
| HMO | $269 | $1,828 | $1,762 | $1,484 | $1,660 | $1,461 |
| PPO | $247 | $1,416 | $1,662 | $1,280 | $1,686 | $1,626 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.6%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1234 | 13.3% | 11.5% to 15.3% | no |
| 43239 | 1221 | 14.2% | 12.3% to 16.2% | no |
| 99285 | 1209 | 13.4% | 11.6% to 15.4% | no |
| 80053 | 1178 | 13.5% | 11.7% to 15.6% | no |
| 85025 | 1168 | 13.6% | 11.8% to 15.7% | no |
| 99213 | 1166 | 13.8% | 11.9% to 15.9% | no |
| 70450 | 1153 | 12.5% | 10.7% to 14.5% | no |
| 99214 | 1149 | 13.7% | 11.8% to 15.8% | no |
| 97110 | 1137 | 13.6% | 11.8% to 15.8% | no |
| 27447 | 925 | 14.4% | 12.3% to 16.8% | no |

## Denial-reason mix by procedure

Among 1567 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 30.751, df = 36, p = 0.7163, Cramer's V = 0.07. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1048 | 22.5% | 15.5% | $1,607 |
| 27447 | 792 | 22.8% | 15.4% | $19,211 |
| 93000 | 1070 | 22.6% | 15.3% | $77 |
| 99213 | 1005 | 22.5% | 15.3% | $93 |
| 97110 | 982 | 22.3% | 15.2% | $94 |
| 99285 | 1047 | 22.4% | 15.1% | $826 |
| 70450 | 1009 | 22.6% | 15.1% | $509 |
| 85025 | 1009 | 22.3% | 15.0% | $41 |
| 99214 | 992 | 22.6% | 15.0% | $130 |
| 80053 | 1019 | 21.9% | 14.9% | $62 |

## Member denial experience

Members with 3+ claims (1849). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 815 | 44.1% |
| 1 denial | 648 | 35.0% |
| 2+ denials | 386 | 20.9% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2051 | 258 | 12.6% | out-of-network provider |
| 18-29 | 1802 | 222 | 12.3% | not medically necessary |
| 30-44 | 1882 | 244 | 13.0% | out-of-network provider |
| 45-59 | 1879 | 261 | 13.9% | out-of-network provider |
| 60-74 | 1977 | 276 | 14.0% | not medically necessary |
| 75+ | 1949 | 306 | 15.7% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +431.0% | +407.0% | +1.26 pp |
| 2026-10 | +9.9% | +3.5% | +1.25 pp |
| 2026-11 | -17.4% | -10.9% | -0.85 pp |

## Potential duplicate services

315 groups share a member, procedure and service date (review queue, not a quality failure).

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

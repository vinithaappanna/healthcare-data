# Healthcare Data - claims pipeline report

Generated 2026-12-12 09:48 UTC. All data is synthetic - no real member, patient or plan information.

**11420 claims** in store. Billed $28,115,334, paid $15,764,591, denied 1549 overall.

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
| 2026-09 | 3408 | $8,115,463 | $6,238,271 | $4,725,446 | 13.2% |
| 2026-10 | 3727 | $9,033,271 | $6,886,919 | $4,925,519 | 14.4% |
| 2026-11 | 3076 | $7,842,500 | $6,002,939 | $4,338,964 | 13.5% |
| 2026-12 | 209 | $558,779 | $415,570 | $255,116 | 16.8% |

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
| 2026-08 | 646 | 5.7% |
| 2026-09 | 3408 | 29.8% |
| 2026-10 (largest) | 3727 | 32.6% |
| 2026-11 | 3076 | 26.9% |
| 2026-12 | 209 | 1.8% |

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
| 2026-09 | generated | 1810 | 53.8% | 12.5% |
| 2026-09 | regenerated | 1553 | 46.2% | 11.5% |
| 2026-10 | generated | 2122 | 57.5% | 14.8% |
| 2026-10 | regenerated | 1571 | 42.5% | 12.0% |
| 2026-11 | generated | 2035 | 66.6% | 14.2% |
| 2026-11 | regenerated | 1022 | 33.4% | 10.6% |
| 2026-12 | generated | 209 | 100.0% | 16.8% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2018 | $2,484 | $2,878,368 | 12.6% |
| J06.9 | Acute upper respiratory infection | 1969 | $2,451 | $2,660,359 | 14.3% |
| M54.5 | Low back pain | 2017 | $2,264 | $2,656,079 | 13.2% |
| Z00.00 | General adult medical exam | 1514 | $2,966 | $2,567,790 | 13.9% |
| R51 | Headache | 2005 | $2,385 | $2,561,383 | 14.1% |
| E11.9 | Type 2 diabetes without complications | 1897 | $2,339 | $2,440,612 | 13.3% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| I10 | 2018 | 12.6% | 11.2% to 14.1% | no |
| M54.5 | 2017 | 13.2% | 11.8% to 14.8% | no |
| R51 | 2005 | 14.1% | 12.6% to 15.7% | no |
| J06.9 | 1969 | 14.3% | 12.8% to 15.9% | no |
| E11.9 | 1897 | 13.3% | 11.9% to 14.9% | no |
| Z00.00 | 1514 | 13.9% | 12.3% to 15.8% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 240 | 12.5% | $11,095 |
| R51 | 93000 | 233 | 12.0% | $13,397 |
| R51 | 43239 | 227 | 15.9% | $265,319 |
| M54.5 | 85025 | 224 | 13.0% | $6,843 |
| M54.5 | 43239 | 221 | 14.5% | $250,214 |
| J06.9 | 99285 | 219 | 13.2% | $132,044 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 8756 | 76.7% | $21,397,559 | $14,020,778 |
| adjusted | 1115 | 9.8% | $2,715,133 | $1,743,813 |
| denied | 1549 | 13.6% | $4,002,643 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 450 | missing prior authorization | 26.2% |
| 2026-10 | 536 | missing prior authorization | 26.7% |
| 2026-11 | 416 | out-of-network provider | 24.8% |
| 2026-12 | 35 | not medically necessary | 31.4% |

## Denial reasons

- out-of-network provider (364)
- not medically necessary (360)
- missing prior authorization (353)
- timely filing exceeded (327)
- duplicate claim (145)

## Plan mix

- EPO: 2933
- HMO: 2902
- PPO: 2833
- HDHP: 2752

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2933 | 13.8% | 54.6% |
| HMO | 2902 | 13.7% | 56.0% |
| PPO | 2833 | 13.0% | 54.5% |
| HDHP | 2752 | 13.7% | 59.0% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2464 | 22.8% | 16.4% |
| HMO | 2506 | 22.7% | 15.5% |
| EPO | 2527 | 23.3% | 15.2% |
| HDHP | 2374 | 22.2% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $4,002,642.72 | 14.2% |
| Network discount | $5,477,149.60 | 19.5% |
| Member share | $2,870,951.21 | 10.2% |
| Plan paid | $15,764,590.77 | 56.1% |
| Total billed | $28,115,334.30 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HMO | 2902 | $149.14 | $2,641.68 | $32,422.01 |
| HDHP | 2752 | $151.84 | $2,691.72 | $32,340.84 |
| PPO | 2833 | $148.94 | $2,540.77 | $32,305.12 |
| EPO | 2933 | $146.13 | $2,532.41 | $31,437.41 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 11420 claims: chi2 = 0.981, df = 3, p = 0.8057. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 11420 claims: chi2 = 13.592, df = 5, p = 0.0184. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1995 members with claims: mean 5.724, variance 5.849, variance-to-mean ratio 1.022. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.36 | 1.53x |
| CLM-61208-B04-000046 | 85025 | 79.86 | 52.36 | 1.53x |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.36 | 1.52x |
| CLM-61118-B03-000014 | 85025 | 79.58 | 52.36 | 1.52x |
| CLM-61120-B09-000001 | 80053 | 119.59 | 78.89 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| PPO | 2833 | 13.0% | 1,078,419.72 | 15.6% |
| EPO | 2933 | 13.8% | 1,076,954.31 | 16.0% |
| HMO | 2902 | 13.7% | 1,023,714.04 | 14.3% |
| HDHP | 2752 | 13.7% | 823,554.65 | 11.3% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 680 | 43.9% | 1,962,903.36 |
| network / coverage | 364 | 23.5% | 910,825.00 |
| clinical review | 360 | 23.2% | 882,493.84 |
| billing error | 145 | 9.4% | 246,420.52 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 8756 | 8756 | 84.9% | 77.5% |
| adjusted | 1115 | 1115 | 84.6% | 78.0% |
| denied | 1549 | 1405 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 327 | $994,024 | 24.8% | $3,040 |
| missing prior authorization | 353 | $968,879 | 24.2% | $2,745 |
| out-of-network provider | 364 | $910,825 | 22.8% | $2,502 |
| not medically necessary | 360 | $882,494 | 22.1% | $2,451 |
| duplicate claim | 145 | $246,421 | 6.2% | $1,699 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 310 (331 later claims)
- Later claims denied as duplicate: 145
- Later claims still paid: 170 ($317,336 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 40 | 2.0% | $100,138 | 0.6% |
| 2 claims | 117 | 5.9% | $313,841 | 2.0% |
| 3 claims | 206 | 10.3% | $799,572 | 5.1% |
| 4+ claims | 1632 | 81.8% | $14,551,040 | 92.3% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3335 | 29.2% | $129,658 | 0.8% | 13.3% |
| $100-$999 | 5306 | 46.5% | $971,756 | 6.2% | 13.6% |
| $1,000-$9,999 | 1862 | 16.3% | $1,885,099 | 12.0% | 13.5% |
| $10,000+ | 917 | 8.0% | $12,778,078 | 81.1% | 14.3% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 11,420 | 11,420 | yes |
| claims: plan mix | 11,420 | 11,420 | yes |
| claims: plan performance | 11,420 | 11,420 | yes |
| claims: age bands | 11,420 | 11,420 | yes |
| claims: cost per member | 11,420 | 11,420 | yes |
| paid $: monthly view | 15,764,590.77 | 15,764,590.77 | yes |
| paid $: age bands | 15,764,576.07 | 15,764,590.77 | yes |
| denied claims: monthly view | 1,549 | 1,549 | yes |
| denied claims: reasons | 1,549 | 1,549 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 6283 |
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
| HDHP | 470 | 2752 | 5.86 | $9,181 |
| HMO | 508 | 2902 | 5.71 | $7,883 |
| PPO | 504 | 2833 | 5.62 | $7,484 |
| EPO | 513 | 2933 | 5.72 | $7,159 |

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
| 27447 | 786 | $19,564,549 | $15,109,656 | 77.2% |
| 70450 | 1000 | $657,431 | $508,903 | 77.4% |
| 93000 | 1058 | $105,526 | $81,744 | 77.5% |
| 99214 | 982 | $164,673 | $127,555 | 77.5% |
| 43239 | 1036 | $2,150,642 | $1,666,159 | 77.5% |
| 99213 | 995 | $119,337 | $92,495 | 77.5% |

## Paid-amount concentration

Share of total paid (11420 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 115 | 17.5% |
| top 5% | 571 | 66.0% |
| top 10% | 1142 | 85.1% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 364 | 99285 (13%), 93000 (12%), 80053 (11%) |
| not medically necessary | 360 | 43239 (13%), 99285 (12%), 99213 (11%) |
| missing prior authorization | 353 | 70450 (11%), 85025 (11%), 97110 (11%) |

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
| 27447 | 917 | $24,934 | $12,778,078 | 14.3% |
| 43239 | 1208 | $2,070 | $1,407,777 | 14.2% |
| 99285 | 1196 | $1,056 | $725,837 | 13.4% |
| 70450 | 1141 | $655 | $432,114 | 12.4% |
| 99214 | 1138 | $168 | $108,315 | 13.7% |

## Member utilization

1838 of 1995 synthetic members have 3+ claims and account for 97.4% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-0297 | 15 | $5,095 |
| MBR-0963 | 14 | $60,406 |
| MBR-1693 | 13 | $43,506 |
| MBR-0187 | 13 | $40,104 |
| MBR-1583 | 13 | $33,790 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 406 | not medically necessary | 101 |
| HDHP | 378 | missing prior authorization | 94 |
| HMO | 396 | not medically necessary | 94 |
| PPO | 369 | not medically necessary | 89 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2933 | 13.8% | 12.6% to 15.1% | no |
| HMO | 2902 | 13.7% | 12.4% to 14.9% | no |
| PPO | 2833 | 13.0% | 11.8% to 14.3% | no |
| HDHP | 2752 | 13.7% | 12.5% to 15.1% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $249 | $1,583 | $1,393 | $1,540 | $1,341 | $1,524 |
| HDHP | $329 | $1,926 | $1,924 | $1,643 | $1,683 | $1,999 |
| HMO | $266 | $1,851 | $1,778 | $1,506 | $1,643 | $1,478 |
| PPO | $249 | $1,423 | $1,641 | $1,288 | $1,708 | $1,637 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.6%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1220 | 13.3% | 11.5% to 15.3% | no |
| 43239 | 1208 | 14.2% | 12.4% to 16.3% | no |
| 99285 | 1196 | 13.4% | 11.6% to 15.4% | no |
| 80053 | 1167 | 13.5% | 11.7% to 15.6% | no |
| 85025 | 1157 | 13.6% | 11.7% to 15.7% | no |
| 99213 | 1153 | 13.7% | 11.8% to 15.8% | no |
| 70450 | 1141 | 12.4% | 10.6% to 14.4% | no |
| 99214 | 1138 | 13.7% | 11.8% to 15.8% | no |
| 97110 | 1123 | 13.7% | 11.8% to 15.8% | no |
| 27447 | 917 | 14.3% | 12.2% to 16.7% | no |

## Denial-reason mix by procedure

Among 1549 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 30.072, df = 36, p = 0.7458, Cramer's V = 0.0697. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1036 | 22.5% | 15.5% | $1,608 |
| 27447 | 786 | 22.8% | 15.4% | $19,223 |
| 93000 | 1058 | 22.5% | 15.3% | $77 |
| 99213 | 995 | 22.5% | 15.3% | $93 |
| 97110 | 969 | 22.4% | 15.1% | $93 |
| 70450 | 1000 | 22.6% | 15.1% | $509 |
| 99285 | 1036 | 22.4% | 15.1% | $825 |
| 99214 | 982 | 22.5% | 15.1% | $130 |
| 85025 | 1000 | 22.2% | 15.0% | $41 |
| 80053 | 1009 | 21.8% | 14.9% | $62 |

## Member denial experience

Members with 3+ claims (1838). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 814 | 44.3% |
| 1 denial | 646 | 35.1% |
| 2+ denials | 378 | 20.6% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2031 | 254 | 12.5% | out-of-network provider |
| 18-29 | 1785 | 220 | 12.3% | missing prior authorization |
| 30-44 | 1862 | 240 | 12.9% | out-of-network provider |
| 45-59 | 1857 | 258 | 13.9% | out-of-network provider |
| 60-74 | 1961 | 273 | 13.9% | not medically necessary |
| 75+ | 1924 | 304 | 15.8% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +427.6% | +402.1% | +1.28 pp |
| 2026-10 | +9.4% | +4.2% | +1.18 pp |
| 2026-11 | -17.5% | -11.9% | -0.86 pp |

## Potential duplicate services

310 groups share a member, procedure and service date (review queue, not a quality failure).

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

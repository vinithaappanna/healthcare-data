# Healthcare Data - claims pipeline report

Generated 2026-12-14 22:03 UTC. All data is synthetic - no real member, patient or plan information.

**12140 claims** in store. Billed $30,301,673, paid $16,944,394, denied 1640 overall.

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
| 2026-09 | 3543 | $8,591,918 | $6,595,716 | $4,992,339 | 13.3% |
| 2026-10 | 3964 | $9,855,889 | $7,517,327 | $5,336,747 | 14.3% |
| 2026-11 | 3327 | $8,503,697 | $6,509,058 | $4,752,343 | 13.4% |
| 2026-12 | 306 | $784,847 | $579,688 | $343,419 | 14.1% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.1% |
| 2025-12 | 44 | 0.4% |
| 2026-01 | 31 | 0.3% |
| 2026-02 | 32 | 0.3% |
| 2026-03 | 45 | 0.4% |
| 2026-04 | 48 | 0.4% |
| 2026-05 | 43 | 0.4% |
| 2026-06 | 46 | 0.4% |
| 2026-07 | 47 | 0.4% |
| 2026-08 | 646 | 5.3% |
| 2026-09 | 3543 | 29.2% |
| 2026-10 (largest) | 3964 | 32.6% |
| 2026-11 | 3327 | 27.4% |
| 2026-12 | 306 | 2.5% |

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
| 2026-09 | generated | 1945 | 55.6% | 12.8% |
| 2026-09 | regenerated | 1553 | 44.4% | 11.5% |
| 2026-10 | generated | 2359 | 60.0% | 14.6% |
| 2026-10 | regenerated | 1571 | 40.0% | 12.0% |
| 2026-11 | generated | 2286 | 69.1% | 14.0% |
| 2026-11 | regenerated | 1022 | 30.9% | 10.6% |
| 2026-12 | generated | 306 | 100.0% | 14.1% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2136 | $2,521 | $3,109,467 | 12.5% |
| M54.5 | Low back pain | 2147 | $2,357 | $2,916,517 | 13.5% |
| Z00.00 | General adult medical exam | 1614 | $3,038 | $2,795,870 | 13.8% |
| J06.9 | Acute upper respiratory infection | 2082 | $2,424 | $2,790,076 | 13.9% |
| R51 | Headache | 2126 | $2,401 | $2,713,853 | 14.1% |
| E11.9 | Type 2 diabetes without complications | 2035 | $2,359 | $2,618,612 | 13.4% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.5%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 2147 | 13.5% | 12.1% to 15.0% | no |
| I10 | 2136 | 12.5% | 11.2% to 14.0% | no |
| R51 | 2126 | 14.1% | 12.7% to 15.6% | no |
| J06.9 | 2082 | 13.9% | 12.5% to 15.5% | no |
| E11.9 | 2035 | 13.4% | 12.0% to 14.9% | no |
| Z00.00 | 1614 | 13.8% | 12.2% to 15.5% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 251 | 12.3% | $11,669 |
| R51 | 93000 | 245 | 12.2% | $14,058 |
| R51 | 43239 | 237 | 15.6% | $276,148 |
| M54.5 | 43239 | 236 | 14.8% | $267,193 |
| M54.5 | 85025 | 232 | 12.9% | $7,079 |
| M54.5 | 93000 | 231 | 12.6% | $13,139 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 9323 | 76.8% | $22,985,672 | $15,038,939 |
| adjusted | 1177 | 9.7% | $2,948,739 | $1,905,456 |
| denied | 1640 | 13.5% | $4,367,261 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 471 | missing prior authorization | 26.3% |
| 2026-10 | 567 | missing prior authorization | 27.0% |
| 2026-11 | 447 | timely filing exceeded | 23.9% |
| 2026-12 | 43 | not medically necessary | 27.9% |

## Denial reasons

- not medically necessary (380)
- out-of-network provider (379)
- missing prior authorization (376)
- timely filing exceeded (348)
- duplicate claim (157)

## Plan mix

- EPO: 3122
- HMO: 3083
- PPO: 3011
- HDHP: 2924

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3122 | 13.8% | 54.9% |
| HMO | 3083 | 13.6% | 55.1% |
| PPO | 3011 | 13.1% | 55.0% |
| HDHP | 2924 | 13.6% | 58.6% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2617 | 22.6% | 16.5% |
| HMO | 2665 | 22.8% | 15.5% |
| EPO | 2691 | 23.1% | 15.2% |
| HDHP | 2527 | 22.4% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $4,367,260.73 | 14.4% |
| Network discount | $5,893,324.40 | 19.4% |
| Member share | $3,096,693.25 | 10.2% |
| Plan paid | $16,944,394.31 | 55.9% |
| Total billed | $30,301,672.69 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 3011 | $148.94 | $2,568.99 | $32,615.02 |
| HMO | 3083 | $148.52 | $2,640.39 | $32,529.59 |
| HDHP | 2924 | $151.99 | $2,732.80 | $32,404.13 |
| EPO | 3122 | $146.90 | $2,544.05 | $31,482.23 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 12140 claims: chi2 = 0.715, df = 3, p = 0.8697. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 12140 claims: chi2 = 12.798, df = 5, p = 0.0253. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1995 members with claims: mean 6.085, variance 6.308, variance-to-mean ratio 1.037. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.34 | 1.53x |
| CLM-61126-B01-000009 | 85025 | 79.83 | 52.34 | 1.53x |
| CLM-61208-B04-000046 | 85025 | 79.86 | 52.34 | 1.53x |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.34 | 1.52x |
| CLM-61117-B05-000050 | 85025 | 79.30 | 52.34 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| HMO | 3083 | 13.6% | 1,183,771.78 | 15.6% |
| EPO | 3122 | 13.8% | 1,149,455.12 | 15.8% |
| PPO | 3011 | 13.1% | 1,133,760.34 | 14.9% |
| HDHP | 2924 | 13.6% | 900,273.49 | 11.5% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 724 | 44.1% | 2,173,420.75 |
| clinical review | 380 | 23.2% | 952,489.05 |
| network / coverage | 379 | 23.1% | 984,143.58 |
| billing error | 157 | 9.6% | 257,207.35 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 9323 | 9323 | 84.9% | 77.5% |
| adjusted | 1177 | 1177 | 84.6% | 78.1% |
| denied | 1640 | 1484 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 348 | $1,109,323 | 25.4% | $3,188 |
| missing prior authorization | 376 | $1,064,098 | 24.4% | $2,830 |
| out-of-network provider | 379 | $984,144 | 22.5% | $2,597 |
| not medically necessary | 380 | $952,489 | 21.8% | $2,507 |
| duplicate claim | 157 | $257,207 | 5.9% | $1,638 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 334 (355 later claims)
- Later claims denied as duplicate: 157
- Later claims still paid: 182 ($359,083 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 26 | 1.3% | $23,443 | 0.1% |
| 2 claims | 89 | 4.5% | $323,301 | 1.9% |
| 3 claims | 180 | 9.0% | $583,579 | 3.4% |
| 4+ claims | 1700 | 85.2% | $16,014,071 | 94.5% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3538 | 29.1% | $137,822 | 0.8% | 13.2% |
| $100-$999 | 5639 | 46.5% | $1,029,465 | 6.1% | 13.5% |
| $1,000-$9,999 | 1971 | 16.2% | $1,988,359 | 11.7% | 13.6% |
| $10,000+ | 992 | 8.2% | $13,788,748 | 81.4% | 14.4% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 12,140 | 12,140 | yes |
| claims: plan mix | 12,140 | 12,140 | yes |
| claims: plan performance | 12,140 | 12,140 | yes |
| claims: age bands | 12,140 | 12,140 | yes |
| claims: cost per member | 12,140 | 12,140 | yes |
| billed $: monthly view | 30,301,672.69 | 30,301,672.69 | yes |
| allowed $: monthly view | 23,179,570.37 | 23,179,570.37 | yes |
| paid $: monthly view | 16,944,394.31 | 16,944,394.31 | yes |
| paid $: age bands | 16,944,394.31 | 16,944,394.31 | yes |
| denied claims: monthly view | 1,640 | 1,640 | yes |
| denied claims: reasons | 1,640 | 1,640 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 7003 |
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
| HDHP | 470 | 2924 | 6.22 | $9,724 |
| PPO | 504 | 3011 | 5.97 | $8,286 |
| HMO | 508 | 3083 | 6.07 | $8,253 |
| EPO | 513 | 3122 | 6.09 | $7,808 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0150 | 10 | 5 | 50.0% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-1168 | 6 | 4 | 66.7% |
| MBR-0752 | 8 | 4 | 50.0% |
| MBR-0786 | 8 | 4 | 50.0% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 849 | $21,128,799 | $16,314,010 | 77.2% |
| 70450 | 1055 | $694,363 | $537,424 | 77.4% |
| 99213 | 1068 | $128,125 | $99,192 | 77.4% |
| 93000 | 1128 | $112,353 | $87,017 | 77.5% |
| 99214 | 1043 | $175,030 | $135,727 | 77.5% |
| 43239 | 1093 | $2,263,051 | $1,755,261 | 77.6% |

## Paid-amount concentration

Share of total paid (12140 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 122 | 17.3% |
| top 5% | 607 | 65.6% |
| top 10% | 1214 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 380 | 43239 (13%), 99285 (12%), 99213 (11%) |
| out-of-network provider | 379 | 99285 (12%), 93000 (12%), 80053 (11%) |
| missing prior authorization | 376 | 70450 (11%), 85025 (11%), 43239 (10%) |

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
| 27447 | 992 | $24,948 | $13,788,748 | 14.4% |
| 43239 | 1275 | $2,065 | $1,482,661 | 14.3% |
| 99285 | 1272 | $1,054 | $768,407 | 13.4% |
| 70450 | 1208 | $656 | $456,424 | 12.7% |
| 99214 | 1206 | $168 | $115,227 | 13.5% |

## Member utilization

1880 of 1995 synthetic members have 3+ claims and account for 98.0% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1583 | 15 | $33,894 |
| MBR-1200 | 15 | $20,251 |
| MBR-0297 | 15 | $5,095 |
| MBR-0963 | 14 | $60,406 |
| MBR-0675 | 14 | $37,792 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 431 | not medically necessary | 107 |
| HDHP | 397 | missing prior authorization | 96 |
| HMO | 418 | not medically necessary | 98 |
| PPO | 394 | not medically necessary | 94 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3122 | 13.8% | 12.6% to 15.1% | no |
| HMO | 3083 | 13.6% | 12.4% to 14.8% | no |
| PPO | 3011 | 13.1% | 11.9% to 14.3% | no |
| HDHP | 2924 | 13.6% | 12.4% to 14.9% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $250 | $1,566 | $1,359 | $1,719 | $1,357 | $1,570 |
| HDHP | $331 | $1,918 | $1,871 | $1,725 | $1,671 | $1,983 |
| HMO | $270 | $1,743 | $1,744 | $1,520 | $1,643 | $1,455 |
| PPO | $246 | $1,455 | $1,630 | $1,273 | $1,779 | $1,850 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.5%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.5%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1299 | 13.2% | 11.4% to 15.1% | no |
| 43239 | 1275 | 14.3% | 12.5% to 16.3% | no |
| 99285 | 1272 | 13.4% | 11.7% to 15.4% | no |
| 99213 | 1237 | 13.7% | 11.9% to 15.7% | no |
| 80053 | 1233 | 13.2% | 11.4% to 15.2% | no |
| 85025 | 1219 | 13.5% | 11.7% to 15.6% | no |
| 70450 | 1208 | 12.7% | 10.9% to 14.7% | no |
| 99214 | 1206 | 13.5% | 11.7% to 15.6% | no |
| 97110 | 1199 | 13.3% | 11.5% to 15.4% | no |
| 27447 | 992 | 14.4% | 12.4% to 16.7% | no |

## Denial-reason mix by procedure

Among 1640 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 30.923, df = 36, p = 0.7086, Cramer's V = 0.0687. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1093 | 22.4% | 15.5% | $1,606 |
| 27447 | 849 | 22.8% | 15.5% | $19,216 |
| 99213 | 1068 | 22.6% | 15.4% | $93 |
| 93000 | 1128 | 22.6% | 15.4% | $77 |
| 99285 | 1101 | 22.4% | 15.2% | $823 |
| 97110 | 1039 | 22.4% | 15.1% | $93 |
| 99214 | 1043 | 22.4% | 15.1% | $130 |
| 70450 | 1055 | 22.6% | 15.1% | $509 |
| 85025 | 1054 | 22.2% | 15.0% | $41 |
| 80053 | 1070 | 21.9% | 15.0% | $62 |

## Member denial experience

Members with 3+ claims (1880). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 803 | 42.7% |
| 1 denial | 670 | 35.6% |
| 2+ denials | 407 | 21.6% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2161 | 269 | 12.4% | out-of-network provider |
| 18-29 | 1897 | 234 | 12.3% | not medically necessary |
| 30-44 | 1970 | 256 | 13.0% | out-of-network provider |
| 45-59 | 1984 | 273 | 13.8% | out-of-network provider |
| 60-74 | 2084 | 289 | 13.9% | not medically necessary |
| 75+ | 2044 | 319 | 15.6% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +448.4% | +430.4% | +1.37 pp |
| 2026-10 | +11.9% | +6.9% | +1.01 pp |
| 2026-11 | -16.1% | -10.9% | -0.87 pp |

## Potential duplicate services

334 groups share a member, procedure and service date (review queue, not a quality failure).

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

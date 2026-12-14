# Healthcare Data - claims pipeline report

Generated 2026-12-14 06:56 UTC. All data is synthetic - no real member, patient or plan information.

**11960 claims** in store. Billed $29,739,031, paid $16,647,268, denied 1621 overall.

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
| 2026-09 | 3522 | $8,526,357 | $6,549,772 | $4,953,563 | 13.3% |
| 2026-10 | 3899 | $9,598,246 | $7,331,499 | $5,213,873 | 14.4% |
| 2026-11 | 3265 | $8,323,186 | $6,369,420 | $4,637,247 | 13.5% |
| 2026-12 | 274 | $725,921 | $537,847 | $323,039 | 14.6% |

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
| 2026-08 | 646 | 5.4% |
| 2026-09 | 3522 | 29.4% |
| 2026-10 (largest) | 3899 | 32.6% |
| 2026-11 | 3265 | 27.3% |
| 2026-12 | 274 | 2.3% |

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
| 2026-09 | generated | 1924 | 55.3% | 12.8% |
| 2026-09 | regenerated | 1553 | 44.7% | 11.5% |
| 2026-10 | generated | 2294 | 59.4% | 14.7% |
| 2026-10 | regenerated | 1571 | 40.6% | 12.0% |
| 2026-11 | generated | 2224 | 68.5% | 14.1% |
| 2026-11 | regenerated | 1022 | 31.5% | 10.6% |
| 2026-12 | generated | 274 | 100.0% | 14.6% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2106 | $2,504 | $3,035,455 | 12.5% |
| M54.5 | Low back pain | 2117 | $2,305 | $2,809,203 | 13.6% |
| J06.9 | Acute upper respiratory infection | 2050 | $2,433 | $2,757,914 | 14.1% |
| Z00.00 | General adult medical exam | 1590 | $3,031 | $2,755,020 | 13.8% |
| R51 | Headache | 2100 | $2,403 | $2,693,778 | 14.1% |
| E11.9 | Type 2 diabetes without complications | 1997 | $2,369 | $2,595,896 | 13.3% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 2117 | 13.6% | 12.2% to 15.1% | no |
| I10 | 2106 | 12.5% | 11.2% to 14.0% | no |
| R51 | 2100 | 14.1% | 12.7% to 15.7% | no |
| J06.9 | 2050 | 14.1% | 12.7% to 15.7% | no |
| E11.9 | 1997 | 13.3% | 11.8% to 14.8% | no |
| Z00.00 | 1590 | 13.8% | 12.2% to 15.6% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 249 | 12.4% | $11,527 |
| R51 | 93000 | 242 | 12.0% | $13,909 |
| R51 | 43239 | 234 | 15.8% | $272,622 |
| M54.5 | 43239 | 233 | 14.6% | $262,734 |
| M54.5 | 85025 | 232 | 12.9% | $7,079 |
| E11.9 | 93000 | 228 | 13.2% | $12,847 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 9177 | 76.7% | $22,591,953 | $14,795,109 |
| adjusted | 1162 | 9.7% | $2,872,936 | $1,852,158 |
| denied | 1621 | 13.6% | $4,274,142 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 469 | missing prior authorization | 26.4% |
| 2026-10 | 560 | missing prior authorization | 27.0% |
| 2026-11 | 440 | timely filing exceeded | 23.9% |
| 2026-12 | 40 | not medically necessary | 30.0% |

## Denial reasons

- out-of-network provider (376)
- not medically necessary (376)
- missing prior authorization (372)
- timely filing exceeded (344)
- duplicate claim (153)

## Plan mix

- EPO: 3071
- HMO: 3039
- PPO: 2970
- HDHP: 2880

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3071 | 13.9% | 54.6% |
| HMO | 3039 | 13.6% | 55.3% |
| PPO | 2970 | 13.1% | 54.9% |
| HDHP | 2880 | 13.5% | 58.9% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2581 | 22.4% | 16.4% |
| HMO | 2625 | 22.7% | 15.6% |
| EPO | 2643 | 23.3% | 15.2% |
| HDHP | 2490 | 22.4% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $4,274,142.26 | 14.4% |
| Network discount | $5,778,553.12 | 19.4% |
| Member share | $3,039,068.39 | 10.2% |
| Plan paid | $16,647,267.52 | 56.0% |
| Total billed | $29,739,031.29 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 2970 | $148.94 | $2,545.75 | $32,639.08 |
| HMO | 3039 | $148.70 | $2,620.94 | $32,484.02 |
| HDHP | 2880 | $151.68 | $2,736.77 | $32,480.68 |
| EPO | 3071 | $146.87 | $2,533.31 | $31,516.75 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 11960 claims: chi2 = 0.925, df = 3, p = 0.8195. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 11960 claims: chi2 = 13.653, df = 5, p = 0.018. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1995 members with claims: mean 5.995, variance 6.18, variance-to-mean ratio 1.031. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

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
| EPO | 3071 | 13.9% | 1,147,782.19 | 16.1% |
| HMO | 3039 | 13.6% | 1,133,073.63 | 15.2% |
| PPO | 2970 | 13.1% | 1,130,594.56 | 15.2% |
| HDHP | 2880 | 13.5% | 862,691.88 | 11.2% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 716 | 44.2% | 2,120,140.89 |
| clinical review | 376 | 23.2% | 918,884.79 |
| network / coverage | 376 | 23.2% | 982,356.68 |
| billing error | 153 | 9.4% | 252,759.90 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 9177 | 9177 | 84.9% | 77.5% |
| adjusted | 1162 | 1162 | 84.6% | 78.1% |
| denied | 1621 | 1469 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 344 | $1,083,141 | 25.3% | $3,149 |
| missing prior authorization | 372 | $1,037,000 | 24.3% | $2,788 |
| out-of-network provider | 376 | $982,357 | 23.0% | $2,613 |
| not medically necessary | 376 | $918,885 | 21.5% | $2,444 |
| duplicate claim | 153 | $252,760 | 5.9% | $1,652 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 327 (348 later claims)
- Later claims denied as duplicate: 153
- Later claims still paid: 179 ($346,599 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 31 | 1.6% | $48,409 | 0.3% |
| 2 claims | 94 | 4.7% | $327,668 | 2.0% |
| 3 claims | 182 | 9.1% | $628,437 | 3.8% |
| 4+ claims | 1688 | 84.6% | $15,642,753 | 94.0% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3485 | 29.1% | $135,601 | 0.8% | 13.2% |
| $100-$999 | 5552 | 46.4% | $1,012,808 | 6.1% | 13.6% |
| $1,000-$9,999 | 1951 | 16.3% | $1,966,742 | 11.8% | 13.6% |
| $10,000+ | 972 | 8.1% | $13,532,117 | 81.3% | 14.4% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 11,960 | 11,960 | yes |
| claims: plan mix | 11,960 | 11,960 | yes |
| claims: plan performance | 11,960 | 11,960 | yes |
| claims: age bands | 11,960 | 11,960 | yes |
| claims: cost per member | 11,960 | 11,960 | yes |
| paid $: monthly view | 16,647,267.52 | 16,647,267.52 | yes |
| paid $: age bands | 16,647,270.76 | 16,647,267.52 | yes |
| denied claims: monthly view | 1,621 | 1,621 | yes |
| denied claims: reasons | 1,621 | 1,621 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 6823 |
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
| HDHP | 470 | 2880 | 6.13 | $9,679 |
| HMO | 508 | 3039 | 5.98 | $8,102 |
| PPO | 504 | 2970 | 5.89 | $8,093 |
| EPO | 513 | 3071 | 5.99 | $7,609 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0150 | 10 | 5 | 50.0% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-1168 | 6 | 4 | 66.7% |
| MBR-0752 | 7 | 4 | 57.1% |
| MBR-0296 | 8 | 4 | 50.0% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 832 | $20,720,191 | $16,006,759 | 77.2% |
| 70450 | 1038 | $683,807 | $529,228 | 77.4% |
| 93000 | 1113 | $110,984 | $85,912 | 77.4% |
| 99213 | 1047 | $125,385 | $97,141 | 77.5% |
| 99214 | 1030 | $172,746 | $133,890 | 77.5% |
| 43239 | 1080 | $2,234,984 | $1,733,279 | 77.5% |

## Paid-amount concentration

Share of total paid (11960 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 120 | 17.4% |
| top 5% | 598 | 65.8% |
| top 10% | 1196 | 85.2% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 376 | 43239 (13%), 99213 (11%), 99285 (11%) |
| out-of-network provider | 376 | 99285 (12%), 93000 (12%), 80053 (11%) |
| missing prior authorization | 372 | 70450 (12%), 85025 (12%), 43239 (10%) |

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
| 27447 | 972 | $24,956 | $13,532,117 | 14.4% |
| 43239 | 1260 | $2,064 | $1,463,547 | 14.3% |
| 99285 | 1256 | $1,056 | $761,057 | 13.4% |
| 70450 | 1188 | $656 | $449,383 | 12.6% |
| 99214 | 1190 | $168 | $113,729 | 13.5% |

## Member utilization

1870 of 1995 synthetic members have 3+ claims and account for 97.7% of paid dollars.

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
| EPO | 428 | not medically necessary | 106 |
| HDHP | 390 | missing prior authorization | 95 |
| HMO | 414 | not medically necessary | 98 |
| PPO | 389 | not medically necessary | 92 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3071 | 13.9% | 12.8% to 15.2% | no |
| HMO | 3039 | 13.6% | 12.4% to 14.9% | no |
| PPO | 2970 | 13.1% | 11.9% to 14.4% | no |
| HDHP | 2880 | 13.5% | 12.3% to 14.8% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $249 | $1,581 | $1,354 | $1,660 | $1,348 | $1,548 |
| HDHP | $334 | $1,938 | $1,878 | $1,742 | $1,694 | $2,002 |
| HMO | $268 | $1,785 | $1,750 | $1,487 | $1,634 | $1,434 |
| PPO | $246 | $1,409 | $1,655 | $1,287 | $1,807 | $1,772 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.6%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1281 | 13.1% | 11.4% to 15.1% | no |
| 43239 | 1260 | 14.3% | 12.5% to 16.3% | no |
| 99285 | 1256 | 13.4% | 11.6% to 15.4% | no |
| 99213 | 1216 | 13.9% | 12.1% to 16.0% | no |
| 80053 | 1215 | 13.3% | 11.5% to 15.4% | no |
| 85025 | 1204 | 13.6% | 11.8% to 15.7% | no |
| 99214 | 1190 | 13.5% | 11.6% to 15.5% | no |
| 70450 | 1188 | 12.6% | 10.9% to 14.6% | no |
| 97110 | 1178 | 13.6% | 11.7% to 15.7% | no |
| 27447 | 972 | 14.4% | 12.3% to 16.8% | no |

## Denial-reason mix by procedure

Among 1621 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 32.808, df = 36, p = 0.6212, Cramer's V = 0.0711. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1080 | 22.4% | 15.6% | $1,605 |
| 27447 | 832 | 22.8% | 15.5% | $19,239 |
| 99213 | 1047 | 22.5% | 15.4% | $93 |
| 93000 | 1113 | 22.6% | 15.3% | $77 |
| 97110 | 1018 | 22.4% | 15.2% | $94 |
| 99285 | 1088 | 22.4% | 15.2% | $824 |
| 70450 | 1038 | 22.6% | 15.1% | $510 |
| 99214 | 1030 | 22.5% | 15.1% | $130 |
| 85025 | 1040 | 22.2% | 15.0% | $41 |
| 80053 | 1053 | 21.9% | 15.0% | $62 |

## Member denial experience

Members with 3+ claims (1870). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 807 | 43.2% |
| 1 denial | 657 | 35.1% |
| 2+ denials | 406 | 21.7% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2131 | 267 | 12.5% | out-of-network provider |
| 18-29 | 1868 | 230 | 12.3% | not medically necessary |
| 30-44 | 1943 | 252 | 13.0% | out-of-network provider |
| 45-59 | 1952 | 271 | 13.9% | out-of-network provider |
| 60-74 | 2049 | 283 | 13.8% | not medically necessary |
| 75+ | 2017 | 318 | 15.8% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +445.2% | +426.3% | +1.40 pp |
| 2026-10 | +10.7% | +5.3% | +1.05 pp |
| 2026-11 | -16.3% | -11.1% | -0.89 pp |

## Potential duplicate services

327 groups share a member, procedure and service date (review queue, not a quality failure).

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

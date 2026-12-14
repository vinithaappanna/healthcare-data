# Healthcare Data - claims pipeline report

Generated 2026-12-14 11:57 UTC. All data is synthetic - no real member, patient or plan information.

**12020 claims** in store. Billed $29,918,416, paid $16,738,148, denied 1628 overall.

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
| 2026-09 | 3533 | $8,532,655 | $6,555,245 | $4,957,705 | 13.3% |
| 2026-10 | 3920 | $9,680,748 | $7,385,332 | $5,243,366 | 14.4% |
| 2026-11 | 3284 | $8,409,424 | $6,435,022 | $4,691,890 | 13.5% |
| 2026-12 | 283 | $730,268 | $540,983 | $325,641 | 14.1% |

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
| 2026-09 | 3533 | 29.4% |
| 2026-10 (largest) | 3920 | 32.6% |
| 2026-11 | 3284 | 27.3% |
| 2026-12 | 283 | 2.4% |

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
| 2026-09 | generated | 1935 | 55.5% | 12.8% |
| 2026-09 | regenerated | 1553 | 44.5% | 11.5% |
| 2026-10 | generated | 2315 | 59.6% | 14.8% |
| 2026-10 | regenerated | 1571 | 40.4% | 12.0% |
| 2026-11 | generated | 2243 | 68.7% | 14.0% |
| 2026-11 | regenerated | 1022 | 31.3% | 10.6% |
| 2026-12 | generated | 283 | 100.0% | 14.1% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2114 | $2,519 | $3,067,178 | 12.5% |
| M54.5 | Low back pain | 2126 | $2,324 | $2,846,417 | 13.6% |
| J06.9 | Acute upper respiratory infection | 2059 | $2,425 | $2,760,639 | 14.1% |
| Z00.00 | General adult medical exam | 1601 | $3,012 | $2,756,556 | 13.7% |
| R51 | Headache | 2108 | $2,396 | $2,695,967 | 14.1% |
| E11.9 | Type 2 diabetes without complications | 2012 | $2,379 | $2,611,392 | 13.3% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.5%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 2126 | 13.6% | 12.2% to 15.1% | no |
| I10 | 2114 | 12.5% | 11.2% to 14.0% | no |
| R51 | 2108 | 14.1% | 12.7% to 15.6% | no |
| J06.9 | 2059 | 14.1% | 12.7% to 15.7% | no |
| E11.9 | 2012 | 13.3% | 11.9% to 14.9% | no |
| Z00.00 | 1601 | 13.7% | 12.1% to 15.5% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 249 | 12.4% | $11,527 |
| R51 | 93000 | 242 | 12.0% | $13,909 |
| M54.5 | 43239 | 236 | 14.8% | $267,193 |
| R51 | 43239 | 235 | 15.7% | $273,187 |
| M54.5 | 85025 | 232 | 12.9% | $7,079 |
| E11.9 | 93000 | 229 | 13.5% | $12,847 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 9222 | 76.7% | $22,730,698 | $14,884,378 |
| adjusted | 1170 | 9.7% | $2,875,967 | $1,853,770 |
| denied | 1628 | 13.5% | $4,311,751 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 470 | missing prior authorization | 26.4% |
| 2026-10 | 564 | missing prior authorization | 27.0% |
| 2026-11 | 442 | timely filing exceeded | 24.0% |
| 2026-12 | 40 | not medically necessary | 30.0% |

## Denial reasons

- not medically necessary (378)
- out-of-network provider (376)
- missing prior authorization (374)
- timely filing exceeded (346)
- duplicate claim (154)

## Plan mix

- EPO: 3089
- HMO: 3057
- PPO: 2982
- HDHP: 2892

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3089 | 13.9% | 54.7% |
| HMO | 3057 | 13.6% | 55.4% |
| PPO | 2982 | 13.1% | 55.0% |
| HDHP | 2892 | 13.6% | 58.6% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2592 | 22.4% | 16.4% |
| HMO | 2642 | 22.8% | 15.5% |
| EPO | 2659 | 23.2% | 15.2% |
| HDHP | 2499 | 22.4% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $4,311,750.64 | 14.4% |
| Network discount | $5,813,690.37 | 19.4% |
| Member share | $3,054,827.01 | 10.2% |
| Plan paid | $16,738,148.45 | 56.0% |
| Total billed | $29,918,416.47 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 2982 | $149.03 | $2,542.09 | $32,636.26 |
| HMO | 3057 | $148.52 | $2,626.09 | $32,540.87 |
| HDHP | 2892 | $151.84 | $2,761.52 | $32,466.64 |
| EPO | 3089 | $146.94 | $2,542.52 | $31,498.36 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 12020 claims: chi2 = 0.933, df = 3, p = 0.8174. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 12020 claims: chi2 = 13.217, df = 5, p = 0.0214. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1995 members with claims: mean 6.025, variance 6.204, variance-to-mean ratio 1.03. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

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
| EPO | 3089 | 13.9% | 1,149,285.02 | 15.9% |
| HMO | 3057 | 13.6% | 1,133,154.89 | 15.1% |
| PPO | 2982 | 13.1% | 1,130,687.38 | 15.2% |
| HDHP | 2892 | 13.6% | 898,623.35 | 11.6% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 720 | 44.2% | 2,122,601.18 |
| clinical review | 378 | 23.2% | 951,032.89 |
| network / coverage | 376 | 23.1% | 982,356.68 |
| billing error | 154 | 9.5% | 255,759.89 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 9222 | 9222 | 84.9% | 77.5% |
| adjusted | 1170 | 1170 | 84.6% | 78.1% |
| denied | 1628 | 1475 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 346 | $1,084,633 | 25.2% | $3,135 |
| missing prior authorization | 374 | $1,037,968 | 24.1% | $2,775 |
| out-of-network provider | 376 | $982,357 | 22.8% | $2,613 |
| not medically necessary | 378 | $951,033 | 22.1% | $2,516 |
| duplicate claim | 154 | $255,760 | 5.9% | $1,661 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 328 (349 later claims)
- Later claims denied as duplicate: 154
- Later claims still paid: 179 ($346,599 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 30 | 1.5% | $48,111 | 0.3% |
| 2 claims | 91 | 4.6% | $311,382 | 1.9% |
| 3 claims | 182 | 9.1% | $642,895 | 3.8% |
| 4+ claims | 1692 | 84.8% | $15,735,760 | 94.0% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3500 | 29.1% | $136,204 | 0.8% | 13.2% |
| $100-$999 | 5583 | 46.5% | $1,018,575 | 6.1% | 13.6% |
| $1,000-$9,999 | 1959 | 16.3% | $1,975,819 | 11.8% | 13.6% |
| $10,000+ | 978 | 8.1% | $13,607,551 | 81.3% | 14.4% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 12,020 | 12,020 | yes |
| claims: plan mix | 12,020 | 12,020 | yes |
| claims: plan performance | 12,020 | 12,020 | yes |
| claims: age bands | 12,020 | 12,020 | yes |
| claims: cost per member | 12,020 | 12,020 | yes |
| paid $: monthly view | 16,738,148.45 | 16,738,148.45 | yes |
| paid $: age bands | 16,738,166.55 | 16,738,148.45 | yes |
| denied claims: monthly view | 1,628 | 1,628 | yes |
| denied claims: reasons | 1,628 | 1,628 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 6883 |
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
| HDHP | 470 | 2892 | 6.15 | $9,686 |
| HMO | 508 | 3057 | 6.02 | $8,181 |
| PPO | 504 | 2982 | 5.92 | $8,100 |
| EPO | 513 | 3089 | 6.02 | $7,694 |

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
| 27447 | 837 | $20,839,751 | $16,095,576 | 77.2% |
| 70450 | 1043 | $686,666 | $531,436 | 77.4% |
| 93000 | 1117 | $111,432 | $86,290 | 77.4% |
| 99213 | 1055 | $126,438 | $97,934 | 77.5% |
| 99214 | 1034 | $173,544 | $134,569 | 77.5% |
| 43239 | 1085 | $2,245,585 | $1,741,944 | 77.6% |

## Paid-amount concentration

Share of total paid (12020 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 121 | 17.4% |
| top 5% | 601 | 65.7% |
| top 10% | 1202 | 85.2% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 378 | 43239 (13%), 99213 (11%), 99285 (11%) |
| out-of-network provider | 376 | 99285 (12%), 93000 (12%), 80053 (11%) |
| missing prior authorization | 374 | 70450 (12%), 85025 (12%), 43239 (10%) |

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
| 27447 | 978 | $24,958 | $13,607,551 | 14.4% |
| 43239 | 1266 | $2,065 | $1,471,312 | 14.3% |
| 99285 | 1264 | $1,055 | $764,396 | 13.5% |
| 70450 | 1194 | $656 | $451,407 | 12.7% |
| 99214 | 1194 | $168 | $114,271 | 13.4% |

## Member utilization

1874 of 1995 synthetic members have 3+ claims and account for 97.9% of paid dollars.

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
| EPO | 430 | not medically necessary | 106 |
| HDHP | 393 | missing prior authorization | 95 |
| HMO | 415 | not medically necessary | 98 |
| PPO | 390 | not medically necessary | 93 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3089 | 13.9% | 12.7% to 15.2% | no |
| HMO | 3057 | 13.6% | 12.4% to 14.8% | no |
| PPO | 2982 | 13.1% | 11.9% to 14.3% | no |
| HDHP | 2892 | 13.6% | 12.4% to 14.9% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $249 | $1,571 | $1,372 | $1,675 | $1,371 | $1,546 |
| HDHP | $333 | $1,933 | $1,864 | $1,738 | $1,686 | $2,002 |
| HMO | $270 | $1,771 | $1,747 | $1,501 | $1,631 | $1,468 |
| PPO | $246 | $1,406 | $1,650 | $1,277 | $1,798 | $1,771 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.5%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.5%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1286 | 13.1% | 11.4% to 15.1% | no |
| 43239 | 1266 | 14.3% | 12.5% to 16.3% | no |
| 99285 | 1264 | 13.5% | 11.7% to 15.4% | no |
| 99213 | 1224 | 13.8% | 12.0% to 15.8% | no |
| 80053 | 1220 | 13.4% | 11.6% to 15.4% | no |
| 85025 | 1207 | 13.6% | 11.8% to 15.6% | no |
| 70450 | 1194 | 12.7% | 10.9% to 14.6% | no |
| 99214 | 1194 | 13.4% | 11.6% to 15.4% | no |
| 97110 | 1187 | 13.5% | 11.7% to 15.5% | no |
| 27447 | 978 | 14.4% | 12.3% to 16.8% | no |

## Denial-reason mix by procedure

Among 1628 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 32.242, df = 36, p = 0.648, Cramer's V = 0.0704. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1085 | 22.4% | 15.5% | $1,605 |
| 27447 | 837 | 22.8% | 15.5% | $19,230 |
| 99213 | 1055 | 22.5% | 15.4% | $93 |
| 93000 | 1117 | 22.6% | 15.4% | $77 |
| 99285 | 1094 | 22.4% | 15.2% | $824 |
| 97110 | 1027 | 22.4% | 15.1% | $93 |
| 99214 | 1034 | 22.5% | 15.1% | $130 |
| 70450 | 1043 | 22.6% | 15.1% | $510 |
| 85025 | 1043 | 22.2% | 15.1% | $41 |
| 80053 | 1057 | 21.9% | 15.0% | $62 |

## Member denial experience

Members with 3+ claims (1874). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 806 | 43.0% |
| 1 denial | 662 | 35.3% |
| 2+ denials | 406 | 21.7% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2142 | 267 | 12.5% | out-of-network provider |
| 18-29 | 1877 | 232 | 12.4% | not medically necessary |
| 30-44 | 1954 | 255 | 13.1% | out-of-network provider |
| 45-59 | 1964 | 272 | 13.9% | out-of-network provider |
| 60-74 | 2060 | 284 | 13.8% | not medically necessary |
| 75+ | 2023 | 318 | 15.7% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +446.9% | +426.8% | +1.38 pp |
| 2026-10 | +10.9% | +5.8% | +1.08 pp |
| 2026-11 | -16.2% | -10.5% | -0.93 pp |

## Potential duplicate services

328 groups share a member, procedure and service date (review queue, not a quality failure).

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

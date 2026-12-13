# Healthcare Data - claims pipeline report

Generated 2026-12-13 05:52 UTC. All data is synthetic - no real member, patient or plan information.

**11660 claims** in store. Billed $28,848,526, paid $16,098,132, denied 1586 overall.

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
| 2026-09 | 3459 | $8,331,493 | $6,395,789 | $4,839,108 | 13.2% |
| 2026-10 | 3806 | $9,259,817 | $7,051,423 | $5,003,763 | 14.5% |
| 2026-11 | 3159 | $8,003,670 | $6,123,128 | $4,437,087 | 13.5% |
| 2026-12 | 236 | $688,224 | $507,239 | $298,628 | 16.1% |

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
| 2026-08 | 646 | 5.5% |
| 2026-09 | 3459 | 29.7% |
| 2026-10 (largest) | 3806 | 32.6% |
| 2026-11 | 3159 | 27.1% |
| 2026-12 | 236 | 2.0% |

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
| 2026-09 | generated | 1861 | 54.5% | 12.6% |
| 2026-09 | regenerated | 1553 | 45.5% | 11.5% |
| 2026-10 | generated | 2201 | 58.4% | 15.0% |
| 2026-10 | regenerated | 1571 | 41.6% | 12.0% |
| 2026-11 | generated | 2118 | 67.5% | 14.1% |
| 2026-11 | regenerated | 1022 | 32.6% | 10.6% |
| 2026-12 | generated | 236 | 100.0% | 16.1% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2051 | $2,474 | $2,913,066 | 12.6% |
| M54.5 | Low back pain | 2067 | $2,311 | $2,741,515 | 13.6% |
| J06.9 | Acute upper respiratory infection | 2009 | $2,449 | $2,715,275 | 14.1% |
| Z00.00 | General adult medical exam | 1546 | $3,012 | $2,643,036 | 13.8% |
| R51 | Headache | 2045 | $2,391 | $2,589,747 | 14.3% |
| E11.9 | Type 2 diabetes without complications | 1942 | $2,332 | $2,495,492 | 13.3% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 2067 | 13.6% | 12.1% to 15.1% | no |
| I10 | 2051 | 12.6% | 11.2% to 14.1% | no |
| R51 | 2045 | 14.3% | 12.8% to 15.9% | no |
| J06.9 | 2009 | 14.1% | 12.7% to 15.7% | no |
| E11.9 | 1942 | 13.3% | 11.8% to 14.9% | no |
| Z00.00 | 1546 | 13.8% | 12.2% to 15.7% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 244 | 12.7% | $11,244 |
| R51 | 93000 | 237 | 11.8% | $13,671 |
| R51 | 43239 | 229 | 15.7% | $267,694 |
| M54.5 | 43239 | 227 | 14.5% | $256,922 |
| M54.5 | 85025 | 227 | 13.2% | $6,906 |
| M54.5 | 93000 | 224 | 13.0% | $12,762 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 8939 | 76.7% | $21,932,078 | $14,334,958 |
| adjusted | 1135 | 9.7% | $2,745,048 | $1,763,174 |
| denied | 1586 | 13.6% | $4,171,401 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 458 | missing prior authorization | 26.0% |
| 2026-10 | 553 | missing prior authorization | 27.1% |
| 2026-11 | 425 | out-of-network provider | 24.2% |
| 2026-12 | 38 | not medically necessary | 28.9% |

## Denial reasons

- out-of-network provider (371)
- not medically necessary (366)
- missing prior authorization (365)
- timely filing exceeded (334)
- duplicate claim (150)

## Plan mix

- EPO: 2994
- HMO: 2968
- PPO: 2898
- HDHP: 2800

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2994 | 14.0% | 54.5% |
| HMO | 2968 | 13.7% | 55.5% |
| PPO | 2898 | 13.0% | 54.4% |
| HDHP | 2800 | 13.6% | 58.7% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2520 | 22.8% | 16.5% |
| HMO | 2561 | 22.7% | 15.6% |
| EPO | 2574 | 23.4% | 15.3% |
| HDHP | 2419 | 22.4% | 14.7% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $4,171,400.61 | 14.5% |
| Network discount | $5,627,239.95 | 19.5% |
| Member share | $2,951,753.39 | 10.2% |
| Plan paid | $16,098,131.95 | 55.8% |
| Total billed | $28,848,525.90 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2800 | $152.39 | $2,729.37 | $32,457.28 |
| HMO | 2968 | $148.69 | $2,643.49 | $32,396.42 |
| PPO | 2898 | $148.88 | $2,536.87 | $32,363.60 |
| EPO | 2994 | $146.84 | $2,539.45 | $31,468.92 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 11660 claims: chi2 = 1.263, df = 3, p = 0.738. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 11660 claims: chi2 = 13.082, df = 5, p = 0.0226. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1995 members with claims: mean 5.845, variance 6.011, variance-to-mean ratio 1.028. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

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
| EPO | 2994 | 14.0% | 1,111,870.71 | 16.0% |
| PPO | 2898 | 13.0% | 1,106,119.06 | 15.7% |
| HMO | 2968 | 13.7% | 1,096,401.50 | 15.0% |
| HDHP | 2800 | 13.6% | 857,009.34 | 11.4% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 699 | 44.1% | 2,029,525.08 |
| network / coverage | 371 | 23.4% | 981,884.95 |
| clinical review | 366 | 23.1% | 911,481.85 |
| billing error | 150 | 9.5% | 248,508.73 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 8939 | 8939 | 84.9% | 77.5% |
| adjusted | 1135 | 1135 | 84.6% | 78.1% |
| denied | 1586 | 1437 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 334 | $1,054,239 | 25.3% | $3,156 |
| out-of-network provider | 371 | $981,885 | 23.5% | $2,647 |
| missing prior authorization | 365 | $975,286 | 23.4% | $2,672 |
| not medically necessary | 366 | $911,482 | 21.9% | $2,490 |
| duplicate claim | 150 | $248,509 | 6.0% | $1,657 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 318 (339 later claims)
- Later claims denied as duplicate: 150
- Later claims still paid: 173 ($317,899 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 37 | 1.8% | $68,263 | 0.4% |
| 2 claims | 103 | 5.2% | $340,464 | 2.1% |
| 3 claims | 199 | 10.0% | $685,398 | 4.3% |
| 4+ claims | 1656 | 83.0% | $15,004,007 | 93.2% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3404 | 29.2% | $132,398 | 0.8% | 13.3% |
| $100-$999 | 5410 | 46.4% | $987,067 | 6.1% | 13.7% |
| $1,000-$9,999 | 1904 | 16.3% | $1,926,705 | 12.0% | 13.5% |
| $10,000+ | 942 | 8.1% | $13,051,961 | 81.1% | 14.5% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 11,660 | 11,660 | yes |
| claims: plan mix | 11,660 | 11,660 | yes |
| claims: plan performance | 11,660 | 11,660 | yes |
| claims: age bands | 11,660 | 11,660 | yes |
| claims: cost per member | 11,660 | 11,660 | yes |
| paid $: monthly view | 16,098,131.95 | 16,098,131.95 | yes |
| paid $: age bands | 16,098,132.75 | 16,098,131.95 | yes |
| denied claims: monthly view | 1,586 | 1,586 | yes |
| denied claims: reasons | 1,586 | 1,586 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 6523 |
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
| HDHP | 470 | 2800 | 5.96 | $9,408 |
| HMO | 508 | 2968 | 5.84 | $7,981 |
| PPO | 504 | 2898 | 5.75 | $7,627 |
| EPO | 513 | 2994 | 5.84 | $7,365 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0150 | 10 | 5 | 50.0% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-1168 | 6 | 4 | 66.7% |
| MBR-0752 | 7 | 4 | 57.1% |
| MBR-0093 | 8 | 4 | 50.0% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 805 | $20,039,119 | $15,452,587 | 77.1% |
| 70450 | 1014 | $666,712 | $516,061 | 77.4% |
| 93000 | 1078 | $107,460 | $83,188 | 77.4% |
| 99214 | 1005 | $168,603 | $130,525 | 77.4% |
| 99213 | 1013 | $121,433 | $94,105 | 77.5% |
| 43239 | 1058 | $2,193,126 | $1,701,202 | 77.6% |

## Paid-amount concentration

Share of total paid (11660 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 117 | 17.4% |
| top 5% | 583 | 65.9% |
| top 10% | 1166 | 85.1% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 371 | 99285 (13%), 93000 (12%), 80053 (11%) |
| not medically necessary | 366 | 43239 (13%), 99285 (11%), 99213 (11%) |
| missing prior authorization | 365 | 85025 (12%), 70450 (12%), 97110 (11%) |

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
| 27447 | 942 | $24,940 | $13,051,961 | 14.5% |
| 43239 | 1233 | $2,066 | $1,436,975 | 14.2% |
| 99285 | 1221 | $1,057 | $741,213 | 13.4% |
| 70450 | 1160 | $655 | $438,281 | 12.6% |
| 99214 | 1163 | $168 | $110,862 | 13.6% |

## Member utilization

1855 of 1995 synthetic members have 3+ claims and account for 97.5% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1583 | 15 | $33,894 |
| MBR-1200 | 15 | $20,251 |
| MBR-0297 | 15 | $5,095 |
| MBR-0963 | 14 | $60,406 |
| MBR-0209 | 14 | $35,589 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 420 | not medically necessary | 103 |
| HDHP | 381 | missing prior authorization | 94 |
| HMO | 407 | not medically necessary | 95 |
| PPO | 378 | not medically necessary | 91 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2994 | 14.0% | 12.8% to 15.3% | no |
| HMO | 2968 | 13.7% | 12.5% to 15.0% | no |
| PPO | 2898 | 13.0% | 11.9% to 14.3% | no |
| HDHP | 2800 | 13.6% | 12.4% to 14.9% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $247 | $1,585 | $1,378 | $1,633 | $1,321 | $1,522 |
| HDHP | $332 | $1,953 | $1,908 | $1,706 | $1,709 | $1,973 |
| HMO | $270 | $1,813 | $1,747 | $1,481 | $1,671 | $1,450 |
| PPO | $245 | $1,408 | $1,650 | $1,309 | $1,664 | $1,637 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.6%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1244 | 13.3% | 11.6% to 15.3% | no |
| 43239 | 1233 | 14.2% | 12.4% to 16.2% | no |
| 99285 | 1221 | 13.4% | 11.6% to 15.5% | no |
| 80053 | 1190 | 13.4% | 11.6% to 15.4% | no |
| 85025 | 1178 | 13.7% | 11.8% to 15.8% | no |
| 99213 | 1175 | 13.8% | 11.9% to 15.9% | no |
| 99214 | 1163 | 13.6% | 11.7% to 15.7% | no |
| 70450 | 1160 | 12.6% | 10.8% to 14.6% | no |
| 97110 | 1154 | 13.7% | 11.8% to 15.8% | no |
| 27447 | 942 | 14.5% | 12.4% to 16.9% | no |

## Denial-reason mix by procedure

Among 1586 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 33.03, df = 36, p = 0.6106, Cramer's V = 0.0722. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 805 | 22.9% | 15.5% | $19,196 |
| 43239 | 1058 | 22.4% | 15.5% | $1,608 |
| 93000 | 1078 | 22.6% | 15.4% | $77 |
| 99213 | 1013 | 22.5% | 15.4% | $93 |
| 97110 | 996 | 22.3% | 15.2% | $93 |
| 99285 | 1057 | 22.4% | 15.1% | $826 |
| 70450 | 1014 | 22.6% | 15.1% | $509 |
| 99214 | 1005 | 22.6% | 15.1% | $130 |
| 85025 | 1017 | 22.2% | 15.0% | $41 |
| 80053 | 1031 | 21.9% | 15.0% | $62 |

## Member denial experience

Members with 3+ claims (1855). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 813 | 43.8% |
| 1 denial | 649 | 35.0% |
| 2+ denials | 393 | 21.2% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2080 | 263 | 12.6% | out-of-network provider |
| 18-29 | 1824 | 225 | 12.3% | not medically necessary |
| 30-44 | 1895 | 247 | 13.0% | out-of-network provider |
| 45-59 | 1897 | 263 | 13.9% | out-of-network provider |
| 60-74 | 1998 | 277 | 13.9% | not medically necessary |
| 75+ | 1966 | 311 | 15.8% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +435.4% | +414.1% | +1.32 pp |
| 2026-10 | +10.0% | +3.4% | +1.29 pp |
| 2026-11 | -17.0% | -11.3% | -1.08 pp |

## Potential duplicate services

318 groups share a member, procedure and service date (review queue, not a quality failure).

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

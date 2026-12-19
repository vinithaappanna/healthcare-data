# Healthcare Data - claims pipeline report

Generated 2026-12-19 02:15 UTC. All data is synthetic - no real member, patient or plan information.

**13340 claims** in store. Billed $33,725,796, paid $18,852,409, denied 1821 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table). 2026-12 is month to date (latest stored service date: 2026-12-18). Do not compare that total with a full month.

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
| 2026-09 | 3747 | $9,122,101 | $7,016,229 | $5,302,092 | 13.2% |
| 2026-10 | 4374 | $10,923,269 | $8,295,515 | $5,888,901 | 14.7% |
| 2026-11 | 3697 | $9,730,282 | $7,439,303 | $5,457,115 | 13.5% |
| 2026-12 | 522 | $1,384,823 | $1,032,933 | $684,756 | 13.8% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%. The date count shows calendar dates with at least one stored claim, not extract completeness or enrollment. Claims with invalid service dates are counted separately and included in the share denominator.

| Month | Claims | Share | Dates with claims / calendar days |
| --- | ---: | ---: | ---: |
| 2025-11 | 18 | 0.1% | 9 / 30 |
| 2025-12 | 44 | 0.3% | 23 / 31 |
| 2026-01 | 31 | 0.2% | 20 / 31 |
| 2026-02 | 32 | 0.2% | 18 / 28 |
| 2026-03 | 45 | 0.3% | 24 / 31 |
| 2026-04 | 48 | 0.4% | 25 / 30 |
| 2026-05 | 43 | 0.3% | 26 / 31 |
| 2026-06 | 46 | 0.3% | 22 / 30 |
| 2026-07 | 47 | 0.4% | 24 / 31 |
| 2026-08 | 646 | 4.8% | 29 / 31 |
| 2026-09 | 3747 | 28.1% | 30 / 30 |
| 2026-10 (largest) | 4374 | 32.8% | 31 / 31 |
| 2026-11 | 3697 | 27.7% | 30 / 30 |
| 2026-12 | 522 | 3.9% | 18 / 31 |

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
| 2026-09 | generated | 2149 | 58.1% | 12.7% |
| 2026-09 | regenerated | 1553 | 41.9% | 11.5% |
| 2026-10 | generated | 2769 | 63.8% | 15.2% |
| 2026-10 | regenerated | 1571 | 36.2% | 12.0% |
| 2026-11 | generated | 2656 | 72.2% | 14.0% |
| 2026-11 | regenerated | 1022 | 27.8% | 10.6% |
| 2026-12 | generated | 522 | 100.0% | 13.8% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2344 | $2,651 | $3,547,451 | 12.8% |
| M54.5 | Low back pain | 2357 | $2,369 | $3,212,157 | 13.4% |
| Z00.00 | General adult medical exam | 1800 | $3,044 | $3,128,354 | 14.0% |
| J06.9 | Acute upper respiratory infection | 2293 | $2,436 | $3,075,205 | 14.3% |
| E11.9 | Type 2 diabetes without complications | 2243 | $2,399 | $2,967,684 | 13.4% |
| R51 | Headache | 2303 | $2,381 | $2,921,558 | 14.2% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 2357 | 13.4% | 12.0% to 14.8% | no |
| I10 | 2344 | 12.8% | 11.5% to 14.2% | no |
| R51 | 2303 | 14.2% | 12.8% to 15.6% | no |
| J06.9 | 2293 | 14.3% | 12.9% to 15.8% | no |
| E11.9 | 2243 | 13.4% | 12.1% to 14.9% | no |
| Z00.00 | 1800 | 14.0% | 12.5% to 15.7% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 43239 | 264 | 16.3% | $305,921 |
| R51 | 80053 | 262 | 12.2% | $12,273 |
| R51 | 93000 | 261 | 13.0% | $14,883 |
| M54.5 | 43239 | 255 | 14.5% | $288,641 |
| J06.9 | 70450 | 253 | 14.6% | $91,426 |
| J06.9 | 93000 | 252 | 12.3% | $14,552 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 10238 | 76.8% | $25,604,340 | $16,769,884 |
| adjusted | 1281 | 9.6% | $3,220,590 | $2,082,525 |
| denied | 1821 | 13.7% | $4,900,866 | $0 |

## Leading denial reason by month

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 495 | missing prior authorization | 25.9% |
| 2026-10 | 643 | missing prior authorization | 25.2% |
| 2026-11 | 499 | out-of-network provider | 23.8% |
| 2026-12 | 72 | not medically necessary | 30.6% |

## Denial reasons

- not medically necessary (422)
- out-of-network provider (420)
- missing prior authorization (406)
- timely filing exceeded (388)
- duplicate claim (185)

## Plan mix

- EPO: 3411
- HMO: 3405
- PPO: 3316
- HDHP: 3208

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3411 | 13.8% | 53.8% |
| HMO | 3405 | 13.8% | 55.6% |
| PPO | 3316 | 13.1% | 55.5% |
| HDHP | 3208 | 13.9% | 58.6% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2881 | 22.6% | 16.1% |
| HMO | 2936 | 23.0% | 15.4% |
| EPO | 2939 | 23.2% | 15.3% |
| HDHP | 2763 | 22.2% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $4,900,866.23 | 14.5% |
| Network discount | $6,548,883.35 | 19.4% |
| Member share | $3,423,637.45 | 10.2% |
| Plan paid | $18,852,408.90 | 55.9% |
| Total billed | $33,725,795.93 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HMO | 3405 | $148.83 | $2,699.40 | $32,517.80 |
| PPO | 3316 | $148.94 | $2,584.34 | $32,461.47 |
| HDHP | 3208 | $152.62 | $2,718.18 | $32,440.29 |
| EPO | 3411 | $147.33 | $2,573.56 | $31,906.11 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 13340 claims: chi2 = 1.075, df = 3, p = 0.783. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 13340 claims: chi2 = 10.653, df = 5, p = 0.0587. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1997 members with claims: mean 6.68, variance 6.888, variance-to-mean ratio 1.031. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.14 | 1.53x |
| CLM-61118-B03-000014 | 85025 | 79.58 | 52.14 | 1.53x |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.14 | 1.53x |
| CLM-61121-B09-000026 | 85025 | 79.64 | 52.14 | 1.53x |
| CLM-61126-B01-000009 | 85025 | 79.83 | 52.14 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 3411 | 13.8% | 1,412,360.72 | 17.3% |
| HMO | 3405 | 13.8% | 1,267,345.71 | 14.6% |
| PPO | 3316 | 13.1% | 1,217,137.20 | 14.6% |
| HDHP | 3208 | 13.9% | 1,004,022.60 | 11.8% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 794 | 43.6% | 2,401,047.96 |
| clinical review | 422 | 23.2% | 1,045,771.27 |
| network / coverage | 420 | 23.1% | 1,130,694.84 |
| billing error | 185 | 10.2% | 323,352.16 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 10238 | 10238 | 84.9% | 77.5% |
| adjusted | 1281 | 1281 | 84.7% | 78.0% |
| denied | 1821 | 1637 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 388 | $1,219,047 | 24.9% | $3,142 |
| missing prior authorization | 406 | $1,182,001 | 24.1% | $2,911 |
| out-of-network provider | 420 | $1,130,695 | 23.1% | $2,692 |
| not medically necessary | 422 | $1,045,771 | 21.3% | $2,478 |
| duplicate claim | 185 | $323,352 | 6.6% | $1,748 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 376 (399 later claims)
- Later claims denied as duplicate: 185
- Later claims still paid: 198 ($409,481 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 12 | 0.6% | $19,788 | 0.1% |
| 2 claims | 59 | 2.9% | $182,664 | 1.0% |
| 3 claims | 133 | 6.7% | $469,042 | 2.5% |
| 4+ claims | 1793 | 89.8% | $18,180,916 | 96.4% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3863 | 29.0% | $149,814 | 0.8% | 13.4% |
| $100-$999 | 6203 | 46.5% | $1,129,374 | 6.0% | 13.7% |
| $1,000-$9,999 | 2166 | 16.2% | $2,189,257 | 11.6% | 13.7% |
| $10,000+ | 1108 | 8.3% | $15,383,963 | 81.6% | 14.4% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 13,340 | 13,340 | yes |
| claims: plan mix | 13,340 | 13,340 | yes |
| claims: plan performance | 13,340 | 13,340 | yes |
| claims: age bands | 13,340 | 13,340 | yes |
| claims: cost per member | 13,340 | 13,340 | yes |
| billed $: monthly view | 33,725,795.93 | 33,725,795.93 | yes |
| allowed $: monthly view | 25,761,760.85 | 25,761,760.85 | yes |
| paid $: monthly view | 18,852,408.9 | 18,852,408.9 | yes |
| paid $: age bands | 18,852,408.9 | 18,852,408.9 | yes |
| billed $: waterfall components | 33,725,795.93 | 33,725,795.93 | yes |
| paid $: waterfall | 18,852,408.9 | 18,852,408.9 | yes |
| denied claims: monthly view | 1,821 | 1,821 | yes |
| denied claims: reasons | 1,821 | 1,821 | yes |
| claims by status: adjusted | 1,281 | 1,281 | yes |
| claims by status: denied | 1,821 | 1,821 | yes |
| claims by status: paid | 10,238 | 10,238 | yes |
| paid $ by status: adjusted | 2,082,524.9 | 2,082,524.9 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 16,769,884.0 | 16,769,884.0 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 8203 |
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
| HDHP | 470 | 3208 | 6.83 | $10,643 |
| HMO | 508 | 3405 | 6.70 | $9,487 |
| PPO | 504 | 3316 | 6.58 | $9,194 |
| EPO | 515 | 3411 | 6.62 | $8,537 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-1168 | 7 | 5 | 71.4% |
| MBR-0232 | 11 | 5 | 45.5% |
| MBR-0296 | 11 | 5 | 45.5% |
| MBR-0961 | 11 | 5 | 45.5% |
| MBR-1244 | 11 | 5 | 45.5% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 948 | $23,545,139 | $18,181,361 | 77.2% |
| 70450 | 1169 | $769,411 | $594,505 | 77.3% |
| 99213 | 1180 | $141,639 | $109,478 | 77.3% |
| 99214 | 1132 | $190,177 | $147,394 | 77.5% |
| 43239 | 1207 | $2,501,104 | $1,940,155 | 77.6% |
| 93000 | 1230 | $122,940 | $95,435 | 77.6% |

## Paid-amount concentration

Share of total paid (13340 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 134 | 17.2% |
| top 5% | 667 | 65.1% |
| top 10% | 1334 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 422 | 43239 (13%), 99285 (12%), 99213 (11%) |
| out-of-network provider | 420 | 99285 (12%), 93000 (11%), 43239 (11%) |
| missing prior authorization | 406 | 70450 (12%), 85025 (12%), 99213 (10%) |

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
| 27447 | 1108 | $24,918 | $15,383,963 | 14.4% |
| 43239 | 1412 | $2,067 | $1,641,015 | 14.5% |
| 99285 | 1382 | $1,052 | $831,720 | 13.7% |
| 70450 | 1343 | $656 | $505,331 | 13.0% |
| 99214 | 1315 | $168 | $125,218 | 13.9% |

## Member utilization

1926 of 1997 synthetic members have 3+ claims and account for 98.9% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1583 | 18 | $50,008 |
| MBR-0963 | 15 | $60,406 |
| MBR-1200 | 15 | $20,251 |
| MBR-0297 | 15 | $5,095 |
| MBR-0587 | 15 | $3,742 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 472 | missing prior authorization | 114 |
| HDHP | 445 | missing prior authorization | 103 |
| HMO | 469 | not medically necessary | 110 |
| PPO | 435 | not medically necessary | 106 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3411 | 13.8% | 12.7% to 15.0% | no |
| HMO | 3405 | 13.8% | 12.7% to 15.0% | no |
| PPO | 3316 | 13.1% | 12.0% to 14.3% | no |
| HDHP | 3208 | 13.9% | 12.7% to 15.1% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $244 | $1,569 | $1,397 | $1,647 | $1,386 | $1,617 |
| HDHP | $311 | $1,989 | $1,765 | $1,785 | $1,705 | $1,938 |
| HMO | $276 | $1,753 | $1,784 | $1,562 | $1,750 | $1,559 |
| PPO | $248 | $1,413 | $1,740 | $1,304 | $1,739 | $1,852 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.7%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1420 | 13.4% | 11.7% to 15.2% | no |
| 43239 | 1412 | 14.5% | 12.8% to 16.4% | no |
| 99285 | 1382 | 13.7% | 12.0% to 15.6% | no |
| 99213 | 1363 | 13.4% | 11.7% to 15.3% | no |
| 85025 | 1345 | 13.8% | 12.0% to 15.7% | no |
| 70450 | 1343 | 13.0% | 11.3% to 14.9% | no |
| 80053 | 1336 | 13.0% | 11.2% to 14.9% | no |
| 97110 | 1316 | 13.6% | 11.9% to 15.6% | no |
| 99214 | 1315 | 13.9% | 12.2% to 15.9% | no |
| 27447 | 1108 | 14.4% | 12.5% to 16.6% | no |

## Denial-reason mix by procedure

Among 1821 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 35.151, df = 36, p = 0.5088, Cramer's V = 0.0695. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1207 | 22.4% | 15.4% | $1,607 |
| 27447 | 948 | 22.8% | 15.4% | $19,179 |
| 93000 | 1230 | 22.4% | 15.3% | $78 |
| 99285 | 1193 | 22.3% | 15.3% | $823 |
| 99213 | 1180 | 22.7% | 15.3% | $93 |
| 85025 | 1160 | 22.3% | 15.1% | $41 |
| 97110 | 1137 | 22.4% | 15.1% | $93 |
| 99214 | 1132 | 22.5% | 15.0% | $130 |
| 70450 | 1169 | 22.7% | 15.0% | $509 |
| 80053 | 1163 | 22.0% | 15.0% | $62 |

## Member denial experience

Members with 3+ claims (1926). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 758 | 39.4% |
| 1 denial | 705 | 36.6% |
| 2+ denials | 463 | 24.0% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2373 | 304 | 12.8% | out-of-network provider |
| 18-29 | 2082 | 263 | 12.6% | timely filing exceeded |
| 30-44 | 2166 | 288 | 13.3% | out-of-network provider |
| 45-59 | 2183 | 305 | 14.0% | out-of-network provider |
| 60-74 | 2287 | 311 | 13.6% | not medically necessary |
| 75+ | 2249 | 350 | 15.6% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +480.0% | +463.3% | +1.29 pp |
| 2026-10 | +16.7% | +11.1% | +1.49 pp |
| 2026-11 | -15.5% | -7.3% | -1.20 pp |

## Potential duplicate services

376 groups share a member, procedure and service date (review queue, not a quality failure).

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

# Healthcare Data - claims pipeline report

Generated 2026-12-21 09:21 UTC. All data is synthetic - no real member, patient or plan information.

**14000 claims** in store. Billed $35,245,396, paid $19,725,248, denied 1909 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table). 2026-12 is month to date (latest stored service date: 2026-12-20). Do not compare that total with a full month.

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
| 2026-09 | 3812 | $9,201,309 | $7,076,502 | $5,351,075 | 13.2% |
| 2026-10 | 4593 | $11,345,341 | $8,605,119 | $6,115,452 | 14.7% |
| 2026-11 | 3910 | $10,346,236 | $7,909,302 | $5,824,212 | 13.5% |
| 2026-12 | 685 | $1,787,189 | $1,341,764 | $914,962 | 13.3% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%. The date count shows calendar dates with at least one stored claim, not extract completeness or enrollment. Claims with invalid service dates are counted separately and included in the share denominator.

| Month | Claims | Share | Dates with claims / calendar days |
| --- | ---: | ---: | ---: |
| 2025-11 | 18 | 0.1% | 9 / 30 |
| 2025-12 | 44 | 0.3% | 23 / 31 |
| 2026-01 | 31 | 0.2% | 20 / 31 |
| 2026-02 | 32 | 0.2% | 18 / 28 |
| 2026-03 | 45 | 0.3% | 24 / 31 |
| 2026-04 | 48 | 0.3% | 25 / 30 |
| 2026-05 | 43 | 0.3% | 26 / 31 |
| 2026-06 | 46 | 0.3% | 22 / 30 |
| 2026-07 | 47 | 0.3% | 24 / 31 |
| 2026-08 | 646 | 4.6% | 29 / 31 |
| 2026-09 | 3812 | 27.2% | 30 / 30 |
| 2026-10 (largest) | 4593 | 32.8% | 31 / 31 |
| 2026-11 | 3910 | 27.9% | 30 / 30 |
| 2026-12 | 685 | 4.9% | 20 / 31 |

## Service months by data origin

Claims and denial rate per month split by data-origin family (months under 30 claims omitted). Origins differ in base rate, so a change in a monthly rate can come from the mix of batches rather than from time. The mix shifts a lot across these months. Historical rows are preserved as ingested.

Excluded claims: 0 with invalid service dates, 117 tagged based on denial outcome, and 17 in months below the volume floor.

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
| 2026-09 | generated | 2214 | 58.8% | 12.7% |
| 2026-09 | regenerated | 1553 | 41.2% | 11.5% |
| 2026-10 | generated | 2988 | 65.5% | 15.1% |
| 2026-10 | regenerated | 1571 | 34.5% | 12.0% |
| 2026-11 | generated | 2869 | 73.7% | 13.9% |
| 2026-11 | regenerated | 1022 | 26.3% | 10.6% |
| 2026-12 | generated | 685 | 100.0% | 13.3% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2485 | $2,581 | $3,653,373 | 13.2% |
| M54.5 | Low back pain | 2470 | $2,380 | $3,392,286 | 13.3% |
| Z00.00 | General adult medical exam | 1882 | $3,074 | $3,301,872 | 14.0% |
| J06.9 | Acute upper respiratory infection | 2413 | $2,435 | $3,255,759 | 14.0% |
| E11.9 | Type 2 diabetes without complications | 2338 | $2,416 | $3,136,591 | 13.2% |
| R51 | Headache | 2412 | $2,341 | $2,985,366 | 14.2% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| I10 | 2485 | 13.2% | 11.9% to 14.5% | no |
| M54.5 | 2470 | 13.3% | 12.0% to 14.7% | no |
| J06.9 | 2413 | 14.0% | 12.7% to 15.4% | no |
| R51 | 2412 | 14.2% | 12.9% to 15.7% | no |
| E11.9 | 2338 | 13.2% | 11.9% to 14.6% | no |
| Z00.00 | 1882 | 14.0% | 12.5% to 15.6% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 43239 | 273 | 16.5% | $317,173 |
| R51 | 80053 | 273 | 11.7% | $12,773 |
| J06.9 | 93000 | 272 | 12.5% | $15,839 |
| R51 | 93000 | 271 | 12.9% | $15,517 |
| I10 | 93000 | 266 | 14.7% | $15,174 |
| M54.5 | 93000 | 265 | 12.4% | $15,264 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 10746 | 76.8% | $26,876,595 | $17,593,386 |
| adjusted | 1345 | 9.6% | $3,297,084 | $2,131,861 |
| denied | 1909 | 13.6% | $5,071,717 | $0 |

## Leading denial reason by month

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 505 | missing prior authorization | 26.1% |
| 2026-10 | 674 | missing prior authorization | 24.6% |
| 2026-11 | 527 | timely filing exceeded | 23.5% |
| 2026-12 | 91 | not medically necessary | 31.9% |

## Denial reasons

- not medically necessary (450)
- out-of-network provider (437)
- missing prior authorization (421)
- timely filing exceeded (405)
- duplicate claim (196)

## Plan mix

- EPO: 3592
- HMO: 3580
- PPO: 3457
- HDHP: 3371

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3592 | 13.8% | 53.8% |
| HMO | 3580 | 13.8% | 55.8% |
| PPO | 3457 | 13.3% | 55.6% |
| HDHP | 3371 | 13.7% | 58.6% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2998 | 22.5% | 16.2% |
| HMO | 3086 | 22.9% | 15.6% |
| EPO | 3097 | 23.2% | 15.3% |
| HDHP | 2910 | 22.3% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $5,071,717.19 | 14.4% |
| Network discount | $6,850,716.38 | 19.4% |
| Member share | $3,597,714.85 | 10.2% |
| Plan paid | $19,725,247.62 | 56.0% |
| Total billed | $35,245,396.04 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HMO | 3580 | $148.55 | $2,671.70 | $32,530.89 |
| PPO | 3457 | $148.85 | $2,612.47 | $32,454.37 |
| HDHP | 3371 | $152.47 | $2,704.09 | $32,199.12 |
| EPO | 3592 | $146.90 | $2,571.90 | $31,920.47 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 14000 claims: chi2 = 0.526, df = 3, p = 0.9131. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 14000 claims: chi2 = 9.312, df = 5, p = 0.0973. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1998 members with claims: mean 7.007, variance 7.253, variance-to-mean ratio 1.035. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.24 | 1.53x |
| CLM-61126-B01-000009 | 85025 | 79.83 | 52.24 | 1.53x |
| CLM-61208-B04-000046 | 85025 | 79.86 | 52.24 | 1.53x |
| CLM-61210-B03-000056 | 85025 | 79.78 | 52.24 | 1.53x |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.24 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 3592 | 13.8% | 1,479,911.52 | 17.2% |
| HMO | 3580 | 13.8% | 1,296,210.06 | 14.3% |
| PPO | 3457 | 13.3% | 1,262,446.50 | 14.4% |
| HDHP | 3371 | 13.7% | 1,033,149.11 | 11.7% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 826 | 43.3% | 2,467,926.55 |
| clinical review | 450 | 23.6% | 1,075,726.21 |
| network / coverage | 437 | 22.9% | 1,162,426.88 |
| billing error | 196 | 10.3% | 365,637.55 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 10746 | 10746 | 84.9% | 77.5% |
| adjusted | 1345 | 1345 | 84.7% | 78.0% |
| denied | 1909 | 1714 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 binomial standard errors from the rate across all claims with valid service dates. Cells under 20 claims contribute to that overall rate but are not screened. The screen treats claims as independent and does not adjust for testing many cells. Flags are prompts to investigate, not findings. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 405 | $1,244,383 | 24.5% | $3,073 |
| missing prior authorization | 421 | $1,223,544 | 24.1% | $2,906 |
| out-of-network provider | 437 | $1,162,427 | 22.9% | $2,660 |
| not medically necessary | 450 | $1,075,726 | 21.2% | $2,390 |
| duplicate claim | 196 | $365,638 | 7.2% | $1,866 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 397 (422 later claims)
- Later claims denied as duplicate: 196
- Later claims still paid: 210 ($415,266 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 8 | 0.4% | $17,930 | 0.1% |
| 2 claims | 52 | 2.6% | $178,889 | 0.9% |
| 3 claims | 108 | 5.4% | $354,942 | 1.8% |
| 4+ claims | 1830 | 91.6% | $19,173,487 | 97.2% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 4072 | 29.1% | $157,834 | 0.8% | 13.4% |
| $100-$999 | 6499 | 46.4% | $1,184,609 | 6.0% | 13.6% |
| $1,000-$9,999 | 2270 | 16.2% | $2,298,199 | 11.7% | 13.8% |
| $10,000+ | 1159 | 8.3% | $16,084,606 | 81.5% | 14.4% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 14,000 | 14,000 | yes |
| claims: plan mix | 14,000 | 14,000 | yes |
| claims: plan performance | 14,000 | 14,000 | yes |
| claims: age bands | 14,000 | 14,000 | yes |
| claims: cost per member | 14,000 | 14,000 | yes |
| billed $: monthly view | 35,245,396.04 | 35,245,396.04 | yes |
| allowed $: monthly view | 26,910,468.11 | 26,910,468.11 | yes |
| paid $: monthly view | 19,725,247.62 | 19,725,247.62 | yes |
| paid $: age bands | 19,725,247.62 | 19,725,247.62 | yes |
| billed $: waterfall components | 35,245,396.04 | 35,245,396.04 | yes |
| paid $: waterfall | 19,725,247.62 | 19,725,247.62 | yes |
| denied claims: monthly view | 1,909 | 1,909 | yes |
| denied claims: reasons | 1,909 | 1,909 | yes |
| claims by status: adjusted | 1,345 | 1,345 | yes |
| claims by status: denied | 1,909 | 1,909 | yes |
| claims by status: paid | 10,746 | 10,746 | yes |
| paid $ by status: adjusted | 2,131,861.48 | 2,131,861.48 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 17,593,386.14 | 17,593,386.14 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 8863 |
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
| HDHP | 470 | 3371 | 7.17 | $11,058 |
| HMO | 509 | 3580 | 7.03 | $9,895 |
| PPO | 504 | 3457 | 6.86 | $9,676 |
| EPO | 515 | 3592 | 6.97 | $8,961 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-1168 | 7 | 5 | 71.4% |
| MBR-0296 | 11 | 5 | 45.5% |
| MBR-0961 | 11 | 5 | 45.5% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-0150 | 12 | 5 | 41.7% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 992 | $24,637,834 | $19,027,272 | 77.2% |
| 99213 | 1239 | $148,483 | $114,787 | 77.3% |
| 70450 | 1220 | $802,881 | $620,822 | 77.3% |
| 99214 | 1183 | $198,810 | $154,228 | 77.6% |
| 97110 | 1200 | $144,236 | $111,956 | 77.6% |
| 43239 | 1264 | $2,624,256 | $2,037,614 | 77.6% |

## Paid-amount concentration

Share of total paid (14000 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 140 | 17.1% |
| top 5% | 700 | 65.2% |
| top 10% | 1400 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 450 | 43239 (13%), 99285 (12%), 99213 (11%) |
| out-of-network provider | 437 | 93000 (12%), 99285 (11%), 80053 (11%) |
| missing prior authorization | 421 | 70450 (12%), 85025 (11%), 99213 (10%) |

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
| 27447 | 1159 | $24,876 | $16,084,606 | 14.4% |
| 43239 | 1479 | $2,072 | $1,724,446 | 14.5% |
| 99285 | 1451 | $1,052 | $872,231 | 13.7% |
| 70450 | 1398 | $656 | $528,281 | 12.7% |
| 99214 | 1377 | $168 | $131,053 | 14.1% |

## Member utilization

1938 of 1998 synthetic members have 3+ claims and account for 99.0% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1583 | 18 | $50,008 |
| MBR-0220 | 17 | $27,003 |
| MBR-0297 | 16 | $5,185 |
| MBR-0587 | 16 | $3,875 |
| MBR-0963 | 15 | $60,406 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 495 | not medically necessary | 121 |
| HDHP | 461 | out-of-network provider | 107 |
| HMO | 494 | not medically necessary | 119 |
| PPO | 459 | not medically necessary | 114 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3592 | 13.8% | 12.7% to 14.9% | no |
| HMO | 3580 | 13.8% | 12.7% to 15.0% | no |
| PPO | 3457 | 13.3% | 12.2% to 14.4% | no |
| HDHP | 3371 | 13.7% | 12.6% to 14.9% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $242 | $1,520 | $1,489 | $1,647 | $1,361 | $1,558 |
| HDHP | $314 | $1,898 | $1,720 | $1,804 | $1,698 | $1,962 |
| HMO | $270 | $1,755 | $1,792 | $1,587 | $1,736 | $1,533 |
| PPO | $255 | $1,418 | $1,793 | $1,361 | $1,756 | $1,803 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.6%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1500 | 13.5% | 11.9% to 15.4% | no |
| 43239 | 1479 | 14.5% | 12.8% to 16.4% | no |
| 99285 | 1451 | 13.7% | 12.0% to 15.6% | no |
| 99213 | 1430 | 13.4% | 11.7% to 15.2% | no |
| 85025 | 1419 | 13.7% | 12.0% to 15.6% | no |
| 80053 | 1402 | 13.1% | 11.4% to 14.9% | no |
| 70450 | 1398 | 12.7% | 11.1% to 14.6% | no |
| 97110 | 1385 | 13.4% | 11.7% to 15.2% | no |
| 99214 | 1377 | 14.1% | 12.3% to 16.0% | no |
| 27447 | 1159 | 14.4% | 12.5% to 16.6% | no |

## Denial-reason mix by procedure

Among 1909 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 34.04, df = 36, p = 0.5621, Cramer's V = 0.0668. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 992 | 22.8% | 15.5% | $19,181 |
| 43239 | 1264 | 22.4% | 15.4% | $1,612 |
| 93000 | 1297 | 22.3% | 15.3% | $78 |
| 99213 | 1239 | 22.7% | 15.3% | $93 |
| 99285 | 1252 | 22.3% | 15.3% | $822 |
| 97110 | 1200 | 22.4% | 15.0% | $93 |
| 99214 | 1183 | 22.4% | 15.0% | $130 |
| 85025 | 1225 | 22.2% | 15.0% | $41 |
| 80053 | 1219 | 22.1% | 15.0% | $62 |
| 70450 | 1220 | 22.7% | 14.9% | $509 |

## Member denial experience

Members with 3+ claims (1938). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 733 | 37.8% |
| 1 denial | 711 | 36.7% |
| 2+ denials | 494 | 25.5% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2503 | 322 | 12.9% | out-of-network provider |
| 18-29 | 2180 | 279 | 12.8% | not medically necessary |
| 30-44 | 2278 | 302 | 13.3% | out-of-network provider |
| 45-59 | 2298 | 326 | 14.2% | out-of-network provider |
| 60-74 | 2400 | 321 | 13.4% | not medically necessary |
| 75+ | 2341 | 359 | 15.3% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +490.1% | +468.6% | +1.33 pp |
| 2026-10 | +20.5% | +14.3% | +1.43 pp |
| 2026-11 | -14.9% | -4.8% | -1.20 pp |

## Potential duplicate services

397 groups share a member, procedure and service date (review queue, not a quality failure).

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

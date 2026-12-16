# Healthcare Data - claims pipeline report

Generated 2026-12-16 09:07 UTC. All data is synthetic - no real member, patient or plan information.

**12560 claims** in store. Billed $31,343,803, paid $17,494,974, denied 1700 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table). 2026-12 is month to date (latest stored service date: 2026-12-16). Do not compare that total with a full month.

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
| 2026-09 | 3627 | $8,707,981 | $6,685,202 | $5,043,054 | 13.2% |
| 2026-10 | 4121 | $10,236,277 | $7,806,619 | $5,524,039 | 14.5% |
| 2026-11 | 3455 | $8,854,594 | $6,774,138 | $4,965,813 | 13.4% |
| 2026-12 | 357 | $979,630 | $706,614 | $442,521 | 14.0% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.1% |
| 2025-12 | 44 | 0.4% |
| 2026-01 | 31 | 0.2% |
| 2026-02 | 32 | 0.2% |
| 2026-03 | 45 | 0.4% |
| 2026-04 | 48 | 0.4% |
| 2026-05 | 43 | 0.3% |
| 2026-06 | 46 | 0.4% |
| 2026-07 | 47 | 0.4% |
| 2026-08 | 646 | 5.1% |
| 2026-09 | 3627 | 28.9% |
| 2026-10 (largest) | 4121 | 32.8% |
| 2026-11 | 3455 | 27.5% |
| 2026-12 | 357 | 2.8% |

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
| 2026-09 | generated | 2029 | 56.6% | 12.6% |
| 2026-09 | regenerated | 1553 | 43.4% | 11.5% |
| 2026-10 | generated | 2516 | 61.6% | 14.9% |
| 2026-10 | regenerated | 1571 | 38.4% | 12.0% |
| 2026-11 | generated | 2414 | 70.3% | 13.9% |
| 2026-11 | regenerated | 1022 | 29.7% | 10.6% |
| 2026-12 | generated | 357 | 100.0% | 14.0% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2203 | $2,552 | $3,239,944 | 12.6% |
| M54.5 | Low back pain | 2216 | $2,337 | $2,983,609 | 13.4% |
| Z00.00 | General adult medical exam | 1677 | $3,040 | $2,901,037 | 13.8% |
| J06.9 | Acute upper respiratory infection | 2162 | $2,423 | $2,886,342 | 13.9% |
| R51 | Headache | 2195 | $2,367 | $2,755,371 | 14.1% |
| E11.9 | Type 2 diabetes without complications | 2107 | $2,378 | $2,728,672 | 13.5% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.5%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 2216 | 13.4% | 12.0% to 14.9% | no |
| I10 | 2203 | 12.6% | 11.2% to 14.0% | no |
| R51 | 2195 | 14.1% | 12.7% to 15.6% | no |
| J06.9 | 2162 | 13.9% | 12.5% to 15.4% | no |
| E11.9 | 2107 | 13.5% | 12.1% to 15.0% | no |
| Z00.00 | 1677 | 13.8% | 12.2% to 15.5% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 255 | 12.6% | $11,831 |
| R51 | 93000 | 252 | 12.3% | $14,470 |
| R51 | 43239 | 245 | 16.3% | $283,549 |
| J06.9 | 93000 | 241 | 11.6% | $14,020 |
| M54.5 | 43239 | 241 | 14.5% | $272,955 |
| M54.5 | 85025 | 241 | 13.3% | $7,287 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 9645 | 76.8% | $23,787,370 | $15,564,087 |
| adjusted | 1215 | 9.7% | $2,989,502 | $1,930,886 |
| denied | 1700 | 13.5% | $4,566,931 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 478 | missing prior authorization | 26.4% |
| 2026-10 | 597 | missing prior authorization | 26.5% |
| 2026-11 | 463 | timely filing exceeded | 24.0% |
| 2026-12 | 50 | not medically necessary | 26.0% |

## Denial reasons

- out-of-network provider (396)
- not medically necessary (393)
- missing prior authorization (385)
- timely filing exceeded (358)
- duplicate claim (168)

## Plan mix

- EPO: 3229
- HMO: 3186
- PPO: 3120
- HDHP: 3025

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3229 | 13.8% | 54.1% |
| HMO | 3186 | 13.6% | 55.1% |
| PPO | 3120 | 13.0% | 55.1% |
| HDHP | 3025 | 13.8% | 58.8% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2714 | 22.7% | 16.4% |
| HMO | 2753 | 22.9% | 15.4% |
| EPO | 2785 | 23.1% | 15.2% |
| HDHP | 2608 | 22.3% | 14.7% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $4,566,931.28 | 14.6% |
| Network discount | $6,092,880.55 | 19.4% |
| Member share | $3,189,017.35 | 10.2% |
| Plan paid | $17,494,973.58 | 55.8% |
| Total billed | $31,343,802.76 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HMO | 3186 | $148.52 | $2,662.92 | $32,528.29 |
| PPO | 3120 | $148.61 | $2,541.30 | $32,460.77 |
| HDHP | 3025 | $151.34 | $2,710.47 | $32,219.48 |
| EPO | 3229 | $146.98 | $2,561.92 | $31,559.64 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 12560 claims: chi2 = 1.025, df = 3, p = 0.7952. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 12560 claims: chi2 = 11.722, df = 5, p = 0.0388. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1996 members with claims: mean 6.293, variance 6.534, variance-to-mean ratio 1.038. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.38 | 1.53x |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.38 | 1.52x |
| CLM-61118-B03-000014 | 85025 | 79.58 | 52.38 | 1.52x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 79.00 | 1.52x |
| CLM-61121-B09-000026 | 85025 | 79.64 | 52.38 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 3229 | 13.8% | 1,287,853.21 | 16.9% |
| HMO | 3186 | 13.6% | 1,229,535.15 | 15.4% |
| PPO | 3120 | 13.0% | 1,141,427.16 | 14.7% |
| HDHP | 3025 | 13.8% | 908,115.76 | 11.3% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 743 | 43.7% | 2,246,978.65 |
| network / coverage | 396 | 23.3% | 1,050,708.46 |
| clinical review | 393 | 23.1% | 982,465.26 |
| billing error | 168 | 9.9% | 286,778.91 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 9645 | 9645 | 84.9% | 77.5% |
| adjusted | 1215 | 1215 | 84.7% | 78.1% |
| denied | 1700 | 1533 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 358 | $1,157,579 | 25.4% | $3,233 |
| missing prior authorization | 385 | $1,089,399 | 23.8% | $2,830 |
| out-of-network provider | 396 | $1,050,708 | 23.0% | $2,653 |
| not medically necessary | 393 | $982,465 | 21.5% | $2,500 |
| duplicate claim | 168 | $286,779 | 6.3% | $1,707 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 349 (370 later claims)
- Later claims denied as duplicate: 168
- Later claims still paid: 186 ($376,823 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 22 | 1.1% | $22,297 | 0.1% |
| 2 claims | 78 | 3.9% | $314,210 | 1.8% |
| 3 claims | 160 | 8.0% | $519,887 | 3.0% |
| 4+ claims | 1736 | 87.0% | $16,638,579 | 95.1% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3662 | 29.2% | $142,540 | 0.8% | 13.2% |
| $100-$999 | 5833 | 46.4% | $1,061,428 | 6.1% | 13.5% |
| $1,000-$9,999 | 2038 | 16.2% | $2,058,426 | 11.8% | 13.6% |
| $10,000+ | 1027 | 8.2% | $14,232,579 | 81.3% | 14.6% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 12,560 | 12,560 | yes |
| claims: plan mix | 12,560 | 12,560 | yes |
| claims: plan performance | 12,560 | 12,560 | yes |
| claims: age bands | 12,560 | 12,560 | yes |
| claims: cost per member | 12,560 | 12,560 | yes |
| billed $: monthly view | 31,343,802.76 | 31,343,802.76 | yes |
| allowed $: monthly view | 23,950,352.46 | 23,950,352.46 | yes |
| paid $: monthly view | 17,494,973.58 | 17,494,973.58 | yes |
| paid $: age bands | 17,494,973.58 | 17,494,973.58 | yes |
| billed $: waterfall components | 31,343,802.76 | 31,343,802.76 | yes |
| paid $: waterfall | 17,494,973.58 | 17,494,973.58 | yes |
| denied claims: monthly view | 1,700 | 1,700 | yes |
| denied claims: reasons | 1,700 | 1,700 | yes |
| claims by status: adjusted | 1,215 | 1,215 | yes |
| claims by status: denied | 1,700 | 1,700 | yes |
| claims by status: paid | 9,645 | 9,645 | yes |
| paid $ by status: adjusted | 1,930,886.46 | 1,930,886.46 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 15,564,087.12 | 15,564,087.12 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 7423 |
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
| HDHP | 470 | 3025 | 6.44 | $10,026 |
| HMO | 508 | 3186 | 6.27 | $8,654 |
| PPO | 504 | 3120 | 6.19 | $8,469 |
| EPO | 514 | 3229 | 6.28 | $8,012 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-1168 | 7 | 5 | 71.4% |
| MBR-0150 | 10 | 5 | 50.0% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-0752 | 8 | 4 | 50.0% |
| MBR-0203 | 9 | 4 | 44.4% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 877 | $21,809,466 | $16,831,251 | 77.2% |
| 99213 | 1112 | $133,296 | $103,087 | 77.3% |
| 70450 | 1090 | $716,128 | $553,899 | 77.3% |
| 93000 | 1170 | $116,703 | $90,499 | 77.5% |
| 43239 | 1132 | $2,345,848 | $1,820,202 | 77.6% |
| 97110 | 1070 | $128,706 | $99,877 | 77.6% |

## Paid-amount concentration

Share of total paid (12560 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 126 | 17.3% |
| top 5% | 628 | 65.6% |
| top 10% | 1256 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 396 | 99285 (12%), 93000 (12%), 80053 (11%) |
| not medically necessary | 393 | 43239 (13%), 99285 (12%), 99213 (11%) |
| missing prior authorization | 385 | 70450 (11%), 85025 (11%), 43239 (10%) |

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
| 27447 | 1027 | $24,929 | $14,232,579 | 14.6% |
| 43239 | 1320 | $2,067 | $1,538,024 | 14.2% |
| 99285 | 1310 | $1,054 | $789,295 | 13.7% |
| 70450 | 1247 | $655 | $470,500 | 12.6% |
| 99214 | 1254 | $168 | $119,914 | 13.6% |

## Member utilization

1896 of 1996 synthetic members have 3+ claims and account for 98.1% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1583 | 17 | $50,008 |
| MBR-1200 | 15 | $20,251 |
| MBR-0297 | 15 | $5,095 |
| MBR-0587 | 15 | $3,742 |
| MBR-0963 | 14 | $60,406 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 444 | not medically necessary | 109 |
| HDHP | 417 | missing prior authorization | 100 |
| HMO | 433 | out-of-network provider | 103 |
| PPO | 406 | not medically necessary | 98 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3229 | 13.8% | 12.6% to 15.0% | no |
| HMO | 3186 | 13.6% | 12.4% to 14.8% | no |
| PPO | 3120 | 13.0% | 11.9% to 14.2% | no |
| HDHP | 3025 | 13.8% | 12.6% to 15.1% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $248 | $1,588 | $1,347 | $1,666 | $1,373 | $1,552 |
| HDHP | $322 | $1,993 | $1,868 | $1,706 | $1,670 | $1,923 |
| HMO | $275 | $1,788 | $1,705 | $1,578 | $1,605 | $1,549 |
| PPO | $242 | $1,423 | $1,597 | $1,260 | $1,736 | $1,858 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.5%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.5%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1347 | 13.1% | 11.4% to 15.0% | no |
| 43239 | 1320 | 14.2% | 12.5% to 16.2% | no |
| 99285 | 1310 | 13.7% | 11.9% to 15.6% | no |
| 99213 | 1283 | 13.3% | 11.6% to 15.3% | no |
| 85025 | 1266 | 13.4% | 11.7% to 15.4% | no |
| 80053 | 1264 | 13.1% | 11.3% to 15.0% | no |
| 99214 | 1254 | 13.6% | 11.8% to 15.7% | no |
| 70450 | 1247 | 12.6% | 10.9% to 14.5% | no |
| 97110 | 1242 | 13.9% | 12.0% to 15.9% | no |
| 27447 | 1027 | 14.6% | 12.6% to 16.9% | no |

## Denial-reason mix by procedure

Among 1700 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 33.879, df = 36, p = 0.5699, Cramer's V = 0.0706. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1132 | 22.4% | 15.5% | $1,608 |
| 27447 | 877 | 22.8% | 15.4% | $19,192 |
| 93000 | 1170 | 22.4% | 15.4% | $77 |
| 99213 | 1112 | 22.7% | 15.3% | $93 |
| 99285 | 1131 | 22.4% | 15.2% | $823 |
| 97110 | 1070 | 22.4% | 15.2% | $93 |
| 85025 | 1096 | 22.3% | 15.1% | $41 |
| 70450 | 1090 | 22.7% | 15.1% | $508 |
| 99214 | 1083 | 22.4% | 15.0% | $130 |
| 80053 | 1099 | 21.9% | 15.0% | $62 |

## Member denial experience

Members with 3+ claims (1896). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 786 | 41.5% |
| 1 denial | 686 | 36.2% |
| 2+ denials | 424 | 22.4% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2241 | 283 | 12.6% | out-of-network provider |
| 18-29 | 1962 | 245 | 12.5% | not medically necessary |
| 30-44 | 2037 | 264 | 13.0% | out-of-network provider |
| 45-59 | 2054 | 281 | 13.7% | out-of-network provider |
| 60-74 | 2154 | 298 | 13.8% | not medically necessary |
| 75+ | 2112 | 329 | 15.6% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +461.5% | +435.8% | +1.26 pp |
| 2026-10 | +13.6% | +9.5% | +1.31 pp |
| 2026-11 | -16.2% | -10.1% | -1.09 pp |

## Potential duplicate services

349 groups share a member, procedure and service date (review queue, not a quality failure).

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

# Healthcare Data - claims pipeline report

Generated 2026-12-18 11:13 UTC. All data is synthetic - no real member, patient or plan information.

**13160 claims** in store. Billed $33,147,552, paid $18,520,880, denied 1799 overall.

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
| 2026-09 | 3728 | $9,051,512 | $6,952,613 | $5,245,885 | 13.2% |
| 2026-10 | 4310 | $10,744,088 | $8,163,334 | $5,791,752 | 14.8% |
| 2026-11 | 3645 | $9,506,110 | $7,264,830 | $5,333,646 | 13.5% |
| 2026-12 | 477 | $1,280,520 | $955,189 | $630,052 | 14.3% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%. The date count shows calendar dates with at least one stored claim, not extract completeness or enrollment.

| Month | Claims | Share | Dates with claims / calendar days |
| --- | ---: | ---: | ---: |
| 2025-11 | 18 | 0.1% | 9 / 30 |
| 2025-12 | 44 | 0.3% | 23 / 31 |
| 2026-01 | 31 | 0.2% | 20 / 31 |
| 2026-02 | 32 | 0.2% | 18 / 28 |
| 2026-03 | 45 | 0.3% | 24 / 31 |
| 2026-04 | 48 | 0.4% | 25 / 30 |
| 2026-05 | 43 | 0.3% | 26 / 31 |
| 2026-06 | 46 | 0.4% | 22 / 30 |
| 2026-07 | 47 | 0.4% | 24 / 31 |
| 2026-08 | 646 | 4.9% | 29 / 31 |
| 2026-09 | 3728 | 28.3% | 30 / 30 |
| 2026-10 (largest) | 4310 | 32.8% | 31 / 31 |
| 2026-11 | 3645 | 27.7% | 30 / 30 |
| 2026-12 | 477 | 3.6% | 18 / 31 |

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
| 2026-09 | generated | 2130 | 57.8% | 12.6% |
| 2026-09 | regenerated | 1553 | 42.2% | 11.5% |
| 2026-10 | generated | 2705 | 63.3% | 15.3% |
| 2026-10 | regenerated | 1571 | 36.7% | 12.0% |
| 2026-11 | generated | 2604 | 71.8% | 14.0% |
| 2026-11 | regenerated | 1022 | 28.2% | 10.6% |
| 2026-12 | generated | 477 | 100.0% | 14.3% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2313 | $2,635 | $3,489,442 | 12.8% |
| M54.5 | Low back pain | 2320 | $2,354 | $3,140,657 | 13.4% |
| Z00.00 | General adult medical exam | 1778 | $3,032 | $3,094,703 | 14.0% |
| J06.9 | Acute upper respiratory infection | 2259 | $2,452 | $3,045,900 | 14.2% |
| R51 | Headache | 2280 | $2,388 | $2,896,144 | 14.2% |
| E11.9 | Type 2 diabetes without complications | 2210 | $2,361 | $2,854,035 | 13.5% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 2320 | 13.4% | 12.1% to 14.8% | no |
| I10 | 2313 | 12.8% | 11.5% to 14.3% | no |
| R51 | 2280 | 14.2% | 12.8% to 15.7% | no |
| J06.9 | 2259 | 14.2% | 12.8% to 15.7% | no |
| E11.9 | 2210 | 13.5% | 12.2% to 15.0% | no |
| Z00.00 | 1778 | 14.0% | 12.4% to 15.6% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 43239 | 262 | 16.4% | $303,405 |
| R51 | 80053 | 261 | 12.3% | $12,245 |
| R51 | 93000 | 259 | 13.1% | $14,697 |
| M54.5 | 43239 | 252 | 14.7% | $284,207 |
| M54.5 | 85025 | 251 | 13.9% | $7,541 |
| I10 | 70450 | 248 | 12.5% | $94,225 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 10094 | 76.7% | $25,120,521 | $16,444,529 |
| adjusted | 1267 | 9.6% | $3,210,393 | $2,076,351 |
| denied | 1799 | 13.7% | $4,816,639 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 492 | missing prior authorization | 25.8% |
| 2026-10 | 636 | missing prior authorization | 25.5% |
| 2026-11 | 491 | out-of-network provider | 23.6% |
| 2026-12 | 68 | not medically necessary | 32.4% |

## Denial reasons

- not medically necessary (420)
- out-of-network provider (415)
- missing prior authorization (400)
- timely filing exceeded (382)
- duplicate claim (182)

## Plan mix

- EPO: 3378
- HMO: 3361
- PPO: 3268
- HDHP: 3153

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3378 | 13.9% | 54.0% |
| HMO | 3361 | 13.8% | 55.7% |
| PPO | 3268 | 13.1% | 55.3% |
| HDHP | 3153 | 13.9% | 58.4% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2839 | 22.7% | 16.3% |
| HMO | 2897 | 23.0% | 15.3% |
| EPO | 2910 | 23.1% | 15.3% |
| HDHP | 2715 | 22.3% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $4,816,638.73 | 14.5% |
| Network discount | $6,443,012.51 | 19.4% |
| Member share | $3,367,020.61 | 10.2% |
| Plan paid | $18,520,880.40 | 55.9% |
| Total billed | $33,147,552.25 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 3268 | $149.12 | $2,570.55 | $32,452.47 |
| HMO | 3361 | $149.03 | $2,686.79 | $32,399.13 |
| HDHP | 3153 | $151.93 | $2,705.40 | $32,338.58 |
| EPO | 3378 | $147.80 | $2,574.87 | $31,926.34 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 13160 claims: chi2 = 1.096, df = 3, p = 0.778. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 13160 claims: chi2 = 10.928, df = 5, p = 0.0528. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1997 members with claims: mean 6.59, variance 6.852, variance-to-mean ratio 1.04. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.20 | 1.53x |
| CLM-61121-B09-000026 | 85025 | 79.64 | 52.20 | 1.53x |
| CLM-61126-B01-000009 | 85025 | 79.83 | 52.20 | 1.53x |
| CLM-61208-B04-000046 | 85025 | 79.86 | 52.20 | 1.53x |
| CLM-61210-B03-000056 | 85025 | 79.78 | 52.20 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 3378 | 13.9% | 1,386,111.85 | 17.1% |
| HMO | 3361 | 13.8% | 1,245,586.18 | 14.6% |
| PPO | 3268 | 13.1% | 1,184,440.59 | 14.5% |
| HDHP | 3153 | 13.9% | 1,000,500.11 | 12.0% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 782 | 43.5% | 2,321,808.09 |
| clinical review | 420 | 23.4% | 1,044,229.65 |
| network / coverage | 415 | 23.1% | 1,127,705.65 |
| billing error | 182 | 10.1% | 322,895.34 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 10094 | 10094 | 84.9% | 77.5% |
| adjusted | 1267 | 1267 | 84.7% | 78.0% |
| denied | 1799 | 1618 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 382 | $1,198,394 | 24.9% | $3,137 |
| out-of-network provider | 415 | $1,127,706 | 23.4% | $2,717 |
| missing prior authorization | 400 | $1,123,414 | 23.3% | $2,809 |
| not medically necessary | 420 | $1,044,230 | 21.7% | $2,486 |
| duplicate claim | 182 | $322,895 | 6.7% | $1,774 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 371 (394 later claims)
- Later claims denied as duplicate: 182
- Later claims still paid: 196 ($408,918 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 16 | 0.8% | $21,104 | 0.1% |
| 2 claims | 63 | 3.1% | $252,559 | 1.4% |
| 3 claims | 143 | 7.2% | $467,305 | 2.5% |
| 4+ claims | 1775 | 88.9% | $17,779,911 | 96.0% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3812 | 29.0% | $147,860 | 0.8% | 13.4% |
| $100-$999 | 6114 | 46.5% | $1,111,938 | 6.0% | 13.7% |
| $1,000-$9,999 | 2145 | 16.3% | $2,166,699 | 11.7% | 13.7% |
| $10,000+ | 1089 | 8.3% | $15,094,384 | 81.5% | 14.4% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 13,160 | 13,160 | yes |
| claims: plan mix | 13,160 | 13,160 | yes |
| claims: plan performance | 13,160 | 13,160 | yes |
| claims: age bands | 13,160 | 13,160 | yes |
| claims: cost per member | 13,160 | 13,160 | yes |
| billed $: monthly view | 33,147,552.25 | 33,147,552.25 | yes |
| allowed $: monthly view | 25,313,746.35 | 25,313,746.35 | yes |
| paid $: monthly view | 18,520,880.4 | 18,520,880.4 | yes |
| paid $: age bands | 18,520,880.4 | 18,520,880.4 | yes |
| billed $: waterfall components | 33,147,552.25 | 33,147,552.25 | yes |
| paid $: waterfall | 18,520,880.4 | 18,520,880.4 | yes |
| denied claims: monthly view | 1,799 | 1,799 | yes |
| denied claims: reasons | 1,799 | 1,799 | yes |
| claims by status: adjusted | 1,267 | 1,267 | yes |
| claims by status: denied | 1,799 | 1,799 | yes |
| claims by status: paid | 10,094 | 10,094 | yes |
| paid $ by status: adjusted | 2,076,351.09 | 2,076,351.09 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 16,444,529.31 | 16,444,529.31 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 8023 |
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
| HDHP | 470 | 3153 | 6.71 | $10,359 |
| HMO | 508 | 3361 | 6.62 | $9,360 |
| PPO | 504 | 3268 | 6.48 | $8,968 |
| EPO | 515 | 3378 | 6.56 | $8,499 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-1168 | 7 | 5 | 71.4% |
| MBR-0232 | 11 | 5 | 45.5% |
| MBR-0961 | 11 | 5 | 45.5% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-0150 | 12 | 5 | 41.7% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 932 | $23,115,178 | $17,842,509 | 77.2% |
| 70450 | 1150 | $755,162 | $583,544 | 77.3% |
| 99213 | 1166 | $139,968 | $108,183 | 77.3% |
| 99214 | 1122 | $188,679 | $146,195 | 77.5% |
| 93000 | 1213 | $121,074 | $93,888 | 77.5% |
| 43239 | 1195 | $2,474,927 | $1,919,896 | 77.6% |

## Paid-amount concentration

Share of total paid (13160 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 132 | 17.2% |
| top 5% | 658 | 65.2% |
| top 10% | 1316 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 420 | 43239 (13%), 99285 (12%), 99213 (11%) |
| out-of-network provider | 415 | 99285 (12%), 93000 (12%), 80053 (11%) |
| missing prior authorization | 400 | 70450 (12%), 85025 (12%), 43239 (10%) |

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
| 27447 | 1089 | $24,887 | $15,094,384 | 14.4% |
| 43239 | 1399 | $2,067 | $1,623,624 | 14.6% |
| 99285 | 1366 | $1,053 | $823,350 | 13.7% |
| 70450 | 1322 | $654 | $495,759 | 13.0% |
| 99214 | 1302 | $168 | $124,232 | 13.8% |

## Member utilization

1918 of 1997 synthetic members have 3+ claims and account for 98.5% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1583 | 17 | $50,008 |
| MBR-0963 | 15 | $60,406 |
| MBR-1200 | 15 | $20,251 |
| MBR-0297 | 15 | $5,095 |
| MBR-0587 | 15 | $3,742 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 468 | not medically necessary | 113 |
| HDHP | 438 | missing prior authorization | 101 |
| HMO | 464 | not medically necessary | 110 |
| PPO | 429 | not medically necessary | 106 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3378 | 13.9% | 12.7% to 15.1% | no |
| HMO | 3361 | 13.8% | 12.7% to 15.0% | no |
| PPO | 3268 | 13.1% | 12.0% to 14.3% | no |
| HDHP | 3153 | 13.9% | 12.7% to 15.1% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $244 | $1,586 | $1,404 | $1,644 | $1,396 | $1,633 |
| HDHP | $313 | $1,972 | $1,794 | $1,687 | $1,723 | $1,915 |
| HMO | $277 | $1,744 | $1,780 | $1,578 | $1,732 | $1,579 |
| PPO | $248 | $1,433 | $1,646 | $1,310 | $1,731 | $1,838 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.7%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1402 | 13.5% | 11.8% to 15.4% | no |
| 43239 | 1399 | 14.6% | 12.8% to 16.5% | no |
| 99285 | 1366 | 13.7% | 12.0% to 15.6% | no |
| 99213 | 1342 | 13.1% | 11.4% to 15.0% | no |
| 85025 | 1328 | 13.9% | 12.1% to 15.8% | no |
| 80053 | 1323 | 13.0% | 11.3% to 14.9% | no |
| 70450 | 1322 | 13.0% | 11.3% to 14.9% | no |
| 99214 | 1302 | 13.8% | 12.1% to 15.8% | no |
| 97110 | 1287 | 13.8% | 12.0% to 15.8% | no |
| 27447 | 1089 | 14.4% | 12.5% to 16.6% | no |

## Denial-reason mix by procedure

Among 1799 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 33.583, df = 36, p = 0.5841, Cramer's V = 0.0683. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1195 | 22.4% | 15.4% | $1,607 |
| 27447 | 932 | 22.8% | 15.4% | $19,144 |
| 99213 | 1166 | 22.7% | 15.3% | $93 |
| 93000 | 1213 | 22.4% | 15.3% | $77 |
| 99285 | 1179 | 22.3% | 15.3% | $824 |
| 97110 | 1109 | 22.4% | 15.2% | $93 |
| 85025 | 1144 | 22.3% | 15.1% | $41 |
| 70450 | 1150 | 22.7% | 15.0% | $507 |
| 99214 | 1122 | 22.5% | 15.0% | $130 |
| 80053 | 1151 | 22.0% | 15.0% | $62 |

## Member denial experience

Members with 3+ claims (1918). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 760 | 39.6% |
| 1 denial | 700 | 36.5% |
| 2+ denials | 458 | 23.9% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2346 | 302 | 12.9% | out-of-network provider |
| 18-29 | 2046 | 257 | 12.6% | not medically necessary |
| 30-44 | 2139 | 285 | 13.3% | out-of-network provider |
| 45-59 | 2161 | 302 | 14.0% | out-of-network provider |
| 60-74 | 2253 | 307 | 13.6% | not medically necessary |
| 75+ | 2215 | 346 | 15.6% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +477.1% | +457.4% | +1.28 pp |
| 2026-10 | +15.6% | +10.4% | +1.56 pp |
| 2026-11 | -15.4% | -7.9% | -1.29 pp |

## Potential duplicate services

371 groups share a member, procedure and service date (review queue, not a quality failure).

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

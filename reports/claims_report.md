# Healthcare Data - claims pipeline report

Generated 2026-12-22 05:24 UTC. All data is synthetic - no real member, patient or plan information.

**14240 claims** in store. Billed $35,703,419, paid $19,963,287, denied 1955 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table). 2026-12 is month to date (latest stored service date: 2026-12-21). Do not compare that total with a full month.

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
| 2026-09 | 3829 | $9,227,923 | $7,095,834 | $5,368,200 | 13.3% |
| 2026-10 | 4688 | $11,547,273 | $8,749,755 | $6,232,405 | 14.8% |
| 2026-11 | 3985 | $10,474,558 | $7,983,690 | $5,883,289 | 13.6% |
| 2026-12 | 738 | $1,888,343 | $1,418,106 | $959,848 | 13.8% |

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
| 2026-08 | 646 | 4.5% | 29 / 31 |
| 2026-09 | 3829 | 26.9% | 30 / 30 |
| 2026-10 (largest) | 4688 | 32.9% | 31 / 31 |
| 2026-11 | 3985 | 28.0% | 30 / 30 |
| 2026-12 | 738 | 5.2% | 21 / 31 |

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
| 2026-09 | generated | 2231 | 59.0% | 12.8% |
| 2026-09 | regenerated | 1553 | 41.0% | 11.5% |
| 2026-10 | generated | 3083 | 66.2% | 15.3% |
| 2026-10 | regenerated | 1571 | 33.8% | 12.0% |
| 2026-11 | generated | 2944 | 74.2% | 14.0% |
| 2026-11 | regenerated | 1022 | 25.8% | 10.6% |
| 2026-12 | generated | 738 | 100.0% | 13.8% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2520 | $2,565 | $3,686,053 | 13.2% |
| M54.5 | Low back pain | 2516 | $2,345 | $3,403,751 | 13.3% |
| Z00.00 | General adult medical exam | 1915 | $3,127 | $3,389,068 | 14.3% |
| J06.9 | Acute upper respiratory infection | 2457 | $2,432 | $3,316,422 | 14.2% |
| E11.9 | Type 2 diabetes without complications | 2377 | $2,387 | $3,150,495 | 13.2% |
| R51 | Headache | 2455 | $2,323 | $3,017,498 | 14.2% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| I10 | 2520 | 13.2% | 12.0% to 14.6% | no |
| M54.5 | 2516 | 13.3% | 12.0% to 14.7% | no |
| J06.9 | 2457 | 14.2% | 12.9% to 15.7% | no |
| R51 | 2455 | 14.2% | 12.9% to 15.7% | no |
| E11.9 | 2377 | 13.2% | 11.9% to 14.6% | no |
| Z00.00 | 1915 | 14.3% | 12.8% to 15.9% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 278 | 12.6% | $16,117 |
| R51 | 43239 | 278 | 16.2% | $325,004 |
| R51 | 80053 | 276 | 11.6% | $12,920 |
| R51 | 93000 | 275 | 13.5% | $15,590 |
| M54.5 | 93000 | 272 | 12.5% | $15,703 |
| I10 | 93000 | 269 | 14.9% | $15,311 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 10920 | 76.7% | $27,195,363 | $17,799,462 |
| adjusted | 1365 | 9.6% | $3,343,698 | $2,163,825 |
| denied | 1955 | 13.7% | $5,164,358 | $0 |

## Leading denial reason by month

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 508 | missing prior authorization | 26.2% |
| 2026-10 | 693 | missing prior authorization | 24.4% |
| 2026-11 | 540 | timely filing exceeded | 23.9% |
| 2026-12 | 102 | not medically necessary | 30.4% |

## Denial reasons

- not medically necessary (458)
- out-of-network provider (452)
- missing prior authorization (430)
- timely filing exceeded (413)
- duplicate claim (202)

## Plan mix

- EPO: 3648
- HMO: 3648
- PPO: 3519
- HDHP: 3425

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3648 | 13.9% | 53.8% |
| HMO | 3648 | 14.0% | 55.8% |
| PPO | 3519 | 13.5% | 55.5% |
| HDHP | 3425 | 13.6% | 58.5% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 3045 | 22.5% | 16.2% |
| HMO | 3139 | 22.9% | 15.6% |
| EPO | 3142 | 23.2% | 15.3% |
| HDHP | 2959 | 22.4% | 14.5% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $5,164,358.13 | 14.5% |
| Network discount | $6,944,994.25 | 19.4% |
| Member share | $3,630,779.72 | 10.2% |
| Plan paid | $19,963,287.16 | 55.9% |
| Total billed | $35,703,419.26 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HMO | 3648 | $148.92 | $2,666.52 | $32,520.11 |
| PPO | 3519 | $148.94 | $2,604.71 | $32,519.88 |
| HDHP | 3425 | $152.88 | $2,710.47 | $32,219.48 |
| EPO | 3648 | $146.68 | $2,556.32 | $31,866.93 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 14240 claims: chi2 = 0.46, df = 3, p = 0.9277. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 14240 claims: chi2 = 8.098, df = 5, p = 0.1509. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1998 members with claims: mean 7.127, variance 7.341, variance-to-mean ratio 1.03. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.33 | 1.53x |
| CLM-61126-B01-000009 | 85025 | 79.83 | 52.33 | 1.53x |
| CLM-61208-B04-000046 | 85025 | 79.86 | 52.33 | 1.53x |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.33 | 1.52x |
| CLM-61117-B05-000050 | 85025 | 79.30 | 52.33 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 3648 | 13.9% | 1,486,140.90 | 17.2% |
| PPO | 3519 | 13.5% | 1,306,063.57 | 14.6% |
| HMO | 3648 | 14.0% | 1,305,991.69 | 14.3% |
| HDHP | 3425 | 13.6% | 1,066,161.97 | 11.8% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 843 | 43.1% | 2,511,480.10 |
| clinical review | 458 | 23.4% | 1,079,583.03 |
| network / coverage | 452 | 23.1% | 1,170,989.22 |
| billing error | 202 | 10.3% | 402,305.78 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 10920 | 10920 | 84.9% | 77.5% |
| adjusted | 1365 | 1365 | 84.7% | 78.0% |
| denied | 1955 | 1754 | 0.0% | 77.1% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 binomial standard errors from the rate across all claims with valid service dates. Cells under 20 claims contribute to that overall rate but are not screened. The screen treats claims as independent and does not adjust for testing many cells. Flags are prompts to investigate, not findings. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 430 | $1,262,386 | 24.4% | $2,936 |
| timely filing exceeded | 413 | $1,249,094 | 24.2% | $3,024 |
| out-of-network provider | 452 | $1,170,989 | 22.7% | $2,591 |
| not medically necessary | 458 | $1,079,583 | 20.9% | $2,357 |
| duplicate claim | 202 | $402,306 | 7.8% | $1,992 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 407 (432 later claims)
- Later claims denied as duplicate: 202
- Later claims still paid: 214 ($417,256 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 8 | 0.4% | $17,930 | 0.1% |
| 2 claims | 44 | 2.2% | $156,904 | 0.8% |
| 3 claims | 103 | 5.2% | $370,070 | 1.8% |
| 4+ claims | 1843 | 92.2% | $19,418,383 | 97.3% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 4134 | 29.0% | $160,064 | 0.8% | 13.5% |
| $100-$999 | 6621 | 46.5% | $1,206,858 | 6.0% | 13.7% |
| $1,000-$9,999 | 2313 | 16.2% | $2,336,091 | 11.7% | 14.0% |
| $10,000+ | 1172 | 8.2% | $16,260,274 | 81.5% | 14.4% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 14,240 | 14,240 | yes |
| claims: plan mix | 14,240 | 14,240 | yes |
| claims: plan performance | 14,240 | 14,240 | yes |
| claims: age bands | 14,240 | 14,240 | yes |
| claims: cost per member | 14,240 | 14,240 | yes |
| billed $: monthly view | 35,703,419.26 | 35,703,419.26 | yes |
| allowed $: monthly view | 27,225,166.83 | 27,225,166.83 | yes |
| paid $: monthly view | 19,963,287.16 | 19,963,287.16 | yes |
| paid $: age bands | 19,963,287.16 | 19,963,287.16 | yes |
| billed $: waterfall components | 35,703,419.26 | 35,703,419.26 | yes |
| paid $: waterfall | 19,963,287.16 | 19,963,287.16 | yes |
| denied claims: monthly view | 1,955 | 1,955 | yes |
| denied claims: reasons | 1,955 | 1,955 | yes |
| claims by status: adjusted | 1,365 | 1,365 | yes |
| claims by status: denied | 1,955 | 1,955 | yes |
| claims by status: paid | 10,920 | 10,920 | yes |
| paid $ by status: adjusted | 2,163,825.31 | 2,163,825.31 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 17,799,461.85 | 17,799,461.85 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 9103 |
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
| HDHP | 470 | 3425 | 7.29 | $11,229 |
| HMO | 509 | 3648 | 7.17 | $10,020 |
| PPO | 504 | 3519 | 6.98 | $9,816 |
| EPO | 515 | 3648 | 7.08 | $9,007 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-1168 | 7 | 5 | 71.4% |
| MBR-0296 | 11 | 5 | 45.5% |
| MBR-0961 | 11 | 5 | 45.5% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-0150 | 12 | 5 | 41.7% |

## Later paid services after a denial: 30-day view

Latest stored service date: 2026-12-21. The table excludes denials less than 30 calendar days before that date. A match is a paid claim for the same member and procedure on a strictly later service date within 30 days.

Claims are not linked; an observed match could be a new visit, not a resubmission or recovery. The cutoff does not establish coverage or enrollment. Synthetic data only.

| Denial reason | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible |
| --- | ---: | ---: | ---: | ---: |
| not medically necessary | 406 | 52 | 43 | 10.59% |
| out-of-network provider | 406 | 46 | 56 | 13.79% |
| missing prior authorization | 393 | 37 | 56 | 14.25% |
| timely filing exceeded | 363 | 50 | 40 | 11.02% |
| duplicate claim | 168 | 34 | 25 | 14.88% |
| All reasons | 1,736 | 219 | 220 | 12.67% |

### By service month of the denied claim

A later match can fall in a different month. Recent exclusions show how much of each cohort is too close to the latest stored date for this comparison. n/a means no eligible denials, not no matches. Earlier backfill is sparse, and cohorts may differ in mix. Do not read these rates as a trend.

| Denied service month | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible |
| --- | ---: | ---: | ---: | ---: |
| 2025-11 | 2 | 0 | 0 | 0.00% |
| 2025-12 | 4 | 0 | 0 | 0.00% |
| 2026-02 | 4 | 0 | 0 | 0.00% |
| 2026-03 | 5 | 0 | 0 | 0.00% |
| 2026-04 | 4 | 0 | 0 | 0.00% |
| 2026-05 | 5 | 0 | 0 | 0.00% |
| 2026-06 | 7 | 0 | 0 | 0.00% |
| 2026-07 | 4 | 0 | 0 | 0.00% |
| 2026-08 | 77 | 0 | 6 | 7.79% |
| 2026-09 | 508 | 0 | 74 | 14.57% |
| 2026-10 | 693 | 0 | 99 | 14.29% |
| 2026-11 | 423 | 117 | 41 | 9.69% |
| 2026-12 | 0 | 102 | 0 | n/a |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 1003 | $24,907,320 | $19,223,410 | 77.2% |
| 99213 | 1254 | $150,206 | $116,061 | 77.3% |
| 70450 | 1240 | $816,234 | $630,881 | 77.3% |
| 99214 | 1213 | $204,047 | $158,345 | 77.6% |
| 97110 | 1218 | $146,489 | $113,714 | 77.6% |
| 43239 | 1284 | $2,667,104 | $2,071,126 | 77.6% |

## Paid-amount concentration

Share of total paid (14240 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 143 | 17.2% |
| top 5% | 712 | 65.4% |
| top 10% | 1424 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 458 | 43239 (13%), 99285 (12%), 99213 (11%) |
| out-of-network provider | 452 | 93000 (12%), 99285 (12%), 43239 (11%) |
| missing prior authorization | 430 | 70450 (12%), 85025 (11%), 43239 (11%) |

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
| 27447 | 1172 | $24,885 | $16,260,274 | 14.4% |
| 43239 | 1507 | $2,073 | $1,751,399 | 14.8% |
| 99285 | 1481 | $1,052 | $890,425 | 13.7% |
| 70450 | 1423 | $656 | $536,727 | 12.9% |
| 99214 | 1411 | $168 | $134,644 | 14.0% |

## Member utilization

1946 of 1998 synthetic members have 3+ claims and account for 99.1% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1583 | 18 | $50,008 |
| MBR-0220 | 18 | $27,042 |
| MBR-0187 | 16 | $40,814 |
| MBR-1200 | 16 | $20,304 |
| MBR-0297 | 16 | $5,185 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 506 | not medically necessary | 121 |
| HDHP | 466 | out-of-network provider | 108 |
| HMO | 509 | not medically necessary | 123 |
| PPO | 474 | not medically necessary | 117 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3648 | 13.9% | 12.8% to 15.0% | no |
| HMO | 3648 | 14.0% | 12.9% to 15.1% | no |
| PPO | 3519 | 13.5% | 12.4% to 14.6% | no |
| HDHP | 3425 | 13.6% | 12.5% to 14.8% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $242 | $1,494 | $1,480 | $1,630 | $1,359 | $1,534 |
| HDHP | $315 | $1,878 | $1,701 | $1,815 | $1,736 | $1,944 |
| HMO | $269 | $1,749 | $1,790 | $1,578 | $1,730 | $1,503 |
| PPO | $256 | $1,440 | $1,757 | $1,350 | $1,772 | $1,797 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.7%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1522 | 13.7% | 12.1% to 15.6% | no |
| 43239 | 1507 | 14.8% | 13.1% to 16.7% | no |
| 99285 | 1481 | 13.7% | 12.0% to 15.6% | no |
| 99213 | 1447 | 13.3% | 11.7% to 15.2% | no |
| 85025 | 1439 | 13.6% | 11.9% to 15.5% | no |
| 80053 | 1430 | 13.4% | 11.7% to 15.2% | no |
| 70450 | 1423 | 12.9% | 11.2% to 14.7% | no |
| 99214 | 1411 | 14.0% | 12.3% to 15.9% | no |
| 97110 | 1408 | 13.5% | 11.8% to 15.4% | no |
| 27447 | 1172 | 14.4% | 12.5% to 16.6% | no |

## Denial-reason mix by procedure

Among 1955 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 30.34, df = 36, p = 0.7343, Cramer's V = 0.0623. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1284 | 22.4% | 15.4% | $1,613 |
| 27447 | 1003 | 22.8% | 15.4% | $19,166 |
| 93000 | 1313 | 22.3% | 15.3% | $78 |
| 99213 | 1254 | 22.7% | 15.3% | $93 |
| 99285 | 1278 | 22.3% | 15.3% | $822 |
| 97110 | 1218 | 22.4% | 15.0% | $93 |
| 85025 | 1243 | 22.2% | 15.0% | $41 |
| 80053 | 1239 | 22.1% | 15.0% | $62 |
| 99214 | 1213 | 22.4% | 15.0% | $131 |
| 70450 | 1240 | 22.7% | 14.9% | $509 |

## Member denial experience

Members with 3+ claims (1946). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 718 | 36.9% |
| 1 denial | 722 | 37.1% |
| 2+ denials | 506 | 26.0% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2555 | 331 | 13.0% | out-of-network provider |
| 18-29 | 2217 | 291 | 13.1% | missing prior authorization |
| 30-44 | 2311 | 308 | 13.3% | out-of-network provider |
| 45-59 | 2325 | 328 | 14.1% | out-of-network provider |
| 60-74 | 2451 | 331 | 13.5% | not medically necessary |
| 75+ | 2381 | 366 | 15.4% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +492.7% | +470.4% | +1.35 pp |
| 2026-10 | +22.4% | +16.1% | +1.52 pp |
| 2026-11 | -15.0% | -5.6% | -1.23 pp |

## Potential duplicate services

407 groups share a member, procedure and service date (review queue, not a quality failure).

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

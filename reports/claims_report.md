# Healthcare Data - claims pipeline report

Generated 2026-12-22 15:26 UTC. All data is synthetic - no real member, patient or plan information.

**14360 claims** in store. Billed $35,993,652, paid $20,109,338, denied 1970 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table). 2026-12 is month to date (latest stored service date: 2026-12-22). Do not compare that total with a full month.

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
| 2026-09 | 3839 | $9,231,530 | $7,098,537 | $5,370,451 | 13.3% |
| 2026-10 | 4727 | $11,577,771 | $8,773,063 | $6,249,593 | 14.8% |
| 2026-11 | 4027 | $10,618,421 | $8,101,462 | $5,968,599 | 13.5% |
| 2026-12 | 767 | $2,000,610 | $1,501,818 | $1,001,149 | 13.8% |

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
| 2026-09 | 3839 | 26.7% | 30 / 30 |
| 2026-10 (largest) | 4727 | 32.9% | 31 / 31 |
| 2026-11 | 4027 | 28.0% | 30 / 30 |
| 2026-12 | 767 | 5.3% | 22 / 31 |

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
| 2026-09 | generated | 2241 | 59.1% | 12.8% |
| 2026-09 | regenerated | 1553 | 40.9% | 11.5% |
| 2026-10 | generated | 3122 | 66.5% | 15.2% |
| 2026-10 | regenerated | 1571 | 33.5% | 12.0% |
| 2026-11 | generated | 2986 | 74.5% | 14.0% |
| 2026-11 | regenerated | 1022 | 25.5% | 10.6% |
| 2026-12 | generated | 767 | 100.0% | 13.8% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2541 | $2,556 | $3,707,258 | 13.3% |
| M54.5 | Low back pain | 2538 | $2,339 | $3,433,347 | 13.3% |
| Z00.00 | General adult medical exam | 1931 | $3,117 | $3,406,151 | 14.2% |
| J06.9 | Acute upper respiratory infection | 2478 | $2,441 | $3,347,431 | 14.2% |
| E11.9 | Type 2 diabetes without complications | 2404 | $2,381 | $3,170,939 | 13.3% |
| R51 | Headache | 2468 | $2,338 | $3,044,213 | 14.2% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| I10 | 2541 | 13.3% | 12.0% to 14.6% | no |
| M54.5 | 2538 | 13.3% | 12.0% to 14.6% | no |
| J06.9 | 2478 | 14.2% | 12.9% to 15.6% | no |
| R51 | 2468 | 14.2% | 12.9% to 15.6% | no |
| E11.9 | 2404 | 13.3% | 12.0% to 14.7% | no |
| Z00.00 | 1931 | 14.2% | 12.8% to 15.9% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 43239 | 282 | 16.0% | $330,968 |
| J06.9 | 93000 | 280 | 12.5% | $16,252 |
| M54.5 | 93000 | 276 | 12.3% | $15,960 |
| R51 | 80053 | 276 | 11.6% | $12,920 |
| R51 | 93000 | 275 | 13.5% | $15,590 |
| I10 | 93000 | 273 | 15.0% | $15,477 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 11014 | 76.7% | $27,403,107 | $17,940,084 |
| adjusted | 1376 | 9.6% | $3,351,255 | $2,169,254 |
| denied | 1970 | 13.7% | $5,239,291 | $0 |

## Leading denial reason by month

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 510 | missing prior authorization | 26.1% |
| 2026-10 | 697 | missing prior authorization | 24.2% |
| 2026-11 | 545 | out-of-network provider | 23.7% |
| 2026-12 | 106 | not medically necessary | 29.2% |

## Denial reasons

- not medically necessary (461)
- out-of-network provider (457)
- missing prior authorization (433)
- timely filing exceeded (417)
- duplicate claim (202)

## Plan mix

- EPO: 3683
- HMO: 3676
- PPO: 3553
- HDHP: 3448

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3683 | 13.8% | 53.6% |
| HMO | 3676 | 13.9% | 55.9% |
| PPO | 3553 | 13.5% | 55.4% |
| HDHP | 3448 | 13.6% | 58.5% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 3073 | 22.4% | 16.2% |
| HMO | 3164 | 22.9% | 15.6% |
| EPO | 3174 | 23.3% | 15.3% |
| HDHP | 2979 | 22.4% | 14.5% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $5,239,290.80 | 14.6% |
| Network discount | $6,991,580.98 | 19.4% |
| Member share | $3,653,442.46 | 10.2% |
| Plan paid | $20,109,338.24 | 55.9% |
| Total billed | $35,993,652.48 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 3553 | $148.94 | $2,603.06 | $32,575.23 |
| HMO | 3676 | $149.04 | $2,667.53 | $32,519.11 |
| HDHP | 3448 | $152.88 | $2,708.10 | $32,209.30 |
| EPO | 3683 | $146.90 | $2,563.98 | $31,829.86 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 14360 claims: chi2 = 0.339, df = 3, p = 0.9525. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 14360 claims: chi2 = 8.475, df = 5, p = 0.1319. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1998 members with claims: mean 7.187, variance 7.346, variance-to-mean ratio 1.022. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.35 | 1.53x |
| CLM-61208-B04-000046 | 85025 | 79.86 | 52.35 | 1.53x |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.35 | 1.52x |
| CLM-61118-B03-000014 | 85025 | 79.58 | 52.35 | 1.52x |
| CLM-61121-B09-000026 | 85025 | 79.64 | 52.35 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 3683 | 13.8% | 1,532,829.10 | 17.5% |
| PPO | 3553 | 13.5% | 1,331,466.92 | 14.8% |
| HMO | 3676 | 13.9% | 1,308,485.18 | 14.2% |
| HDHP | 3448 | 13.6% | 1,066,509.60 | 11.8% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 850 | 43.1% | 2,562,621.79 |
| clinical review | 461 | 23.4% | 1,081,941.87 |
| network / coverage | 457 | 23.2% | 1,192,421.36 |
| billing error | 202 | 10.2% | 402,305.78 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 11014 | 11014 | 84.9% | 77.5% |
| adjusted | 1376 | 1376 | 84.7% | 78.0% |
| denied | 1970 | 1769 | 0.0% | 77.1% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 binomial standard errors from the rate across all claims with valid service dates. Cells under 20 claims contribute to that overall rate but are not screened. The screen treats claims as independent and does not adjust for testing many cells. Flags are prompts to investigate, not findings. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 433 | $1,285,982 | 24.5% | $2,970 |
| timely filing exceeded | 417 | $1,276,639 | 24.4% | $3,061 |
| out-of-network provider | 457 | $1,192,421 | 22.8% | $2,609 |
| not medically necessary | 461 | $1,081,942 | 20.6% | $2,347 |
| duplicate claim | 202 | $402,306 | 7.7% | $1,992 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 410 (435 later claims)
- Later claims denied as duplicate: 202
- Later claims still paid: 217 ($419,223 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 7 | 0.4% | $17,512 | 0.1% |
| 2 claims | 44 | 2.2% | $155,638 | 0.8% |
| 3 claims | 99 | 5.0% | $349,501 | 1.7% |
| 4+ claims | 1848 | 92.5% | $19,586,688 | 97.4% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 4161 | 29.0% | $161,105 | 0.8% | 13.6% |
| $100-$999 | 6682 | 46.5% | $1,219,819 | 6.1% | 13.6% |
| $1,000-$9,999 | 2335 | 16.3% | $2,361,483 | 11.7% | 13.9% |
| $10,000+ | 1182 | 8.2% | $16,366,932 | 81.4% | 14.5% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 14,360 | 14,360 | yes |
| claims: plan mix | 14,360 | 14,360 | yes |
| claims: plan performance | 14,360 | 14,360 | yes |
| claims: age bands | 14,360 | 14,360 | yes |
| claims: cost per member | 14,360 | 14,360 | yes |
| billed $: monthly view | 35,993,652.48 | 35,993,652.48 | yes |
| allowed $: monthly view | 27,452,660.33 | 27,452,660.33 | yes |
| paid $: monthly view | 20,109,338.24 | 20,109,338.24 | yes |
| paid $: age bands | 20,109,338.24 | 20,109,338.24 | yes |
| billed $: waterfall components | 35,993,652.48 | 35,993,652.48 | yes |
| paid $: waterfall | 20,109,338.24 | 20,109,338.24 | yes |
| denied claims: monthly view | 1,970 | 1,970 | yes |
| denied claims: reasons | 1,970 | 1,970 | yes |
| claims by status: adjusted | 1,376 | 1,376 | yes |
| claims by status: denied | 1,970 | 1,970 | yes |
| claims by status: paid | 11,014 | 11,014 | yes |
| paid $ by status: adjusted | 2,169,253.77 | 2,169,253.77 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 17,940,084.47 | 17,940,084.47 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 9223 |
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
| HDHP | 470 | 3448 | 7.34 | $11,255 |
| HMO | 509 | 3676 | 7.22 | $10,084 |
| PPO | 504 | 3553 | 7.05 | $9,920 |
| EPO | 515 | 3683 | 7.15 | $9,101 |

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

Latest stored service date: 2026-12-22. The table excludes denials less than 30 calendar days before that date. A match is a paid claim for the same member and procedure on a strictly later service date within 30 days.

Claims are not linked; an observed match could be a new visit, not a resubmission or recovery. The cutoff does not establish coverage or enrollment. Synthetic data only.

| Denial reason | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible |
| --- | ---: | ---: | ---: | ---: |
| not medically necessary | 416 | 45 | 45 | 10.82% |
| out-of-network provider | 414 | 43 | 58 | 14.01% |
| missing prior authorization | 396 | 37 | 58 | 14.65% |
| timely filing exceeded | 370 | 47 | 42 | 11.35% |
| duplicate claim | 171 | 31 | 25 | 14.62% |
| All reasons | 1,767 | 203 | 228 | 12.90% |

### Cumulative matches on the same eligible denials

All rows use the same 30-day eligible cohort. The shorter windows do not add recent denials. A match at day 7 also counts at day 14 and day 30, so do not add the rows.

| Days after denied service | Eligible denials | Denials with later paid match | Share of eligible |
| ---: | ---: | ---: | ---: |
| 7 | 1,767 | 68 | 3.85% |
| 14 | 1,767 | 123 | 6.96% |
| 30 | 1,767 | 228 | 12.90% |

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
| 2026-09 | 510 | 0 | 76 | 14.90% |
| 2026-10 | 697 | 0 | 103 | 14.78% |
| 2026-11 | 448 | 97 | 43 | 9.60% |
| 2026-12 | 0 | 106 | 0 | n/a |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 1010 | $25,063,573 | $19,345,255 | 77.2% |
| 70450 | 1255 | $826,363 | $638,716 | 77.3% |
| 99213 | 1270 | $152,137 | $117,623 | 77.3% |
| 97110 | 1224 | $147,192 | $114,233 | 77.6% |
| 99214 | 1222 | $205,515 | $159,493 | 77.6% |
| 43239 | 1298 | $2,695,494 | $2,093,854 | 77.7% |

## Paid-amount concentration

Share of total paid (14360 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 144 | 17.2% |
| top 5% | 718 | 65.4% |
| top 10% | 1436 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 461 | 43239 (13%), 99285 (12%), 99213 (11%) |
| out-of-network provider | 457 | 93000 (12%), 99285 (11%), 80053 (11%) |
| missing prior authorization | 433 | 70450 (12%), 85025 (11%), 43239 (11%) |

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
| 27447 | 1182 | $24,866 | $16,366,932 | 14.5% |
| 43239 | 1521 | $2,073 | $1,770,104 | 14.7% |
| 99285 | 1498 | $1,052 | $900,334 | 13.8% |
| 70450 | 1439 | $656 | $543,447 | 12.8% |
| 99214 | 1420 | $168 | $135,570 | 13.9% |

## Member utilization

1947 of 1998 synthetic members have 3+ claims and account for 99.1% of paid dollars.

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
| EPO | 509 | not medically necessary | 121 |
| HDHP | 469 | out-of-network provider | 109 |
| HMO | 512 | not medically necessary | 124 |
| PPO | 480 | not medically necessary | 118 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3683 | 13.8% | 12.7% to 15.0% | no |
| HMO | 3676 | 13.9% | 12.8% to 15.1% | no |
| PPO | 3553 | 13.5% | 12.4% to 14.7% | no |
| HDHP | 3448 | 13.6% | 12.5% to 14.8% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $241 | $1,500 | $1,467 | $1,639 | $1,356 | $1,544 |
| HDHP | $323 | $1,871 | $1,694 | $1,809 | $1,731 | $1,940 |
| HMO | $271 | $1,760 | $1,771 | $1,570 | $1,720 | $1,514 |
| PPO | $254 | $1,433 | $1,736 | $1,375 | $1,793 | $1,792 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.7%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1534 | 13.8% | 12.1% to 15.6% | no |
| 43239 | 1521 | 14.7% | 13.0% to 16.5% | no |
| 99285 | 1498 | 13.8% | 12.1% to 15.6% | no |
| 99213 | 1465 | 13.3% | 11.7% to 15.2% | no |
| 85025 | 1446 | 13.7% | 12.0% to 15.6% | no |
| 80053 | 1440 | 13.3% | 11.7% to 15.2% | no |
| 70450 | 1439 | 12.8% | 11.2% to 14.6% | no |
| 99214 | 1420 | 13.9% | 12.2% to 15.8% | no |
| 97110 | 1415 | 13.5% | 11.8% to 15.4% | no |
| 27447 | 1182 | 14.5% | 12.7% to 16.7% | no |

## Denial-reason mix by procedure

Among 1970 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 30.723, df = 36, p = 0.7175, Cramer's V = 0.0624. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1298 | 22.3% | 15.5% | $1,613 |
| 27447 | 1010 | 22.8% | 15.4% | $19,154 |
| 93000 | 1323 | 22.3% | 15.4% | $78 |
| 99213 | 1270 | 22.7% | 15.3% | $93 |
| 99285 | 1292 | 22.3% | 15.2% | $822 |
| 97110 | 1224 | 22.4% | 15.1% | $93 |
| 85025 | 1248 | 22.2% | 15.0% | $41 |
| 99214 | 1222 | 22.4% | 15.0% | $131 |
| 80053 | 1248 | 22.1% | 15.0% | $62 |
| 70450 | 1255 | 22.7% | 14.9% | $509 |

## Member denial experience

Members with 3+ claims (1947). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 714 | 36.7% |
| 1 denial | 722 | 37.1% |
| 2+ denials | 511 | 26.2% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2584 | 333 | 12.9% | out-of-network provider |
| 18-29 | 2233 | 292 | 13.1% | missing prior authorization |
| 30-44 | 2339 | 311 | 13.3% | out-of-network provider |
| 45-59 | 2341 | 330 | 14.1% | out-of-network provider |
| 60-74 | 2469 | 336 | 13.6% | not medically necessary |
| 75+ | 2394 | 368 | 15.4% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +494.3% | +470.6% | +1.37 pp |
| 2026-10 | +23.1% | +16.4% | +1.46 pp |
| 2026-11 | -14.8% | -4.5% | -1.21 pp |

## Potential duplicate services

410 groups share a member, procedure and service date (review queue, not a quality failure).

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

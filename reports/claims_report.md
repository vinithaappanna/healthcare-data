# Healthcare Data - claims pipeline report

Generated 2026-12-22 20:26 UTC. All data is synthetic - no real member, patient or plan information.

**14420 claims** in store. Billed $36,130,793, paid $20,164,431, denied 1979 overall.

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
| 2026-09 | 3844 | $9,232,051 | $7,098,948 | $5,370,811 | 13.3% |
| 2026-10 | 4748 | $11,607,424 | $8,793,963 | $6,267,801 | 14.7% |
| 2026-11 | 4048 | $10,670,853 | $8,142,199 | $5,984,146 | 13.6% |
| 2026-12 | 780 | $2,055,144 | $1,529,063 | $1,022,127 | 13.9% |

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
| 2026-09 | 3844 | 26.7% | 30 / 30 |
| 2026-10 (largest) | 4748 | 32.9% | 31 / 31 |
| 2026-11 | 4048 | 28.1% | 30 / 30 |
| 2026-12 | 780 | 5.4% | 22 / 31 |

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
| 2026-09 | generated | 2246 | 59.1% | 12.8% |
| 2026-09 | regenerated | 1553 | 40.9% | 11.5% |
| 2026-10 | generated | 3143 | 66.7% | 15.2% |
| 2026-10 | regenerated | 1571 | 33.3% | 12.0% |
| 2026-11 | generated | 3007 | 74.6% | 14.0% |
| 2026-11 | regenerated | 1022 | 25.4% | 10.6% |
| 2026-12 | generated | 780 | 100.0% | 13.9% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2552 | $2,547 | $3,709,703 | 13.2% |
| M54.5 | Low back pain | 2547 | $2,339 | $3,446,819 | 13.3% |
| Z00.00 | General adult medical exam | 1944 | $3,123 | $3,426,171 | 14.2% |
| J06.9 | Acute upper respiratory infection | 2486 | $2,455 | $3,361,475 | 14.3% |
| E11.9 | Type 2 diabetes without complications | 2416 | $2,371 | $3,174,804 | 13.2% |
| R51 | Headache | 2475 | $2,332 | $3,045,459 | 14.1% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| I10 | 2552 | 13.2% | 12.0% to 14.6% | no |
| M54.5 | 2547 | 13.3% | 12.0% to 14.7% | no |
| J06.9 | 2486 | 14.3% | 13.0% to 15.7% | no |
| R51 | 2475 | 14.1% | 12.8% to 15.6% | no |
| E11.9 | 2416 | 13.2% | 11.9% to 14.7% | no |
| Z00.00 | 1944 | 14.2% | 12.8% to 15.9% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 43239 | 283 | 15.9% | $331,618 |
| J06.9 | 93000 | 282 | 12.8% | $16,339 |
| R51 | 80053 | 278 | 11.5% | $13,085 |
| M54.5 | 93000 | 276 | 12.3% | $15,960 |
| R51 | 93000 | 275 | 13.5% | $15,590 |
| I10 | 93000 | 274 | 15.0% | $15,582 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 11054 | 76.7% | $27,435,246 | $17,961,913 |
| adjusted | 1387 | 9.6% | $3,400,311 | $2,202,518 |
| denied | 1979 | 13.7% | $5,295,236 | $0 |

## Leading denial reason by month

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 510 | missing prior authorization | 26.1% |
| 2026-10 | 700 | missing prior authorization | 24.4% |
| 2026-11 | 549 | timely filing exceeded | 23.9% |
| 2026-12 | 108 | not medically necessary | 28.7% |

## Denial reasons

- not medically necessary (462)
- out-of-network provider (458)
- missing prior authorization (437)
- timely filing exceeded (419)
- duplicate claim (203)

## Plan mix

- EPO: 3702
- HMO: 3691
- PPO: 3567
- HDHP: 3460

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3702 | 13.9% | 53.3% |
| HMO | 3691 | 13.9% | 55.9% |
| PPO | 3567 | 13.6% | 55.4% |
| HDHP | 3460 | 13.6% | 58.5% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 3083 | 22.4% | 16.2% |
| HMO | 3179 | 22.9% | 15.6% |
| EPO | 3189 | 23.2% | 15.3% |
| HDHP | 2990 | 22.4% | 14.5% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $5,295,235.80 | 14.7% |
| Network discount | $7,005,477.82 | 19.4% |
| Member share | $3,665,648.42 | 10.2% |
| Plan paid | $20,164,431.04 | 55.8% |
| Total billed | $36,130,793.08 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 3567 | $148.95 | $2,595.30 | $32,560.01 |
| HMO | 3691 | $148.88 | $2,660.84 | $32,518.58 |
| HDHP | 3460 | $152.80 | $2,715.15 | $32,203.99 |
| EPO | 3702 | $147.01 | $2,571.90 | $31,808.57 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 14420 claims: chi2 = 0.253, df = 3, p = 0.9685. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 14420 claims: chi2 = 8.952, df = 5, p = 0.111. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1998 members with claims: mean 7.217, variance 7.424, variance-to-mean ratio 1.029. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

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
| EPO | 3702 | 13.9% | 1,587,881.17 | 18.0% |
| PPO | 3567 | 13.6% | 1,332,211.37 | 14.8% |
| HMO | 3691 | 13.9% | 1,308,485.18 | 14.2% |
| HDHP | 3460 | 13.6% | 1,066,658.08 | 11.7% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 856 | 43.2% | 2,563,487.27 |
| clinical review | 462 | 23.4% | 1,112,010.68 |
| network / coverage | 458 | 23.1% | 1,192,516.40 |
| billing error | 203 | 10.3% | 427,221.45 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 11054 | 11054 | 84.9% | 77.5% |
| adjusted | 1387 | 1387 | 84.7% | 78.0% |
| denied | 1979 | 1777 | 0.0% | 77.1% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 binomial standard errors from the rate across all claims with valid service dates. Cells under 20 claims contribute to that overall rate but are not screened. The screen treats claims as independent and does not adjust for testing many cells. Flags are prompts to investigate, not findings. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 437 | $1,286,764 | 24.3% | $2,945 |
| timely filing exceeded | 419 | $1,276,724 | 24.1% | $3,047 |
| out-of-network provider | 458 | $1,192,516 | 22.5% | $2,604 |
| not medically necessary | 462 | $1,112,011 | 21.0% | $2,407 |
| duplicate claim | 203 | $427,221 | 8.1% | $2,105 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 412 (437 later claims)
- Later claims denied as duplicate: 203
- Later claims still paid: 218 ($419,374 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 7 | 0.4% | $17,512 | 0.1% |
| 2 claims | 44 | 2.2% | $155,638 | 0.8% |
| 3 claims | 95 | 4.8% | $333,255 | 1.7% |
| 4+ claims | 1852 | 92.7% | $19,658,027 | 97.5% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 4179 | 29.0% | $161,663 | 0.8% | 13.6% |
| $100-$999 | 6713 | 46.6% | $1,225,110 | 6.1% | 13.6% |
| $1,000-$9,999 | 2341 | 16.2% | $2,366,393 | 11.7% | 13.9% |
| $10,000+ | 1187 | 8.2% | $16,411,265 | 81.4% | 14.7% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 14,420 | 14,420 | yes |
| claims: plan mix | 14,420 | 14,420 | yes |
| claims: plan performance | 14,420 | 14,420 | yes |
| claims: age bands | 14,420 | 14,420 | yes |
| claims: cost per member | 14,420 | 14,420 | yes |
| billed $: monthly view | 36,130,793.08 | 36,130,793.08 | yes |
| allowed $: monthly view | 27,541,953.87 | 27,541,953.87 | yes |
| paid $: monthly view | 20,164,431.04 | 20,164,431.04 | yes |
| paid $: age bands | 20,164,431.04 | 20,164,431.04 | yes |
| billed $: waterfall components | 36,130,793.08 | 36,130,793.08 | yes |
| paid $: waterfall | 20,164,431.04 | 20,164,431.04 | yes |
| denied claims: monthly view | 1,979 | 1,979 | yes |
| denied claims: reasons | 1,979 | 1,979 | yes |
| denial follow-up: matchable denials | 1,979 | 1,979 | yes |
| denial follow-up: 30-day eligible denials | 1,773 | 1,773 | yes |
| claims by status: adjusted | 1,387 | 1,387 | yes |
| claims by status: denied | 1,979 | 1,979 | yes |
| claims by status: paid | 11,054 | 11,054 | yes |
| paid $ by status: adjusted | 2,202,518.17 | 2,202,518.17 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 17,961,912.87 | 17,961,912.87 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 9283 |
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
| HDHP | 470 | 3460 | 7.36 | $11,314 |
| HMO | 509 | 3691 | 7.25 | $10,087 |
| PPO | 504 | 3567 | 7.08 | $9,926 |
| EPO | 515 | 3702 | 7.19 | $9,145 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-1168 | 7 | 5 | 71.4% |
| MBR-0800 | 10 | 5 | 50.0% |
| MBR-0296 | 11 | 5 | 45.5% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-0150 | 12 | 5 | 41.7% |

## Later paid services after a denial: 30-day view

Latest stored service date: 2026-12-22. The table excludes denials less than 30 calendar days before that date. A match is a paid claim for the same member and procedure on a strictly later service date within 30 days.

Claims are not linked; an observed match could be a new visit, not a resubmission or recovery. The cutoff does not establish coverage or enrollment. Synthetic data only.

| Denial reason | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible |
| --- | ---: | ---: | ---: | ---: |
| not medically necessary | 417 | 45 | 45 | 10.79% |
| out-of-network provider | 415 | 43 | 58 | 13.98% |
| missing prior authorization | 398 | 39 | 58 | 14.57% |
| timely filing exceeded | 372 | 47 | 43 | 11.56% |
| duplicate claim | 171 | 32 | 25 | 14.62% |
| All reasons | 1,773 | 206 | 229 | 12.92% |

### Cumulative matches on the same eligible denials

All rows use the same 30-day eligible cohort. The shorter windows do not add recent denials. A match at day 7 also counts at day 14 and day 30, so do not add the rows.

| Days after denied service | Eligible denials | Denials with later paid match | Share of eligible |
| ---: | ---: | ---: | ---: |
| 7 | 1,773 | 68 | 3.84% |
| 14 | 1,773 | 123 | 6.94% |
| 30 | 1,773 | 229 | 12.92% |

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
| 2026-10 | 700 | 0 | 103 | 14.71% |
| 2026-11 | 451 | 98 | 44 | 9.76% |
| 2026-12 | 0 | 108 | 0 | n/a |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 1013 | $25,128,224 | $19,399,617 | 77.2% |
| 70450 | 1260 | $829,556 | $641,141 | 77.3% |
| 99213 | 1277 | $153,050 | $118,302 | 77.3% |
| 97110 | 1228 | $147,657 | $114,582 | 77.6% |
| 99214 | 1232 | $207,131 | $160,754 | 77.6% |
| 43239 | 1300 | $2,698,009 | $2,095,564 | 77.7% |

## Paid-amount concentration

Share of total paid (14420 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 145 | 17.3% |
| top 5% | 721 | 65.5% |
| top 10% | 1442 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 462 | 43239 (13%), 99285 (12%), 99213 (11%) |
| out-of-network provider | 458 | 93000 (12%), 99285 (11%), 80053 (11%) |
| missing prior authorization | 437 | 70450 (12%), 85025 (11%), 43239 (11%) |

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
| 27447 | 1187 | $24,862 | $16,411,265 | 14.7% |
| 43239 | 1523 | $2,072 | $1,771,475 | 14.6% |
| 99285 | 1504 | $1,052 | $904,800 | 13.7% |
| 70450 | 1445 | $656 | $545,625 | 12.8% |
| 99214 | 1431 | $168 | $136,659 | 13.9% |

## Member utilization

1947 of 1998 synthetic members have 3+ claims and account for 99.1% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1583 | 18 | $50,008 |
| MBR-0220 | 18 | $27,042 |
| MBR-1200 | 17 | $20,954 |
| MBR-0187 | 16 | $40,814 |
| MBR-0297 | 16 | $5,185 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 513 | not medically necessary | 122 |
| HDHP | 470 | out-of-network provider | 109 |
| HMO | 512 | not medically necessary | 124 |
| PPO | 484 | not medically necessary | 118 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3702 | 13.9% | 12.8% to 15.0% | no |
| HMO | 3691 | 13.9% | 12.8% to 15.0% | no |
| PPO | 3567 | 13.6% | 12.5% to 14.7% | no |
| HDHP | 3460 | 13.6% | 12.5% to 14.8% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $242 | $1,495 | $1,465 | $1,650 | $1,350 | $1,536 |
| HDHP | $323 | $1,868 | $1,715 | $1,806 | $1,736 | $1,936 |
| HMO | $271 | $1,748 | $1,766 | $1,562 | $1,715 | $1,507 |
| PPO | $253 | $1,431 | $1,729 | $1,374 | $1,788 | $1,784 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.7%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1539 | 13.8% | 12.1% to 15.6% | no |
| 43239 | 1523 | 14.6% | 13.0% to 16.5% | no |
| 99285 | 1504 | 13.7% | 12.0% to 15.5% | no |
| 99213 | 1472 | 13.2% | 11.6% to 15.1% | no |
| 85025 | 1452 | 13.8% | 12.1% to 15.6% | no |
| 80053 | 1448 | 13.4% | 11.7% to 15.2% | no |
| 70450 | 1445 | 12.8% | 11.2% to 14.6% | no |
| 99214 | 1431 | 13.9% | 12.2% to 15.8% | no |
| 97110 | 1419 | 13.5% | 11.8% to 15.3% | no |
| 27447 | 1187 | 14.7% | 12.8% to 16.8% | no |

## Denial-reason mix by procedure

Among 1979 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 30.419, df = 36, p = 0.7309, Cramer's V = 0.062. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1300 | 22.3% | 15.5% | $1,612 |
| 27447 | 1013 | 22.8% | 15.4% | $19,151 |
| 93000 | 1327 | 22.3% | 15.3% | $78 |
| 99285 | 1298 | 22.2% | 15.3% | $823 |
| 99213 | 1277 | 22.7% | 15.2% | $93 |
| 97110 | 1228 | 22.4% | 15.0% | $93 |
| 85025 | 1252 | 22.1% | 15.0% | $41 |
| 99214 | 1232 | 22.4% | 15.0% | $130 |
| 80053 | 1254 | 22.1% | 15.0% | $62 |
| 70450 | 1260 | 22.7% | 14.9% | $509 |

## Member denial experience

Members with 3+ claims (1947). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 711 | 36.5% |
| 1 denial | 723 | 37.1% |
| 2+ denials | 513 | 26.4% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2593 | 336 | 13.0% | out-of-network provider |
| 18-29 | 2241 | 292 | 13.0% | missing prior authorization |
| 30-44 | 2346 | 311 | 13.3% | out-of-network provider |
| 45-59 | 2353 | 333 | 14.1% | out-of-network provider |
| 60-74 | 2482 | 336 | 13.5% | not medically necessary |
| 75+ | 2405 | 371 | 15.4% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +495.1% | +470.7% | +1.35 pp |
| 2026-10 | +23.5% | +16.7% | +1.48 pp |
| 2026-11 | -14.7% | -4.5% | -1.18 pp |

## Potential duplicate services

412 groups share a member, procedure and service date (review queue, not a quality failure).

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

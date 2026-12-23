# Healthcare Data - claims pipeline report

Generated 2026-12-23 11:28 UTC. All data is synthetic - no real member, patient or plan information.

**14600 claims** in store. Billed $36,597,555, paid $20,452,581, denied 1994 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table). 2026-12 is month to date (latest stored service date: 2026-12-23). Do not compare that total with a full month.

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
| 2026-09 | 3853 | $9,234,822 | $7,101,429 | $5,372,572 | 13.3% |
| 2026-10 | 4807 | $11,798,274 | $8,954,529 | $6,381,311 | 14.7% |
| 2026-11 | 4118 | $10,926,430 | $8,343,489 | $6,145,812 | 13.5% |
| 2026-12 | 822 | $2,072,707 | $1,542,090 | $1,033,340 | 13.5% |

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
| 2026-08 | 646 | 4.4% | 29 / 31 |
| 2026-09 | 3853 | 26.4% | 30 / 30 |
| 2026-10 (largest) | 4807 | 32.9% | 31 / 31 |
| 2026-11 | 4118 | 28.2% | 30 / 30 |
| 2026-12 | 822 | 5.6% | 23 / 31 |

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
| 2026-09 | generated | 2255 | 59.2% | 12.8% |
| 2026-09 | regenerated | 1553 | 40.8% | 11.5% |
| 2026-10 | generated | 3202 | 67.1% | 15.1% |
| 2026-10 | regenerated | 1571 | 32.9% | 12.0% |
| 2026-11 | generated | 3077 | 75.1% | 13.9% |
| 2026-11 | regenerated | 1022 | 24.9% | 10.6% |
| 2026-12 | generated | 822 | 100.0% | 13.5% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2587 | $2,529 | $3,739,360 | 13.2% |
| M54.5 | Low back pain | 2581 | $2,363 | $3,538,360 | 13.3% |
| Z00.00 | General adult medical exam | 1969 | $3,106 | $3,461,650 | 14.1% |
| J06.9 | Acute upper respiratory infection | 2518 | $2,454 | $3,411,991 | 14.2% |
| E11.9 | Type 2 diabetes without complications | 2452 | $2,394 | $3,246,362 | 13.2% |
| R51 | Headache | 2493 | $2,322 | $3,054,858 | 14.0% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| I10 | 2587 | 13.2% | 11.9% to 14.5% | no |
| M54.5 | 2581 | 13.3% | 12.0% to 14.6% | no |
| J06.9 | 2518 | 14.2% | 12.9% to 15.6% | no |
| R51 | 2493 | 14.0% | 12.7% to 15.5% | no |
| E11.9 | 2452 | 13.2% | 12.0% to 14.6% | no |
| Z00.00 | 1969 | 14.1% | 12.7% to 15.7% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 289 | 12.5% | $16,775 |
| R51 | 43239 | 288 | 15.6% | $337,308 |
| R51 | 80053 | 279 | 11.5% | $13,181 |
| M54.5 | 93000 | 278 | 12.2% | $16,111 |
| I10 | 93000 | 277 | 14.8% | $15,766 |
| R51 | 93000 | 277 | 13.4% | $15,683 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 11205 | 76.8% | $27,834,376 | $18,233,670 |
| adjusted | 1401 | 9.6% | $3,428,115 | $2,218,912 |
| denied | 1994 | 13.7% | $5,335,064 | $0 |

## Leading denial reason by month

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 511 | missing prior authorization | 26.0% |
| 2026-10 | 705 | missing prior authorization | 24.7% |
| 2026-11 | 555 | timely filing exceeded | 24.0% |
| 2026-12 | 111 | not medically necessary | 27.9% |

## Denial reasons

- not medically necessary (464)
- out-of-network provider (463)
- missing prior authorization (441)
- timely filing exceeded (421)
- duplicate claim (205)

## Plan mix

- EPO: 3746
- HMO: 3739
- PPO: 3609
- HDHP: 3506

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3746 | 13.8% | 53.3% |
| HMO | 3739 | 13.8% | 56.0% |
| PPO | 3609 | 13.6% | 55.5% |
| HDHP | 3506 | 13.6% | 58.7% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 3120 | 22.4% | 16.2% |
| HMO | 3225 | 22.9% | 15.6% |
| EPO | 3230 | 23.2% | 15.3% |
| HDHP | 3031 | 22.3% | 14.5% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $5,335,064.26 | 14.6% |
| Network discount | $7,088,318.71 | 19.4% |
| Member share | $3,721,590.82 | 10.2% |
| Plan paid | $20,452,581.09 | 55.9% |
| Total billed | $36,597,554.88 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 3609 | $148.95 | $2,604.71 | $32,521.63 |
| HMO | 3739 | $148.83 | $2,647.30 | $32,481.81 |
| HDHP | 3506 | $153.51 | $2,704.91 | $32,227.89 |
| EPO | 3746 | $146.96 | $2,573.81 | $31,939.75 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 14600 claims: chi2 = 0.14, df = 3, p = 0.9866. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 14600 claims: chi2 = 8.909, df = 5, p = 0.1127. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1998 members with claims: mean 7.307, variance 7.547, variance-to-mean ratio 1.033. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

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
| EPO | 3746 | 13.8% | 1,622,765.83 | 18.1% |
| PPO | 3609 | 13.6% | 1,334,662.86 | 14.6% |
| HMO | 3739 | 13.8% | 1,308,677.38 | 14.1% |
| HDHP | 3506 | 13.6% | 1,068,958.19 | 11.6% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 862 | 43.2% | 2,566,046.90 |
| clinical review | 464 | 23.3% | 1,112,283.00 |
| network / coverage | 463 | 23.2% | 1,227,645.50 |
| billing error | 205 | 10.3% | 429,088.86 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 11205 | 11205 | 84.9% | 77.5% |
| adjusted | 1401 | 1401 | 84.7% | 78.0% |
| denied | 1994 | 1790 | 0.0% | 77.1% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 binomial standard errors from the rate across all claims with valid service dates. Cells under 20 claims contribute to that overall rate but are not screened. The screen treats claims as independent and does not adjust for testing many cells. Flags are prompts to investigate, not findings. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 441 | $1,287,208 | 24.1% | $2,919 |
| timely filing exceeded | 421 | $1,278,839 | 24.0% | $3,038 |
| out-of-network provider | 463 | $1,227,646 | 23.0% | $2,652 |
| not medically necessary | 464 | $1,112,283 | 20.8% | $2,397 |
| duplicate claim | 205 | $429,089 | 8.0% | $2,093 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 415 (440 later claims)
- Later claims denied as duplicate: 205
- Later claims still paid: 219 ($419,457 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 7 | 0.4% | $17,512 | 0.1% |
| 2 claims | 42 | 2.1% | $154,753 | 0.8% |
| 3 claims | 86 | 4.3% | $302,477 | 1.5% |
| 4+ claims | 1863 | 93.2% | $19,977,839 | 97.7% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 4225 | 28.9% | $163,416 | 0.8% | 13.6% |
| $100-$999 | 6799 | 46.6% | $1,241,132 | 6.1% | 13.5% |
| $1,000-$9,999 | 2375 | 16.3% | $2,405,498 | 11.8% | 13.8% |
| $10,000+ | 1201 | 8.2% | $16,642,536 | 81.4% | 14.6% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 14,600 | 14,600 | yes |
| claims: plan mix | 14,600 | 14,600 | yes |
| claims: plan performance | 14,600 | 14,600 | yes |
| claims: age bands | 14,600 | 14,600 | yes |
| claims: cost per member | 14,600 | 14,600 | yes |
| billed $: monthly view | 36,597,554.88 | 36,597,554.88 | yes |
| allowed $: monthly view | 27,919,317.97 | 27,919,317.97 | yes |
| paid $: monthly view | 20,452,581.09 | 20,452,581.09 | yes |
| paid $: age bands | 20,452,581.09 | 20,452,581.09 | yes |
| billed $: waterfall components | 36,597,554.88 | 36,597,554.88 | yes |
| paid $: waterfall | 20,452,581.09 | 20,452,581.09 | yes |
| denied claims: monthly view | 1,994 | 1,994 | yes |
| denied claims: reasons | 1,994 | 1,994 | yes |
| denial follow-up: matchable denials | 1,994 | 1,994 | yes |
| denial follow-up: 30-day eligible denials | 1,800 | 1,800 | yes |
| denial follow-up: matches within 30 days | 236 | 236 | yes |
| claims by status: adjusted | 1,401 | 1,401 | yes |
| claims by status: denied | 1,994 | 1,994 | yes |
| claims by status: paid | 11,205 | 11,205 | yes |
| paid $ by status: adjusted | 2,218,911.54 | 2,218,911.54 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 18,233,669.55 | 18,233,669.55 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 9463 |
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
| HDHP | 470 | 3506 | 7.46 | $11,469 |
| HMO | 509 | 3739 | 7.35 | $10,223 |
| PPO | 504 | 3609 | 7.16 | $10,052 |
| EPO | 515 | 3746 | 7.27 | $9,305 |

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

Latest stored service date: 2026-12-23. The table excludes denials less than 30 calendar days before that date. A match is a paid claim for the same member and procedure on a strictly later service date within 30 days.

Claims are not linked; an observed match could be a new visit, not a resubmission or recovery. The cutoff does not establish coverage or enrollment. Synthetic data only.

| Denial reason | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible |
| --- | ---: | ---: | ---: | ---: |
| not medically necessary | 422 | 42 | 45 | 10.66% |
| out-of-network provider | 422 | 41 | 61 | 14.45% |
| missing prior authorization | 405 | 36 | 59 | 14.57% |
| timely filing exceeded | 377 | 44 | 44 | 11.67% |
| duplicate claim | 174 | 31 | 27 | 15.52% |
| All reasons | 1,800 | 194 | 236 | 13.11% |

The 236 matched denials point to 230 distinct nearest paid member/procedure/date keys. 6 of those keys match more than one denial, covering 12 denials. A key is a grouping of service records, not a claim link or a count of visits.

19 matched denials had more than one distinct candidate paid date within 30 days. The nearest date is used for timing; that choice does not identify which paid claim, if any, relates to the denial.

### Cumulative matches on the same eligible denials

All rows use the same 30-day eligible cohort. The shorter windows do not add recent denials. A match at day 7 also counts at day 14 and day 30, so do not add the rows.

| Days after denied service | Eligible denials | Denials with later paid match | Share of eligible |
| ---: | ---: | ---: | ---: |
| 7 | 1,800 | 69 | 3.83% |
| 14 | 1,800 | 127 | 7.06% |
| 30 | 1,800 | 236 | 13.11% |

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
| 2026-09 | 511 | 0 | 76 | 14.87% |
| 2026-10 | 705 | 0 | 109 | 15.46% |
| 2026-11 | 472 | 83 | 45 | 9.53% |
| 2026-12 | 0 | 111 | 0 | n/a |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 70450 | 1278 | $840,819 | $649,274 | 77.2% |
| 27447 | 1026 | $25,467,870 | $19,676,053 | 77.3% |
| 99213 | 1291 | $154,933 | $119,702 | 77.3% |
| 97110 | 1244 | $149,555 | $116,051 | 77.6% |
| 99214 | 1248 | $209,717 | $162,811 | 77.6% |
| 43239 | 1322 | $2,745,142 | $2,132,842 | 77.7% |

## Paid-amount concentration

Share of total paid (14600 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 146 | 17.2% |
| top 5% | 730 | 65.4% |
| top 10% | 1460 | 85.2% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 464 | 43239 (13%), 99285 (12%), 99213 (11%) |
| out-of-network provider | 463 | 93000 (12%), 99285 (11%), 80053 (11%) |
| missing prior authorization | 441 | 70450 (12%), 85025 (12%), 99213 (11%) |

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
| 27447 | 1201 | $24,884 | $16,642,536 | 14.6% |
| 43239 | 1546 | $2,073 | $1,802,511 | 14.5% |
| 99285 | 1524 | $1,052 | $917,174 | 13.7% |
| 70450 | 1463 | $656 | $552,498 | 12.7% |
| 99214 | 1450 | $168 | $138,376 | 13.9% |

## Member utilization

1949 of 1998 synthetic members have 3+ claims and account for 99.2% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1583 | 18 | $50,008 |
| MBR-0220 | 18 | $27,042 |
| MBR-0784 | 17 | $47,846 |
| MBR-1200 | 17 | $20,954 |
| MBR-1276 | 17 | $13,931 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 516 | missing prior authorization | 122 |
| HDHP | 475 | out-of-network provider | 111 |
| HMO | 514 | not medically necessary | 124 |
| PPO | 489 | not medically necessary | 119 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3746 | 13.8% | 12.7% to 14.9% | no |
| HMO | 3739 | 13.8% | 12.7% to 14.9% | no |
| PPO | 3609 | 13.6% | 12.5% to 14.7% | no |
| HDHP | 3506 | 13.6% | 12.5% to 14.7% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $243 | $1,480 | $1,504 | $1,652 | $1,336 | $1,570 |
| HDHP | $326 | $1,859 | $1,682 | $1,868 | $1,740 | $1,925 |
| HMO | $272 | $1,737 | $1,738 | $1,588 | $1,738 | $1,503 |
| PPO | $252 | $1,424 | $1,747 | $1,387 | $1,785 | $1,773 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.7%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1560 | 13.6% | 12.0% to 15.4% | no |
| 43239 | 1546 | 14.5% | 12.8% to 16.3% | no |
| 99285 | 1524 | 13.7% | 12.0% to 15.5% | no |
| 99213 | 1488 | 13.2% | 11.6% to 15.1% | no |
| 85025 | 1469 | 13.9% | 12.2% to 15.8% | no |
| 70450 | 1463 | 12.7% | 11.0% to 14.4% | no |
| 80053 | 1463 | 13.3% | 11.7% to 15.2% | no |
| 99214 | 1450 | 13.9% | 12.2% to 15.8% | no |
| 97110 | 1436 | 13.4% | 11.7% to 15.2% | no |
| 27447 | 1201 | 14.6% | 12.7% to 16.7% | no |

## Denial-reason mix by procedure

Among 1994 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 30.032, df = 36, p = 0.7475, Cramer's V = 0.0614. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1322 | 22.3% | 15.5% | $1,613 |
| 27447 | 1026 | 22.7% | 15.4% | $19,177 |
| 93000 | 1348 | 22.2% | 15.4% | $78 |
| 99213 | 1291 | 22.7% | 15.3% | $93 |
| 99285 | 1316 | 22.3% | 15.3% | $822 |
| 97110 | 1244 | 22.4% | 15.0% | $93 |
| 99214 | 1248 | 22.4% | 15.0% | $130 |
| 85025 | 1265 | 22.2% | 15.0% | $41 |
| 80053 | 1268 | 22.1% | 15.0% | $62 |
| 70450 | 1278 | 22.8% | 14.9% | $508 |

## Member denial experience

Members with 3+ claims (1949). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 705 | 36.2% |
| 1 denial | 724 | 37.1% |
| 2+ denials | 520 | 26.7% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2631 | 338 | 12.8% | out-of-network provider |
| 18-29 | 2265 | 295 | 13.0% | missing prior authorization |
| 30-44 | 2385 | 315 | 13.2% | out-of-network provider |
| 45-59 | 2375 | 335 | 14.1% | out-of-network provider |
| 60-74 | 2511 | 338 | 13.5% | not medically necessary |
| 75+ | 2433 | 373 | 15.3% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +496.4% | +470.8% | +1.34 pp |
| 2026-10 | +24.8% | +18.8% | +1.40 pp |
| 2026-11 | -14.3% | -3.7% | -1.19 pp |

## Potential duplicate services

415 groups share a member, procedure and service date (review queue, not a quality failure).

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

# Healthcare Data - claims pipeline report

Generated 2026-12-23 06:28 UTC. All data is synthetic - no real member, patient or plan information.

**14540 claims** in store. Billed $36,402,441, paid $20,325,251, denied 1990 overall.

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
| 2026-09 | 3851 | $9,234,724 | $7,101,342 | $5,372,501 | 13.3% |
| 2026-10 | 4793 | $11,732,854 | $8,899,756 | $6,331,314 | 14.7% |
| 2026-11 | 4089 | $10,799,902 | $8,246,898 | $6,070,266 | 13.5% |
| 2026-12 | 807 | $2,069,639 | $1,540,030 | $1,031,624 | 13.8% |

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
| 2026-09 | 3851 | 26.5% | 30 / 30 |
| 2026-10 (largest) | 4793 | 33.0% | 31 / 31 |
| 2026-11 | 4089 | 28.1% | 30 / 30 |
| 2026-12 | 807 | 5.5% | 23 / 31 |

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
| 2026-09 | generated | 2253 | 59.2% | 12.8% |
| 2026-09 | regenerated | 1553 | 40.8% | 11.5% |
| 2026-10 | generated | 3188 | 67.0% | 15.1% |
| 2026-10 | regenerated | 1571 | 33.0% | 12.0% |
| 2026-11 | generated | 3048 | 74.9% | 14.0% |
| 2026-11 | regenerated | 1022 | 25.1% | 10.6% |
| 2026-12 | generated | 807 | 100.0% | 13.8% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2574 | $2,540 | $3,736,876 | 13.2% |
| M54.5 | Low back pain | 2569 | $2,333 | $3,469,260 | 13.3% |
| Z00.00 | General adult medical exam | 1962 | $3,116 | $3,460,680 | 14.1% |
| J06.9 | Acute upper respiratory infection | 2508 | $2,443 | $3,377,134 | 14.2% |
| E11.9 | Type 2 diabetes without complications | 2442 | $2,394 | $3,230,563 | 13.3% |
| R51 | Headache | 2485 | $2,327 | $3,050,739 | 14.1% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| I10 | 2574 | 13.2% | 12.0% to 14.6% | no |
| M54.5 | 2569 | 13.3% | 12.0% to 14.7% | no |
| J06.9 | 2508 | 14.2% | 12.9% to 15.6% | no |
| R51 | 2485 | 14.1% | 12.8% to 15.5% | no |
| E11.9 | 2442 | 13.3% | 12.0% to 14.7% | no |
| Z00.00 | 1962 | 14.1% | 12.7% to 15.7% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 289 | 12.5% | $16,775 |
| R51 | 43239 | 286 | 15.7% | $334,879 |
| R51 | 80053 | 279 | 11.5% | $13,181 |
| M54.5 | 93000 | 277 | 12.3% | $16,023 |
| I10 | 93000 | 276 | 14.9% | $15,696 |
| R51 | 93000 | 276 | 13.4% | $15,647 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 11153 | 76.7% | $27,643,002 | $18,107,330 |
| adjusted | 1397 | 9.6% | $3,426,485 | $2,217,921 |
| denied | 1990 | 13.7% | $5,332,954 | $0 |

## Leading denial reason by month

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 511 | missing prior authorization | 26.0% |
| 2026-10 | 703 | missing prior authorization | 24.6% |
| 2026-11 | 553 | timely filing exceeded | 24.1% |
| 2026-12 | 111 | not medically necessary | 27.9% |

## Denial reasons

- out-of-network provider (463)
- not medically necessary (463)
- missing prior authorization (439)
- timely filing exceeded (421)
- duplicate claim (204)

## Plan mix

- EPO: 3729
- HMO: 3725
- PPO: 3598
- HDHP: 3488

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3729 | 13.8% | 53.3% |
| HMO | 3725 | 13.8% | 55.9% |
| PPO | 3598 | 13.6% | 55.5% |
| HDHP | 3488 | 13.5% | 58.6% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 3109 | 22.3% | 16.2% |
| HMO | 3211 | 22.9% | 15.6% |
| EPO | 3214 | 23.2% | 15.3% |
| HDHP | 3016 | 22.4% | 14.5% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $5,332,954.50 | 14.6% |
| Network discount | $7,048,571.27 | 19.4% |
| Member share | $3,695,664.30 | 10.2% |
| Plan paid | $20,325,251.21 | 55.8% |
| Total billed | $36,402,441.28 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 3598 | $149.12 | $2,604.78 | $32,526.29 |
| HMO | 3725 | $148.90 | $2,646.29 | $32,495.22 |
| HDHP | 3488 | $153.18 | $2,708.10 | $32,191.59 |
| EPO | 3729 | $146.94 | $2,573.66 | $31,911.48 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 14540 claims: chi2 = 0.187, df = 3, p = 0.9797. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 14540 claims: chi2 = 8.933, df = 5, p = 0.1118. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1998 members with claims: mean 7.277, variance 7.533, variance-to-mean ratio 1.035. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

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
| EPO | 3729 | 13.8% | 1,622,691.33 | 18.2% |
| PPO | 3598 | 13.6% | 1,334,662.86 | 14.7% |
| HMO | 3725 | 13.8% | 1,308,677.38 | 14.2% |
| HDHP | 3488 | 13.5% | 1,066,922.93 | 11.7% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 860 | 43.2% | 2,565,854.74 |
| clinical review | 463 | 23.3% | 1,112,154.80 |
| network / coverage | 463 | 23.3% | 1,227,645.50 |
| billing error | 204 | 10.2% | 427,299.46 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 11153 | 11153 | 84.9% | 77.5% |
| adjusted | 1397 | 1397 | 84.7% | 78.0% |
| denied | 1990 | 1787 | 0.0% | 77.1% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 binomial standard errors from the rate across all claims with valid service dates. Cells under 20 claims contribute to that overall rate but are not screened. The screen treats claims as independent and does not adjust for testing many cells. Flags are prompts to investigate, not findings. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 439 | $1,287,016 | 24.1% | $2,932 |
| timely filing exceeded | 421 | $1,278,839 | 24.0% | $3,038 |
| out-of-network provider | 463 | $1,227,646 | 23.0% | $2,652 |
| not medically necessary | 463 | $1,112,155 | 20.8% | $2,402 |
| duplicate claim | 204 | $427,299 | 8.0% | $2,095 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 414 (439 later claims)
- Later claims denied as duplicate: 204
- Later claims still paid: 219 ($419,457 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 7 | 0.4% | $17,512 | 0.1% |
| 2 claims | 43 | 2.1% | $155,145 | 0.8% |
| 3 claims | 92 | 4.6% | $329,467 | 1.6% |
| 4+ claims | 1856 | 92.9% | $19,823,129 | 97.5% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 4208 | 28.9% | $162,734 | 0.8% | 13.6% |
| $100-$999 | 6772 | 46.6% | $1,236,417 | 6.1% | 13.5% |
| $1,000-$9,999 | 2365 | 16.3% | $2,395,435 | 11.8% | 13.8% |
| $10,000+ | 1195 | 8.2% | $16,530,665 | 81.3% | 14.6% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 14,540 | 14,540 | yes |
| claims: plan mix | 14,540 | 14,540 | yes |
| claims: plan performance | 14,540 | 14,540 | yes |
| claims: age bands | 14,540 | 14,540 | yes |
| claims: cost per member | 14,540 | 14,540 | yes |
| billed $: monthly view | 36,402,441.28 | 36,402,441.28 | yes |
| allowed $: monthly view | 27,765,808.25 | 27,765,808.25 | yes |
| paid $: monthly view | 20,325,251.21 | 20,325,251.21 | yes |
| paid $: age bands | 20,325,251.21 | 20,325,251.21 | yes |
| billed $: waterfall components | 36,402,441.28 | 36,402,441.28 | yes |
| paid $: waterfall | 20,325,251.21 | 20,325,251.21 | yes |
| denied claims: monthly view | 1,990 | 1,990 | yes |
| denied claims: reasons | 1,990 | 1,990 | yes |
| denial follow-up: matchable denials | 1,990 | 1,990 | yes |
| denial follow-up: 30-day eligible denials | 1,796 | 1,796 | yes |
| denial follow-up: matches within 30 days | 236 | 236 | yes |
| claims by status: adjusted | 1,397 | 1,397 | yes |
| claims by status: denied | 1,990 | 1,990 | yes |
| claims by status: paid | 11,153 | 11,153 | yes |
| paid $ by status: adjusted | 2,217,921.24 | 2,217,921.24 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 18,107,329.97 | 18,107,329.97 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 9403 |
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
| HDHP | 470 | 3488 | 7.42 | $11,391 |
| HMO | 509 | 3725 | 7.32 | $10,152 |
| PPO | 504 | 3598 | 7.14 | $10,017 |
| EPO | 515 | 3729 | 7.24 | $9,235 |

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
| out-of-network provider | 422 | 41 | 61 | 14.45% |
| not medically necessary | 421 | 42 | 45 | 10.69% |
| missing prior authorization | 403 | 36 | 59 | 14.64% |
| timely filing exceeded | 377 | 44 | 44 | 11.67% |
| duplicate claim | 173 | 31 | 27 | 15.61% |
| All reasons | 1,796 | 194 | 236 | 13.14% |

The 236 matched denials point to 230 distinct nearest paid member/procedure/date keys. 6 of those keys match more than one denial, covering 12 denials. A key is a grouping of service records, not a claim link or a count of visits.

### Cumulative matches on the same eligible denials

All rows use the same 30-day eligible cohort. The shorter windows do not add recent denials. A match at day 7 also counts at day 14 and day 30, so do not add the rows.

| Days after denied service | Eligible denials | Denials with later paid match | Share of eligible |
| ---: | ---: | ---: | ---: |
| 7 | 1,796 | 69 | 3.84% |
| 14 | 1,796 | 127 | 7.07% |
| 30 | 1,796 | 236 | 13.14% |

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
| 2026-10 | 703 | 0 | 109 | 15.50% |
| 2026-11 | 470 | 83 | 45 | 9.57% |
| 2026-12 | 0 | 111 | 0 | n/a |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 1020 | $25,299,311 | $19,540,777 | 77.2% |
| 70450 | 1270 | $835,899 | $645,797 | 77.3% |
| 99213 | 1287 | $154,463 | $119,346 | 77.3% |
| 97110 | 1238 | $148,896 | $115,536 | 77.6% |
| 99214 | 1243 | $208,908 | $162,243 | 77.7% |
| 43239 | 1316 | $2,733,468 | $2,123,960 | 77.7% |

## Paid-amount concentration

Share of total paid (14540 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 146 | 17.2% |
| top 5% | 727 | 65.5% |
| top 10% | 1454 | 85.2% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 463 | 43239 (13%), 99285 (12%), 99213 (11%) |
| out-of-network provider | 463 | 93000 (12%), 99285 (11%), 80053 (11%) |
| missing prior authorization | 439 | 70450 (12%), 85025 (11%), 99213 (11%) |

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
| 27447 | 1195 | $24,868 | $16,530,665 | 14.6% |
| 43239 | 1539 | $2,073 | $1,794,454 | 14.5% |
| 99285 | 1520 | $1,051 | $914,670 | 13.7% |
| 70450 | 1455 | $656 | $549,579 | 12.7% |
| 99214 | 1444 | $168 | $137,936 | 13.9% |

## Member utilization

1948 of 1998 synthetic members have 3+ claims and account for 99.2% of paid dollars.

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
| EPO | 515 | not medically necessary | 122 |
| HDHP | 472 | out-of-network provider | 111 |
| HMO | 514 | not medically necessary | 124 |
| PPO | 489 | not medically necessary | 119 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3729 | 13.8% | 12.7% to 15.0% | no |
| HMO | 3725 | 13.8% | 12.7% to 14.9% | no |
| PPO | 3598 | 13.6% | 12.5% to 14.8% | no |
| HDHP | 3488 | 13.5% | 12.4% to 14.7% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $241 | $1,483 | $1,463 | $1,660 | $1,342 | $1,570 |
| HDHP | $326 | $1,865 | $1,700 | $1,816 | $1,745 | $1,925 |
| HMO | $272 | $1,743 | $1,749 | $1,590 | $1,708 | $1,487 |
| PPO | $252 | $1,426 | $1,752 | $1,367 | $1,793 | $1,773 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.7%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1555 | 13.6% | 12.0% to 15.4% | no |
| 43239 | 1539 | 14.5% | 12.8% to 16.3% | no |
| 99285 | 1520 | 13.7% | 12.0% to 15.5% | no |
| 99213 | 1484 | 13.3% | 11.6% to 15.1% | no |
| 85025 | 1463 | 13.9% | 12.2% to 15.7% | no |
| 70450 | 1455 | 12.7% | 11.1% to 14.5% | no |
| 80053 | 1455 | 13.3% | 11.7% to 15.2% | no |
| 99214 | 1444 | 13.9% | 12.2% to 15.8% | no |
| 97110 | 1430 | 13.4% | 11.8% to 15.3% | no |
| 27447 | 1195 | 14.6% | 12.8% to 16.8% | no |

## Denial-reason mix by procedure

Among 1990 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 29.54, df = 36, p = 0.768, Cramer's V = 0.0609. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1316 | 22.3% | 15.5% | $1,614 |
| 27447 | 1020 | 22.8% | 15.4% | $19,158 |
| 93000 | 1343 | 22.3% | 15.4% | $78 |
| 99213 | 1287 | 22.7% | 15.3% | $93 |
| 99285 | 1312 | 22.2% | 15.2% | $822 |
| 97110 | 1238 | 22.4% | 15.0% | $93 |
| 85025 | 1260 | 22.1% | 15.0% | $41 |
| 99214 | 1243 | 22.3% | 15.0% | $131 |
| 80053 | 1261 | 22.1% | 15.0% | $62 |
| 70450 | 1270 | 22.7% | 14.9% | $508 |

## Member denial experience

Members with 3+ claims (1948). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 708 | 36.3% |
| 1 denial | 721 | 37.0% |
| 2+ denials | 519 | 26.6% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2618 | 337 | 12.9% | out-of-network provider |
| 18-29 | 2258 | 293 | 13.0% | missing prior authorization |
| 30-44 | 2365 | 314 | 13.3% | out-of-network provider |
| 45-59 | 2366 | 335 | 14.2% | out-of-network provider |
| 60-74 | 2502 | 338 | 13.5% | not medically necessary |
| 75+ | 2431 | 373 | 15.3% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +496.1% | +470.8% | +1.35 pp |
| 2026-10 | +24.5% | +17.8% | +1.40 pp |
| 2026-11 | -14.7% | -4.1% | -1.14 pp |

## Potential duplicate services

414 groups share a member, procedure and service date (review queue, not a quality failure).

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

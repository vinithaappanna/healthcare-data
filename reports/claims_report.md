# Healthcare Data - claims pipeline report

Generated 2026-12-23 16:24 UTC. All data is synthetic - no real member, patient or plan information.

**14660 claims** in store. Billed $36,737,185, paid $20,530,286, denied 2000 overall.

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
| 2026-09 | 3854 | $9,234,869 | $7,101,463 | $5,372,601 | 13.3% |
| 2026-10 | 4828 | $11,840,528 | $8,986,368 | $6,407,370 | 14.7% |
| 2026-11 | 4136 | $10,989,677 | $8,392,722 | $6,175,700 | 13.5% |
| 2026-12 | 842 | $2,106,790 | $1,566,178 | $1,055,070 | 13.3% |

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
| 2026-09 | 3854 | 26.3% | 30 / 30 |
| 2026-10 (largest) | 4828 | 32.9% | 31 / 31 |
| 2026-11 | 4136 | 28.2% | 30 / 30 |
| 2026-12 | 842 | 5.7% | 23 / 31 |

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
| 2026-09 | generated | 2256 | 59.2% | 12.8% |
| 2026-09 | regenerated | 1553 | 40.8% | 11.5% |
| 2026-10 | generated | 3223 | 67.2% | 15.1% |
| 2026-10 | regenerated | 1571 | 32.8% | 12.0% |
| 2026-11 | generated | 3095 | 75.2% | 13.9% |
| 2026-11 | regenerated | 1022 | 24.8% | 10.6% |
| 2026-12 | generated | 842 | 100.0% | 13.3% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2593 | $2,544 | $3,761,639 | 13.2% |
| M54.5 | Low back pain | 2587 | $2,359 | $3,540,560 | 13.3% |
| Z00.00 | General adult medical exam | 1979 | $3,110 | $3,486,566 | 14.1% |
| J06.9 | Acute upper respiratory infection | 2534 | $2,440 | $3,413,638 | 14.1% |
| E11.9 | Type 2 diabetes without complications | 2462 | $2,386 | $3,249,914 | 13.2% |
| R51 | Headache | 2505 | $2,326 | $3,077,970 | 14.0% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| I10 | 2593 | 13.2% | 11.9% to 14.5% | no |
| M54.5 | 2587 | 13.3% | 12.0% to 14.7% | no |
| J06.9 | 2534 | 14.1% | 12.8% to 15.5% | no |
| R51 | 2505 | 14.0% | 12.7% to 15.4% | no |
| E11.9 | 2462 | 13.2% | 12.0% to 14.6% | no |
| Z00.00 | 1979 | 14.1% | 12.6% to 15.7% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 292 | 12.3% | $16,949 |
| R51 | 43239 | 291 | 15.5% | $342,995 |
| R51 | 80053 | 279 | 11.5% | $13,181 |
| M54.5 | 93000 | 278 | 12.2% | $16,111 |
| R51 | 93000 | 278 | 13.3% | $15,751 |
| I10 | 93000 | 277 | 14.8% | $15,766 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 11255 | 76.8% | $27,954,282 | $18,311,085 |
| adjusted | 1405 | 9.6% | $3,428,573 | $2,219,201 |
| denied | 2000 | 13.6% | $5,354,329 | $0 |

## Leading denial reason by month

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 511 | missing prior authorization | 26.0% |
| 2026-10 | 708 | missing prior authorization | 24.7% |
| 2026-11 | 557 | timely filing exceeded | 23.9% |
| 2026-12 | 112 | not medically necessary | 27.7% |

## Denial reasons

- not medically necessary (466)
- out-of-network provider (464)
- missing prior authorization (444)
- timely filing exceeded (421)
- duplicate claim (205)

## Plan mix

- EPO: 3762
- HMO: 3748
- PPO: 3624
- HDHP: 3526

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3762 | 13.7% | 53.4% |
| HMO | 3748 | 13.7% | 56.0% |
| PPO | 3624 | 13.6% | 55.5% |
| HDHP | 3526 | 13.5% | 58.6% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 3133 | 22.4% | 16.2% |
| HMO | 3233 | 22.9% | 15.6% |
| EPO | 3245 | 23.2% | 15.3% |
| HDHP | 3049 | 22.3% | 14.5% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $5,354,329.45 | 14.6% |
| Network discount | $7,116,640.47 | 19.4% |
| Member share | $3,735,928.40 | 10.2% |
| Plan paid | $20,530,286.32 | 55.9% |
| Total billed | $36,737,184.64 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 3624 | $148.94 | $2,602.31 | $32,519.01 |
| HMO | 3748 | $148.79 | $2,645.80 | $32,473.18 |
| HDHP | 3526 | $153.54 | $2,704.91 | $32,219.03 |
| EPO | 3762 | $147.01 | $2,580.48 | $32,119.75 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 14660 claims: chi2 = 0.129, df = 3, p = 0.9881. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 14660 claims: chi2 = 9.303, df = 5, p = 0.0976. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1999 members with claims: mean 7.334, variance 7.578, variance-to-mean ratio 1.033. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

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
| EPO | 3762 | 13.7% | 1,622,848.66 | 17.8% |
| PPO | 3624 | 13.6% | 1,334,995.42 | 14.6% |
| HMO | 3748 | 13.7% | 1,310,790.28 | 14.1% |
| HDHP | 3526 | 13.5% | 1,085,695.09 | 11.8% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 865 | 43.2% | 2,568,359.67 |
| clinical review | 466 | 23.3% | 1,129,121.89 |
| network / coverage | 464 | 23.2% | 1,227,759.03 |
| billing error | 205 | 10.2% | 429,088.86 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 11255 | 11255 | 84.9% | 77.5% |
| adjusted | 1405 | 1405 | 84.7% | 78.0% |
| denied | 2000 | 1796 | 0.0% | 77.1% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 binomial standard errors from the rate across all claims with valid service dates. Cells under 20 claims contribute to that overall rate but are not screened. The screen treats claims as independent and does not adjust for testing many cells. Flags are prompts to investigate, not findings. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 444 | $1,289,521 | 24.1% | $2,904 |
| timely filing exceeded | 421 | $1,278,839 | 23.9% | $3,038 |
| out-of-network provider | 464 | $1,227,759 | 22.9% | $2,646 |
| not medically necessary | 466 | $1,129,122 | 21.1% | $2,423 |
| duplicate claim | 205 | $429,089 | 8.0% | $2,093 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 416 (441 later claims)
- Later claims denied as duplicate: 205
- Later claims still paid: 220 ($419,545 to review)
- Claims denied as duplicate with no matching original: 0
- Duplicate denials where no claim on that member/procedure/date has any paid amount: 26 claims in 25 groups ($33,837 billed)

The last line includes single-claim groups counted above, so do not add them. It is a prompt to check the denial, not evidence it was wrong: an original could sit outside this store. Billed is not an amount owed.

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 8 | 0.4% | $17,551 | 0.1% |
| 2 claims | 42 | 2.1% | $154,753 | 0.8% |
| 3 claims | 80 | 4.0% | $300,232 | 1.5% |
| 4+ claims | 1869 | 93.5% | $20,057,751 | 97.7% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 4243 | 28.9% | $164,182 | 0.8% | 13.6% |
| $100-$999 | 6827 | 46.6% | $1,245,197 | 6.1% | 13.5% |
| $1,000-$9,999 | 2385 | 16.3% | $2,418,912 | 11.8% | 13.8% |
| $10,000+ | 1205 | 8.2% | $16,701,995 | 81.3% | 14.6% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 14,660 | 14,660 | yes |
| claims: plan mix | 14,660 | 14,660 | yes |
| claims: plan performance | 14,660 | 14,660 | yes |
| claims: age bands | 14,660 | 14,660 | yes |
| claims: cost per member | 14,660 | 14,660 | yes |
| billed $: monthly view | 36,737,184.64 | 36,737,184.64 | yes |
| allowed $: monthly view | 28,024,512.53 | 28,024,512.53 | yes |
| paid $: monthly view | 20,530,286.32 | 20,530,286.32 | yes |
| paid $: age bands | 20,530,286.32 | 20,530,286.32 | yes |
| billed $: waterfall components | 36,737,184.64 | 36,737,184.64 | yes |
| paid $: waterfall | 20,530,286.32 | 20,530,286.32 | yes |
| denied claims: monthly view | 2,000 | 2,000 | yes |
| denied claims: reasons | 2,000 | 2,000 | yes |
| denial follow-up: matchable denials | 2,000 | 2,000 | yes |
| denial follow-up: 30-day eligible denials | 1,805 | 1,805 | yes |
| denial follow-up: matches within 30 days | 236 | 236 | yes |
| claims by status: adjusted | 1,405 | 1,405 | yes |
| claims by status: denied | 2,000 | 2,000 | yes |
| claims by status: paid | 11,255 | 11,255 | yes |
| paid $ by status: adjusted | 2,219,201.36 | 2,219,201.36 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 18,311,084.96 | 18,311,084.96 | yes |
| duplicate denials with nothing paid on the service key | 26 | 26 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 9523 |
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
| HDHP | 471 | 3526 | 7.49 | $11,459 |
| HMO | 509 | 3748 | 7.36 | $10,225 |
| PPO | 504 | 3624 | 7.19 | $10,063 |
| EPO | 515 | 3762 | 7.30 | $9,431 |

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
| not medically necessary | 424 | 42 | 45 | 10.61% |
| out-of-network provider | 423 | 41 | 61 | 14.42% |
| missing prior authorization | 407 | 37 | 59 | 14.50% |
| timely filing exceeded | 377 | 44 | 44 | 11.67% |
| duplicate claim | 174 | 31 | 27 | 15.52% |
| All reasons | 1,805 | 195 | 236 | 13.07% |

The 236 matched denials point to 230 distinct nearest paid member/procedure/date keys. 6 of those keys match more than one denial, covering 12 denials. A key is a grouping of service records, not a claim link or a count of visits.

19 matched denials had more than one distinct candidate paid date within 30 days. The nearest date is used for timing; that choice does not identify which paid claim, if any, relates to the denial.

### Cumulative matches on the same eligible denials

All rows use the same 30-day eligible cohort. The shorter windows do not add recent denials. A match at day 7 also counts at day 14 and day 30, so do not add the rows.

| Days after denied service | Eligible denials | Denials with later paid match | Share of eligible |
| ---: | ---: | ---: | ---: |
| 7 | 1,805 | 69 | 3.82% |
| 14 | 1,805 | 127 | 7.04% |
| 30 | 1,805 | 236 | 13.07% |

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
| 2026-10 | 708 | 0 | 109 | 15.40% |
| 2026-11 | 474 | 83 | 45 | 9.49% |
| 2026-12 | 0 | 112 | 0 | n/a |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 70450 | 1282 | $842,957 | $650,777 | 77.2% |
| 27447 | 1029 | $25,562,054 | $19,747,476 | 77.2% |
| 99213 | 1294 | $155,333 | $120,003 | 77.2% |
| 97110 | 1246 | $149,839 | $116,274 | 77.6% |
| 99214 | 1260 | $211,721 | $164,324 | 77.6% |
| 43239 | 1328 | $2,760,369 | $2,145,253 | 77.7% |

## Paid-amount concentration

Share of total paid (14660 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 147 | 17.2% |
| top 5% | 733 | 65.5% |
| top 10% | 1466 | 85.2% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 466 | 43239 (13%), 99285 (12%), 99214 (11%) |
| out-of-network provider | 464 | 93000 (12%), 99285 (11%), 80053 (11%) |
| missing prior authorization | 444 | 70450 (11%), 85025 (11%), 99213 (11%) |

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
| 27447 | 1205 | $24,894 | $16,701,995 | 14.6% |
| 43239 | 1553 | $2,075 | $1,813,342 | 14.5% |
| 99285 | 1528 | $1,052 | $920,551 | 13.6% |
| 70450 | 1467 | $655 | $553,828 | 12.6% |
| 99214 | 1463 | $168 | $139,691 | 13.9% |

## Member utilization

1949 of 1999 synthetic members have 3+ claims and account for 99.2% of paid dollars.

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
| EPO | 517 | missing prior authorization | 123 |
| HDHP | 477 | out-of-network provider | 112 |
| HMO | 515 | not medically necessary | 124 |
| PPO | 491 | not medically necessary | 120 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3762 | 13.7% | 12.7% to 14.9% | no |
| HMO | 3748 | 13.7% | 12.7% to 14.9% | no |
| PPO | 3624 | 13.6% | 12.5% to 14.7% | no |
| HDHP | 3526 | 13.5% | 12.4% to 14.7% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $246 | $1,508 | $1,501 | $1,645 | $1,371 | $1,587 |
| HDHP | $325 | $1,846 | $1,675 | $1,850 | $1,735 | $1,922 |
| HMO | $272 | $1,731 | $1,733 | $1,585 | $1,735 | $1,498 |
| PPO | $252 | $1,420 | $1,741 | $1,385 | $1,776 | $1,770 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.6%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1567 | 13.5% | 11.9% to 15.3% | no |
| 43239 | 1553 | 14.5% | 12.8% to 16.3% | no |
| 99285 | 1528 | 13.6% | 12.0% to 15.4% | no |
| 99213 | 1493 | 13.3% | 11.7% to 15.2% | no |
| 85025 | 1476 | 13.8% | 12.2% to 15.7% | no |
| 80053 | 1469 | 13.3% | 11.6% to 15.1% | no |
| 70450 | 1467 | 12.6% | 11.0% to 14.4% | no |
| 99214 | 1463 | 13.9% | 12.2% to 15.7% | no |
| 97110 | 1439 | 13.4% | 11.8% to 15.3% | no |
| 27447 | 1205 | 14.6% | 12.7% to 16.7% | no |

## Denial-reason mix by procedure

Among 2000 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 30.093, df = 36, p = 0.7449, Cramer's V = 0.0613. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1328 | 22.3% | 15.5% | $1,615 |
| 27447 | 1029 | 22.8% | 15.4% | $19,191 |
| 93000 | 1355 | 22.3% | 15.4% | $78 |
| 99213 | 1294 | 22.8% | 15.3% | $93 |
| 99285 | 1320 | 22.3% | 15.2% | $823 |
| 97110 | 1246 | 22.4% | 15.0% | $93 |
| 85025 | 1272 | 22.2% | 15.0% | $41 |
| 99214 | 1260 | 22.4% | 15.0% | $130 |
| 80053 | 1274 | 22.1% | 15.0% | $62 |
| 70450 | 1282 | 22.8% | 14.9% | $508 |

## Member denial experience

Members with 3+ claims (1949). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 703 | 36.1% |
| 1 denial | 726 | 37.2% |
| 2+ denials | 520 | 26.7% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2641 | 339 | 12.8% | out-of-network provider |
| 18-29 | 2278 | 295 | 13.0% | missing prior authorization |
| 30-44 | 2394 | 315 | 13.2% | out-of-network provider |
| 45-59 | 2388 | 338 | 14.1% | out-of-network provider |
| 60-74 | 2518 | 339 | 13.5% | not medically necessary |
| 75+ | 2441 | 374 | 15.3% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +496.6% | +470.8% | +1.34 pp |
| 2026-10 | +25.3% | +19.3% | +1.41 pp |
| 2026-11 | -14.3% | -3.6% | -1.20 pp |

## Potential duplicate services

416 groups share a member, procedure and service date (review queue, not a quality failure).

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

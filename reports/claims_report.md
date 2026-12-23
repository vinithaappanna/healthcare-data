# Healthcare Data - claims pipeline report

Generated 2026-12-23 01:27 UTC. All data is synthetic - no real member, patient or plan information.

**14480 claims** in store. Billed $36,277,736, paid $20,267,824, denied 1985 overall.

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
| 2026-09 | 3848 | $9,234,341 | $7,101,056 | $5,372,354 | 13.2% |
| 2026-10 | 4765 | $11,665,583 | $8,844,092 | $6,311,865 | 14.7% |
| 2026-11 | 4073 | $10,752,142 | $8,210,328 | $6,038,857 | 13.6% |
| 2026-12 | 794 | $2,060,349 | $1,532,875 | $1,025,202 | 13.9% |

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
| 2026-09 | 3848 | 26.6% | 30 / 30 |
| 2026-10 (largest) | 4765 | 32.9% | 31 / 31 |
| 2026-11 | 4073 | 28.1% | 30 / 30 |
| 2026-12 | 794 | 5.5% | 22 / 31 |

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
| 2026-09 | generated | 2250 | 59.2% | 12.8% |
| 2026-09 | regenerated | 1553 | 40.8% | 11.5% |
| 2026-10 | generated | 3160 | 66.8% | 15.2% |
| 2026-10 | regenerated | 1571 | 33.2% | 12.0% |
| 2026-11 | generated | 3032 | 74.8% | 14.0% |
| 2026-11 | regenerated | 1022 | 25.2% | 10.6% |
| 2026-12 | generated | 794 | 100.0% | 13.9% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2560 | $2,552 | $3,732,573 | 13.3% |
| Z00.00 | General adult medical exam | 1956 | $3,125 | $3,459,264 | 14.2% |
| M54.5 | Low back pain | 2559 | $2,332 | $3,454,995 | 13.3% |
| J06.9 | Acute upper respiratory infection | 2497 | $2,451 | $3,373,810 | 14.2% |
| E11.9 | Type 2 diabetes without complications | 2431 | $2,373 | $3,200,206 | 13.2% |
| R51 | Headache | 2477 | $2,331 | $3,046,976 | 14.1% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| I10 | 2560 | 13.3% | 12.0% to 14.6% | no |
| M54.5 | 2559 | 13.3% | 12.1% to 14.7% | no |
| J06.9 | 2497 | 14.2% | 12.9% to 15.6% | no |
| R51 | 2477 | 14.1% | 12.8% to 15.6% | no |
| E11.9 | 2431 | 13.2% | 12.0% to 14.6% | no |
| Z00.00 | 1956 | 14.2% | 12.7% to 15.8% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 284 | 12.7% | $16,465 |
| R51 | 43239 | 283 | 15.9% | $331,618 |
| R51 | 80053 | 278 | 11.5% | $13,085 |
| M54.5 | 93000 | 277 | 12.3% | $16,023 |
| R51 | 93000 | 275 | 13.5% | $15,590 |
| I10 | 93000 | 274 | 15.0% | $15,582 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 11105 | 76.7% | $27,579,352 | $18,064,590 |
| adjusted | 1390 | 9.6% | $3,401,393 | $2,203,235 |
| denied | 1985 | 13.7% | $5,296,991 | $0 |

## Leading denial reason by month

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 510 | missing prior authorization | 26.1% |
| 2026-10 | 701 | missing prior authorization | 24.5% |
| 2026-11 | 552 | timely filing exceeded | 23.9% |
| 2026-12 | 110 | not medically necessary | 28.2% |

## Denial reasons

- not medically necessary (462)
- out-of-network provider (461)
- missing prior authorization (438)
- timely filing exceeded (420)
- duplicate claim (204)

## Plan mix

- EPO: 3711
- HMO: 3706
- PPO: 3589
- HDHP: 3474

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3711 | 13.9% | 53.4% |
| HMO | 3706 | 13.8% | 55.9% |
| PPO | 3589 | 13.6% | 55.5% |
| HDHP | 3474 | 13.6% | 58.5% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 3102 | 22.3% | 16.2% |
| HMO | 3193 | 22.9% | 15.5% |
| EPO | 3197 | 23.2% | 15.3% |
| HDHP | 3003 | 22.4% | 14.5% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $5,296,991.11 | 14.6% |
| Network discount | $7,027,779.88 | 19.4% |
| Member share | $3,685,140.92 | 10.2% |
| Plan paid | $20,267,824.30 | 55.9% |
| Total billed | $36,277,736.21 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 3589 | $149.13 | $2,604.71 | $32,536.08 |
| HMO | 3706 | $148.86 | $2,654.80 | $32,513.43 |
| HDHP | 3474 | $152.88 | $2,705.24 | $32,197.79 |
| EPO | 3711 | $146.98 | $2,572.70 | $31,889.33 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 14480 claims: chi2 = 0.245, df = 3, p = 0.97. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 14480 claims: chi2 = 9.265, df = 5, p = 0.0989. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1998 members with claims: mean 7.247, variance 7.483, variance-to-mean ratio 1.033. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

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
| EPO | 3711 | 13.9% | 1,587,959.78 | 17.9% |
| PPO | 3589 | 13.6% | 1,333,634.19 | 14.7% |
| HMO | 3706 | 13.8% | 1,308,563.19 | 14.2% |
| HDHP | 3474 | 13.6% | 1,066,833.95 | 11.7% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 858 | 43.2% | 2,564,856.00 |
| clinical review | 462 | 23.3% | 1,112,010.68 |
| network / coverage | 461 | 23.2% | 1,192,824.97 |
| billing error | 204 | 10.3% | 427,299.46 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 11105 | 11105 | 84.9% | 77.5% |
| adjusted | 1390 | 1390 | 84.7% | 78.0% |
| denied | 1985 | 1782 | 0.0% | 77.1% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 binomial standard errors from the rate across all claims with valid service dates. Cells under 20 claims contribute to that overall rate but are not screened. The screen treats claims as independent and does not adjust for testing many cells. Flags are prompts to investigate, not findings. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 438 | $1,286,902 | 24.3% | $2,938 |
| timely filing exceeded | 420 | $1,277,954 | 24.1% | $3,043 |
| out-of-network provider | 461 | $1,192,825 | 22.5% | $2,587 |
| not medically necessary | 462 | $1,112,011 | 21.0% | $2,407 |
| duplicate claim | 204 | $427,299 | 8.1% | $2,095 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 413 (438 later claims)
- Later claims denied as duplicate: 204
- Later claims still paid: 218 ($419,374 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 7 | 0.4% | $17,512 | 0.1% |
| 2 claims | 44 | 2.2% | $155,638 | 0.8% |
| 3 claims | 94 | 4.7% | $333,030 | 1.6% |
| 4+ claims | 1853 | 92.7% | $19,761,645 | 97.5% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 4196 | 29.0% | $162,224 | 0.8% | 13.6% |
| $100-$999 | 6738 | 46.5% | $1,230,297 | 6.1% | 13.6% |
| $1,000-$9,999 | 2355 | 16.3% | $2,383,532 | 11.8% | 13.8% |
| $10,000+ | 1191 | 8.2% | $16,491,771 | 81.4% | 14.6% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 14,480 | 14,480 | yes |
| claims: plan mix | 14,480 | 14,480 | yes |
| claims: plan performance | 14,480 | 14,480 | yes |
| claims: age bands | 14,480 | 14,480 | yes |
| claims: cost per member | 14,480 | 14,480 | yes |
| billed $: monthly view | 36,277,736.21 | 36,277,736.21 | yes |
| allowed $: monthly view | 27,666,131.81 | 27,666,131.81 | yes |
| paid $: monthly view | 20,267,824.3 | 20,267,824.3 | yes |
| paid $: age bands | 20,267,824.3 | 20,267,824.3 | yes |
| billed $: waterfall components | 36,277,736.21 | 36,277,736.21 | yes |
| paid $: waterfall | 20,267,824.3 | 20,267,824.3 | yes |
| denied claims: monthly view | 1,985 | 1,985 | yes |
| denied claims: reasons | 1,985 | 1,985 | yes |
| denial follow-up: matchable denials | 1,985 | 1,985 | yes |
| denial follow-up: 30-day eligible denials | 1,777 | 1,777 | yes |
| denial follow-up: matches within 30 days | 230 | 230 | yes |
| claims by status: adjusted | 1,390 | 1,390 | yes |
| claims by status: denied | 1,985 | 1,985 | yes |
| claims by status: paid | 11,105 | 11,105 | yes |
| paid $ by status: adjusted | 2,203,234.57 | 2,203,234.57 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 18,064,589.73 | 18,064,589.73 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 9343 |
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
| HDHP | 470 | 3474 | 7.39 | $11,325 |
| HMO | 509 | 3706 | 7.28 | $10,140 |
| PPO | 504 | 3589 | 7.12 | $10,009 |
| EPO | 515 | 3711 | 7.21 | $9,203 |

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
| out-of-network provider | 417 | 44 | 58 | 13.91% |
| missing prior authorization | 399 | 39 | 59 | 14.79% |
| timely filing exceeded | 373 | 47 | 43 | 11.53% |
| duplicate claim | 171 | 33 | 25 | 14.62% |
| All reasons | 1,777 | 208 | 230 | 12.94% |

### Cumulative matches on the same eligible denials

All rows use the same 30-day eligible cohort. The shorter windows do not add recent denials. A match at day 7 also counts at day 14 and day 30, so do not add the rows.

| Days after denied service | Eligible denials | Denials with later paid match | Share of eligible |
| ---: | ---: | ---: | ---: |
| 7 | 1,777 | 68 | 3.83% |
| 14 | 1,777 | 124 | 6.98% |
| 30 | 1,777 | 230 | 12.94% |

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
| 2026-10 | 701 | 0 | 104 | 14.84% |
| 2026-11 | 454 | 98 | 44 | 9.69% |
| 2026-12 | 0 | 110 | 0 | n/a |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 1017 | $25,240,119 | $19,494,951 | 77.2% |
| 99213 | 1282 | $153,767 | $118,789 | 77.2% |
| 70450 | 1264 | $832,011 | $643,036 | 77.3% |
| 97110 | 1234 | $148,515 | $115,252 | 77.6% |
| 99214 | 1235 | $207,649 | $161,201 | 77.6% |
| 43239 | 1308 | $2,716,302 | $2,111,211 | 77.7% |

## Paid-amount concentration

Share of total paid (14480 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 145 | 17.2% |
| top 5% | 724 | 65.5% |
| top 10% | 1448 | 85.2% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 462 | 43239 (13%), 99285 (12%), 99213 (11%) |
| out-of-network provider | 461 | 93000 (12%), 99285 (11%), 80053 (11%) |
| missing prior authorization | 438 | 70450 (12%), 85025 (11%), 99213 (11%) |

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
| 27447 | 1191 | $24,873 | $16,491,771 | 14.6% |
| 43239 | 1531 | $2,073 | $1,784,020 | 14.6% |
| 99285 | 1514 | $1,052 | $911,514 | 13.7% |
| 70450 | 1449 | $656 | $547,173 | 12.8% |
| 99214 | 1435 | $168 | $137,053 | 13.9% |

## Member utilization

1947 of 1998 synthetic members have 3+ claims and account for 99.2% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1583 | 18 | $50,008 |
| MBR-0220 | 18 | $27,042 |
| MBR-0784 | 17 | $47,846 |
| MBR-1200 | 17 | $20,954 |
| MBR-0187 | 16 | $40,814 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 514 | not medically necessary | 122 |
| HDHP | 471 | out-of-network provider | 110 |
| HMO | 513 | not medically necessary | 124 |
| PPO | 487 | not medically necessary | 118 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3711 | 13.9% | 12.8% to 15.0% | no |
| HMO | 3706 | 13.8% | 12.8% to 15.0% | no |
| PPO | 3589 | 13.6% | 12.5% to 14.7% | no |
| HDHP | 3474 | 13.6% | 12.5% to 14.7% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $242 | $1,489 | $1,465 | $1,650 | $1,348 | $1,579 |
| HDHP | $326 | $1,868 | $1,707 | $1,802 | $1,728 | $1,933 |
| HMO | $272 | $1,747 | $1,761 | $1,590 | $1,712 | $1,496 |
| PPO | $253 | $1,429 | $1,755 | $1,367 | $1,799 | $1,777 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.7%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1546 | 13.7% | 12.1% to 15.5% | no |
| 43239 | 1531 | 14.6% | 12.9% to 16.4% | no |
| 99285 | 1514 | 13.7% | 12.0% to 15.5% | no |
| 99213 | 1478 | 13.3% | 11.6% to 15.1% | no |
| 85025 | 1459 | 13.9% | 12.2% to 15.8% | no |
| 80053 | 1452 | 13.4% | 11.7% to 15.2% | no |
| 70450 | 1449 | 12.8% | 11.2% to 14.6% | no |
| 99214 | 1435 | 13.9% | 12.2% to 15.8% | no |
| 97110 | 1425 | 13.4% | 11.7% to 15.3% | no |
| 27447 | 1191 | 14.6% | 12.7% to 16.7% | no |

## Denial-reason mix by procedure

Among 1985 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 29.992, df = 36, p = 0.7492, Cramer's V = 0.0615. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1308 | 22.3% | 15.5% | $1,614 |
| 27447 | 1017 | 22.8% | 15.4% | $19,169 |
| 93000 | 1334 | 22.3% | 15.4% | $78 |
| 99213 | 1282 | 22.8% | 15.2% | $93 |
| 99285 | 1307 | 22.2% | 15.2% | $823 |
| 97110 | 1234 | 22.4% | 15.0% | $93 |
| 85025 | 1256 | 22.1% | 15.0% | $41 |
| 80053 | 1258 | 22.1% | 15.0% | $62 |
| 99214 | 1235 | 22.4% | 15.0% | $131 |
| 70450 | 1264 | 22.7% | 14.9% | $509 |

## Member denial experience

Members with 3+ claims (1947). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 710 | 36.5% |
| 1 denial | 719 | 36.9% |
| 2+ denials | 518 | 26.6% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2607 | 337 | 12.9% | out-of-network provider |
| 18-29 | 2249 | 292 | 13.0% | missing prior authorization |
| 30-44 | 2355 | 313 | 13.3% | out-of-network provider |
| 45-59 | 2360 | 334 | 14.1% | out-of-network provider |
| 60-74 | 2492 | 336 | 13.5% | not medically necessary |
| 75+ | 2417 | 373 | 15.4% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +495.7% | +470.8% | +1.33 pp |
| 2026-10 | +23.8% | +17.5% | +1.46 pp |
| 2026-11 | -14.5% | -4.3% | -1.16 pp |

## Potential duplicate services

413 groups share a member, procedure and service date (review queue, not a quality failure).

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

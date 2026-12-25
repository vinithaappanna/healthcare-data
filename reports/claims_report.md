# Healthcare Data - claims pipeline report

Generated 2026-12-25 23:36 UTC. All data is synthetic - no real member, patient or plan information.

**15320 claims** in store. Billed $38,544,538, paid $21,502,868, denied 2099 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table). 2026-12 is month to date (latest stored service date: 2026-12-25). Do not compare that total with a full month.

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
| 2026-09 | 3896 | $9,384,488 | $7,219,982 | $5,430,143 | 13.3% |
| 2026-10 | 5033 | $12,337,465 | $9,367,582 | $6,705,069 | 14.7% |
| 2026-11 | 4353 | $11,448,266 | $8,734,565 | $6,387,611 | 13.6% |
| 2026-12 | 1038 | $2,808,997 | $2,089,568 | $1,460,499 | 13.6% |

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
| 2026-08 | 646 | 4.2% | 29 / 31 |
| 2026-09 | 3896 | 25.4% | 30 / 30 |
| 2026-10 (largest) | 5033 | 32.9% | 31 / 31 |
| 2026-11 | 4353 | 28.4% | 30 / 30 |
| 2026-12 | 1038 | 6.8% | 25 / 31 |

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
| 2026-09 | generated | 2298 | 59.7% | 12.8% |
| 2026-09 | regenerated | 1553 | 40.3% | 11.5% |
| 2026-10 | generated | 3428 | 68.6% | 15.0% |
| 2026-10 | regenerated | 1571 | 31.4% | 12.0% |
| 2026-11 | generated | 3312 | 76.4% | 14.0% |
| 2026-11 | regenerated | 1022 | 23.6% | 10.6% |
| 2026-12 | generated | 1038 | 100.0% | 13.6% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2710 | $2,570 | $3,997,645 | 13.1% |
| M54.5 | Low back pain | 2705 | $2,380 | $3,730,541 | 13.5% |
| Z00.00 | General adult medical exam | 2072 | $3,103 | $3,614,741 | 14.3% |
| J06.9 | Acute upper respiratory infection | 2657 | $2,427 | $3,582,399 | 14.2% |
| E11.9 | Type 2 diabetes without complications | 2566 | $2,405 | $3,406,722 | 13.3% |
| R51 | Headache | 2610 | $2,333 | $3,170,820 | 14.0% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| I10 | 2710 | 13.1% | 11.8% to 14.4% | no |
| M54.5 | 2705 | 13.5% | 12.3% to 14.8% | no |
| J06.9 | 2657 | 14.2% | 12.9% to 15.6% | no |
| R51 | 2610 | 14.0% | 12.7% to 15.4% | no |
| E11.9 | 2566 | 13.3% | 12.1% to 14.7% | no |
| Z00.00 | 2072 | 14.3% | 12.8% to 15.9% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 306 | 12.4% | $17,657 |
| R51 | 43239 | 301 | 15.3% | $355,463 |
| M54.5 | 80053 | 291 | 14.1% | $12,745 |
| R51 | 80053 | 290 | 11.7% | $13,716 |
| M54.5 | 85025 | 289 | 13.8% | $8,758 |
| I10 | 70450 | 288 | 12.5% | $110,052 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 11752 | 76.7% | $29,157,948 | $19,106,381 |
| adjusted | 1469 | 9.6% | $3,685,248 | $2,396,486 |
| denied | 2099 | 13.7% | $5,701,342 | $0 |

## Leading denial reason by month

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 517 | missing prior authorization | 26.1% |
| 2026-10 | 738 | missing prior authorization | 24.5% |
| 2026-11 | 591 | out-of-network provider | 23.9% |
| 2026-12 | 141 | not medically necessary | 27.7% |

## Denial reasons

- not medically necessary (494)
- out-of-network provider (485)
- missing prior authorization (468)
- timely filing exceeded (435)
- duplicate claim (217)

## Plan mix

- HMO: 3925
- EPO: 3924
- PPO: 3772
- HDHP: 3699

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| HMO | 3925 | 13.9% | 55.5% |
| EPO | 3924 | 13.7% | 53.8% |
| PPO | 3772 | 13.7% | 55.5% |
| HDHP | 3699 | 13.6% | 58.3% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 3257 | 22.4% | 16.2% |
| HMO | 3379 | 22.8% | 15.6% |
| EPO | 3388 | 23.0% | 15.2% |
| HDHP | 3197 | 22.3% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $5,701,341.53 | 14.8% |
| Network discount | $7,434,417.64 | 19.3% |
| Member share | $3,905,910.70 | 10.1% |
| Plan paid | $21,502,867.74 | 55.8% |
| Total billed | $38,544,537.61 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 3772 | $148.88 | $2,566.69 | $32,554.57 |
| HMO | 3925 | $148.93 | $2,668.04 | $32,413.09 |
| HDHP | 3699 | $152.88 | $2,736.02 | $32,291.47 |
| EPO | 3924 | $148.03 | $2,596.65 | $32,074.49 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 15320 claims: chi2 = 0.212, df = 3, p = 0.9757. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 15320 claims: chi2 = 9.456, df = 5, p = 0.0922. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1999 members with claims: mean 7.664, variance 7.935, variance-to-mean ratio 1.035. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.37 | 1.53x |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.37 | 1.52x |
| CLM-61118-B03-000014 | 85025 | 79.58 | 52.37 | 1.52x |
| CLM-61121-B09-000026 | 85025 | 79.64 | 52.37 | 1.52x |
| CLM-61124-B07-000025 | 85025 | 79.43 | 52.37 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 3924 | 13.7% | 1,688,188.73 | 17.6% |
| HMO | 3925 | 13.9% | 1,460,007.63 | 14.8% |
| PPO | 3772 | 13.7% | 1,372,203.21 | 14.7% |
| HDHP | 3699 | 13.6% | 1,180,941.96 | 12.2% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 903 | 43.0% | 2,647,659.83 |
| clinical review | 494 | 23.5% | 1,221,960.54 |
| network / coverage | 485 | 23.1% | 1,331,976.53 |
| billing error | 217 | 10.3% | 499,744.63 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 11752 | 11752 | 84.9% | 77.5% |
| adjusted | 1469 | 1469 | 84.8% | 78.1% |
| denied | 2099 | 1883 | 0.0% | 77.1% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 binomial standard errors from the rate across all claims with valid service dates. Cells under 20 claims contribute to that overall rate but are not screened. The screen treats claims as independent and does not adjust for testing many cells. Flags are prompts to investigate, not findings. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 468 | $1,363,873 | 23.9% | $2,914 |
| out-of-network provider | 485 | $1,331,977 | 23.4% | $2,746 |
| timely filing exceeded | 435 | $1,283,787 | 22.5% | $2,951 |
| not medically necessary | 494 | $1,221,961 | 21.4% | $2,474 |
| duplicate claim | 217 | $499,745 | 8.8% | $2,303 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 436 (462 later claims)
- Later claims denied as duplicate: 217
- Later claims still paid: 229 ($422,624 to review)
- Claims denied as duplicate with no matching original: 0
- Duplicate denials where no claim on that member/procedure/date has any paid amount: 28 claims in 27 groups ($57,751 billed)

The last line includes single-claim groups counted above, so do not add them. It is a prompt to check the denial, not evidence it was wrong: an original could sit outside this store. Billed is not an amount owed.

What else is on those service keys (one row per group):

| Other claims in the group | Groups |
| --- | ---: |
| out-of-network provider | 9 |
| timely filing exceeded | 8 |
| missing prior authorization | 6 |
| not medically necessary | 4 |

An earlier denial for another reason may explain a repeat being marked duplicate. These claims are not linked, and claim order here does not show which came first.

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 6 | 0.3% | $15,774 | 0.1% |
| 2 claims | 34 | 1.7% | $123,251 | 0.6% |
| 3 claims | 62 | 3.1% | $230,932 | 1.1% |
| 4+ claims | 1897 | 94.9% | $21,132,910 | 98.3% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 4432 | 28.9% | $171,383 | 0.8% | 13.6% |
| $100-$999 | 7136 | 46.6% | $1,302,230 | 6.1% | 13.5% |
| $1,000-$9,999 | 2486 | 16.2% | $2,519,681 | 11.7% | 13.8% |
| $10,000+ | 1266 | 8.3% | $17,509,574 | 81.4% | 14.8% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 15,320 | 15,320 | yes |
| claims: plan mix | 15,320 | 15,320 | yes |
| claims: plan performance | 15,320 | 15,320 | yes |
| claims: age bands | 15,320 | 15,320 | yes |
| claims: cost per member | 15,320 | 15,320 | yes |
| billed $: monthly view | 38,544,537.61 | 38,544,537.61 | yes |
| allowed $: monthly view | 29,389,478.94 | 29,389,478.94 | yes |
| paid $: monthly view | 21,502,867.74 | 21,502,867.74 | yes |
| paid $: age bands | 21,502,867.74 | 21,502,867.74 | yes |
| billed $: waterfall components | 38,544,537.61 | 38,544,537.61 | yes |
| paid $: waterfall | 21,502,867.74 | 21,502,867.74 | yes |
| denied claims: monthly view | 2,099 | 2,099 | yes |
| denied claims: reasons | 2,099 | 2,099 | yes |
| denial follow-up: matchable denials | 2,099 | 2,099 | yes |
| denial follow-up: 30-day eligible denials | 1,893 | 1,893 | yes |
| denial follow-up: matches within 30 days | 252 | 252 | yes |
| claims by status: adjusted | 1,469 | 1,469 | yes |
| claims by status: denied | 2,099 | 2,099 | yes |
| claims by status: paid | 11,752 | 11,752 | yes |
| paid $ by status: adjusted | 2,396,486.5 | 2,396,486.5 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 19,106,381.24 | 19,106,381.24 | yes |
| denial follow-up: EPO eligible denials | 485 | 485 | yes |
| denial follow-up: EPO matches within 30 days | 77 | 77 | yes |
| denial follow-up: HDHP eligible denials | 455 | 455 | yes |
| denial follow-up: HDHP matches within 30 days | 56 | 56 | yes |
| denial follow-up: HMO eligible denials | 482 | 482 | yes |
| denial follow-up: HMO matches within 30 days | 57 | 57 | yes |
| denial follow-up: PPO eligible denials | 471 | 471 | yes |
| denial follow-up: PPO matches within 30 days | 62 | 62 | yes |
| duplicate denials with nothing paid on the service key | 28 | 28 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 10183 |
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
| HDHP | 471 | 3699 | 7.85 | $12,009 |
| HMO | 509 | 3925 | 7.71 | $10,768 |
| PPO | 504 | 3772 | 7.48 | $10,302 |
| EPO | 515 | 3924 | 7.62 | $10,045 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-1168 | 7 | 5 | 71.4% |
| MBR-0800 | 10 | 5 | 50.0% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-0150 | 12 | 5 | 41.7% |
| MBR-0296 | 12 | 5 | 41.7% |

## Later paid services after a denial: 30-day view

Latest stored service date: 2026-12-25. The table excludes denials less than 30 calendar days before that date. A match is a paid claim for the same member and procedure on a strictly later service date within 30 days.

Claims are not linked; an observed match could be a new visit, not a resubmission or recovery. The cutoff does not establish coverage or enrollment. Synthetic data only.

| Denial reason | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible |
| --- | ---: | ---: | ---: | ---: |
| not medically necessary | 447 | 47 | 46 | 10.29% |
| out-of-network provider | 445 | 40 | 66 | 14.83% |
| missing prior authorization | 422 | 46 | 62 | 14.69% |
| timely filing exceeded | 391 | 44 | 49 | 12.53% |
| duplicate claim | 188 | 29 | 29 | 15.43% |
| All reasons | 1,893 | 206 | 252 | 13.31% |

The 252 matched denials point to 246 distinct nearest paid member/procedure/date keys. 6 of those keys match more than one denial, covering 12 denials. A key is a grouping of service records, not a claim link or a count of visits.

20 matched denials had more than one distinct candidate paid date within 30 days. The nearest date is used for timing; that choice does not identify which paid claim, if any, relates to the denial.

### By plan of the denied claim

Same eligible denials, split by the plan on the denied claim. The later match may carry a different plan. Reason and month mix can differ between plans, so do not read a gap as a plan effect. The 95% Wilson interval treats denials as independent, but members can have several, so it is likely narrower than it should be. Overlapping intervals do not show that plans are the same.

| Plan | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible | 95% interval |
| --- | ---: | ---: | ---: | ---: | ---: |
| EPO | 485 | 51 | 77 | 15.88% | 12.9% to 19.4% |
| HDHP | 455 | 47 | 56 | 12.31% | 9.6% to 15.7% |
| HMO | 482 | 64 | 57 | 11.83% | 9.2% to 15.0% |
| PPO | 471 | 44 | 62 | 13.16% | 10.4% to 16.5% |

### Cumulative matches on the same eligible denials

All rows use the same 30-day eligible cohort. The shorter windows do not add recent denials. A match at day 7 also counts at day 14 and day 30, so do not add the rows.

| Days after denied service | Eligible denials | Denials with later paid match | Share of eligible |
| ---: | ---: | ---: | ---: |
| 7 | 1,893 | 74 | 3.91% |
| 14 | 1,893 | 135 | 7.13% |
| 30 | 1,893 | 252 | 13.31% |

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
| 2026-09 | 517 | 0 | 81 | 15.67% |
| 2026-10 | 738 | 0 | 115 | 15.58% |
| 2026-11 | 526 | 65 | 50 | 9.51% |
| 2026-12 | 0 | 141 | 0 | n/a |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 70450 | 1349 | $885,380 | $683,510 | 77.2% |
| 99213 | 1348 | $161,881 | $125,069 | 77.3% |
| 27447 | 1078 | $26,771,187 | $20,696,924 | 77.3% |
| 99214 | 1318 | $221,715 | $171,924 | 77.5% |
| 97110 | 1300 | $156,466 | $121,346 | 77.5% |
| 99285 | 1378 | $1,456,846 | $1,130,574 | 77.6% |

## Paid-amount concentration

Share of total paid (15320 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 154 | 17.2% |
| top 5% | 766 | 65.5% |
| top 10% | 1532 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Stop-loss sensitivity by service year

Paid dollars above a per-member attachment point, adding up each member's claims within one service calendar year. Illustrative synthetic data: not a quote, contract terms or a forecast. A year's months with claims and latest service date do not show the year is complete.

| Service year | Months with claims | Latest service date | Members | Attachment | Members above | Paid above | Share of year's paid |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 2025 | 2 | 2025-12-30 | 60 | $10,000 | 1 | $7,067 | 19.9% |
| 2025 | 2 | 2025-12-30 | 60 | $25,000 | 0 | $0 | 0.0% |
| 2025 | 2 | 2025-12-30 | 60 | $50,000 | 0 | $0 | 0.0% |
| 2026 | 12 | 2026-12-25 | 1999 | $10,000 | 764 | $11,230,830 | 52.3% |
| 2026 | 12 | 2026-12-25 | 1999 | $25,000 | 271 | $3,417,174 | 15.9% |
| 2026 | 12 | 2026-12-25 | 1999 | $50,000 | 32 | $400,313 | 1.9% |

## Stop-loss watch list

Members by paid dollars in service year 2026, latest stored service date 2026-12-25. Approaching means at least 50% of the attachment but not above it. Illustrative synthetic data: not contract terms, and it does not predict who will cross. Member list: `python scripts/query.py stopwatch --csv`.

| Attachment | Members above | Members approaching |
| --- | ---: | ---: |
| $25,000 | 271 | 452 |
| $50,000 | 32 | 239 |

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 494 | 43239 (13%), 99285 (12%), 93000 (11%) |
| out-of-network provider | 485 | 93000 (11%), 99285 (11%), 43239 (11%) |
| missing prior authorization | 468 | 85025 (12%), 70450 (11%), 99213 (11%) |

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
| 27447 | 1266 | $24,890 | $17,509,574 | 14.8% |
| 43239 | 1618 | $2,075 | $1,888,733 | 14.6% |
| 99285 | 1595 | $1,051 | $958,771 | 13.6% |
| 70450 | 1543 | $654 | $581,816 | 12.6% |
| 99214 | 1528 | $168 | $146,057 | 13.7% |

## Member utilization

1959 of 1999 synthetic members have 3+ claims and account for 99.4% of paid dollars.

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
| EPO | 536 | missing prior authorization | 129 |
| HDHP | 502 | out-of-network provider | 119 |
| HMO | 546 | not medically necessary | 132 |
| PPO | 515 | not medically necessary | 129 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| HMO | 3925 | 13.9% | 12.9% to 15.0% | no |
| EPO | 3924 | 13.7% | 12.6% to 14.8% | no |
| PPO | 3772 | 13.7% | 12.6% to 14.8% | no |
| HDHP | 3699 | 13.6% | 12.5% to 14.7% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $255 | $1,601 | $1,496 | $1,617 | $1,419 | $1,631 |
| HDHP | $317 | $1,844 | $1,726 | $1,822 | $1,681 | $1,944 |
| HMO | $268 | $1,779 | $1,804 | $1,511 | $1,676 | $1,553 |
| PPO | $250 | $1,377 | $1,691 | $1,367 | $1,710 | $1,786 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.7%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1626 | 13.5% | 11.9% to 15.3% | no |
| 43239 | 1618 | 14.6% | 13.0% to 16.4% | no |
| 99285 | 1595 | 13.6% | 12.0% to 15.4% | no |
| 99213 | 1560 | 13.6% | 12.0% to 15.4% | no |
| 70450 | 1543 | 12.6% | 11.0% to 14.3% | no |
| 80053 | 1543 | 13.4% | 11.7% to 15.1% | no |
| 85025 | 1539 | 13.9% | 12.3% to 15.7% | no |
| 99214 | 1528 | 13.7% | 12.1% to 15.6% | no |
| 97110 | 1502 | 13.5% | 11.8% to 15.3% | no |
| 27447 | 1266 | 14.8% | 13.0% to 16.9% | no |

## Denial-reason mix by procedure

Among 2099 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 29.535, df = 36, p = 0.7682, Cramer's V = 0.0593. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1382 | 22.3% | 15.4% | $1,616 |
| 27447 | 1078 | 22.7% | 15.4% | $19,199 |
| 93000 | 1406 | 22.3% | 15.4% | $77 |
| 99213 | 1348 | 22.7% | 15.2% | $93 |
| 99285 | 1378 | 22.4% | 15.2% | $820 |
| 99214 | 1318 | 22.5% | 15.0% | $130 |
| 97110 | 1300 | 22.4% | 15.0% | $93 |
| 85025 | 1325 | 22.2% | 15.0% | $41 |
| 80053 | 1337 | 22.1% | 14.9% | $62 |
| 70450 | 1349 | 22.8% | 14.9% | $507 |

## Member denial experience

Members with 3+ claims (1959). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 675 | 34.5% |
| 1 denial | 728 | 37.2% |
| 2+ denials | 556 | 28.4% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2732 | 351 | 12.8% | out-of-network provider |
| 18-29 | 2377 | 306 | 12.9% | not medically necessary |
| 30-44 | 2514 | 332 | 13.2% | out-of-network provider |
| 45-59 | 2511 | 358 | 14.3% | out-of-network provider |
| 60-74 | 2636 | 363 | 13.8% | not medically necessary |
| 75+ | 2550 | 389 | 15.2% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +503.1% | +476.9% | +1.35 pp |
| 2026-10 | +29.2% | +23.5% | +1.39 pp |
| 2026-11 | -13.5% | -4.7% | -1.09 pp |

## Potential duplicate services

436 groups share a member, procedure and service date (review queue, not a quality failure).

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

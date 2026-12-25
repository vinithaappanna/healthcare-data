# Healthcare Data - claims pipeline report

Generated 2026-12-25 13:35 UTC. All data is synthetic - no real member, patient or plan information.

**15200 claims** in store. Billed $38,199,786, paid $21,307,477, denied 2078 overall.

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
| 2026-09 | 3887 | $9,359,055 | $7,198,956 | $5,414,978 | 13.2% |
| 2026-10 | 4995 | $12,212,581 | $9,277,374 | $6,629,523 | 14.7% |
| 2026-11 | 4317 | $11,342,676 | $8,647,277 | $6,326,113 | 13.5% |
| 2026-12 | 1001 | $2,720,153 | $2,036,256 | $1,417,318 | 13.6% |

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
| 2026-09 | 3887 | 25.6% | 30 / 30 |
| 2026-10 (largest) | 4995 | 32.9% | 31 / 31 |
| 2026-11 | 4317 | 28.4% | 30 / 30 |
| 2026-12 | 1001 | 6.6% | 25 / 31 |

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
| 2026-09 | generated | 2289 | 59.6% | 12.7% |
| 2026-09 | regenerated | 1553 | 40.4% | 11.5% |
| 2026-10 | generated | 3390 | 68.3% | 15.1% |
| 2026-10 | regenerated | 1571 | 31.7% | 12.0% |
| 2026-11 | generated | 3276 | 76.2% | 13.9% |
| 2026-11 | regenerated | 1022 | 23.8% | 10.6% |
| 2026-12 | generated | 1001 | 100.0% | 13.6% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2687 | $2,587 | $3,989,427 | 13.1% |
| M54.5 | Low back pain | 2686 | $2,376 | $3,689,857 | 13.4% |
| Z00.00 | General adult medical exam | 2053 | $3,097 | $3,584,892 | 14.2% |
| J06.9 | Acute upper respiratory infection | 2637 | $2,398 | $3,504,227 | 14.1% |
| E11.9 | Type 2 diabetes without complications | 2543 | $2,402 | $3,373,648 | 13.3% |
| R51 | Headache | 2594 | $2,344 | $3,165,426 | 14.0% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| I10 | 2687 | 13.1% | 11.8% to 14.4% | no |
| M54.5 | 2686 | 13.4% | 12.2% to 14.8% | no |
| J06.9 | 2637 | 14.1% | 12.8% to 15.5% | no |
| R51 | 2594 | 14.0% | 12.8% to 15.4% | no |
| E11.9 | 2543 | 13.3% | 12.0% to 14.7% | no |
| Z00.00 | 2053 | 14.2% | 12.8% to 15.8% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 305 | 12.1% | $17,657 |
| R51 | 43239 | 300 | 15.3% | $353,870 |
| R51 | 80053 | 290 | 11.7% | $13,716 |
| M54.5 | 80053 | 289 | 13.8% | $12,710 |
| M54.5 | 43239 | 286 | 15.0% | $325,799 |
| M54.5 | 85025 | 286 | 13.6% | $8,696 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 11662 | 76.7% | $28,886,839 | $18,926,418 |
| adjusted | 1460 | 9.6% | $3,661,389 | $2,381,060 |
| denied | 2078 | 13.7% | $5,651,558 | $0 |

## Leading denial reason by month

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 514 | missing prior authorization | 26.1% |
| 2026-10 | 733 | missing prior authorization | 24.3% |
| 2026-11 | 583 | out-of-network provider | 23.8% |
| 2026-12 | 136 | not medically necessary | 28.7% |

## Denial reasons

- not medically necessary (491)
- out-of-network provider (480)
- missing prior authorization (461)
- timely filing exceeded (430)
- duplicate claim (216)

## Plan mix

- HMO: 3894
- EPO: 3887
- PPO: 3752
- HDHP: 3667

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| HMO | 3894 | 13.9% | 55.5% |
| EPO | 3887 | 13.7% | 53.7% |
| PPO | 3752 | 13.6% | 55.5% |
| HDHP | 3667 | 13.5% | 58.4% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 3241 | 22.4% | 16.2% |
| HMO | 3353 | 22.8% | 15.6% |
| EPO | 3355 | 23.1% | 15.2% |
| HDHP | 3173 | 22.3% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $5,651,558.10 | 14.8% |
| Network discount | $7,367,624.06 | 19.3% |
| Member share | $3,873,126.67 | 10.1% |
| Plan paid | $21,307,477.44 | 55.8% |
| Total billed | $38,199,786.27 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 3752 | $148.94 | $2,574.04 | $32,576.32 |
| HMO | 3894 | $148.86 | $2,657.22 | $32,386.33 |
| HDHP | 3667 | $152.88 | $2,731.08 | $32,345.23 |
| EPO | 3887 | $147.68 | $2,596.56 | $32,112.93 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 15200 claims: chi2 = 0.296, df = 3, p = 0.9608. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 15200 claims: chi2 = 9.384, df = 5, p = 0.0947. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1999 members with claims: mean 7.604, variance 7.866, variance-to-mean ratio 1.034. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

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
| EPO | 3887 | 13.7% | 1,686,190.32 | 17.8% |
| HMO | 3894 | 13.9% | 1,439,547.98 | 14.8% |
| PPO | 3752 | 13.6% | 1,367,959.17 | 14.6% |
| HDHP | 3667 | 13.5% | 1,157,860.63 | 12.0% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 891 | 42.9% | 2,626,374.64 |
| clinical review | 491 | 23.6% | 1,219,743.97 |
| network / coverage | 480 | 23.1% | 1,326,487.42 |
| billing error | 216 | 10.4% | 478,952.07 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 11662 | 11662 | 84.9% | 77.5% |
| adjusted | 1460 | 1460 | 84.7% | 78.1% |
| denied | 2078 | 1863 | 0.0% | 77.1% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 binomial standard errors from the rate across all claims with valid service dates. Cells under 20 claims contribute to that overall rate but are not screened. The screen treats claims as independent and does not adjust for testing many cells. Flags are prompts to investigate, not findings. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 461 | $1,343,524 | 23.8% | $2,914 |
| out-of-network provider | 480 | $1,326,487 | 23.5% | $2,764 |
| timely filing exceeded | 430 | $1,282,850 | 22.7% | $2,983 |
| not medically necessary | 491 | $1,219,744 | 21.6% | $2,484 |
| duplicate claim | 216 | $478,952 | 8.5% | $2,217 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 433 (459 later claims)
- Later claims denied as duplicate: 216
- Later claims still paid: 227 ($421,205 to review)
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
| 2 claims | 35 | 1.8% | $123,670 | 0.6% |
| 3 claims | 66 | 3.3% | $259,103 | 1.2% |
| 4+ claims | 1892 | 94.7% | $20,908,931 | 98.1% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 4400 | 28.9% | $170,233 | 0.8% | 13.6% |
| $100-$999 | 7078 | 46.6% | $1,287,956 | 6.0% | 13.5% |
| $1,000-$9,999 | 2468 | 16.2% | $2,505,165 | 11.8% | 13.7% |
| $10,000+ | 1254 | 8.2% | $17,344,123 | 81.4% | 14.8% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 15,200 | 15,200 | yes |
| claims: plan mix | 15,200 | 15,200 | yes |
| claims: plan performance | 15,200 | 15,200 | yes |
| claims: age bands | 15,200 | 15,200 | yes |
| claims: cost per member | 15,200 | 15,200 | yes |
| billed $: monthly view | 38,199,786.27 | 38,199,786.27 | yes |
| allowed $: monthly view | 29,137,644.29 | 29,137,644.29 | yes |
| paid $: monthly view | 21,307,477.44 | 21,307,477.44 | yes |
| paid $: age bands | 21,307,477.44 | 21,307,477.44 | yes |
| billed $: waterfall components | 38,199,786.27 | 38,199,786.27 | yes |
| paid $: waterfall | 21,307,477.44 | 21,307,477.44 | yes |
| denied claims: monthly view | 2,078 | 2,078 | yes |
| denied claims: reasons | 2,078 | 2,078 | yes |
| denial follow-up: matchable denials | 2,078 | 2,078 | yes |
| denial follow-up: 30-day eligible denials | 1,879 | 1,879 | yes |
| denial follow-up: matches within 30 days | 246 | 246 | yes |
| claims by status: adjusted | 1,460 | 1,460 | yes |
| claims by status: denied | 2,078 | 2,078 | yes |
| claims by status: paid | 11,662 | 11,662 | yes |
| paid $ by status: adjusted | 2,381,059.53 | 2,381,059.53 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 18,926,417.91 | 18,926,417.91 | yes |
| denial follow-up: EPO eligible denials | 484 | 484 | yes |
| denial follow-up: EPO matches within 30 days | 75 | 75 | yes |
| denial follow-up: HDHP eligible denials | 448 | 448 | yes |
| denial follow-up: HDHP matches within 30 days | 53 | 53 | yes |
| denial follow-up: HMO eligible denials | 478 | 478 | yes |
| denial follow-up: HMO matches within 30 days | 56 | 56 | yes |
| denial follow-up: PPO eligible denials | 469 | 469 | yes |
| denial follow-up: PPO matches within 30 days | 62 | 62 | yes |
| duplicate denials with nothing paid on the service key | 28 | 28 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 10063 |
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
| HDHP | 471 | 3667 | 7.79 | $11,944 |
| HMO | 509 | 3894 | 7.65 | $10,615 |
| PPO | 504 | 3752 | 7.44 | $10,293 |
| EPO | 515 | 3887 | 7.55 | $9,885 |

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
| not medically necessary | 445 | 46 | 46 | 10.34% |
| out-of-network provider | 442 | 38 | 64 | 14.48% |
| missing prior authorization | 416 | 45 | 60 | 14.42% |
| timely filing exceeded | 388 | 42 | 47 | 12.11% |
| duplicate claim | 188 | 28 | 29 | 15.43% |
| All reasons | 1,879 | 199 | 246 | 13.09% |

The 246 matched denials point to 240 distinct nearest paid member/procedure/date keys. 6 of those keys match more than one denial, covering 12 denials. A key is a grouping of service records, not a claim link or a count of visits.

19 matched denials had more than one distinct candidate paid date within 30 days. The nearest date is used for timing; that choice does not identify which paid claim, if any, relates to the denial.

### By plan of the denied claim

Same eligible denials, split by the plan on the denied claim. The later match may carry a different plan. Reason and month mix can differ between plans, so do not read a gap as a plan effect. The 95% Wilson interval treats denials as independent, but members can have several, so it is likely narrower than it should be. Overlapping intervals do not show that plans are the same.

| Plan | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible | 95% interval |
| --- | ---: | ---: | ---: | ---: | ---: |
| EPO | 484 | 48 | 75 | 15.50% | 12.5% to 19.0% |
| HDHP | 448 | 46 | 53 | 11.83% | 9.2% to 15.2% |
| HMO | 478 | 63 | 56 | 11.72% | 9.1% to 14.9% |
| PPO | 469 | 42 | 62 | 13.22% | 10.4% to 16.6% |

### Cumulative matches on the same eligible denials

All rows use the same 30-day eligible cohort. The shorter windows do not add recent denials. A match at day 7 also counts at day 14 and day 30, so do not add the rows.

| Days after denied service | Eligible denials | Denials with later paid match | Share of eligible |
| ---: | ---: | ---: | ---: |
| 7 | 1,879 | 72 | 3.83% |
| 14 | 1,879 | 133 | 7.08% |
| 30 | 1,879 | 246 | 13.09% |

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
| 2026-09 | 514 | 0 | 79 | 15.37% |
| 2026-10 | 733 | 0 | 112 | 15.28% |
| 2026-11 | 520 | 63 | 49 | 9.42% |
| 2026-12 | 0 | 136 | 0 | n/a |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 70450 | 1330 | $873,085 | $673,489 | 77.1% |
| 99213 | 1342 | $161,199 | $124,575 | 77.3% |
| 27447 | 1068 | $26,521,758 | $20,503,054 | 77.3% |
| 97110 | 1291 | $155,313 | $120,403 | 77.5% |
| 99214 | 1309 | $220,247 | $170,826 | 77.6% |
| 99285 | 1364 | $1,442,335 | $1,119,719 | 77.6% |

## Paid-amount concentration

Share of total paid (15200 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 152 | 17.2% |
| top 5% | 760 | 65.5% |
| top 10% | 1520 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 491 | 43239 (13%), 99285 (12%), 93000 (11%) |
| out-of-network provider | 480 | 93000 (11%), 80053 (11%), 99285 (11%) |
| missing prior authorization | 461 | 85025 (12%), 70450 (11%), 99213 (11%) |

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
| 27447 | 1254 | $24,898 | $17,344,123 | 14.8% |
| 43239 | 1608 | $2,074 | $1,880,715 | 14.4% |
| 99285 | 1580 | $1,051 | $949,292 | 13.7% |
| 70450 | 1522 | $654 | $572,905 | 12.6% |
| 99214 | 1518 | $168 | $145,123 | 13.8% |

## Member utilization

1958 of 1999 synthetic members have 3+ claims and account for 99.4% of paid dollars.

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
| EPO | 532 | missing prior authorization | 127 |
| HDHP | 494 | out-of-network provider | 117 |
| HMO | 541 | not medically necessary | 132 |
| PPO | 511 | not medically necessary | 127 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| HMO | 3894 | 13.9% | 12.8% to 15.0% | no |
| EPO | 3887 | 13.7% | 12.6% to 14.8% | no |
| PPO | 3752 | 13.6% | 12.6% to 14.8% | no |
| HDHP | 3667 | 13.5% | 12.4% to 14.6% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $254 | $1,612 | $1,509 | $1,631 | $1,379 | $1,585 |
| HDHP | $318 | $1,841 | $1,717 | $1,834 | $1,695 | $1,958 |
| HMO | $267 | $1,743 | $1,750 | $1,525 | $1,689 | $1,562 |
| PPO | $250 | $1,384 | $1,699 | $1,375 | $1,727 | $1,788 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.7%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1614 | 13.6% | 12.0% to 15.3% | no |
| 43239 | 1608 | 14.4% | 12.8% to 16.2% | no |
| 99285 | 1580 | 13.7% | 12.1% to 15.4% | no |
| 99213 | 1550 | 13.4% | 11.8% to 15.2% | no |
| 80053 | 1533 | 13.3% | 11.7% to 15.1% | no |
| 85025 | 1531 | 13.9% | 12.3% to 15.7% | no |
| 70450 | 1522 | 12.6% | 11.0% to 14.4% | no |
| 99214 | 1518 | 13.8% | 12.1% to 15.6% | no |
| 97110 | 1490 | 13.4% | 11.7% to 15.2% | no |
| 27447 | 1254 | 14.8% | 13.0% to 16.9% | no |

## Denial-reason mix by procedure

Among 2078 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 29.216, df = 36, p = 0.7812, Cramer's V = 0.0593. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1376 | 22.2% | 15.4% | $1,616 |
| 27447 | 1068 | 22.7% | 15.4% | $19,198 |
| 93000 | 1395 | 22.3% | 15.4% | $77 |
| 99213 | 1342 | 22.7% | 15.3% | $93 |
| 99285 | 1364 | 22.4% | 15.2% | $821 |
| 99214 | 1309 | 22.4% | 15.0% | $130 |
| 97110 | 1291 | 22.5% | 15.0% | $93 |
| 85025 | 1318 | 22.2% | 15.0% | $41 |
| 70450 | 1330 | 22.9% | 14.9% | $506 |
| 80053 | 1329 | 22.1% | 14.9% | $62 |

## Member denial experience

Members with 3+ claims (1958). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 681 | 34.8% |
| 1 denial | 729 | 37.2% |
| 2+ denials | 548 | 28.0% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2717 | 348 | 12.8% | out-of-network provider |
| 18-29 | 2360 | 304 | 12.9% | not medically necessary |
| 30-44 | 2493 | 329 | 13.2% | out-of-network provider |
| 45-59 | 2488 | 356 | 14.3% | out-of-network provider |
| 60-74 | 2611 | 356 | 13.6% | not medically necessary |
| 75+ | 2531 | 385 | 15.2% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +501.7% | +475.3% | +1.30 pp |
| 2026-10 | +28.5% | +22.4% | +1.45 pp |
| 2026-11 | -13.6% | -4.6% | -1.17 pp |

## Potential duplicate services

433 groups share a member, procedure and service date (review queue, not a quality failure).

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

# Healthcare Data - claims pipeline report

Generated 2026-12-24 22:33 UTC. All data is synthetic - no real member, patient or plan information.

**15020 claims** in store. Billed $37,750,295, paid $21,075,664, denied 2053 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table). 2026-12 is month to date (latest stored service date: 2026-12-24). Do not compare that total with a full month.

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
| 2026-09 | 3875 | $9,328,847 | $7,178,889 | $5,410,853 | 13.2% |
| 2026-10 | 4940 | $12,148,217 | $9,228,559 | $6,588,779 | 14.7% |
| 2026-11 | 4260 | $11,211,639 | $8,543,481 | $6,246,793 | 13.5% |
| 2026-12 | 945 | $2,496,271 | $1,871,537 | $1,309,693 | 13.4% |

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
| 2026-08 | 646 | 4.3% | 29 / 31 |
| 2026-09 | 3875 | 25.8% | 30 / 30 |
| 2026-10 (largest) | 4940 | 32.9% | 31 / 31 |
| 2026-11 | 4260 | 28.4% | 30 / 30 |
| 2026-12 | 945 | 6.3% | 24 / 31 |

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
| 2026-09 | generated | 2277 | 59.5% | 12.7% |
| 2026-09 | regenerated | 1553 | 40.6% | 11.5% |
| 2026-10 | generated | 3335 | 68.0% | 15.1% |
| 2026-10 | regenerated | 1571 | 32.0% | 12.0% |
| 2026-11 | generated | 3219 | 75.9% | 13.9% |
| 2026-11 | regenerated | 1022 | 24.1% | 10.6% |
| 2026-12 | generated | 945 | 100.0% | 13.4% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2651 | $2,587 | $3,938,959 | 13.1% |
| M54.5 | Low back pain | 2657 | $2,371 | $3,639,179 | 13.4% |
| Z00.00 | General adult medical exam | 2022 | $3,111 | $3,540,734 | 14.2% |
| J06.9 | Acute upper respiratory infection | 2603 | $2,410 | $3,475,494 | 14.1% |
| E11.9 | Type 2 diabetes without complications | 2519 | $2,397 | $3,353,789 | 13.3% |
| R51 | Headache | 2568 | $2,333 | $3,127,508 | 14.0% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 2657 | 13.4% | 12.1% to 14.7% | no |
| I10 | 2651 | 13.1% | 11.9% to 14.5% | no |
| J06.9 | 2603 | 14.1% | 12.8% to 15.5% | no |
| R51 | 2568 | 14.0% | 12.7% to 15.4% | no |
| E11.9 | 2519 | 13.3% | 12.0% to 14.6% | no |
| Z00.00 | 2022 | 14.2% | 12.8% to 15.8% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 300 | 12.0% | $17,379 |
| R51 | 43239 | 295 | 15.6% | $347,470 |
| R51 | 80053 | 286 | 11.5% | $13,544 |
| M54.5 | 80053 | 285 | 13.3% | $12,602 |
| I10 | 93000 | 283 | 14.8% | $16,109 |
| M54.5 | 85025 | 282 | 13.5% | $8,600 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 11526 | 76.7% | $28,630,809 | $18,753,120 |
| adjusted | 1441 | 9.6% | $3,559,852 | $2,322,544 |
| denied | 2053 | 13.7% | $5,559,635 | $0 |

## Leading denial reason by month

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 512 | missing prior authorization | 26.0% |
| 2026-10 | 727 | missing prior authorization | 24.3% |
| 2026-11 | 575 | out-of-network provider | 23.8% |
| 2026-12 | 127 | not medically necessary | 29.1% |

## Denial reasons

- not medically necessary (483)
- out-of-network provider (477)
- missing prior authorization (453)
- timely filing exceeded (428)
- duplicate claim (212)

## Plan mix

- EPO: 3847
- HMO: 3842
- PPO: 3711
- HDHP: 3620

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3847 | 13.7% | 53.4% |
| HMO | 3842 | 13.8% | 55.6% |
| PPO | 3711 | 13.7% | 55.6% |
| HDHP | 3620 | 13.5% | 58.6% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 3204 | 22.3% | 16.2% |
| HMO | 3311 | 22.7% | 15.6% |
| EPO | 3319 | 23.2% | 15.3% |
| HDHP | 3133 | 22.3% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $5,559,634.82 | 14.7% |
| Network discount | $7,279,304.56 | 19.3% |
| Member share | $3,835,692.61 | 10.2% |
| Plan paid | $21,075,663.50 | 55.8% |
| Total billed | $37,750,295.49 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 3711 | $148.91 | $2,574.20 | $32,521.28 |
| HMO | 3842 | $148.89 | $2,669.56 | $32,406.50 |
| HDHP | 3620 | $152.62 | $2,729.37 | $32,277.09 |
| EPO | 3847 | $147.58 | $2,589.07 | $32,123.84 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 15020 claims: chi2 = 0.229, df = 3, p = 0.9728. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 15020 claims: chi2 = 9.978, df = 5, p = 0.0759. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1999 members with claims: mean 7.514, variance 7.768, variance-to-mean ratio 1.034. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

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
| EPO | 3847 | 13.7% | 1,684,331.92 | 18.0% |
| HMO | 3842 | 13.8% | 1,413,673.69 | 14.7% |
| PPO | 3711 | 13.7% | 1,340,354.23 | 14.5% |
| HDHP | 3620 | 13.5% | 1,121,274.98 | 11.8% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 881 | 42.9% | 2,596,147.33 |
| clinical review | 483 | 23.5% | 1,160,156.07 |
| network / coverage | 477 | 23.2% | 1,325,115.83 |
| billing error | 212 | 10.3% | 478,215.59 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 11526 | 11526 | 84.9% | 77.5% |
| adjusted | 1441 | 1441 | 84.8% | 78.1% |
| denied | 2053 | 1842 | 0.0% | 77.1% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 binomial standard errors from the rate across all claims with valid service dates. Cells under 20 claims contribute to that overall rate but are not screened. The screen treats claims as independent and does not adjust for testing many cells. Flags are prompts to investigate, not findings. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| out-of-network provider | 477 | $1,325,116 | 23.8% | $2,778 |
| missing prior authorization | 453 | $1,313,404 | 23.6% | $2,899 |
| timely filing exceeded | 428 | $1,282,744 | 23.1% | $2,997 |
| not medically necessary | 483 | $1,160,156 | 20.9% | $2,402 |
| duplicate claim | 212 | $478,216 | 8.6% | $2,256 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 425 (451 later claims)
- Later claims denied as duplicate: 212
- Later claims still paid: 223 ($420,378 to review)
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
| 2 claims | 41 | 2.1% | $143,057 | 0.7% |
| 3 claims | 63 | 3.1% | $262,678 | 1.2% |
| 4+ claims | 1889 | 94.5% | $20,654,154 | 98.0% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 4356 | 29.0% | $168,493 | 0.8% | 13.6% |
| $100-$999 | 6990 | 46.5% | $1,274,848 | 6.0% | 13.5% |
| $1,000-$9,999 | 2434 | 16.2% | $2,470,461 | 11.7% | 13.8% |
| $10,000+ | 1240 | 8.3% | $17,161,862 | 81.4% | 14.8% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 15,020 | 15,020 | yes |
| claims: plan mix | 15,020 | 15,020 | yes |
| claims: plan performance | 15,020 | 15,020 | yes |
| claims: age bands | 15,020 | 15,020 | yes |
| claims: cost per member | 15,020 | 15,020 | yes |
| billed $: monthly view | 37,750,295.49 | 37,750,295.49 | yes |
| allowed $: monthly view | 28,800,247.87 | 28,800,247.87 | yes |
| paid $: monthly view | 21,075,663.5 | 21,075,663.5 | yes |
| paid $: age bands | 21,075,663.5 | 21,075,663.5 | yes |
| billed $: waterfall components | 37,750,295.49 | 37,750,295.49 | yes |
| paid $: waterfall | 21,075,663.5 | 21,075,663.5 | yes |
| denied claims: monthly view | 2,053 | 2,053 | yes |
| denied claims: reasons | 2,053 | 2,053 | yes |
| denial follow-up: matchable denials | 2,053 | 2,053 | yes |
| denial follow-up: 30-day eligible denials | 1,853 | 1,853 | yes |
| denial follow-up: matches within 30 days | 244 | 244 | yes |
| claims by status: adjusted | 1,441 | 1,441 | yes |
| claims by status: denied | 2,053 | 2,053 | yes |
| claims by status: paid | 11,526 | 11,526 | yes |
| paid $ by status: adjusted | 2,322,543.85 | 2,322,543.85 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 18,753,119.65 | 18,753,119.65 | yes |
| denial follow-up: EPO eligible denials | 476 | 476 | yes |
| denial follow-up: EPO matches within 30 days | 74 | 74 | yes |
| denial follow-up: HDHP eligible denials | 439 | 439 | yes |
| denial follow-up: HDHP matches within 30 days | 53 | 53 | yes |
| denial follow-up: HMO eligible denials | 474 | 474 | yes |
| denial follow-up: HMO matches within 30 days | 55 | 55 | yes |
| denial follow-up: PPO eligible denials | 464 | 464 | yes |
| denial follow-up: PPO matches within 30 days | 62 | 62 | yes |
| duplicate denials with nothing paid on the service key | 28 | 28 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 9883 |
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
| HDHP | 471 | 3620 | 7.69 | $11,824 |
| HMO | 509 | 3842 | 7.55 | $10,527 |
| PPO | 504 | 3711 | 7.36 | $10,216 |
| EPO | 515 | 3847 | 7.47 | $9,708 |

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

Latest stored service date: 2026-12-24. The table excludes denials less than 30 calendar days before that date. A match is a paid claim for the same member and procedure on a strictly later service date within 30 days.

Claims are not linked; an observed match could be a new visit, not a resubmission or recovery. The cutoff does not establish coverage or enrollment. Synthetic data only.

| Denial reason | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible |
| --- | ---: | ---: | ---: | ---: |
| out-of-network provider | 438 | 39 | 64 | 14.61% |
| not medically necessary | 437 | 46 | 46 | 10.53% |
| missing prior authorization | 410 | 43 | 59 | 14.39% |
| timely filing exceeded | 385 | 43 | 46 | 11.95% |
| duplicate claim | 183 | 29 | 29 | 15.85% |
| All reasons | 1,853 | 200 | 244 | 13.17% |

The 244 matched denials point to 238 distinct nearest paid member/procedure/date keys. 6 of those keys match more than one denial, covering 12 denials. A key is a grouping of service records, not a claim link or a count of visits.

19 matched denials had more than one distinct candidate paid date within 30 days. The nearest date is used for timing; that choice does not identify which paid claim, if any, relates to the denial.

### By plan of the denied claim

Same eligible denials, split by the plan on the denied claim. The later match may carry a different plan. Reason and month mix can differ between plans, so do not read a gap as a plan effect.

| Plan | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible |
| --- | ---: | ---: | ---: | ---: |
| EPO | 476 | 52 | 74 | 15.55% |
| HDHP | 439 | 48 | 53 | 12.07% |
| HMO | 474 | 57 | 55 | 11.60% |
| PPO | 464 | 43 | 62 | 13.36% |

### Cumulative matches on the same eligible denials

All rows use the same 30-day eligible cohort. The shorter windows do not add recent denials. A match at day 7 also counts at day 14 and day 30, so do not add the rows.

| Days after denied service | Eligible denials | Denials with later paid match | Share of eligible |
| ---: | ---: | ---: | ---: |
| 7 | 1,853 | 70 | 3.78% |
| 14 | 1,853 | 131 | 7.07% |
| 30 | 1,853 | 244 | 13.17% |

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
| 2026-09 | 512 | 0 | 78 | 15.23% |
| 2026-10 | 727 | 0 | 112 | 15.41% |
| 2026-11 | 502 | 73 | 48 | 9.56% |
| 2026-12 | 0 | 127 | 0 | n/a |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 70450 | 1314 | $863,450 | $666,509 | 77.2% |
| 99213 | 1326 | $159,239 | $123,025 | 77.3% |
| 27447 | 1057 | $26,241,360 | $20,292,848 | 77.3% |
| 97110 | 1275 | $153,577 | $119,050 | 77.5% |
| 99214 | 1294 | $217,523 | $168,802 | 77.6% |
| 99285 | 1348 | $1,425,716 | $1,107,377 | 77.7% |

## Paid-amount concentration

Share of total paid (15020 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 151 | 17.3% |
| top 5% | 751 | 65.4% |
| top 10% | 1502 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 483 | 43239 (13%), 99285 (12%), 99213 (11%) |
| out-of-network provider | 477 | 93000 (11%), 80053 (11%), 99285 (11%) |
| missing prior authorization | 453 | 85025 (12%), 70450 (11%), 99213 (11%) |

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
| 27447 | 1240 | $24,887 | $17,161,862 | 14.8% |
| 43239 | 1585 | $2,076 | $1,853,221 | 14.5% |
| 99285 | 1560 | $1,052 | $939,446 | 13.6% |
| 70450 | 1505 | $655 | $567,174 | 12.7% |
| 99214 | 1501 | $168 | $143,449 | 13.8% |

## Member utilization

1952 of 1999 synthetic members have 3+ claims and account for 99.2% of paid dollars.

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
| EPO | 528 | missing prior authorization | 126 |
| HDHP | 487 | out-of-network provider | 116 |
| HMO | 531 | not medically necessary | 129 |
| PPO | 507 | not medically necessary | 126 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3847 | 13.7% | 12.7% to 14.8% | no |
| HMO | 3842 | 13.8% | 12.8% to 14.9% | no |
| PPO | 3711 | 13.7% | 12.6% to 14.8% | no |
| HDHP | 3620 | 13.5% | 12.4% to 14.6% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $251 | $1,591 | $1,497 | $1,621 | $1,391 | $1,560 |
| HDHP | $320 | $1,855 | $1,732 | $1,855 | $1,688 | $1,948 |
| HMO | $269 | $1,766 | $1,744 | $1,538 | $1,703 | $1,562 |
| PPO | $252 | $1,399 | $1,715 | $1,376 | $1,737 | $1,776 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.7%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1599 | 13.5% | 11.9% to 15.2% | no |
| 43239 | 1585 | 14.5% | 12.9% to 16.3% | no |
| 99285 | 1560 | 13.6% | 12.0% to 15.4% | no |
| 99213 | 1532 | 13.5% | 11.8% to 15.2% | no |
| 80053 | 1513 | 13.3% | 11.7% to 15.1% | no |
| 85025 | 1513 | 14.0% | 12.3% to 15.8% | no |
| 70450 | 1505 | 12.7% | 11.1% to 14.5% | no |
| 99214 | 1501 | 13.8% | 12.1% to 15.6% | no |
| 97110 | 1472 | 13.4% | 11.7% to 15.2% | no |
| 27447 | 1240 | 14.8% | 12.9% to 16.8% | no |

## Denial-reason mix by procedure

Among 2053 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 30.249, df = 36, p = 0.7382, Cramer's V = 0.0607. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1355 | 22.2% | 15.4% | $1,618 |
| 27447 | 1057 | 22.7% | 15.4% | $19,199 |
| 93000 | 1384 | 22.3% | 15.4% | $77 |
| 99213 | 1326 | 22.7% | 15.3% | $93 |
| 99285 | 1348 | 22.3% | 15.2% | $822 |
| 97110 | 1275 | 22.5% | 15.0% | $93 |
| 99214 | 1294 | 22.4% | 15.0% | $130 |
| 80053 | 1312 | 22.1% | 15.0% | $62 |
| 85025 | 1302 | 22.1% | 15.0% | $41 |
| 70450 | 1314 | 22.8% | 14.9% | $507 |

## Member denial experience

Members with 3+ claims (1952). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 682 | 34.9% |
| 1 denial | 728 | 37.3% |
| 2+ denials | 542 | 27.8% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2691 | 344 | 12.8% | out-of-network provider |
| 18-29 | 2333 | 300 | 12.9% | not medically necessary |
| 30-44 | 2460 | 325 | 13.2% | out-of-network provider |
| 45-59 | 2455 | 351 | 14.3% | out-of-network provider |
| 60-74 | 2584 | 351 | 13.6% | not medically necessary |
| 75+ | 2497 | 382 | 15.3% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +499.9% | +474.9% | +1.29 pp |
| 2026-10 | +27.5% | +21.8% | +1.50 pp |
| 2026-11 | -13.8% | -5.2% | -1.22 pp |

## Potential duplicate services

425 groups share a member, procedure and service date (review queue, not a quality failure).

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

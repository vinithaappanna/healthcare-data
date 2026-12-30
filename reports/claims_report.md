# Healthcare Data - claims pipeline report

Generated 2026-12-30 23:50 UTC. All data is synthetic - no real member, patient or plan information.

**16760 claims** in store. Billed $41,867,015, paid $23,371,776, denied 2274 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table). 2026-12 is month to date (latest stored service date: 2026-12-30). Do not compare that total with a full month.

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
| 2026-09 | 3914 | $9,435,091 | $7,259,648 | $5,436,178 | 13.3% |
| 2026-10 | 5508 | $13,211,634 | $10,018,179 | $7,233,946 | 14.4% |
| 2026-11 | 4830 | $12,728,549 | $9,712,054 | $7,108,878 | 13.4% |
| 2026-12 | 1508 | $3,926,419 | $2,958,650 | $2,073,229 | 13.3% |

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
| 2026-08 | 646 | 3.9% | 29 / 31 |
| 2026-09 | 3914 | 23.4% | 30 / 30 |
| 2026-10 (largest) | 5508 | 32.9% | 31 / 31 |
| 2026-11 | 4830 | 28.8% | 30 / 30 |
| 2026-12 | 1508 | 9.0% | 30 / 31 |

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
| 2026-09 | generated | 2316 | 59.9% | 12.9% |
| 2026-09 | regenerated | 1553 | 40.1% | 11.5% |
| 2026-10 | generated | 3903 | 71.3% | 14.6% |
| 2026-10 | regenerated | 1571 | 28.7% | 12.0% |
| 2026-11 | generated | 3789 | 78.8% | 13.7% |
| 2026-11 | regenerated | 1022 | 21.2% | 10.6% |
| 2026-12 | generated | 1508 | 100.0% | 13.3% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2957 | $2,538 | $4,304,097 | 13.1% |
| J06.9 | Acute upper respiratory infection | 2891 | $2,499 | $4,070,168 | 13.7% |
| Z00.00 | General adult medical exam | 2255 | $3,081 | $3,924,572 | 14.3% |
| M54.5 | Low back pain | 2939 | $2,332 | $3,923,935 | 13.5% |
| E11.9 | Type 2 diabetes without complications | 2837 | $2,346 | $3,658,903 | 13.4% |
| R51 | Headache | 2881 | $2,318 | $3,490,102 | 13.6% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| I10 | 2957 | 13.1% | 11.9% to 14.3% | no |
| M54.5 | 2939 | 13.5% | 12.3% to 14.8% | no |
| J06.9 | 2891 | 13.7% | 12.5% to 15.0% | no |
| R51 | 2881 | 13.6% | 12.4% to 14.9% | no |
| E11.9 | 2837 | 13.4% | 12.2% to 14.7% | no |
| Z00.00 | 2255 | 14.3% | 12.9% to 15.8% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 43239 | 339 | 15.3% | $396,381 |
| J06.9 | 93000 | 329 | 12.2% | $18,938 |
| R51 | 80053 | 326 | 11.7% | $15,518 |
| M54.5 | 80053 | 322 | 14.0% | $14,218 |
| I10 | 93000 | 318 | 15.1% | $18,062 |
| I10 | 99214 | 318 | 11.6% | $31,490 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 12841 | 76.6% | $31,546,365 | $20,648,078 |
| adjusted | 1645 | 9.8% | $4,178,311 | $2,723,698 |
| denied | 2274 | 13.6% | $6,142,339 | $0 |

## Leading denial reason by month

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 522 | missing prior authorization | 26.1% |
| 2026-10 | 792 | out-of-network provider | 24.5% |
| 2026-11 | 647 | timely filing exceeded | 23.3% |
| 2026-12 | 201 | not medically necessary | 27.4% |

## Denial reasons

- not medically necessary (533)
- out-of-network provider (523)
- missing prior authorization (501)
- timely filing exceeded (471)
- duplicate claim (246)

## Plan mix

- HMO: 4297
- EPO: 4295
- PPO: 4119
- HDHP: 4049

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| HMO | 4297 | 13.7% | 55.0% |
| EPO | 4295 | 13.6% | 54.2% |
| PPO | 4119 | 13.5% | 55.7% |
| HDHP | 4049 | 13.5% | 58.4% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 3565 | 22.5% | 16.1% |
| HMO | 3707 | 23.0% | 15.6% |
| EPO | 3713 | 23.0% | 15.0% |
| HDHP | 3501 | 22.4% | 14.7% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $6,142,338.80 | 14.7% |
| Network discount | $8,125,438.42 | 19.4% |
| Member share | $4,227,461.55 | 10.1% |
| Plan paid | $23,371,775.95 | 55.8% |
| Total billed | $41,867,014.72 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 4119 | $148.64 | $2,545.78 | $32,519.88 |
| HMO | 4297 | $148.88 | $2,670.47 | $32,426.23 |
| HDHP | 4049 | $152.53 | $2,729.94 | $32,375.47 |
| EPO | 4295 | $148.03 | $2,603.35 | $32,228.27 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 16760 claims: chi2 = 0.151, df = 3, p = 0.9851. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 16760 claims: chi2 = 9.271, df = 5, p = 0.0987. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1999 members with claims: mean 8.384, variance 8.773, variance-to-mean ratio 1.046. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.53 | 1.52x |
| CLM-61121-B09-000026 | 85025 | 79.64 | 52.53 | 1.52x |
| CLM-61126-B01-000009 | 85025 | 79.83 | 52.53 | 1.52x |
| CLM-61208-B04-000046 | 85025 | 79.86 | 52.53 | 1.52x |
| CLM-61210-B03-000056 | 85025 | 79.78 | 52.53 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 4295 | 13.6% | 1,808,842.05 | 17.2% |
| HMO | 4297 | 13.7% | 1,643,269.02 | 15.3% |
| PPO | 4119 | 13.5% | 1,439,964.43 | 14.3% |
| HDHP | 4049 | 13.5% | 1,250,263.30 | 11.8% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 972 | 42.7% | 2,913,458.50 |
| clinical review | 533 | 23.4% | 1,340,561.87 |
| network / coverage | 523 | 23.0% | 1,375,488.55 |
| billing error | 246 | 10.8% | 512,829.88 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 12841 | 12841 | 84.9% | 77.4% |
| adjusted | 1645 | 1645 | 84.8% | 78.0% |
| denied | 2274 | 2029 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 binomial standard errors from the rate across all claims with valid service dates. Cells under 20 claims contribute to that overall rate but are not screened. The screen treats claims as independent and does not adjust for testing many cells. Flags are prompts to investigate, not findings. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 501 | $1,481,961 | 24.1% | $2,958 |
| timely filing exceeded | 471 | $1,431,497 | 23.3% | $3,039 |
| out-of-network provider | 523 | $1,375,489 | 22.4% | $2,630 |
| not medically necessary | 533 | $1,340,562 | 21.8% | $2,515 |
| duplicate claim | 246 | $512,830 | 8.3% | $2,085 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 477 (507 later claims)
- Later claims denied as duplicate: 246
- Later claims still paid: 244 ($465,541 to review)
- Claims denied as duplicate with no matching original: 0
- Of the later paid claims, 213 ($434,650) follow an earlier paid claim in the group; 31 ($30,891) have no earlier paid claim, so they are not a second payment in this store
- Duplicate denials where no claim on that member/procedure/date has any paid amount: 30 claims in 29 groups ($59,719 billed)

The last line includes single-claim groups counted above, so do not add them. It is a prompt to check the denial, not evidence it was wrong: an original could sit outside this store. Billed is not an amount owed.

What else is on those service keys (one row per group):

| Other claims in the group | Groups |
| --- | ---: |
| out-of-network provider | 9 |
| timely filing exceeded | 8 |
| missing prior authorization | 7 |
| not medically necessary | 5 |

An earlier denial for another reason may explain a repeat being marked duplicate. These claims are not linked, and claim order here does not show which came first.

Which to look at first: later paid claims that follow an earlier paid claim, by whether the billed amount matches one of those earlier claims. A match is a stronger reason to check, not proof. A different amount does not clear a claim. The synthetic generator copies billed and diagnosis into its deliberate repeats, so this split is not a real-world duplicate rate.

| Compared with earlier paid claims | Later paid claims | Paid to review |
| --- | ---: | ---: |
| same billed and diagnosis | 109 | $215,686 |
| different billed | 104 | $218,964 |

Where the later paid dollars sit, by procedure. Later means a higher claim ID in the same group. Paid is what to review, not a confirmed overpayment. Claim list: `python scripts/query.py duppaid --csv`.

| Procedure | Later paid claims | Paid to review | Share of paid to review |
| --- | ---: | ---: | ---: |
| 27447 | 24 | $398,318 | 85.6% |
| 43239 | 18 | $23,045 | 5.0% |
| 99285 | 28 | $19,202 | 4.1% |
| 70450 | 34 | $14,631 | 3.1% |
| 99214 | 23 | $2,626 | 0.6% |
| 97110 | 26 | $2,114 | 0.5% |
| 93000 | 25 | $1,974 | 0.4% |
| 99213 | 16 | $1,404 | 0.3% |
| 80053 | 26 | $1,325 | 0.3% |
| 85025 | 24 | $902 | 0.2% |

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 4 | 0.2% | $15,646 | 0.1% |
| 2 claims | 16 | 0.8% | $42,345 | 0.2% |
| 3 claims | 43 | 2.1% | $186,118 | 0.8% |
| 4+ claims | 1936 | 96.9% | $23,127,667 | 99.0% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 4849 | 28.9% | $188,598 | 0.8% | 13.4% |
| $100-$999 | 7815 | 46.6% | $1,423,544 | 6.1% | 13.4% |
| $1,000-$9,999 | 2723 | 16.2% | $2,758,414 | 11.8% | 13.7% |
| $10,000+ | 1373 | 8.2% | $19,001,220 | 81.3% | 14.8% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 16,760 | 16,760 | yes |
| claims: plan mix | 16,760 | 16,760 | yes |
| claims: plan performance | 16,760 | 16,760 | yes |
| claims: age bands | 16,760 | 16,760 | yes |
| claims: cost per member | 16,760 | 16,760 | yes |
| billed $: monthly view | 41,867,014.72 | 41,867,014.72 | yes |
| allowed $: monthly view | 31,926,311.2 | 31,926,311.2 | yes |
| paid $: monthly view | 23,371,775.95 | 23,371,775.95 | yes |
| paid $: age bands | 23,371,775.95 | 23,371,775.95 | yes |
| billed $: waterfall components | 41,867,014.72 | 41,867,014.72 | yes |
| paid $: waterfall | 23,371,775.95 | 23,371,775.95 | yes |
| denied claims: monthly view | 2,274 | 2,274 | yes |
| denied claims: reasons | 2,274 | 2,274 | yes |
| denial follow-up: matchable denials | 2,274 | 2,274 | yes |
| denial follow-up: 30-day eligible denials | 2,073 | 2,073 | yes |
| denial follow-up: matches within 30 days | 299 | 299 | yes |
| claims by status: adjusted | 1,645 | 1,645 | yes |
| claims by status: denied | 2,274 | 2,274 | yes |
| claims by status: paid | 12,841 | 12,841 | yes |
| paid $ by status: adjusted | 2,723,698.19 | 2,723,698.19 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 20,648,077.76 | 20,648,077.76 | yes |
| denial follow-up: EPO eligible denials | 529 | 529 | yes |
| denial follow-up: EPO matches within 30 days | 90 | 90 | yes |
| denial follow-up: HDHP eligible denials | 502 | 502 | yes |
| denial follow-up: HDHP matches within 30 days | 69 | 69 | yes |
| denial follow-up: HMO eligible denials | 531 | 531 | yes |
| denial follow-up: HMO matches within 30 days | 73 | 73 | yes |
| denial follow-up: PPO eligible denials | 511 | 511 | yes |
| denial follow-up: PPO matches within 30 days | 67 | 67 | yes |
| duplicate denials with nothing paid on the service key | 30 | 30 | yes |
| stop-loss $25,000: watch list above | 309 | 309 | yes |
| stop-loss $25,000: plan split members | 1,999 | 1,999 | yes |
| stop-loss $25,000: plan split above | 309 | 309 | yes |
| stop-loss $25,000: plan split $ above | 4,093,898.86 | 4,093,898.86 | yes |
| stop-loss $25,000: duplicate what-if above | 309 | 309 | yes |
| stop-loss $25,000: procedure breakdown above | 309 | 309 | yes |
| stop-loss $25,000: lookback members | 1,999 | 1,999 | yes |
| stop-loss $25,000: lookback above by latest | 309 | 309 | yes |
| stop-loss $50,000: watch list above | 40 | 40 | yes |
| stop-loss $50,000: plan split members | 1,999 | 1,999 | yes |
| stop-loss $50,000: plan split above | 40 | 40 | yes |
| stop-loss $50,000: plan split $ above | 542,185.62 | 542,185.62 | yes |
| stop-loss $50,000: duplicate what-if above | 40 | 40 | yes |
| stop-loss $50,000: procedure breakdown above | 40 | 40 | yes |
| stop-loss $50,000: lookback members | 1,999 | 1,999 | yes |
| stop-loss $50,000: lookback above by latest | 40 | 40 | yes |
| out-of-pocket 2025: members | 55 | 55 | yes |
| out-of-pocket 2025: cost share $ | 4,817.14 | 4,817.14 | yes |
| out-of-pocket 2025: above $3,000 | 0 | 0 | yes |
| out-of-pocket 2025: above $6,000 | 0 | 0 | yes |
| out-of-pocket 2025: above $9,000 | 0 | 0 | yes |
| out-of-pocket 2026: members | 1,999 | 1,999 | yes |
| out-of-pocket 2026: cost share $ | 4,222,644.41 | 4,222,644.41 | yes |
| out-of-pocket 2026: above $3,000 | 533 | 533 | yes |
| out-of-pocket 2026: above $6,000 | 217 | 217 | yes |
| out-of-pocket 2026: above $9,000 | 68 | 68 | yes |
| out-of-pocket watch: members | 103 | 103 | yes |
| out-of-pocket by plan: members | 1,999 | 1,999 | yes |
| out-of-pocket by plan: above | 217 | 217 | yes |
| out-of-pocket crossing months: above by latest date | 217 | 217 | yes |
| out-of-pocket $3,000 / $25,000 before: members above | 309 | 309 | yes |
| out-of-pocket $3,000 / $25,000 before: $ above | 4,093,898.86 | 4,093,898.86 | yes |
| out-of-pocket $3,000 / $25,000 after: members above | 350 | 350 | yes |
| out-of-pocket $3,000 / $25,000 after: $ above | 5,306,243.9 | 5,306,243.9 | yes |
| out-of-pocket $3,000 / $50,000 before: members above | 40 | 40 | yes |
| out-of-pocket $3,000 / $50,000 before: $ above | 542,185.62 | 542,185.62 | yes |
| out-of-pocket $3,000 / $50,000 after: members above | 56 | 56 | yes |
| out-of-pocket $3,000 / $50,000 after: $ above | 894,541.61 | 894,541.61 | yes |
| out-of-pocket $6,000 / $25,000 before: members above | 309 | 309 | yes |
| out-of-pocket $6,000 / $25,000 before: $ above | 4,093,898.86 | 4,093,898.86 | yes |
| out-of-pocket $6,000 / $25,000 after: members above | 315 | 315 | yes |
| out-of-pocket $6,000 / $25,000 after: $ above | 4,615,886.17 | 4,615,886.17 | yes |
| out-of-pocket $6,000 / $50,000 before: members above | 40 | 40 | yes |
| out-of-pocket $6,000 / $50,000 before: $ above | 542,185.62 | 542,185.62 | yes |
| out-of-pocket $6,000 / $50,000 after: members above | 50 | 50 | yes |
| out-of-pocket $6,000 / $50,000 after: $ above | 754,201.32 | 754,201.32 | yes |
| out-of-pocket $9,000 / $25,000 before: members above | 309 | 309 | yes |
| out-of-pocket $9,000 / $25,000 before: $ above | 4,093,898.86 | 4,093,898.86 | yes |
| out-of-pocket $9,000 / $25,000 after: members above | 309 | 309 | yes |
| out-of-pocket $9,000 / $25,000 after: $ above | 4,278,529.36 | 4,278,529.36 | yes |
| out-of-pocket $9,000 / $50,000 before: members above | 40 | 40 | yes |
| out-of-pocket $9,000 / $50,000 before: $ above | 542,185.62 | 542,185.62 | yes |
| out-of-pocket $9,000 / $50,000 after: members above | 42 | 42 | yes |
| out-of-pocket $9,000 / $50,000 after: $ above | 651,748.56 | 651,748.56 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 11623 |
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
| HDHP | 471 | 4049 | 8.60 | $13,082 |
| HMO | 509 | 4297 | 8.44 | $11,599 |
| PPO | 504 | 4119 | 8.17 | $11,145 |
| EPO | 515 | 4295 | 8.34 | $11,047 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0825 | 7 | 5 | 71.4% |
| MBR-1168 | 8 | 5 | 62.5% |
| MBR-0800 | 10 | 5 | 50.0% |
| MBR-0296 | 12 | 5 | 41.7% |
| MBR-0961 | 12 | 5 | 41.7% |

## Later paid services after a denial: 30-day view

Latest stored service date: 2026-12-30. The table excludes denials less than 30 calendar days before that date. A match is a paid claim for the same member and procedure on a strictly later service date within 30 days.

Claims are not linked; an observed match could be a new visit, not a resubmission or recovery. The cutoff does not establish coverage or enrollment. Synthetic data only.

| Denial reason | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible |
| --- | ---: | ---: | ---: | ---: |
| out-of-network provider | 488 | 35 | 77 | 15.78% |
| not medically necessary | 478 | 55 | 55 | 11.51% |
| missing prior authorization | 458 | 43 | 75 | 16.38% |
| timely filing exceeded | 433 | 38 | 58 | 13.39% |
| duplicate claim | 216 | 30 | 34 | 15.74% |
| All reasons | 2,073 | 201 | 299 | 14.42% |

The 299 matched denials point to 292 distinct nearest paid member/procedure/date keys. 7 of those keys match more than one denial, covering 14 denials. A key is a grouping of service records, not a claim link or a count of visits.

28 matched denials had more than one distinct candidate paid date within 30 days. The nearest date is used for timing; that choice does not identify which paid claim, if any, relates to the denial.

### By plan of the denied claim

Same eligible denials, split by the plan on the denied claim. The later match may carry a different plan. Reason and month mix can differ between plans, so do not read a gap as a plan effect. The 95% Wilson interval treats denials as independent, but members can have several, so it is likely narrower than it should be. Overlapping intervals do not show that plans are the same.

| Plan | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible | 95% interval |
| --- | ---: | ---: | ---: | ---: | ---: |
| EPO | 529 | 53 | 90 | 17.01% | 14.1% to 20.4% |
| HDHP | 502 | 46 | 69 | 13.75% | 11.0% to 17.0% |
| HMO | 531 | 59 | 73 | 13.75% | 11.1% to 16.9% |
| PPO | 511 | 43 | 67 | 13.11% | 10.5% to 16.3% |

### Cumulative matches on the same eligible denials

All rows use the same 30-day eligible cohort. The shorter windows do not add recent denials. A match at day 7 also counts at day 14 and day 30, so do not add the rows.

| Days after denied service | Eligible denials | Denials with later paid match | Share of eligible |
| ---: | ---: | ---: | ---: |
| 7 | 2,073 | 88 | 4.25% |
| 14 | 2,073 | 161 | 7.77% |
| 30 | 2,073 | 299 | 14.42% |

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
| 2026-09 | 522 | 0 | 91 | 17.43% |
| 2026-10 | 792 | 0 | 134 | 16.92% |
| 2026-11 | 647 | 0 | 68 | 10.51% |
| 2026-12 | 0 | 201 | 0 | n/a |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 1170 | $29,071,832 | $22,441,866 | 77.2% |
| 70450 | 1468 | $961,347 | $742,663 | 77.2% |
| 99213 | 1479 | $177,312 | $137,005 | 77.3% |
| 99214 | 1451 | $244,688 | $189,664 | 77.5% |
| 99285 | 1518 | $1,604,596 | $1,244,324 | 77.5% |
| 43239 | 1509 | $3,144,721 | $2,439,464 | 77.6% |

## Paid-amount concentration

Share of total paid (16760 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 168 | 17.3% |
| top 5% | 838 | 65.7% |
| top 10% | 1676 | 85.2% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Stop-loss sensitivity by service year

Paid dollars above a per-member attachment point, adding up each member's claims within one service calendar year. Illustrative synthetic data: not a quote, contract terms or a forecast. A year's months with claims and latest service date do not show the year is complete.

| Service year | Months with claims | Latest service date | Members | Attachment | Members above | Paid above | Share of year's paid |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 2025 | 2 | 2025-12-30 | 60 | $10,000 | 1 | $7,067 | 19.9% |
| 2025 | 2 | 2025-12-30 | 60 | $25,000 | 0 | $0 | 0.0% |
| 2025 | 2 | 2025-12-30 | 60 | $50,000 | 0 | $0 | 0.0% |
| 2026 | 12 | 2026-12-30 | 1999 | $10,000 | 804 | $12,526,482 | 53.7% |
| 2026 | 12 | 2026-12-30 | 1999 | $25,000 | 309 | $4,093,899 | 17.5% |
| 2026 | 12 | 2026-12-30 | 1999 | $50,000 | 40 | $542,186 | 2.3% |

## Stop-loss watch list

![Paid per member with attachment lines](member_paid_distribution.png)

Members by paid dollars in service year 2026, latest stored service date 2026-12-30. Approaching means at least 50% of the attachment but not above it. Illustrative synthetic data: not contract terms, and it does not predict who will cross. Member list: `python scripts/query.py stopwatch --csv`.

| Attachment | Members above | Members approaching |
| --- | ---: | ---: |
| $25,000 | 309 | 454 |
| $50,000 | 40 | 269 |

## Out-of-pocket limit screen

![Cost share per member with limit lines](cost_share_distribution.png)

Each member's cost share (allowed minus paid on non-denied claims) added up within a service year and compared with hypothetical annual limits. The synthetic generator applies no deductible or limit, so a member above one is not an adjudication error. Denied claims are left out. A year may be only partly covered. Not plan terms. Command: `python scripts/query.py oopscreen`.

| Service year | Members | Limit | Members above | Cost share above limit | Largest member cost share |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2025 | 55 | $3,000 | 0 | $0 | $1,755 |
| 2025 | 55 | $6,000 | 0 | $0 | $1,755 |
| 2025 | 55 | $9,000 | 0 | $0 | $1,755 |
| 2026 | 1999 | $3,000 | 533 | $1,652,623 | $25,978 |
| 2026 | 1999 | $6,000 | 217 | $572,762 | $25,978 |
| 2026 | 1999 | $9,000 | 68 | $184,648 | $25,978 |

### Members above the limit by plan

Service year 2026, hypothetical $6,000 limit, with a 95% interval. The generator applies no plan design, so differences between plan types here are not benefit effects, and overlapping intervals are weak evidence of any difference. No enrollment data.

| Plan | Members with a non-denied claim | Above limit | Share above (95% interval) |
| --- | ---: | ---: | ---: |
| EPO | 515 | 47 | 9.1% (6.9% to 11.9%) |
| HDHP | 471 | 47 | 10.0% (7.6% to 13.0%) |
| HMO | 509 | 62 | 12.2% (9.6% to 15.3%) |
| PPO | 504 | 61 | 12.1% (9.5% to 15.2%) |

### Members close to the limit

Service year 2026: 103 members have cost share of at least 80% of a hypothetical $6,000 limit and are not above it. Being close does not predict crossing. Member list: `python scripts/query.py oopwatch --csv`.

### When members went above the limit

Service year 2026, hypothetical $6,000 limit, cost share added in service-date order through 2026-12-30. Early months are sparse backfill and the latest month may be partial, so the monthly counts are not a seasonal pattern or a forecast.

| Service month | Newly above | Above by month end |
| --- | ---: | ---: |
| 2026-01 | 0 | 0 |
| 2026-02 | 1 | 1 |
| 2026-03 | 0 | 1 |
| 2026-04 | 0 | 1 |
| 2026-05 | 0 | 1 |
| 2026-06 | 0 | 1 |
| 2026-07 | 1 | 2 |
| 2026-08 | 2 | 4 |
| 2026-09 | 42 | 46 |
| 2026-10 | 52 | 98 |
| 2026-11 | 91 | 189 |
| 2026-12 | 28 | 217 |

## Out-of-pocket limit and stop-loss together

Service year 2026. What if the plan had absorbed cost share above a hypothetical out-of-pocket limit? That amount is added to each member's paid dollars, then compared with the stop-loss attachments. It assumes every such dollar counts toward the attachment, which a real contract may not. Synthetic data; not plan or contract terms.

| Limit | Attachment | Members above: as paid | Members above: with limit | Dollars above: as paid | Dollars above: with limit |
| ---: | ---: | ---: | ---: | ---: | ---: |
| $3,000 | $25,000 | 309 | 350 | $4,093,899 | $5,306,244 |
| $3,000 | $50,000 | 40 | 56 | $542,186 | $894,542 |
| $6,000 | $25,000 | 309 | 315 | $4,093,899 | $4,615,886 |
| $6,000 | $50,000 | 40 | 50 | $542,186 | $754,201 |
| $9,000 | $25,000 | 309 | 309 | $4,093,899 | $4,278,529 |
| $9,000 | $50,000 | 40 | 42 | $542,186 | $651,749 |

## Members above an attachment by plan

Service year 2026. Share of members with a claim whose paid dollars are above the attachment, with a 95% interval. Overlapping intervals are weak evidence of a real difference between plans. There is no enrollment data, so this is not a rate per enrolled member. Synthetic data; illustrative attachments.

| Attachment | Plan | Members with claims | Above | Share above (95% interval) | Paid above |
| --- | --- | ---: | ---: | ---: | ---: |
| $25,000 | EPO | 515 | 67 | 13.0% (10.4% to 16.2%) | $841,798 |
| $25,000 | HDHP | 471 | 86 | 18.3% (15.0% to 22.0%) | $1,165,688 |
| $25,000 | HMO | 509 | 74 | 14.5% (11.7% to 17.9%) | $994,837 |
| $25,000 | PPO | 504 | 82 | 16.3% (13.3% to 19.7%) | $1,091,577 |
| $50,000 | EPO | 515 | 6 | 1.2% (0.5% to 2.5%) | $77,622 |
| $50,000 | HDHP | 471 | 13 | 2.8% (1.6% to 4.7%) | $210,536 |
| $50,000 | HMO | 509 | 11 | 2.2% (1.2% to 3.8%) | $141,937 |
| $50,000 | PPO | 504 | 10 | 2.0% (1.1% to 3.6%) | $112,090 |

## Who ended up above the attachment

Members grouped by paid dollars for service through 2026-10-31, then checked for service through 2026-12-30. Approaching means at least 50% of the attachment but not above it. This looks back by service date: claims for early dates were also added later, so it is not what a watch list would have shown then, and the shares are not a forecast. Synthetic data.

| Attachment | Position at cutoff | Members | Above by latest date | Share |
| --- | --- | ---: | ---: | ---: |
| $25,000 | above | 153 | 153 | 100.0% |
| $25,000 | approaching | 335 | 84 | 25.1% |
| $25,000 | below | 1496 | 71 | 4.7% |
| $25,000 | no claim yet | 15 | 1 | 6.7% |
| $50,000 | above | 12 | 12 | 100.0% |
| $50,000 | approaching | 141 | 17 | 12.1% |
| $50,000 | below | 1831 | 11 | 0.6% |
| $50,000 | no claim yet | 15 | 0 | 0.0% |

## Stop-loss what-if: later paid repeats

Service year 2026, with and without later paid claims that follow an earlier paid claim on the same member, procedure and service date. Check these before counting the dollars toward an attachment. Repeat services can be legitimate, so the second column is not a corrected figure. Synthetic data; illustrative attachments.

| Attachment | Members above | Above without repeats | Paid above | Paid above without repeats |
| --- | ---: | ---: | ---: | ---: |
| $25,000 | 309 | 298 | $4,093,899 | $3,774,656 |
| $50,000 | 40 | 34 | $542,186 | $444,367 |

Above $25,000 only with those claims: MBR-0257, MBR-0598, MBR-1150, MBR-0076, MBR-1012, MBR-0115, MBR-0458, MBR-1705, MBR-1305, MBR-0573 and 1 more.

Above $50,000 only with those claims: MBR-1973, MBR-1155, MBR-0371, MBR-1695, MBR-0743, MBR-0200.

## New above an attachment with the latest batch

Members who are above the attachment in service year 2026 only once batch CLM-61230-B04 is counted. A batch can carry back-dated service, so new means new to this store, not newly incurred. Synthetic data; illustrative attachments, not a notification rule.

| Attachment | Member | Paid before batch | Added by batch | Paid now |
| --- | --- | ---: | ---: | ---: |
| $25,000 | none | - | - | - |
| $50,000 | none | - | - | - |

## What the dollars are for members above the attachment

Members above $50,000 paid in service year 2026: 40, with $2,542,186 paid in total (all of it, not only the part above the attachment). The group is picked by paid dollars, so costly procedures are expected to lead it. It does not show why anyone crossed. Top five procedures, synthetic data.

| Procedure | Paid for this group | Share of group's paid | Share of everyone else's paid | Members in group with it |
| --- | ---: | ---: | ---: | ---: |
| 27447 | $2,437,484 | 95.9% | 79.6% | 40 |
| 43239 | $58,091 | 2.3% | 9.6% | 29 |
| 99285 | $22,905 | 0.9% | 4.9% | 23 |
| 70450 | $11,685 | 0.5% | 3.0% | 19 |
| 99214 | $3,471 | 0.1% | 0.8% | 21 |

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 533 | 43239 (13%), 99285 (12%), 99213 (11%) |
| out-of-network provider | 523 | 80053 (12%), 43239 (11%), 99285 (11%) |
| missing prior authorization | 501 | 85025 (12%), 99213 (11%), 43239 (11%) |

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
| 27447 | 1373 | $24,887 | $19,001,220 | 14.8% |
| 43239 | 1768 | $2,077 | $2,062,270 | 14.6% |
| 99285 | 1751 | $1,051 | $1,055,681 | 13.3% |
| 70450 | 1681 | $652 | $632,086 | 12.7% |
| 99214 | 1674 | $169 | $161,170 | 13.3% |

## Member utilization

1979 of 1999 synthetic members have 3+ claims and account for 99.8% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1200 | 21 | $21,984 |
| MBR-0220 | 19 | $27,042 |
| MBR-1025 | 18 | $86,078 |
| MBR-1583 | 18 | $50,008 |
| MBR-1276 | 18 | $13,981 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 582 | not medically necessary | 136 |
| HDHP | 548 | out-of-network provider | 127 |
| HMO | 590 | not medically necessary | 141 |
| PPO | 554 | not medically necessary | 138 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| HMO | 4297 | 13.7% | 12.7% to 14.8% | no |
| EPO | 4295 | 13.6% | 12.6% to 14.6% | no |
| PPO | 4119 | 13.5% | 12.4% to 14.5% | no |
| HDHP | 4049 | 13.5% | 12.5% to 14.6% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $255 | $1,529 | $1,608 | $1,650 | $1,395 | $1,614 |
| HDHP | $320 | $1,821 | $1,701 | $1,856 | $1,673 | $1,909 |
| HMO | $278 | $1,733 | $1,750 | $1,528 | $1,620 | $1,548 |
| PPO | $258 | $1,368 | $1,605 | $1,375 | $1,735 | $1,763 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.6%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

![Procedure denial rates](procedure_denial_intervals.png)

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1781 | 13.3% | 11.8% to 15.0% | no |
| 43239 | 1768 | 14.6% | 13.1% to 16.4% | no |
| 99285 | 1751 | 13.3% | 11.8% to 15.0% | no |
| 99213 | 1713 | 13.7% | 12.1% to 15.4% | no |
| 80053 | 1695 | 13.5% | 11.9% to 15.2% | no |
| 70450 | 1681 | 12.7% | 11.2% to 14.3% | no |
| 99214 | 1674 | 13.3% | 11.8% to 15.0% | no |
| 85025 | 1666 | 13.8% | 12.2% to 15.5% | no |
| 97110 | 1658 | 13.0% | 11.4% to 14.7% | no |
| 27447 | 1373 | 14.8% | 13.0% to 16.8% | no |

## Denial-reason mix by procedure

Among 2274 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 31.849, df = 36, p = 0.6664, Cramer's V = 0.0592. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1509 | 22.4% | 15.5% | $1,617 |
| 27447 | 1170 | 22.8% | 15.3% | $19,181 |
| 93000 | 1544 | 22.3% | 15.3% | $77 |
| 99213 | 1479 | 22.7% | 15.2% | $93 |
| 99285 | 1518 | 22.4% | 15.2% | $820 |
| 97110 | 1443 | 22.4% | 15.1% | $93 |
| 99214 | 1451 | 22.5% | 15.0% | $131 |
| 80053 | 1467 | 22.1% | 14.9% | $62 |
| 85025 | 1437 | 22.3% | 14.9% | $41 |
| 70450 | 1468 | 22.8% | 14.9% | $506 |

## Member denial experience

Members with 3+ claims (1979). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 637 | 32.2% |
| 1 denial | 722 | 36.5% |
| 2+ denials | 620 | 31.3% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2988 | 378 | 12.7% | out-of-network provider |
| 18-29 | 2617 | 343 | 13.1% | missing prior authorization |
| 30-44 | 2741 | 359 | 13.1% | out-of-network provider |
| 45-59 | 2754 | 387 | 14.1% | not medically necessary |
| 60-74 | 2871 | 386 | 13.4% | not medically necessary |
| 75+ | 2789 | 421 | 15.1% | missing prior authorization |

## Denial-reason shift, latest two ended months

Each reason's share of all claims, 2026-10 (5,508 claims) to 2026-11 (4,830 claims), with a 95% interval for the change. Several reasons are tested at once without adjustment and claims from one member are treated as independent, so read an interval that excludes zero as a prompt to look, not a finding. Synthetic data.

| Reason | 2026-10 | 2026-11 | Change (points) | 95% interval (points) |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 190 (3.45%) | 114 (2.36%) | -1.09 | -1.74 to -0.44 |
| duplicate claim | 77 (1.40%) | 95 (1.97%) | +0.57 | +0.07 to +1.08 |
| out-of-network provider | 194 (3.52%) | 148 (3.06%) | -0.46 | -1.15 to +0.24 |
| not medically necessary | 182 (3.30%) | 139 (2.88%) | -0.43 | -1.09 to +0.25 |
| timely filing exceeded | 149 (2.71%) | 151 (3.13%) | +0.42 | -0.23 to +1.08 |

## What moved paid dollars, latest two ended months

![Paid change bridge](paid_change_bridge.png)

Paid went from $7,233,946 on 5,508 claims (2026-10) to $7,108,878 on 4,830 claims (2026-11). The three parts add up to the change (rounding aside). Synthetic data: monthly claim volume follows how batches were generated and months differ in length, so do not read volume as utilization.

| Part | Paid dollars |
| --- | ---: |
| Claim volume | -$890,453 |
| Procedure mix | $678,569 |
| Paid per claim within procedure (includes denial changes) | $86,816 |
| Total change | -$125,068 |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +505.9% | +477.6% | +1.42 pp |
| 2026-10 | +40.7% | +33.1% | +1.04 pp |
| 2026-11 | -12.3% | -1.7% | -0.98 pp |

## Potential duplicate services

477 groups share a member, procedure and service date (review queue, not a quality failure).

| Member | Procedure | Date | Claims | Paid |
| --- | --- | --- | ---: | ---: |
| MBR-1973 | 27447 | 2026-10-13 | 3 | $55,302 |
| MBR-0743 | 27447 | 2026-08-29 | 2 | $54,807 |
| MBR-1155 | 27447 | 2026-11-03 | 2 | $43,752 |
| MBR-1733 | 27447 | 2026-10-01 | 2 | $42,544 |
| MBR-0327 | 27447 | 2026-11-03 | 2 | $40,452 |

## Cost by age band

![Average paid by age band](age_band_costs.png)

![Monthly billed vs paid](monthly_financials.png)

![Denial rate by service month](monthly_denial_rate.png)

![Denial reasons](denial_reasons.png)

Synthetic data generated by `healthdata.claims.ClaimGenerator`. Codes, plan types and payment rules are illustrative examples, not authoritative coding or adjudication logic. Not medical, financial or insurance advice.

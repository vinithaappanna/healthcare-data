# Healthcare Data - claims pipeline report

Generated 2026-12-29 07:47 UTC. All data is synthetic - no real member, patient or plan information.

**16280 claims** in store. Billed $40,833,709, paid $22,784,868, denied 2225 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table). 2026-12 is month to date (latest stored service date: 2026-12-28). Do not compare that total with a full month.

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
| 2026-10 | 5351 | $12,978,341 | $9,841,428 | $7,092,593 | 14.6% |
| 2026-11 | 4676 | $12,287,429 | $9,377,646 | $6,867,500 | 13.5% |
| 2026-12 | 1339 | $3,567,526 | $2,676,589 | $1,869,052 | 13.5% |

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
| 2026-08 | 646 | 4.0% | 29 / 31 |
| 2026-09 | 3914 | 24.0% | 30 / 30 |
| 2026-10 (largest) | 5351 | 32.9% | 31 / 31 |
| 2026-11 | 4676 | 28.7% | 30 / 30 |
| 2026-12 | 1339 | 8.2% | 28 / 31 |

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
| 2026-10 | generated | 3746 | 70.5% | 14.9% |
| 2026-10 | regenerated | 1571 | 29.5% | 12.0% |
| 2026-11 | generated | 3635 | 78.0% | 13.8% |
| 2026-11 | regenerated | 1022 | 21.9% | 10.6% |
| 2026-12 | generated | 1339 | 100.0% | 13.5% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2883 | $2,535 | $4,213,021 | 13.2% |
| J06.9 | Acute upper respiratory infection | 2812 | $2,466 | $3,887,648 | 13.9% |
| Z00.00 | General adult medical exam | 2196 | $3,136 | $3,885,525 | 14.4% |
| M54.5 | Low back pain | 2854 | $2,373 | $3,883,427 | 13.5% |
| E11.9 | Type 2 diabetes without complications | 2749 | $2,337 | $3,508,272 | 13.5% |
| R51 | Headache | 2786 | $2,336 | $3,406,976 | 13.8% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| I10 | 2883 | 13.2% | 12.0% to 14.4% | no |
| M54.5 | 2854 | 13.5% | 12.3% to 14.8% | no |
| J06.9 | 2812 | 13.9% | 12.6% to 15.2% | no |
| R51 | 2786 | 13.8% | 12.5% to 15.1% | no |
| E11.9 | 2749 | 13.5% | 12.3% to 14.8% | no |
| Z00.00 | 2196 | 14.4% | 13.0% to 15.9% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 43239 | 323 | 15.5% | $377,666 |
| J06.9 | 93000 | 322 | 12.1% | $18,560 |
| R51 | 80053 | 314 | 11.8% | $14,906 |
| I10 | 93000 | 309 | 15.5% | $17,469 |
| M54.5 | 80053 | 308 | 14.0% | $13,615 |
| I10 | 99214 | 307 | 12.0% | $30,206 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 12467 | 76.6% | $30,866,072 | $20,207,675 |
| adjusted | 1588 | 9.8% | $3,948,816 | $2,577,194 |
| denied | 2225 | 13.7% | $6,018,820 | $0 |

## Leading denial reason by month

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 522 | missing prior authorization | 26.1% |
| 2026-10 | 780 | missing prior authorization | 24.2% |
| 2026-11 | 630 | out-of-network provider | 23.5% |
| 2026-12 | 181 | not medically necessary | 27.1% |

## Denial reasons

- not medically necessary (517)
- out-of-network provider (515)
- missing prior authorization (493)
- timely filing exceeded (463)
- duplicate claim (237)

## Plan mix

- HMO: 4184
- EPO: 4175
- PPO: 3993
- HDHP: 3928

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| HMO | 4184 | 13.9% | 55.1% |
| EPO | 4175 | 13.6% | 54.0% |
| PPO | 3993 | 13.7% | 55.6% |
| HDHP | 3928 | 13.5% | 58.6% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 3448 | 22.5% | 16.2% |
| HMO | 3604 | 23.0% | 15.6% |
| EPO | 3607 | 23.0% | 14.9% |
| HDHP | 3396 | 22.4% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $6,018,820.43 | 14.7% |
| Network discount | $7,909,172.85 | 19.4% |
| Member share | $4,120,847.70 | 10.1% |
| Plan paid | $22,784,868.13 | 55.8% |
| Total billed | $40,833,709.11 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 3993 | $148.64 | $2,545.01 | $32,531.73 |
| HMO | 4184 | $148.92 | $2,682.78 | $32,438.69 |
| HDHP | 3928 | $152.88 | $2,730.51 | $32,410.75 |
| EPO | 4175 | $148.16 | $2,606.02 | $31,997.74 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 16280 claims: chi2 = 0.201, df = 3, p = 0.9775. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 16280 claims: chi2 = 9.252, df = 5, p = 0.0994. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1999 members with claims: mean 8.144, variance 8.533, variance-to-mean ratio 1.048. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61118-B03-000014 | 85025 | 79.58 | 52.52 | 1.52x |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.52 | 1.52x |
| CLM-61121-B09-000026 | 85025 | 79.64 | 52.52 | 1.52x |
| CLM-61126-B01-000009 | 85025 | 79.83 | 52.52 | 1.52x |
| CLM-61208-B04-000046 | 85025 | 79.86 | 52.52 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 4175 | 13.6% | 1,802,586.73 | 17.6% |
| HMO | 4184 | 13.9% | 1,608,148.29 | 15.3% |
| PPO | 3993 | 13.7% | 1,411,523.46 | 14.4% |
| HDHP | 3928 | 13.5% | 1,196,561.95 | 11.7% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 956 | 43.0% | 2,856,311.12 |
| clinical review | 517 | 23.2% | 1,282,133.24 |
| network / coverage | 515 | 23.2% | 1,371,939.59 |
| billing error | 237 | 10.7% | 508,436.48 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 12467 | 12467 | 84.9% | 77.5% |
| adjusted | 1588 | 1588 | 84.8% | 78.0% |
| denied | 2225 | 1989 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 binomial standard errors from the rate across all claims with valid service dates. Cells under 20 claims contribute to that overall rate but are not screened. The screen treats claims as independent and does not adjust for testing many cells. Flags are prompts to investigate, not findings. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 493 | $1,447,293 | 24.1% | $2,936 |
| timely filing exceeded | 463 | $1,409,018 | 23.4% | $3,043 |
| out-of-network provider | 515 | $1,371,940 | 22.8% | $2,664 |
| not medically necessary | 517 | $1,282,133 | 21.3% | $2,480 |
| duplicate claim | 237 | $508,436 | 8.5% | $2,145 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 461 (489 later claims)
- Later claims denied as duplicate: 237
- Later claims still paid: 235 ($463,553 to review)
- Claims denied as duplicate with no matching original: 0
- Of the later paid claims, 206 ($432,827) follow an earlier paid claim in the group; 29 ($30,726) have no earlier paid claim, so they are not a second payment in this store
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
| same billed and diagnosis | 103 | $214,433 |
| different billed | 103 | $218,395 |

Where the later paid dollars sit, by procedure. Later means a higher claim ID in the same group. Paid is what to review, not a confirmed overpayment. Claim list: `python scripts/query.py duppaid --csv`.

| Procedure | Later paid claims | Paid to review | Share of paid to review |
| --- | ---: | ---: | ---: |
| 27447 | 24 | $398,318 | 85.9% |
| 43239 | 18 | $23,045 | 5.0% |
| 99285 | 26 | $17,800 | 3.8% |
| 70450 | 34 | $14,631 | 3.2% |
| 99214 | 22 | $2,530 | 0.5% |
| 97110 | 24 | $1,909 | 0.4% |
| 93000 | 24 | $1,847 | 0.4% |
| 80053 | 25 | $1,292 | 0.3% |
| 99213 | 14 | $1,279 | 0.3% |
| 85025 | 24 | $902 | 0.2% |

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 5 | 0.2% | $15,735 | 0.1% |
| 2 claims | 22 | 1.1% | $85,364 | 0.4% |
| 3 claims | 45 | 2.2% | $211,929 | 0.9% |
| 4+ claims | 1927 | 96.4% | $22,471,840 | 98.6% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 4717 | 29.0% | $183,149 | 0.8% | 13.5% |
| $100-$999 | 7580 | 46.6% | $1,384,283 | 6.1% | 13.5% |
| $1,000-$9,999 | 2642 | 16.2% | $2,668,823 | 11.7% | 13.9% |
| $10,000+ | 1341 | 8.2% | $18,548,614 | 81.4% | 14.8% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 16,280 | 16,280 | yes |
| claims: plan mix | 16,280 | 16,280 | yes |
| claims: plan performance | 16,280 | 16,280 | yes |
| claims: age bands | 16,280 | 16,280 | yes |
| claims: cost per member | 16,280 | 16,280 | yes |
| billed $: monthly view | 40,833,709.11 | 40,833,709.11 | yes |
| allowed $: monthly view | 31,133,092.32 | 31,133,092.32 | yes |
| paid $: monthly view | 22,784,868.13 | 22,784,868.13 | yes |
| paid $: age bands | 22,784,868.13 | 22,784,868.13 | yes |
| billed $: waterfall components | 40,833,709.11 | 40,833,709.11 | yes |
| paid $: waterfall | 22,784,868.13 | 22,784,868.13 | yes |
| denied claims: monthly view | 2,225 | 2,225 | yes |
| denied claims: reasons | 2,225 | 2,225 | yes |
| denial follow-up: matchable denials | 2,225 | 2,225 | yes |
| denial follow-up: 30-day eligible denials | 2,015 | 2,015 | yes |
| denial follow-up: matches within 30 days | 285 | 285 | yes |
| claims by status: adjusted | 1,588 | 1,588 | yes |
| claims by status: denied | 2,225 | 2,225 | yes |
| claims by status: paid | 12,467 | 12,467 | yes |
| paid $ by status: adjusted | 2,577,193.5 | 2,577,193.5 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 20,207,674.63 | 20,207,674.63 | yes |
| denial follow-up: EPO eligible denials | 519 | 519 | yes |
| denial follow-up: EPO matches within 30 days | 86 | 86 | yes |
| denial follow-up: HDHP eligible denials | 481 | 481 | yes |
| denial follow-up: HDHP matches within 30 days | 65 | 65 | yes |
| denial follow-up: HMO eligible denials | 519 | 519 | yes |
| denial follow-up: HMO matches within 30 days | 69 | 69 | yes |
| denial follow-up: PPO eligible denials | 496 | 496 | yes |
| denial follow-up: PPO matches within 30 days | 65 | 65 | yes |
| duplicate denials with nothing paid on the service key | 30 | 30 | yes |
| stop-loss $25,000: watch list above | 296 | 296 | yes |
| stop-loss $25,000: plan split members | 1,999 | 1,999 | yes |
| stop-loss $25,000: plan split above | 296 | 296 | yes |
| stop-loss $25,000: plan split $ above | 3,898,985.22 | 3,898,985.22 | yes |
| stop-loss $25,000: duplicate what-if above | 296 | 296 | yes |
| stop-loss $25,000: procedure breakdown above | 296 | 296 | yes |
| stop-loss $25,000: lookback members | 1,999 | 1,999 | yes |
| stop-loss $25,000: lookback above by latest | 296 | 296 | yes |
| stop-loss $50,000: watch list above | 39 | 39 | yes |
| stop-loss $50,000: plan split members | 1,999 | 1,999 | yes |
| stop-loss $50,000: plan split above | 39 | 39 | yes |
| stop-loss $50,000: plan split $ above | 501,835.24 | 501,835.24 | yes |
| stop-loss $50,000: duplicate what-if above | 39 | 39 | yes |
| stop-loss $50,000: procedure breakdown above | 39 | 39 | yes |
| stop-loss $50,000: lookback members | 1,999 | 1,999 | yes |
| stop-loss $50,000: lookback above by latest | 39 | 39 | yes |
| out-of-pocket 2025: members | 55 | 55 | yes |
| out-of-pocket 2025: cost share $ | 4,817.14 | 4,817.14 | yes |
| out-of-pocket 2025: above $3,000 | 0 | 0 | yes |
| out-of-pocket 2025: above $6,000 | 0 | 0 | yes |
| out-of-pocket 2025: above $9,000 | 0 | 0 | yes |
| out-of-pocket 2026: members | 1,998 | 1,998 | yes |
| out-of-pocket 2026: cost share $ | 4,116,030.56 | 4,116,030.56 | yes |
| out-of-pocket 2026: above $3,000 | 520 | 520 | yes |
| out-of-pocket 2026: above $6,000 | 210 | 210 | yes |
| out-of-pocket 2026: above $9,000 | 65 | 65 | yes |
| out-of-pocket $3,000 / $25,000 before: members above | 296 | 296 | yes |
| out-of-pocket $3,000 / $25,000 before: $ above | 3,898,985.22 | 3,898,985.22 | yes |
| out-of-pocket $3,000 / $25,000 after: members above | 335 | 335 | yes |
| out-of-pocket $3,000 / $25,000 after: $ above | 5,049,950.61 | 5,049,950.61 | yes |
| out-of-pocket $3,000 / $50,000 before: members above | 39 | 39 | yes |
| out-of-pocket $3,000 / $50,000 before: $ above | 501,835.24 | 501,835.24 | yes |
| out-of-pocket $3,000 / $50,000 after: members above | 54 | 54 | yes |
| out-of-pocket $3,000 / $50,000 after: $ above | 839,833.73 | 839,833.73 | yes |
| out-of-pocket $6,000 / $25,000 before: members above | 296 | 296 | yes |
| out-of-pocket $6,000 / $25,000 before: $ above | 3,898,985.22 | 3,898,985.22 | yes |
| out-of-pocket $6,000 / $25,000 after: members above | 301 | 301 | yes |
| out-of-pocket $6,000 / $25,000 after: $ above | 4,395,502.91 | 4,395,502.91 | yes |
| out-of-pocket $6,000 / $50,000 before: members above | 39 | 39 | yes |
| out-of-pocket $6,000 / $50,000 before: $ above | 501,835.24 | 501,835.24 | yes |
| out-of-pocket $6,000 / $50,000 after: members above | 49 | 49 | yes |
| out-of-pocket $6,000 / $50,000 after: $ above | 702,853.16 | 702,853.16 | yes |
| out-of-pocket $9,000 / $25,000 before: members above | 296 | 296 | yes |
| out-of-pocket $9,000 / $25,000 before: $ above | 3,898,985.22 | 3,898,985.22 | yes |
| out-of-pocket $9,000 / $25,000 after: members above | 296 | 296 | yes |
| out-of-pocket $9,000 / $25,000 after: $ above | 4,074,565.41 | 4,074,565.41 | yes |
| out-of-pocket $9,000 / $50,000 before: members above | 39 | 39 | yes |
| out-of-pocket $9,000 / $50,000 before: $ above | 501,835.24 | 501,835.24 | yes |
| out-of-pocket $9,000 / $50,000 after: members above | 41 | 41 | yes |
| out-of-pocket $9,000 / $50,000 after: $ above | 603,104.67 | 603,104.67 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 11143 |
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
| HDHP | 471 | 3928 | 8.34 | $12,758 |
| HMO | 509 | 4184 | 8.22 | $11,372 |
| PPO | 504 | 3993 | 7.92 | $10,814 |
| EPO | 515 | 4175 | 8.11 | $10,753 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0825 | 7 | 5 | 71.4% |
| MBR-1168 | 8 | 5 | 62.5% |
| MBR-0800 | 10 | 5 | 50.0% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-0296 | 12 | 5 | 41.7% |

## Later paid services after a denial: 30-day view

Latest stored service date: 2026-12-28. The table excludes denials less than 30 calendar days before that date. A match is a paid claim for the same member and procedure on a strictly later service date within 30 days.

Claims are not linked; an observed match could be a new visit, not a resubmission or recovery. The cutoff does not establish coverage or enrollment. Synthetic data only.

| Denial reason | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible |
| --- | ---: | ---: | ---: | ---: |
| out-of-network provider | 476 | 39 | 72 | 15.13% |
| not medically necessary | 466 | 51 | 51 | 10.94% |
| missing prior authorization | 447 | 46 | 72 | 16.11% |
| timely filing exceeded | 418 | 45 | 56 | 13.40% |
| duplicate claim | 208 | 29 | 34 | 16.35% |
| All reasons | 2,015 | 210 | 285 | 14.14% |

The 285 matched denials point to 278 distinct nearest paid member/procedure/date keys. 7 of those keys match more than one denial, covering 14 denials. A key is a grouping of service records, not a claim link or a count of visits.

26 matched denials had more than one distinct candidate paid date within 30 days. The nearest date is used for timing; that choice does not identify which paid claim, if any, relates to the denial.

### By plan of the denied claim

Same eligible denials, split by the plan on the denied claim. The later match may carry a different plan. Reason and month mix can differ between plans, so do not read a gap as a plan effect. The 95% Wilson interval treats denials as independent, but members can have several, so it is likely narrower than it should be. Overlapping intervals do not show that plans are the same.

| Plan | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible | 95% interval |
| --- | ---: | ---: | ---: | ---: | ---: |
| EPO | 519 | 49 | 86 | 16.57% | 13.6% to 20.0% |
| HDHP | 481 | 51 | 65 | 13.51% | 10.8% to 16.9% |
| HMO | 519 | 61 | 69 | 13.29% | 10.6% to 16.5% |
| PPO | 496 | 49 | 65 | 13.10% | 10.4% to 16.4% |

### Cumulative matches on the same eligible denials

All rows use the same 30-day eligible cohort. The shorter windows do not add recent denials. A match at day 7 also counts at day 14 and day 30, so do not add the rows.

| Days after denied service | Eligible denials | Denials with later paid match | Share of eligible |
| ---: | ---: | ---: | ---: |
| 7 | 2,015 | 82 | 4.07% |
| 14 | 2,015 | 153 | 7.59% |
| 30 | 2,015 | 285 | 14.14% |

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
| 2026-09 | 522 | 0 | 89 | 17.05% |
| 2026-10 | 780 | 0 | 129 | 16.54% |
| 2026-11 | 601 | 29 | 61 | 10.15% |
| 2026-12 | 0 | 181 | 0 | n/a |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 1142 | $28,372,283 | $21,908,574 | 77.2% |
| 70450 | 1429 | $936,709 | $723,685 | 77.3% |
| 99213 | 1428 | $171,555 | $132,539 | 77.3% |
| 97110 | 1391 | $167,009 | $129,558 | 77.6% |
| 99214 | 1409 | $237,318 | $184,106 | 77.6% |
| 99285 | 1472 | $1,556,652 | $1,208,053 | 77.6% |

## Paid-amount concentration

Share of total paid (16280 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 163 | 17.2% |
| top 5% | 814 | 65.6% |
| top 10% | 1628 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Stop-loss sensitivity by service year

Paid dollars above a per-member attachment point, adding up each member's claims within one service calendar year. Illustrative synthetic data: not a quote, contract terms or a forecast. A year's months with claims and latest service date do not show the year is complete.

| Service year | Months with claims | Latest service date | Members | Attachment | Members above | Paid above | Share of year's paid |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 2025 | 2 | 2025-12-30 | 60 | $10,000 | 1 | $7,067 | 19.9% |
| 2025 | 2 | 2025-12-30 | 60 | $25,000 | 0 | $0 | 0.0% |
| 2025 | 2 | 2025-12-30 | 60 | $50,000 | 0 | $0 | 0.0% |
| 2026 | 12 | 2026-12-28 | 1999 | $10,000 | 792 | $12,112,569 | 53.2% |
| 2026 | 12 | 2026-12-28 | 1999 | $25,000 | 296 | $3,898,985 | 17.1% |
| 2026 | 12 | 2026-12-28 | 1999 | $50,000 | 39 | $501,835 | 2.2% |

## Stop-loss watch list

![Paid per member with attachment lines](member_paid_distribution.png)

Members by paid dollars in service year 2026, latest stored service date 2026-12-28. Approaching means at least 50% of the attachment but not above it. Illustrative synthetic data: not contract terms, and it does not predict who will cross. Member list: `python scripts/query.py stopwatch --csv`.

| Attachment | Members above | Members approaching |
| --- | ---: | ---: |
| $25,000 | 296 | 454 |
| $50,000 | 39 | 257 |

## Out-of-pocket limit screen

![Cost share per member with limit lines](cost_share_distribution.png)

Each member's cost share (allowed minus paid on non-denied claims) added up within a service year and compared with hypothetical annual limits. The synthetic generator applies no deductible or limit, so a member above one is not an adjudication error. Denied claims are left out. A year may be only partly covered. Not plan terms. Command: `python scripts/query.py oopscreen`.

| Service year | Members | Limit | Members above | Cost share above limit | Largest member cost share |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2025 | 55 | $3,000 | 0 | $0 | $1,755 |
| 2025 | 55 | $6,000 | 0 | $0 | $1,755 |
| 2025 | 55 | $9,000 | 0 | $0 | $1,755 |
| 2026 | 1998 | $3,000 | 520 | $1,596,024 | $25,964 |
| 2026 | 1998 | $6,000 | 210 | $548,248 | $25,964 |
| 2026 | 1998 | $9,000 | 65 | $175,589 | $25,964 |

## Out-of-pocket limit and stop-loss together

Service year 2026. What if the plan had absorbed cost share above a hypothetical out-of-pocket limit? That amount is added to each member's paid dollars, then compared with the stop-loss attachments. It assumes every such dollar counts toward the attachment, which a real contract may not. Synthetic data; not plan or contract terms.

| Limit | Attachment | Members above: as paid | Members above: with limit | Dollars above: as paid | Dollars above: with limit |
| ---: | ---: | ---: | ---: | ---: | ---: |
| $3,000 | $25,000 | 296 | 335 | $3,898,985 | $5,049,951 |
| $3,000 | $50,000 | 39 | 54 | $501,835 | $839,834 |
| $6,000 | $25,000 | 296 | 301 | $3,898,985 | $4,395,503 |
| $6,000 | $50,000 | 39 | 49 | $501,835 | $702,853 |
| $9,000 | $25,000 | 296 | 296 | $3,898,985 | $4,074,565 |
| $9,000 | $50,000 | 39 | 41 | $501,835 | $603,105 |

## Members above an attachment by plan

Service year 2026. Share of members with a claim whose paid dollars are above the attachment, with a 95% interval. Overlapping intervals are weak evidence of a real difference between plans. There is no enrollment data, so this is not a rate per enrolled member. Synthetic data; illustrative attachments.

| Attachment | Plan | Members with claims | Above | Share above (95% interval) | Paid above |
| --- | --- | ---: | ---: | ---: | ---: |
| $25,000 | EPO | 515 | 65 | 12.6% (10.0% to 15.8%) | $813,900 |
| $25,000 | HDHP | 471 | 83 | 17.6% (14.4% to 21.3%) | $1,088,297 |
| $25,000 | HMO | 509 | 71 | 13.9% (11.2% to 17.2%) | $960,269 |
| $25,000 | PPO | 504 | 77 | 15.3% (12.4% to 18.7%) | $1,036,519 |
| $50,000 | EPO | 515 | 6 | 1.2% (0.5% to 2.5%) | $77,413 |
| $50,000 | HDHP | 471 | 12 | 2.5% (1.5% to 4.4%) | $172,505 |
| $50,000 | HMO | 509 | 11 | 2.2% (1.2% to 3.8%) | $140,562 |
| $50,000 | PPO | 504 | 10 | 2.0% (1.1% to 3.6%) | $111,356 |

## Who ended up above the attachment

Members grouped by paid dollars for service through 2026-10-31, then checked for service through 2026-12-28. Approaching means at least 50% of the attachment but not above it. This looks back by service date: claims for early dates were also added later, so it is not what a watch list would have shown then, and the shares are not a forecast. Synthetic data.

| Attachment | Position at cutoff | Members | Above by latest date | Share |
| --- | --- | ---: | ---: | ---: |
| $25,000 | above | 150 | 150 | 100.0% |
| $25,000 | approaching | 337 | 75 | 22.3% |
| $25,000 | below | 1495 | 70 | 4.7% |
| $25,000 | no claim yet | 17 | 1 | 5.9% |
| $50,000 | above | 11 | 11 | 100.0% |
| $50,000 | approaching | 139 | 18 | 12.9% |
| $50,000 | below | 1832 | 10 | 0.5% |
| $50,000 | no claim yet | 17 | 0 | 0.0% |

## Stop-loss what-if: later paid repeats

Service year 2026, with and without later paid claims that follow an earlier paid claim on the same member, procedure and service date. Check these before counting the dollars toward an attachment. Repeat services can be legitimate, so the second column is not a corrected figure. Synthetic data; illustrative attachments.

| Attachment | Members above | Above without repeats | Paid above | Paid above without repeats |
| --- | ---: | ---: | ---: | ---: |
| $25,000 | 296 | 285 | $3,898,985 | $3,580,737 |
| $50,000 | 39 | 33 | $501,835 | $404,795 |

Above $25,000 only with those claims: MBR-0257, MBR-0598, MBR-1150, MBR-0076, MBR-1012, MBR-0115, MBR-0458, MBR-1705, MBR-1305, MBR-0573 and 1 more.

Above $50,000 only with those claims: MBR-1973, MBR-1155, MBR-0371, MBR-1695, MBR-0743, MBR-0200.

## New above an attachment with the latest batch

Members who are above the attachment in service year 2026 only once batch CLM-61229-B01 is counted. A batch can carry back-dated service, so new means new to this store, not newly incurred. Synthetic data; illustrative attachments, not a notification rule.

| Attachment | Member | Paid before batch | Added by batch | Paid now |
| --- | --- | ---: | ---: | ---: |
| $25,000 | MBR-1556 | $1,763 | $26,307 | $28,071 |
| $25,000 | MBR-0118 | $1,570 | $26,074 | $27,644 |
| $25,000 | MBR-0039 | $1,072 | $24,397 | $25,469 |
| $50,000 | none | - | - | - |

## What the dollars are for members above the attachment

Members above $50,000 paid in service year 2026: 39, with $2,451,835 paid in total (all of it, not only the part above the attachment). The group is picked by paid dollars, so costly procedures are expected to lead it. It does not show why anyone crossed. Top five procedures, synthetic data.

| Procedure | Paid for this group | Share of group's paid | Share of everyone else's paid | Members in group with it |
| --- | ---: | ---: | ---: | ---: |
| 27447 | $2,355,896 | 96.1% | 79.7% | 39 |
| 43239 | $52,321 | 2.1% | 9.5% | 26 |
| 99285 | $22,171 | 0.9% | 4.9% | 23 |
| 70450 | $10,332 | 0.4% | 3.0% | 17 |
| 99214 | $3,354 | 0.1% | 0.8% | 21 |

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 517 | 43239 (13%), 99285 (12%), 99213 (11%) |
| out-of-network provider | 515 | 43239 (12%), 80053 (11%), 99285 (11%) |
| missing prior authorization | 493 | 85025 (12%), 99213 (11%), 43239 (11%) |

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
| 27447 | 1341 | $24,881 | $18,548,614 | 14.8% |
| 43239 | 1716 | $2,074 | $1,993,861 | 14.9% |
| 99285 | 1698 | $1,052 | $1,025,142 | 13.3% |
| 70450 | 1637 | $653 | $615,945 | 12.7% |
| 99214 | 1629 | $169 | $156,446 | 13.5% |

## Member utilization

1972 of 1999 synthetic members have 3+ claims and account for 99.6% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1200 | 20 | $21,198 |
| MBR-1583 | 18 | $50,008 |
| MBR-0220 | 18 | $27,042 |
| MBR-1276 | 18 | $13,981 |
| MBR-1709 | 17 | $58,727 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 568 | missing prior authorization | 133 |
| HDHP | 532 | out-of-network provider | 125 |
| HMO | 580 | not medically necessary | 138 |
| PPO | 545 | not medically necessary | 135 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| HMO | 4184 | 13.9% | 12.8% to 14.9% | no |
| EPO | 4175 | 13.6% | 12.6% to 14.7% | no |
| PPO | 3993 | 13.7% | 12.6% to 14.8% | no |
| HDHP | 3928 | 13.5% | 12.5% to 14.6% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $254 | $1,553 | $1,549 | $1,655 | $1,427 | $1,618 |
| HDHP | $321 | $1,845 | $1,722 | $1,820 | $1,663 | $1,957 |
| HMO | $274 | $1,772 | $1,742 | $1,536 | $1,625 | $1,568 |
| PPO | $254 | $1,379 | $1,625 | $1,401 | $1,706 | $1,747 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.7%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1729 | 13.5% | 11.9% to 15.2% | no |
| 43239 | 1716 | 14.9% | 13.3% to 16.7% | no |
| 99285 | 1698 | 13.3% | 11.8% to 15.0% | no |
| 99213 | 1656 | 13.8% | 12.2% to 15.5% | no |
| 80053 | 1644 | 13.4% | 11.9% to 15.2% | no |
| 70450 | 1637 | 12.7% | 11.2% to 14.4% | no |
| 85025 | 1629 | 13.8% | 12.2% to 15.5% | no |
| 99214 | 1629 | 13.5% | 11.9% to 15.2% | no |
| 97110 | 1601 | 13.1% | 11.6% to 14.9% | no |
| 27447 | 1341 | 14.8% | 13.0% to 16.8% | no |

## Denial-reason mix by procedure

Among 2225 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 30.725, df = 36, p = 0.7174, Cramer's V = 0.0588. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1460 | 22.4% | 15.4% | $1,614 |
| 93000 | 1496 | 22.2% | 15.4% | $77 |
| 27447 | 1142 | 22.8% | 15.3% | $19,184 |
| 99213 | 1428 | 22.7% | 15.2% | $93 |
| 99285 | 1472 | 22.4% | 15.1% | $821 |
| 97110 | 1391 | 22.4% | 15.0% | $93 |
| 99214 | 1409 | 22.4% | 15.0% | $131 |
| 85025 | 1405 | 22.3% | 15.0% | $41 |
| 80053 | 1423 | 22.1% | 14.9% | $62 |
| 70450 | 1429 | 22.7% | 14.9% | $506 |

## Member denial experience

Members with 3+ claims (1972). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 650 | 33.0% |
| 1 denial | 721 | 36.6% |
| 2+ denials | 601 | 30.5% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2898 | 369 | 12.7% | out-of-network provider |
| 18-29 | 2526 | 333 | 13.2% | missing prior authorization |
| 30-44 | 2669 | 356 | 13.3% | out-of-network provider |
| 45-59 | 2682 | 379 | 14.1% | out-of-network provider |
| 60-74 | 2782 | 373 | 13.4% | not medically necessary |
| 75+ | 2723 | 415 | 15.2% | missing prior authorization |

## Denial-reason shift, latest two ended months

Each reason's share of all claims, 2026-10 (5,351 claims) to 2026-11 (4,676 claims), with a 95% interval for the change. Several reasons are tested at once without adjustment and claims from one member are treated as independent, so read an interval that excludes zero as a prompt to look, not a finding. Synthetic data.

| Reason | 2026-10 | 2026-11 | Change (points) | 95% interval (points) |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 189 (3.53%) | 110 (2.35%) | -1.18 | -1.84 to -0.52 |
| duplicate claim | 76 (1.42%) | 92 (1.97%) | +0.55 | +0.04 to +1.07 |
| not medically necessary | 179 (3.35%) | 132 (2.82%) | -0.52 | -1.20 to +0.16 |
| timely filing exceeded | 148 (2.77%) | 148 (3.17%) | +0.40 | -0.26 to +1.08 |
| out-of-network provider | 188 (3.51%) | 148 (3.17%) | -0.35 | -1.05 to +0.36 |

## What moved paid dollars, latest two ended months

Paid went from $7,092,593 on 5,351 claims (2026-10) to $6,867,500 on 4,676 claims (2026-11). The three parts add up to the change (rounding aside). Synthetic data: monthly claim volume follows how batches were generated and months differ in length, so do not read volume as utilization.

| Part | Paid dollars |
| --- | ---: |
| Claim volume | -$894,693 |
| Procedure mix | $577,668 |
| Paid per claim within procedure (includes denial changes) | $91,932 |
| Total change | -$225,093 |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +505.9% | +477.6% | +1.42 pp |
| 2026-10 | +36.7% | +30.5% | +1.24 pp |
| 2026-11 | -12.6% | -3.2% | -1.10 pp |

## Potential duplicate services

461 groups share a member, procedure and service date (review queue, not a quality failure).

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

![Denial reasons](denial_reasons.png)

Synthetic data generated by `healthdata.claims.ClaimGenerator`. Codes, plan types and payment rules are illustrative examples, not authoritative coding or adjudication logic. Not medical, financial or insurance advice.

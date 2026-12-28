# Healthcare Data - claims pipeline report

Generated 2026-12-28 21:44 UTC. All data is synthetic - no real member, patient or plan information.

**16160 claims** in store. Billed $40,413,512, paid $22,531,520, denied 2207 overall.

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
| 2026-09 | 3913 | $9,414,784 | $7,243,003 | $5,436,178 | 13.3% |
| 2026-10 | 5313 | $12,918,238 | $9,801,819 | $7,061,413 | 14.5% |
| 2026-11 | 4636 | $12,082,764 | $9,223,635 | $6,741,886 | 13.5% |
| 2026-12 | 1298 | $3,432,404 | $2,568,026 | $1,772,498 | 13.6% |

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
| 2026-09 | 3913 | 24.2% | 30 / 30 |
| 2026-10 (largest) | 5313 | 32.9% | 31 / 31 |
| 2026-11 | 4636 | 28.7% | 30 / 30 |
| 2026-12 | 1298 | 8.0% | 28 / 31 |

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
| 2026-09 | generated | 2315 | 59.9% | 12.9% |
| 2026-09 | regenerated | 1553 | 40.2% | 11.5% |
| 2026-10 | generated | 3708 | 70.2% | 14.9% |
| 2026-10 | regenerated | 1571 | 29.8% | 12.0% |
| 2026-11 | generated | 3595 | 77.9% | 13.9% |
| 2026-11 | regenerated | 1022 | 22.1% | 10.6% |
| 2026-12 | generated | 1298 | 100.0% | 13.6% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2860 | $2,536 | $4,182,418 | 13.1% |
| M54.5 | Low back pain | 2834 | $2,374 | $3,857,509 | 13.6% |
| Z00.00 | General adult medical exam | 2182 | $3,129 | $3,843,947 | 14.4% |
| J06.9 | Acute upper respiratory infection | 2790 | $2,435 | $3,787,394 | 13.9% |
| E11.9 | Type 2 diabetes without complications | 2732 | $2,341 | $3,504,292 | 13.5% |
| R51 | Headache | 2762 | $2,323 | $3,355,962 | 13.7% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| I10 | 2860 | 13.1% | 11.9% to 14.4% | no |
| M54.5 | 2834 | 13.6% | 12.3% to 14.9% | no |
| J06.9 | 2790 | 13.9% | 12.7% to 15.3% | no |
| R51 | 2762 | 13.7% | 12.4% to 15.0% | no |
| E11.9 | 2732 | 13.5% | 12.2% to 14.8% | no |
| Z00.00 | 2182 | 14.4% | 13.0% to 16.0% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 319 | 12.2% | $18,381 |
| R51 | 43239 | 319 | 15.4% | $373,947 |
| R51 | 80053 | 312 | 11.9% | $14,804 |
| I10 | 93000 | 307 | 15.3% | $17,409 |
| M54.5 | 80053 | 304 | 13.8% | $13,375 |
| E11.9 | 99213 | 302 | 14.2% | $20,739 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 12382 | 76.6% | $30,512,706 | $19,983,704 |
| adjusted | 1571 | 9.7% | $3,910,944 | $2,547,816 |
| denied | 2207 | 13.7% | $5,989,863 | $0 |

## Leading denial reason by month

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 521 | missing prior authorization | 25.9% |
| 2026-10 | 773 | missing prior authorization | 24.2% |
| 2026-11 | 625 | out-of-network provider | 23.7% |
| 2026-12 | 176 | not medically necessary | 27.3% |

## Denial reasons

- not medically necessary (515)
- out-of-network provider (512)
- missing prior authorization (487)
- timely filing exceeded (459)
- duplicate claim (234)

## Plan mix

- HMO: 4156
- EPO: 4141
- PPO: 3971
- HDHP: 3892

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| HMO | 4156 | 13.9% | 55.1% |
| EPO | 4141 | 13.6% | 53.9% |
| PPO | 3971 | 13.6% | 55.5% |
| HDHP | 3892 | 13.5% | 58.5% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 3430 | 22.5% | 16.2% |
| HMO | 3579 | 22.9% | 15.6% |
| EPO | 3578 | 23.0% | 14.9% |
| HDHP | 3366 | 22.4% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $5,989,863.06 | 14.8% |
| Network discount | $7,814,930.14 | 19.3% |
| Member share | $4,077,199.16 | 10.1% |
| Plan paid | $22,531,519.96 | 55.8% |
| Total billed | $40,413,512.32 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 3971 | $148.64 | $2,545.72 | $32,555.66 |
| HMO | 4156 | $148.89 | $2,667.53 | $32,381.86 |
| HDHP | 3892 | $152.88 | $2,733.94 | $32,235.32 |
| EPO | 4141 | $148.02 | $2,596.73 | $32,048.91 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 16160 claims: chi2 = 0.264, df = 3, p = 0.9666. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 16160 claims: chi2 = 9.444, df = 5, p = 0.0926. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1999 members with claims: mean 8.084, variance 8.436, variance-to-mean ratio 1.044. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.38 | 1.53x |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.38 | 1.52x |
| CLM-61118-B03-000014 | 85025 | 79.58 | 52.38 | 1.52x |
| CLM-61121-B09-000026 | 85025 | 79.64 | 52.38 | 1.52x |
| CLM-61124-B07-000025 | 85025 | 79.43 | 52.38 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 4141 | 13.6% | 1,798,577.15 | 17.7% |
| HMO | 4156 | 13.9% | 1,586,237.41 | 15.3% |
| PPO | 3971 | 13.6% | 1,409,840.14 | 14.5% |
| HDHP | 3892 | 13.5% | 1,195,208.36 | 11.8% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 946 | 42.9% | 2,832,166.70 |
| clinical review | 515 | 23.3% | 1,281,190.11 |
| network / coverage | 512 | 23.2% | 1,370,081.40 |
| billing error | 234 | 10.6% | 506,424.85 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 12382 | 12382 | 84.9% | 77.5% |
| adjusted | 1571 | 1571 | 84.8% | 78.0% |
| denied | 2207 | 1974 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 binomial standard errors from the rate across all claims with valid service dates. Cells under 20 claims contribute to that overall rate but are not screened. The screen treats claims as independent and does not adjust for testing many cells. Flags are prompts to investigate, not findings. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 487 | $1,424,650 | 23.8% | $2,925 |
| timely filing exceeded | 459 | $1,407,516 | 23.5% | $3,066 |
| out-of-network provider | 512 | $1,370,081 | 22.9% | $2,676 |
| not medically necessary | 515 | $1,281,190 | 21.4% | $2,488 |
| duplicate claim | 234 | $506,425 | 8.5% | $2,164 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 458 (486 later claims)
- Later claims denied as duplicate: 234
- Later claims still paid: 235 ($463,553 to review)
- Claims denied as duplicate with no matching original: 0
- Of the later paid claims, 206 ($432,827) follow an earlier paid claim in the group; 29 ($30,726) have no earlier paid claim, so they are not a second payment in this store
- Duplicate denials where no claim on that member/procedure/date has any paid amount: 29 claims in 28 groups ($57,853 billed)

The last line includes single-claim groups counted above, so do not add them. It is a prompt to check the denial, not evidence it was wrong: an original could sit outside this store. Billed is not an amount owed.

What else is on those service keys (one row per group):

| Other claims in the group | Groups |
| --- | ---: |
| out-of-network provider | 9 |
| timely filing exceeded | 8 |
| missing prior authorization | 6 |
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
| 2 claims | 24 | 1.2% | $85,846 | 0.4% |
| 3 claims | 45 | 2.2% | $214,357 | 0.9% |
| 4+ claims | 1925 | 96.3% | $22,215,581 | 98.6% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 4689 | 29.0% | $182,203 | 0.8% | 13.4% |
| $100-$999 | 7519 | 46.5% | $1,375,450 | 6.1% | 13.5% |
| $1,000-$9,999 | 2626 | 16.2% | $2,657,405 | 11.8% | 13.9% |
| $10,000+ | 1326 | 8.2% | $18,316,461 | 81.3% | 14.9% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 16,160 | 16,160 | yes |
| claims: plan mix | 16,160 | 16,160 | yes |
| claims: plan performance | 16,160 | 16,160 | yes |
| claims: age bands | 16,160 | 16,160 | yes |
| claims: cost per member | 16,160 | 16,160 | yes |
| billed $: monthly view | 40,413,512.32 | 40,413,512.32 | yes |
| allowed $: monthly view | 30,814,263.37 | 30,814,263.37 | yes |
| paid $: monthly view | 22,531,519.96 | 22,531,519.96 | yes |
| paid $: age bands | 22,531,519.96 | 22,531,519.96 | yes |
| billed $: waterfall components | 40,413,512.32 | 40,413,512.32 | yes |
| paid $: waterfall | 22,531,519.96 | 22,531,519.96 | yes |
| denied claims: monthly view | 2,207 | 2,207 | yes |
| denied claims: reasons | 2,207 | 2,207 | yes |
| denial follow-up: matchable denials | 2,207 | 2,207 | yes |
| denial follow-up: 30-day eligible denials | 2,003 | 2,003 | yes |
| denial follow-up: matches within 30 days | 274 | 274 | yes |
| claims by status: adjusted | 1,571 | 1,571 | yes |
| claims by status: denied | 2,207 | 2,207 | yes |
| claims by status: paid | 12,382 | 12,382 | yes |
| paid $ by status: adjusted | 2,547,815.9 | 2,547,815.9 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 19,983,704.06 | 19,983,704.06 | yes |
| denial follow-up: EPO eligible denials | 516 | 516 | yes |
| denial follow-up: EPO matches within 30 days | 81 | 81 | yes |
| denial follow-up: HDHP eligible denials | 477 | 477 | yes |
| denial follow-up: HDHP matches within 30 days | 62 | 62 | yes |
| denial follow-up: HMO eligible denials | 516 | 516 | yes |
| denial follow-up: HMO matches within 30 days | 67 | 67 | yes |
| denial follow-up: PPO eligible denials | 494 | 494 | yes |
| denial follow-up: PPO matches within 30 days | 64 | 64 | yes |
| duplicate denials with nothing paid on the service key | 29 | 29 | yes |
| stop-loss $25,000: watch list above | 292 | 292 | yes |
| stop-loss $25,000: plan split members | 1,999 | 1,999 | yes |
| stop-loss $25,000: plan split above | 292 | 292 | yes |
| stop-loss $25,000: plan split $ above | 3,815,011.01 | 3,815,011.01 | yes |
| stop-loss $25,000: duplicate what-if above | 292 | 292 | yes |
| stop-loss $25,000: procedure breakdown above | 292 | 292 | yes |
| stop-loss $25,000: lookback members | 1,999 | 1,999 | yes |
| stop-loss $25,000: lookback above by latest | 292 | 292 | yes |
| stop-loss $50,000: watch list above | 37 | 37 | yes |
| stop-loss $50,000: plan split members | 1,999 | 1,999 | yes |
| stop-loss $50,000: plan split above | 37 | 37 | yes |
| stop-loss $50,000: plan split $ above | 485,605.67 | 485,605.67 | yes |
| stop-loss $50,000: duplicate what-if above | 37 | 37 | yes |
| stop-loss $50,000: procedure breakdown above | 37 | 37 | yes |
| stop-loss $50,000: lookback members | 1,999 | 1,999 | yes |
| stop-loss $50,000: lookback above by latest | 37 | 37 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 11023 |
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
| HDHP | 471 | 3892 | 8.26 | $12,610 |
| HMO | 509 | 4156 | 8.17 | $11,220 |
| PPO | 504 | 3971 | 7.88 | $10,736 |
| EPO | 515 | 4141 | 8.04 | $10,622 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-1168 | 8 | 5 | 62.5% |
| MBR-0800 | 10 | 5 | 50.0% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-0296 | 12 | 5 | 41.7% |
| MBR-0961 | 12 | 5 | 41.7% |

## Later paid services after a denial: 30-day view

Latest stored service date: 2026-12-28. The table excludes denials less than 30 calendar days before that date. A match is a paid claim for the same member and procedure on a strictly later service date within 30 days.

Claims are not linked; an observed match could be a new visit, not a resubmission or recovery. The cutoff does not establish coverage or enrollment. Synthetic data only.

| Denial reason | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible |
| --- | ---: | ---: | ---: | ---: |
| out-of-network provider | 474 | 38 | 72 | 15.19% |
| not medically necessary | 465 | 50 | 48 | 10.32% |
| missing prior authorization | 442 | 45 | 68 | 15.38% |
| timely filing exceeded | 416 | 43 | 54 | 12.98% |
| duplicate claim | 206 | 28 | 32 | 15.53% |
| All reasons | 2,003 | 204 | 274 | 13.68% |

The 274 matched denials point to 268 distinct nearest paid member/procedure/date keys. 6 of those keys match more than one denial, covering 12 denials. A key is a grouping of service records, not a claim link or a count of visits.

25 matched denials had more than one distinct candidate paid date within 30 days. The nearest date is used for timing; that choice does not identify which paid claim, if any, relates to the denial.

### By plan of the denied claim

Same eligible denials, split by the plan on the denied claim. The later match may carry a different plan. Reason and month mix can differ between plans, so do not read a gap as a plan effect. The 95% Wilson interval treats denials as independent, but members can have several, so it is likely narrower than it should be. Overlapping intervals do not show that plans are the same.

| Plan | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible | 95% interval |
| --- | ---: | ---: | ---: | ---: | ---: |
| EPO | 516 | 47 | 81 | 15.70% | 12.8% to 19.1% |
| HDHP | 477 | 49 | 62 | 13.00% | 10.3% to 16.3% |
| HMO | 516 | 61 | 67 | 12.98% | 10.4% to 16.2% |
| PPO | 494 | 47 | 64 | 12.96% | 10.3% to 16.2% |

### Cumulative matches on the same eligible denials

All rows use the same 30-day eligible cohort. The shorter windows do not add recent denials. A match at day 7 also counts at day 14 and day 30, so do not add the rows.

| Days after denied service | Eligible denials | Denials with later paid match | Share of eligible |
| ---: | ---: | ---: | ---: |
| 7 | 2,003 | 79 | 3.94% |
| 14 | 2,003 | 148 | 7.39% |
| 30 | 2,003 | 274 | 13.68% |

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
| 2026-09 | 521 | 0 | 87 | 16.70% |
| 2026-10 | 773 | 0 | 122 | 15.78% |
| 2026-11 | 597 | 28 | 59 | 9.88% |
| 2026-12 | 0 | 176 | 0 | n/a |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 1128 | $28,013,225 | $21,636,690 | 77.2% |
| 99213 | 1419 | $170,363 | $131,581 | 77.2% |
| 70450 | 1420 | $931,152 | $719,511 | 77.3% |
| 99214 | 1394 | $234,741 | $182,080 | 77.6% |
| 97110 | 1381 | $165,726 | $128,564 | 77.6% |
| 99285 | 1463 | $1,547,117 | $1,200,511 | 77.6% |

## Paid-amount concentration

Share of total paid (16160 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 162 | 17.3% |
| top 5% | 808 | 65.7% |
| top 10% | 1616 | 85.2% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Stop-loss sensitivity by service year

Paid dollars above a per-member attachment point, adding up each member's claims within one service calendar year. Illustrative synthetic data: not a quote, contract terms or a forecast. A year's months with claims and latest service date do not show the year is complete.

| Service year | Months with claims | Latest service date | Members | Attachment | Members above | Paid above | Share of year's paid |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 2025 | 2 | 2025-12-30 | 60 | $10,000 | 1 | $7,067 | 19.9% |
| 2025 | 2 | 2025-12-30 | 60 | $25,000 | 0 | $0 | 0.0% |
| 2025 | 2 | 2025-12-30 | 60 | $50,000 | 0 | $0 | 0.0% |
| 2026 | 12 | 2026-12-28 | 1999 | $10,000 | 786 | $11,933,570 | 53.0% |
| 2026 | 12 | 2026-12-28 | 1999 | $25,000 | 292 | $3,815,011 | 17.0% |
| 2026 | 12 | 2026-12-28 | 1999 | $50,000 | 37 | $485,606 | 2.2% |

## Stop-loss watch list

![Paid per member with attachment lines](member_paid_distribution.png)

Members by paid dollars in service year 2026, latest stored service date 2026-12-28. Approaching means at least 50% of the attachment but not above it. Illustrative synthetic data: not contract terms, and it does not predict who will cross. Member list: `python scripts/query.py stopwatch --csv`.

| Attachment | Members above | Members approaching |
| --- | ---: | ---: |
| $25,000 | 292 | 452 |
| $50,000 | 37 | 255 |

## Out-of-pocket limit screen

Each member's cost share (allowed minus paid on non-denied claims) added up within a service year and compared with hypothetical annual limits. The synthetic generator applies no deductible or limit, so a member above one is not an adjudication error. Denied claims are left out. A year may be only partly covered. Not plan terms. Command: `python scripts/query.py oopscreen`.

| Service year | Members | Limit | Members above | Cost share above limit | Largest member cost share |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2025 | 55 | $3,000 | 0 | $0 | $1,755 |
| 2025 | 55 | $6,000 | 0 | $0 | $1,755 |
| 2025 | 55 | $9,000 | 0 | $0 | $1,755 |
| 2026 | 1998 | $3,000 | 517 | $1,567,826 | $25,964 |
| 2026 | 1998 | $6,000 | 206 | $533,643 | $25,964 |
| 2026 | 1998 | $9,000 | 64 | $167,543 | $25,964 |

## Out-of-pocket limit and stop-loss together

Service year 2026. What if the plan had absorbed cost share above a hypothetical out-of-pocket limit? That amount is added to each member's paid dollars, then compared with the stop-loss attachments. It assumes every such dollar counts toward the attachment, which a real contract may not. Synthetic data; not plan or contract terms.

| Limit | Attachment | Members above: as paid | Members above: with limit | Dollars above: as paid | Dollars above: with limit |
| ---: | ---: | ---: | ---: | ---: | ---: |
| $3,000 | $25,000 | 292 | 330 | $3,815,011 | $4,940,003 |
| $3,000 | $50,000 | 37 | 52 | $485,606 | $799,495 |
| $6,000 | $25,000 | 292 | 297 | $3,815,011 | $4,298,372 |
| $6,000 | $50,000 | 37 | 47 | $485,606 | $668,514 |
| $9,000 | $25,000 | 292 | 292 | $3,815,011 | $3,982,545 |
| $9,000 | $50,000 | 37 | 39 | $485,606 | $574,973 |

## Members above an attachment by plan

Service year 2026. Share of members with a claim whose paid dollars are above the attachment, with a 95% interval. Overlapping intervals are weak evidence of a real difference between plans. There is no enrollment data, so this is not a rate per enrolled member. Synthetic data; illustrative attachments.

| Attachment | Plan | Members with claims | Above | Share above (95% interval) | Paid above |
| --- | --- | ---: | ---: | ---: | ---: |
| $25,000 | EPO | 515 | 65 | 12.6% (10.0% to 15.8%) | $802,213 |
| $25,000 | HDHP | 471 | 82 | 17.4% (14.3% to 21.1%) | $1,047,723 |
| $25,000 | HMO | 509 | 69 | 13.6% (10.9% to 16.8%) | $942,277 |
| $25,000 | PPO | 504 | 76 | 15.1% (12.2% to 18.5%) | $1,022,798 |
| $50,000 | EPO | 515 | 5 | 1.0% (0.4% to 2.3%) | $70,939 |
| $50,000 | HDHP | 471 | 11 | 2.3% (1.3% to 4.1%) | $163,701 |
| $50,000 | HMO | 509 | 11 | 2.2% (1.2% to 3.8%) | $139,813 |
| $50,000 | PPO | 504 | 10 | 2.0% (1.1% to 3.6%) | $111,154 |

## Who ended up above the attachment

Members grouped by paid dollars for service through 2026-10-31, then checked for service through 2026-12-28. Approaching means at least 50% of the attachment but not above it. This looks back by service date: claims for early dates were also added later, so it is not what a watch list would have shown then, and the shares are not a forecast. Synthetic data.

| Attachment | Position at cutoff | Members | Above by latest date | Share |
| --- | --- | ---: | ---: | ---: |
| $25,000 | above | 149 | 149 | 100.0% |
| $25,000 | approaching | 338 | 75 | 22.2% |
| $25,000 | below | 1495 | 67 | 4.5% |
| $25,000 | no claim yet | 17 | 1 | 5.9% |
| $50,000 | above | 11 | 11 | 100.0% |
| $50,000 | approaching | 138 | 17 | 12.3% |
| $50,000 | below | 1833 | 9 | 0.5% |
| $50,000 | no claim yet | 17 | 0 | 0.0% |

## Stop-loss what-if: later paid repeats

Service year 2026, with and without later paid claims that follow an earlier paid claim on the same member, procedure and service date. Check these before counting the dollars toward an attachment. Repeat services can be legitimate, so the second column is not a corrected figure. Synthetic data; illustrative attachments.

| Attachment | Members above | Above without repeats | Paid above | Paid above without repeats |
| --- | ---: | ---: | ---: | ---: |
| $25,000 | 292 | 281 | $3,815,011 | $3,496,847 |
| $50,000 | 37 | 31 | $485,606 | $388,642 |

Above $25,000 only with those claims: MBR-0257, MBR-0598, MBR-1150, MBR-0076, MBR-1012, MBR-0115, MBR-0458, MBR-1705, MBR-1305, MBR-0573 and 1 more.

Above $50,000 only with those claims: MBR-1973, MBR-1155, MBR-0371, MBR-1695, MBR-0743, MBR-0200.

## New above an attachment with the latest batch

Members who are above the attachment in service year 2026 only once batch CLM-61228-B04 is counted. A batch can carry back-dated service, so new means new to this store, not newly incurred. Synthetic data; illustrative attachments, not a notification rule.

| Attachment | Member | Paid before batch | Added by batch | Paid now |
| --- | --- | ---: | ---: | ---: |
| $25,000 | MBR-1323 | $17,705 | $15,889 | $33,593 |
| $25,000 | MBR-0965 | $15,142 | $16,090 | $31,232 |
| $50,000 | none | - | - | - |

## What the dollars are for members above the attachment

Members above $50,000 paid in service year 2026: 37, with $2,335,606 paid in total (all of it, not only the part above the attachment). The group is picked by paid dollars, so costly procedures are expected to lead it. It does not show why anyone crossed. Top five procedures, synthetic data.

| Procedure | Paid for this group | Share of group's paid | Share of everyone else's paid | Members in group with it |
| --- | ---: | ---: | ---: | ---: |
| 27447 | $2,249,889 | 96.3% | 79.6% | 37 |
| 43239 | $44,967 | 1.9% | 9.6% | 24 |
| 99285 | $20,658 | 0.9% | 4.9% | 22 |
| 70450 | $9,879 | 0.4% | 3.0% | 16 |
| 99214 | $3,247 | 0.1% | 0.7% | 20 |

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 515 | 43239 (13%), 99285 (12%), 99213 (11%) |
| out-of-network provider | 512 | 43239 (12%), 80053 (12%), 99285 (11%) |
| missing prior authorization | 487 | 85025 (12%), 99213 (12%), 43239 (11%) |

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
| 27447 | 1326 | $24,876 | $18,316,461 | 14.9% |
| 43239 | 1707 | $2,075 | $1,987,824 | 14.8% |
| 99285 | 1689 | $1,052 | $1,018,731 | 13.4% |
| 70450 | 1627 | $653 | $612,453 | 12.7% |
| 99214 | 1610 | $169 | $154,685 | 13.4% |

## Member utilization

1970 of 1999 synthetic members have 3+ claims and account for 99.6% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1200 | 19 | $21,113 |
| MBR-1583 | 18 | $50,008 |
| MBR-0220 | 18 | $27,042 |
| MBR-1276 | 18 | $13,981 |
| MBR-0784 | 17 | $47,846 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 563 | not medically necessary | 132 |
| HDHP | 526 | out-of-network provider | 125 |
| HMO | 577 | not medically necessary | 138 |
| PPO | 541 | not medically necessary | 135 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| HMO | 4156 | 13.9% | 12.9% to 15.0% | no |
| EPO | 4141 | 13.6% | 12.6% to 14.7% | no |
| PPO | 3971 | 13.6% | 12.6% to 14.7% | no |
| HDHP | 3892 | 13.5% | 12.5% to 14.6% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $254 | $1,541 | $1,541 | $1,628 | $1,433 | $1,622 |
| HDHP | $323 | $1,820 | $1,735 | $1,804 | $1,673 | $1,948 |
| HMO | $275 | $1,790 | $1,736 | $1,489 | $1,634 | $1,539 |
| PPO | $255 | $1,381 | $1,638 | $1,387 | $1,711 | $1,733 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.7%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1711 | 13.4% | 11.9% to 15.1% | no |
| 43239 | 1707 | 14.8% | 13.2% to 16.5% | no |
| 99285 | 1689 | 13.4% | 11.8% to 15.1% | no |
| 99213 | 1647 | 13.8% | 12.3% to 15.6% | no |
| 80053 | 1634 | 13.5% | 11.9% to 15.2% | no |
| 70450 | 1627 | 12.7% | 11.2% to 14.4% | no |
| 85025 | 1619 | 13.7% | 12.1% to 15.4% | no |
| 99214 | 1610 | 13.4% | 11.8% to 15.2% | no |
| 97110 | 1590 | 13.1% | 11.6% to 14.9% | no |
| 27447 | 1326 | 14.9% | 13.1% to 17.0% | no |

## Denial-reason mix by procedure

Among 2207 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 31.885, df = 36, p = 0.6647, Cramer's V = 0.0601. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1455 | 22.4% | 15.4% | $1,615 |
| 27447 | 1128 | 22.8% | 15.3% | $19,181 |
| 93000 | 1481 | 22.2% | 15.3% | $77 |
| 99213 | 1419 | 22.8% | 15.2% | $93 |
| 99285 | 1463 | 22.4% | 15.1% | $821 |
| 99214 | 1394 | 22.4% | 15.0% | $131 |
| 97110 | 1381 | 22.4% | 15.0% | $93 |
| 80053 | 1414 | 22.1% | 15.0% | $62 |
| 85025 | 1398 | 22.3% | 14.9% | $41 |
| 70450 | 1420 | 22.7% | 14.9% | $507 |

## Member denial experience

Members with 3+ claims (1970). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 651 | 33.1% |
| 1 denial | 724 | 36.8% |
| 2+ denials | 595 | 30.2% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2875 | 364 | 12.7% | out-of-network provider |
| 18-29 | 2511 | 331 | 13.2% | missing prior authorization |
| 30-44 | 2646 | 354 | 13.4% | out-of-network provider |
| 45-59 | 2665 | 376 | 14.1% | out-of-network provider |
| 60-74 | 2767 | 371 | 13.4% | not medically necessary |
| 75+ | 2696 | 411 | 15.2% | missing prior authorization |

## Denial-reason shift, latest two ended months

Each reason's share of all claims, 2026-10 (5,313 claims) to 2026-11 (4,636 claims), with a 95% interval for the change. Several reasons are tested at once without adjustment and claims from one member are treated as independent, so read an interval that excludes zero as a prompt to look, not a finding. Synthetic data.

| Reason | 2026-10 | 2026-11 | Change (points) | 95% interval (points) |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 187 (3.52%) | 108 (2.33%) | -1.19 | -1.85 to -0.53 |
| duplicate claim | 75 (1.41%) | 91 (1.96%) | +0.55 | +0.05 to +1.08 |
| not medically necessary | 178 (3.35%) | 132 (2.85%) | -0.50 | -1.18 to +0.18 |
| timely filing exceeded | 147 (2.77%) | 146 (3.15%) | +0.38 | -0.28 to +1.06 |
| out-of-network provider | 186 (3.50%) | 148 (3.19%) | -0.31 | -1.01 to +0.41 |

## What moved paid dollars, latest two ended months

Paid went from $7,061,413 on 5,313 claims (2026-10) to $6,741,886 on 4,636 claims (2026-11). The three parts add up to the change (rounding aside). Synthetic data: monthly claim volume follows how batches were generated and months differ in length, so do not read volume as utilization.

| Part | Paid dollars |
| --- | ---: |
| Claim volume | -$899,788 |
| Procedure mix | $524,242 |
| Paid per claim within procedure (includes denial changes) | $56,020 |
| Total change | -$319,527 |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +505.7% | +477.6% | +1.40 pp |
| 2026-10 | +35.8% | +29.9% | +1.23 pp |
| 2026-11 | -12.7% | -4.5% | -1.07 pp |

## Potential duplicate services

458 groups share a member, procedure and service date (review queue, not a quality failure).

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

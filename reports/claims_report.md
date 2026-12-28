# Healthcare Data - claims pipeline report

Generated 2026-12-28 11:43 UTC. All data is synthetic - no real member, patient or plan information.

**16040 claims** in store. Billed $40,157,897, paid $22,401,480, denied 2195 overall.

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
| 2026-09 | 3912 | $9,414,667 | $7,242,895 | $5,436,096 | 13.3% |
| 2026-10 | 5270 | $12,826,747 | $9,732,547 | $7,003,377 | 14.6% |
| 2026-11 | 4605 | $12,046,941 | $9,193,679 | $6,714,883 | 13.5% |
| 2026-12 | 1253 | $3,304,221 | $2,468,460 | $1,727,578 | 13.5% |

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
| 2026-09 | 3912 | 24.4% | 30 / 30 |
| 2026-10 (largest) | 5270 | 32.9% | 31 / 31 |
| 2026-11 | 4605 | 28.7% | 30 / 30 |
| 2026-12 | 1253 | 7.8% | 28 / 31 |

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
| 2026-09 | generated | 2314 | 59.8% | 12.9% |
| 2026-09 | regenerated | 1553 | 40.2% | 11.5% |
| 2026-10 | generated | 3665 | 70.0% | 15.0% |
| 2026-10 | regenerated | 1571 | 30.0% | 12.0% |
| 2026-11 | generated | 3564 | 77.7% | 13.9% |
| 2026-11 | regenerated | 1022 | 22.3% | 10.6% |
| 2026-12 | generated | 1253 | 100.0% | 13.5% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2837 | $2,545 | $4,160,946 | 13.1% |
| M54.5 | Low back pain | 2821 | $2,369 | $3,848,371 | 13.6% |
| Z00.00 | General adult medical exam | 2165 | $3,110 | $3,788,195 | 14.4% |
| J06.9 | Acute upper respiratory infection | 2768 | $2,451 | $3,780,778 | 14.0% |
| E11.9 | Type 2 diabetes without complications | 2713 | $2,348 | $3,501,728 | 13.5% |
| R51 | Headache | 2736 | $2,327 | $3,321,463 | 13.7% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| I10 | 2837 | 13.1% | 11.9% to 14.4% | no |
| M54.5 | 2821 | 13.6% | 12.4% to 14.9% | no |
| J06.9 | 2768 | 14.0% | 12.8% to 15.4% | no |
| R51 | 2736 | 13.7% | 12.5% to 15.0% | no |
| E11.9 | 2713 | 13.5% | 12.3% to 14.8% | no |
| Z00.00 | 2165 | 14.4% | 13.0% to 16.0% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 43239 | 318 | 15.1% | $373,947 |
| J06.9 | 93000 | 317 | 12.3% | $18,293 |
| R51 | 80053 | 306 | 11.8% | $14,545 |
| I10 | 93000 | 305 | 15.4% | $17,267 |
| M54.5 | 80053 | 303 | 13.9% | $13,326 |
| M54.5 | 99285 | 301 | 16.3% | $175,547 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 12291 | 76.6% | $30,312,104 | $19,856,800 |
| adjusted | 1554 | 9.7% | $3,906,627 | $2,544,680 |
| denied | 2195 | 13.7% | $5,939,166 | $0 |

## Leading denial reason by month

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 521 | missing prior authorization | 25.9% |
| 2026-10 | 771 | missing prior authorization | 24.2% |
| 2026-11 | 622 | out-of-network provider | 23.8% |
| 2026-12 | 169 | not medically necessary | 26.0% |

## Denial reasons

- out-of-network provider (511)
- not medically necessary (510)
- missing prior authorization (487)
- timely filing exceeded (456)
- duplicate claim (231)

## Plan mix

- HMO: 4123
- EPO: 4104
- PPO: 3947
- HDHP: 3866

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| HMO | 4123 | 13.9% | 55.1% |
| EPO | 4104 | 13.5% | 54.1% |
| PPO | 3947 | 13.7% | 55.5% |
| HDHP | 3866 | 13.6% | 58.5% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 3406 | 22.5% | 16.2% |
| HMO | 3549 | 22.9% | 15.6% |
| EPO | 3549 | 22.9% | 15.0% |
| HDHP | 3341 | 22.4% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $5,939,166.32 | 14.8% |
| Network discount | $7,763,341.05 | 19.3% |
| Member share | $4,053,910.06 | 10.1% |
| Plan paid | $22,401,479.99 | 55.8% |
| Total billed | $40,157,897.42 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 3947 | $148.61 | $2,545.84 | $32,581.76 |
| HMO | 4123 | $149.09 | $2,669.06 | $32,382.92 |
| HDHP | 3866 | $152.89 | $2,757.72 | $32,250.40 |
| EPO | 4104 | $148.16 | $2,596.13 | $31,957.35 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 16040 claims: chi2 = 0.324, df = 3, p = 0.9554. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 16040 claims: chi2 = 8.435, df = 5, p = 0.1339. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1999 members with claims: mean 8.024, variance 8.263, variance-to-mean ratio 1.03. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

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
| EPO | 4104 | 13.5% | 1,748,333.80 | 17.4% |
| HMO | 4123 | 13.9% | 1,585,929.33 | 15.4% |
| PPO | 3947 | 13.7% | 1,409,840.14 | 14.5% |
| HDHP | 3866 | 13.6% | 1,195,063.05 | 11.8% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 943 | 43.0% | 2,805,639.12 |
| network / coverage | 511 | 23.3% | 1,369,971.99 |
| clinical review | 510 | 23.2% | 1,257,441.12 |
| billing error | 231 | 10.5% | 506,114.09 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 12291 | 12291 | 84.9% | 77.5% |
| adjusted | 1554 | 1554 | 84.7% | 78.0% |
| denied | 2195 | 1965 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 binomial standard errors from the rate across all claims with valid service dates. Cells under 20 claims contribute to that overall rate but are not screened. The screen treats claims as independent and does not adjust for testing many cells. Flags are prompts to investigate, not findings. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 487 | $1,424,650 | 24.0% | $2,925 |
| timely filing exceeded | 456 | $1,380,989 | 23.2% | $3,028 |
| out-of-network provider | 511 | $1,369,972 | 23.1% | $2,681 |
| not medically necessary | 510 | $1,257,441 | 21.2% | $2,466 |
| duplicate claim | 231 | $506,114 | 8.5% | $2,191 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 455 (482 later claims)
- Later claims denied as duplicate: 231
- Later claims still paid: 234 ($463,485 to review)
- Claims denied as duplicate with no matching original: 0
- Of the later paid claims, 205 ($432,759) follow an earlier paid claim in the group; 29 ($30,726) have no earlier paid claim, so they are not a second payment in this store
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
| same billed and diagnosis | 102 | $214,364 |
| different billed | 103 | $218,395 |

Where the later paid dollars sit, by procedure. Later means a higher claim ID in the same group. Paid is what to review, not a confirmed overpayment. Claim list: `python scripts/query.py duppaid --csv`.

| Procedure | Later paid claims | Paid to review | Share of paid to review |
| --- | ---: | ---: | ---: |
| 27447 | 24 | $398,318 | 85.9% |
| 43239 | 18 | $23,045 | 5.0% |
| 99285 | 26 | $17,800 | 3.8% |
| 70450 | 34 | $14,631 | 3.2% |
| 99214 | 22 | $2,530 | 0.5% |
| 93000 | 24 | $1,847 | 0.4% |
| 97110 | 23 | $1,840 | 0.4% |
| 80053 | 25 | $1,292 | 0.3% |
| 99213 | 14 | $1,279 | 0.3% |
| 85025 | 24 | $902 | 0.2% |

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 5 | 0.2% | $15,735 | 0.1% |
| 2 claims | 24 | 1.2% | $85,846 | 0.4% |
| 3 claims | 48 | 2.4% | $218,203 | 1.0% |
| 4+ claims | 1922 | 96.2% | $22,081,695 | 98.6% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 4647 | 29.0% | $180,294 | 0.8% | 13.5% |
| $100-$999 | 7464 | 46.5% | $1,366,185 | 6.1% | 13.6% |
| $1,000-$9,999 | 2612 | 16.3% | $2,643,068 | 11.8% | 13.9% |
| $10,000+ | 1317 | 8.2% | $18,211,933 | 81.3% | 14.9% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 16,040 | 16,040 | yes |
| claims: plan mix | 16,040 | 16,040 | yes |
| claims: plan performance | 16,040 | 16,040 | yes |
| claims: age bands | 16,040 | 16,040 | yes |
| claims: cost per member | 16,040 | 16,040 | yes |
| billed $: monthly view | 40,157,897.42 | 40,157,897.42 | yes |
| allowed $: monthly view | 30,615,362.38 | 30,615,362.38 | yes |
| paid $: monthly view | 22,401,479.99 | 22,401,479.99 | yes |
| paid $: age bands | 22,401,479.99 | 22,401,479.99 | yes |
| billed $: waterfall components | 40,157,897.42 | 40,157,897.42 | yes |
| paid $: waterfall | 22,401,479.99 | 22,401,479.99 | yes |
| denied claims: monthly view | 2,195 | 2,195 | yes |
| denied claims: reasons | 2,195 | 2,195 | yes |
| denial follow-up: matchable denials | 2,195 | 2,195 | yes |
| denial follow-up: 30-day eligible denials | 1,998 | 1,998 | yes |
| denial follow-up: matches within 30 days | 268 | 268 | yes |
| claims by status: adjusted | 1,554 | 1,554 | yes |
| claims by status: denied | 2,195 | 2,195 | yes |
| claims by status: paid | 12,291 | 12,291 | yes |
| paid $ by status: adjusted | 2,544,680.29 | 2,544,680.29 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 19,856,799.7 | 19,856,799.7 | yes |
| denial follow-up: EPO eligible denials | 512 | 512 | yes |
| denial follow-up: EPO matches within 30 days | 80 | 80 | yes |
| denial follow-up: HDHP eligible denials | 477 | 477 | yes |
| denial follow-up: HDHP matches within 30 days | 60 | 60 | yes |
| denial follow-up: HMO eligible denials | 515 | 515 | yes |
| denial follow-up: HMO matches within 30 days | 64 | 64 | yes |
| denial follow-up: PPO eligible denials | 494 | 494 | yes |
| denial follow-up: PPO matches within 30 days | 64 | 64 | yes |
| duplicate denials with nothing paid on the service key | 29 | 29 | yes |
| stop-loss $25,000: watch list above | 290 | 290 | yes |
| stop-loss $25,000: plan split members | 1,999 | 1,999 | yes |
| stop-loss $25,000: plan split above | 290 | 290 | yes |
| stop-loss $25,000: plan split $ above | 3,756,789.88 | 3,756,789.88 | yes |
| stop-loss $25,000: duplicate what-if above | 290 | 290 | yes |
| stop-loss $25,000: procedure breakdown above | 290 | 290 | yes |
| stop-loss $25,000: lookback members | 1,999 | 1,999 | yes |
| stop-loss $25,000: lookback above by latest | 290 | 290 | yes |
| stop-loss $50,000: watch list above | 36 | 36 | yes |
| stop-loss $50,000: plan split members | 1,999 | 1,999 | yes |
| stop-loss $50,000: plan split above | 36 | 36 | yes |
| stop-loss $50,000: plan split $ above | 463,675.6 | 463,675.6 | yes |
| stop-loss $50,000: duplicate what-if above | 36 | 36 | yes |
| stop-loss $50,000: procedure breakdown above | 36 | 36 | yes |
| stop-loss $50,000: lookback members | 1,999 | 1,999 | yes |
| stop-loss $50,000: lookback above by latest | 36 | 36 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 10903 |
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
| HDHP | 471 | 3866 | 8.21 | $12,588 |
| HMO | 509 | 4123 | 8.10 | $11,147 |
| PPO | 504 | 3947 | 7.83 | $10,680 |
| EPO | 515 | 4104 | 7.97 | $10,517 |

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
| out-of-network provider | 473 | 38 | 72 | 15.22% |
| not medically necessary | 464 | 46 | 46 | 9.91% |
| missing prior authorization | 442 | 45 | 67 | 15.16% |
| timely filing exceeded | 415 | 41 | 52 | 12.53% |
| duplicate claim | 204 | 27 | 31 | 15.20% |
| All reasons | 1,998 | 197 | 268 | 13.41% |

The 268 matched denials point to 262 distinct nearest paid member/procedure/date keys. 6 of those keys match more than one denial, covering 12 denials. A key is a grouping of service records, not a claim link or a count of visits.

24 matched denials had more than one distinct candidate paid date within 30 days. The nearest date is used for timing; that choice does not identify which paid claim, if any, relates to the denial.

### By plan of the denied claim

Same eligible denials, split by the plan on the denied claim. The later match may carry a different plan. Reason and month mix can differ between plans, so do not read a gap as a plan effect. The 95% Wilson interval treats denials as independent, but members can have several, so it is likely narrower than it should be. Overlapping intervals do not show that plans are the same.

| Plan | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible | 95% interval |
| --- | ---: | ---: | ---: | ---: | ---: |
| EPO | 512 | 43 | 80 | 15.62% | 12.7% to 19.0% |
| HDHP | 477 | 48 | 60 | 12.58% | 9.9% to 15.9% |
| HMO | 515 | 59 | 64 | 12.43% | 9.8% to 15.6% |
| PPO | 494 | 47 | 64 | 12.96% | 10.3% to 16.2% |

### Cumulative matches on the same eligible denials

All rows use the same 30-day eligible cohort. The shorter windows do not add recent denials. A match at day 7 also counts at day 14 and day 30, so do not add the rows.

| Days after denied service | Eligible denials | Denials with later paid match | Share of eligible |
| ---: | ---: | ---: | ---: |
| 7 | 1,998 | 78 | 3.90% |
| 14 | 1,998 | 144 | 7.21% |
| 30 | 1,998 | 268 | 13.41% |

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
| 2026-09 | 521 | 0 | 86 | 16.51% |
| 2026-10 | 771 | 0 | 120 | 15.56% |
| 2026-11 | 594 | 28 | 56 | 9.43% |
| 2026-12 | 0 | 169 | 0 | n/a |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 70450 | 1412 | $926,141 | $715,356 | 77.2% |
| 27447 | 1121 | $27,848,239 | $21,513,294 | 77.2% |
| 99213 | 1406 | $168,844 | $130,430 | 77.2% |
| 99214 | 1381 | $232,451 | $180,186 | 77.5% |
| 97110 | 1365 | $163,929 | $127,133 | 77.5% |
| 99285 | 1456 | $1,540,613 | $1,195,359 | 77.6% |

## Paid-amount concentration

Share of total paid (16040 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 161 | 17.3% |
| top 5% | 802 | 65.6% |
| top 10% | 1604 | 85.2% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Stop-loss sensitivity by service year

Paid dollars above a per-member attachment point, adding up each member's claims within one service calendar year. Illustrative synthetic data: not a quote, contract terms or a forecast. A year's months with claims and latest service date do not show the year is complete.

| Service year | Months with claims | Latest service date | Members | Attachment | Members above | Paid above | Share of year's paid |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 2025 | 2 | 2025-12-30 | 60 | $10,000 | 1 | $7,067 | 19.9% |
| 2025 | 2 | 2025-12-30 | 60 | $25,000 | 0 | $0 | 0.0% |
| 2025 | 2 | 2025-12-30 | 60 | $50,000 | 0 | $0 | 0.0% |
| 2026 | 12 | 2026-12-28 | 1999 | $10,000 | 783 | $11,838,969 | 52.9% |
| 2026 | 12 | 2026-12-28 | 1999 | $25,000 | 290 | $3,756,790 | 16.8% |
| 2026 | 12 | 2026-12-28 | 1999 | $50,000 | 36 | $463,676 | 2.1% |

## Stop-loss watch list

![Paid per member with attachment lines](member_paid_distribution.png)

Members by paid dollars in service year 2026, latest stored service date 2026-12-28. Approaching means at least 50% of the attachment but not above it. Illustrative synthetic data: not contract terms, and it does not predict who will cross. Member list: `python scripts/query.py stopwatch --csv`.

| Attachment | Members above | Members approaching |
| --- | ---: | ---: |
| $25,000 | 290 | 452 |
| $50,000 | 36 | 254 |

## Members above an attachment by plan

Service year 2026. Share of members with a claim whose paid dollars are above the attachment, with a 95% interval. Overlapping intervals are weak evidence of a real difference between plans. There is no enrollment data, so this is not a rate per enrolled member. Synthetic data; illustrative attachments.

| Attachment | Plan | Members with claims | Above | Share above (95% interval) | Paid above |
| --- | --- | ---: | ---: | ---: | ---: |
| $25,000 | EPO | 515 | 64 | 12.4% (9.9% to 15.6%) | $774,796 |
| $25,000 | HDHP | 471 | 82 | 17.4% (14.3% to 21.1%) | $1,045,873 |
| $25,000 | HMO | 509 | 69 | 13.6% (10.9% to 16.8%) | $924,062 |
| $25,000 | PPO | 504 | 75 | 14.9% (12.0% to 18.3%) | $1,012,059 |
| $50,000 | EPO | 515 | 5 | 1.0% (0.4% to 2.3%) | $50,001 |
| $50,000 | HDHP | 471 | 11 | 2.3% (1.3% to 4.1%) | $163,701 |
| $50,000 | HMO | 509 | 10 | 2.0% (1.1% to 3.6%) | $139,270 |
| $50,000 | PPO | 504 | 10 | 2.0% (1.1% to 3.6%) | $110,704 |

## Who ended up above the attachment

Members grouped by paid dollars for service through 2026-10-31, then checked for service through 2026-12-28. Approaching means at least 50% of the attachment but not above it. This looks back by service date: claims for early dates were also added later, so it is not what a watch list would have shown then, and the shares are not a forecast. Synthetic data.

| Attachment | Position at cutoff | Members | Above by latest date | Share |
| --- | --- | ---: | ---: | ---: |
| $25,000 | above | 148 | 148 | 100.0% |
| $25,000 | approaching | 337 | 74 | 22.0% |
| $25,000 | below | 1497 | 67 | 4.5% |
| $25,000 | no claim yet | 17 | 1 | 5.9% |
| $50,000 | above | 11 | 11 | 100.0% |
| $50,000 | approaching | 137 | 16 | 11.7% |
| $50,000 | below | 1834 | 9 | 0.5% |
| $50,000 | no claim yet | 17 | 0 | 0.0% |

## Stop-loss what-if: later paid repeats

Service year 2026, with and without later paid claims that follow an earlier paid claim on the same member, procedure and service date. Check these before counting the dollars toward an attachment. Repeat services can be legitimate, so the second column is not a corrected figure. Synthetic data; illustrative attachments.

| Attachment | Members above | Above without repeats | Paid above | Paid above without repeats |
| --- | ---: | ---: | ---: | ---: |
| $25,000 | 290 | 279 | $3,756,790 | $3,438,748 |
| $50,000 | 36 | 30 | $463,676 | $366,763 |

Above $25,000 only with those claims: MBR-0257, MBR-0598, MBR-1150, MBR-0076, MBR-1012, MBR-0115, MBR-0458, MBR-1705, MBR-1305, MBR-0573 and 1 more.

Above $50,000 only with those claims: MBR-1973, MBR-1155, MBR-0371, MBR-1695, MBR-0743, MBR-0200.

## New above an attachment with the latest batch

Members who are above the attachment in service year 2026 only once batch CLM-61228-B02 is counted. A batch can carry back-dated service, so new means new to this store, not newly incurred. Synthetic data; illustrative attachments, not a notification rule.

| Attachment | Member | Paid before batch | Added by batch | Paid now |
| --- | --- | ---: | ---: | ---: |
| $25,000 | MBR-1130 | $24,361 | $17,698 | $42,058 |
| $50,000 | none | - | - | - |

## What the dollars are for members above the attachment

Members above $50,000 paid in service year 2026: 36, with $2,263,676 paid in total (all of it, not only the part above the attachment). The group is picked by paid dollars, so costly procedures are expected to lead it. It does not show why anyone crossed. Top five procedures, synthetic data.

| Procedure | Paid for this group | Share of group's paid | Share of everyone else's paid | Members in group with it |
| --- | ---: | ---: | ---: | ---: |
| 27447 | $2,178,686 | 96.2% | 79.7% | 36 |
| 43239 | $44,967 | 2.0% | 9.6% | 24 |
| 99285 | $20,260 | 0.9% | 4.9% | 22 |
| 70450 | $9,879 | 0.4% | 3.0% | 16 |
| 99214 | $3,247 | 0.1% | 0.7% | 20 |

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 511 | 43239 (12%), 80053 (12%), 99285 (11%) |
| not medically necessary | 510 | 43239 (13%), 99285 (12%), 99213 (11%) |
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
| 27447 | 1317 | $24,886 | $18,211,933 | 14.9% |
| 43239 | 1697 | $2,074 | $1,975,744 | 14.8% |
| 99285 | 1681 | $1,052 | $1,014,237 | 13.4% |
| 70450 | 1619 | $653 | $609,178 | 12.8% |
| 99214 | 1597 | $168 | $153,080 | 13.5% |

## Member utilization

1970 of 1999 synthetic members have 3+ claims and account for 99.6% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1583 | 18 | $50,008 |
| MBR-0220 | 18 | $27,042 |
| MBR-1200 | 18 | $21,008 |
| MBR-1276 | 18 | $13,981 |
| MBR-0784 | 17 | $47,846 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 555 | missing prior authorization | 131 |
| HDHP | 525 | out-of-network provider | 125 |
| HMO | 574 | not medically necessary | 135 |
| PPO | 541 | not medically necessary | 135 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| HMO | 4123 | 13.9% | 12.9% to 15.0% | no |
| EPO | 4104 | 13.5% | 12.5% to 14.6% | no |
| PPO | 3947 | 13.7% | 12.7% to 14.8% | no |
| HDHP | 3866 | 13.6% | 12.5% to 14.7% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $255 | $1,553 | $1,549 | $1,600 | $1,419 | $1,642 |
| HDHP | $320 | $1,828 | $1,742 | $1,811 | $1,681 | $1,966 |
| HMO | $276 | $1,802 | $1,747 | $1,509 | $1,622 | $1,526 |
| PPO | $256 | $1,384 | $1,641 | $1,384 | $1,702 | $1,744 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.7%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1700 | 13.5% | 12.0% to 15.2% | no |
| 43239 | 1697 | 14.8% | 13.2% to 16.6% | no |
| 99285 | 1681 | 13.4% | 11.8% to 15.1% | no |
| 99213 | 1631 | 13.8% | 12.2% to 15.6% | no |
| 70450 | 1619 | 12.8% | 11.2% to 14.5% | no |
| 80053 | 1615 | 13.4% | 11.9% to 15.2% | no |
| 85025 | 1611 | 13.7% | 12.1% to 15.5% | no |
| 99214 | 1597 | 13.5% | 11.9% to 15.3% | no |
| 97110 | 1572 | 13.2% | 11.6% to 14.9% | no |
| 27447 | 1317 | 14.9% | 13.1% to 16.9% | no |

## Denial-reason mix by procedure

Among 2195 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 32.017, df = 36, p = 0.6585, Cramer's V = 0.0604. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1446 | 22.3% | 15.4% | $1,615 |
| 93000 | 1470 | 22.2% | 15.4% | $77 |
| 27447 | 1121 | 22.8% | 15.3% | $19,191 |
| 99213 | 1406 | 22.8% | 15.2% | $93 |
| 99285 | 1456 | 22.4% | 15.2% | $821 |
| 97110 | 1365 | 22.4% | 15.0% | $93 |
| 99214 | 1381 | 22.5% | 15.0% | $130 |
| 85025 | 1390 | 22.2% | 15.0% | $41 |
| 80053 | 1398 | 22.1% | 14.9% | $62 |
| 70450 | 1412 | 22.8% | 14.8% | $507 |

## Member denial experience

Members with 3+ claims (1970). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 655 | 33.2% |
| 1 denial | 724 | 36.8% |
| 2+ denials | 591 | 30.0% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2854 | 363 | 12.7% | out-of-network provider |
| 18-29 | 2497 | 330 | 13.2% | missing prior authorization |
| 30-44 | 2631 | 353 | 13.4% | out-of-network provider |
| 45-59 | 2643 | 372 | 14.1% | out-of-network provider |
| 60-74 | 2743 | 371 | 13.5% | not medically necessary |
| 75+ | 2672 | 406 | 15.2% | missing prior authorization |

## Denial-reason shift, latest two ended months

Each reason's share of all claims, 2026-10 (5,270 claims) to 2026-11 (4,605 claims), with a 95% interval for the change. Several reasons are tested at once without adjustment and claims from one member are treated as independent, so read an interval that excludes zero as a prompt to look, not a finding. Synthetic data.

| Reason | 2026-10 | 2026-11 | Change (points) | 95% interval (points) |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 187 (3.55%) | 108 (2.35%) | -1.20 | -1.87 to -0.53 |
| not medically necessary | 178 (3.38%) | 131 (2.84%) | -0.53 | -1.22 to +0.16 |
| duplicate claim | 75 (1.42%) | 89 (1.93%) | +0.51 | +0.00 to +1.03 |
| timely filing exceeded | 146 (2.77%) | 146 (3.17%) | +0.40 | -0.27 to +1.08 |
| out-of-network provider | 185 (3.51%) | 148 (3.21%) | -0.30 | -1.01 to +0.42 |

## What moved paid dollars, latest two ended months

Paid went from $7,003,377 on 5,270 claims (2026-10) to $6,714,883 on 4,605 claims (2026-11). The three parts add up to the change (rounding aside). Synthetic data: monthly claim volume follows how batches were generated and months differ in length, so do not read volume as utilization.

| Part | Paid dollars |
| --- | ---: |
| Claim volume | -$883,728 |
| Procedure mix | $534,383 |
| Paid per claim within procedure (includes denial changes) | $60,851 |
| Total change | -$288,494 |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +505.6% | +477.6% | +1.40 pp |
| 2026-10 | +34.7% | +28.8% | +1.31 pp |
| 2026-11 | -12.6% | -4.1% | -1.12 pp |

## Potential duplicate services

455 groups share a member, procedure and service date (review queue, not a quality failure).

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

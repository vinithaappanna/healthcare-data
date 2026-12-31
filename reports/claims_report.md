# Healthcare Data - claims pipeline report

Generated 2026-12-31 14:52 UTC. All data is synthetic - no real member, patient or plan information.

**16940 claims** in store. Billed $42,205,195, paid $23,560,096, denied 2299 overall.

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
| 2026-10 | 5561 | $13,304,649 | $10,096,445 | $7,295,233 | 14.3% |
| 2026-11 | 4897 | $12,823,619 | $9,775,989 | $7,141,938 | 13.4% |
| 2026-12 | 1568 | $4,076,513 | $3,079,527 | $2,167,202 | 13.4% |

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
| 2026-05 | 43 | 0.2% | 26 / 31 |
| 2026-06 | 46 | 0.3% | 22 / 30 |
| 2026-07 | 47 | 0.3% | 24 / 31 |
| 2026-08 | 646 | 3.8% | 29 / 31 |
| 2026-09 | 3914 | 23.1% | 30 / 30 |
| 2026-10 (largest) | 5561 | 32.8% | 31 / 31 |
| 2026-11 | 4897 | 28.9% | 30 / 30 |
| 2026-12 | 1568 | 9.3% | 30 / 31 |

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
| 2026-10 | generated | 3956 | 71.6% | 14.5% |
| 2026-10 | regenerated | 1571 | 28.4% | 12.0% |
| 2026-11 | generated | 3856 | 79.0% | 13.8% |
| 2026-11 | regenerated | 1022 | 20.9% | 10.6% |
| 2026-12 | generated | 1568 | 100.0% | 13.4% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2982 | $2,532 | $4,313,049 | 13.0% |
| J06.9 | Acute upper respiratory infection | 2918 | $2,487 | $4,093,406 | 13.6% |
| M54.5 | Low back pain | 2977 | $2,324 | $3,956,420 | 13.7% |
| Z00.00 | General adult medical exam | 2287 | $3,058 | $3,948,890 | 14.1% |
| E11.9 | Type 2 diabetes without complications | 2868 | $2,339 | $3,691,004 | 13.5% |
| R51 | Headache | 2908 | $2,331 | $3,557,327 | 13.6% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| I10 | 2982 | 13.0% | 11.8% to 14.3% | no |
| M54.5 | 2977 | 13.7% | 12.5% to 14.9% | no |
| J06.9 | 2918 | 13.6% | 12.4% to 14.9% | no |
| R51 | 2908 | 13.6% | 12.4% to 14.9% | no |
| E11.9 | 2868 | 13.5% | 12.3% to 14.8% | no |
| Z00.00 | 2287 | 14.1% | 12.8% to 15.6% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 43239 | 342 | 15.2% | $400,093 |
| J06.9 | 93000 | 331 | 12.1% | $19,101 |
| R51 | 80053 | 329 | 11.6% | $15,655 |
| M54.5 | 80053 | 326 | 13.8% | $14,449 |
| I10 | 99214 | 322 | 11.5% | $31,895 |
| R51 | 93000 | 320 | 12.2% | $18,350 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 12977 | 76.6% | $31,803,980 | $20,822,262 |
| adjusted | 1664 | 9.8% | $4,199,887 | $2,737,835 |
| denied | 2299 | 13.6% | $6,201,327 | $0 |

## Leading denial reason by month

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 522 | missing prior authorization | 26.1% |
| 2026-10 | 797 | out-of-network provider | 24.5% |
| 2026-11 | 658 | timely filing exceeded | 23.4% |
| 2026-12 | 210 | not medically necessary | 28.6% |

## Denial reasons

- not medically necessary (542)
- out-of-network provider (527)
- missing prior authorization (503)
- timely filing exceeded (475)
- duplicate claim (252)

## Plan mix

- EPO: 4340
- HMO: 4339
- PPO: 4171
- HDHP: 4090

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 4340 | 13.6% | 54.3% |
| HMO | 4339 | 13.7% | 54.9% |
| PPO | 4171 | 13.4% | 55.7% |
| HDHP | 4090 | 13.6% | 58.3% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 3611 | 22.5% | 16.1% |
| HMO | 3743 | 23.0% | 15.6% |
| EPO | 3752 | 22.9% | 15.0% |
| HDHP | 3535 | 22.4% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $6,201,327.32 | 14.7% |
| Network discount | $8,179,757.11 | 19.4% |
| Member share | $4,264,013.78 | 10.1% |
| Plan paid | $23,560,096.49 | 55.8% |
| Total billed | $42,205,194.70 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 4171 | $148.61 | $2,542.16 | $32,510.79 |
| HMO | 4339 | $148.70 | $2,661.67 | $32,407.66 |
| HDHP | 4090 | $152.87 | $2,716.18 | $32,306.59 |
| EPO | 4340 | $148.16 | $2,597.83 | $32,260.06 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 16940 claims: chi2 = 0.177, df = 3, p = 0.9812. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 16940 claims: chi2 = 8.774, df = 5, p = 0.1184. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1999 members with claims: mean 8.474, variance 8.88, variance-to-mean ratio 1.048. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.60 | 1.52x |
| CLM-61126-B01-000009 | 85025 | 79.83 | 52.60 | 1.52x |
| CLM-61208-B04-000046 | 85025 | 79.86 | 52.60 | 1.52x |
| CLM-61210-B03-000056 | 85025 | 79.78 | 52.60 | 1.52x |
| CLM-61222-B03-000039 | 85025 | 79.70 | 52.60 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 4340 | 13.6% | 1,809,990.25 | 17.0% |
| HMO | 4339 | 13.7% | 1,676,912.55 | 15.5% |
| PPO | 4171 | 13.4% | 1,443,435.92 | 14.2% |
| HDHP | 4090 | 13.6% | 1,270,988.60 | 12.0% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 978 | 42.5% | 2,914,181.32 |
| clinical review | 542 | 23.6% | 1,363,774.35 |
| network / coverage | 527 | 22.9% | 1,408,767.70 |
| billing error | 252 | 11.0% | 514,603.95 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 12977 | 12977 | 84.9% | 77.5% |
| adjusted | 1664 | 1664 | 84.8% | 78.1% |
| denied | 2299 | 2048 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 binomial standard errors from the rate across all claims with valid service dates. Cells under 20 claims contribute to that overall rate but are not screened. The screen treats claims as independent and does not adjust for testing many cells. Flags are prompts to investigate, not findings. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 503 | $1,482,152 | 23.9% | $2,947 |
| timely filing exceeded | 475 | $1,432,029 | 23.1% | $3,015 |
| out-of-network provider | 527 | $1,408,768 | 22.7% | $2,673 |
| not medically necessary | 542 | $1,363,774 | 22.0% | $2,516 |
| duplicate claim | 252 | $514,604 | 8.3% | $2,042 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 485 (518 later claims)
- Later claims denied as duplicate: 252
- Later claims still paid: 249 ($467,167 to review)
- Claims denied as duplicate with no matching original: 0
- Of the later paid claims, 218 ($436,275) follow an earlier paid claim in the group; 31 ($30,891) have no earlier paid claim, so they are not a second payment in this store
- Duplicate denials where no claim on that member/procedure/date has any paid amount: 31 claims in 30 groups ($59,810 billed)

The last line includes single-claim groups counted above, so do not add them. It is a prompt to check the denial, not evidence it was wrong: an original could sit outside this store. Billed is not an amount owed.

What else is on those service keys (one row per group):

| Other claims in the group | Groups |
| --- | ---: |
| out-of-network provider | 9 |
| timely filing exceeded | 8 |
| missing prior authorization | 7 |
| not medically necessary | 6 |

An earlier denial for another reason may explain a repeat being marked duplicate. These claims are not linked, and claim order here does not show which came first.

Which to look at first: later paid claims that follow an earlier paid claim, by whether the billed amount matches one of those earlier claims. A match is a stronger reason to check, not proof. A different amount does not clear a claim. The synthetic generator copies billed and diagnosis into its deliberate repeats, so this split is not a real-world duplicate rate.

| Compared with earlier paid claims | Later paid claims | Paid to review |
| --- | ---: | ---: |
| same billed and diagnosis | 113 | $216,067 |
| different billed | 105 | $220,209 |

Where the later paid dollars sit, by procedure. Later means a higher claim ID in the same group. Paid is what to review, not a confirmed overpayment. Claim list: `python scripts/query.py duppaid --csv`.

| Procedure | Later paid claims | Paid to review | Share of paid to review |
| --- | ---: | ---: | ---: |
| 27447 | 24 | $398,318 | 85.3% |
| 43239 | 19 | $24,290 | 5.2% |
| 99285 | 28 | $19,202 | 4.1% |
| 70450 | 34 | $14,631 | 3.1% |
| 99214 | 24 | $2,722 | 0.6% |
| 97110 | 26 | $2,114 | 0.5% |
| 93000 | 25 | $1,974 | 0.4% |
| 99213 | 19 | $1,689 | 0.4% |
| 80053 | 26 | $1,325 | 0.3% |
| 85025 | 24 | $902 | 0.2% |

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 4 | 0.2% | $15,646 | 0.1% |
| 2 claims | 14 | 0.7% | $30,241 | 0.1% |
| 3 claims | 42 | 2.1% | $180,351 | 0.8% |
| 4+ claims | 1939 | 97.0% | $23,333,858 | 99.0% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 4898 | 28.9% | $190,525 | 0.8% | 13.4% |
| $100-$999 | 7902 | 46.7% | $1,438,806 | 6.1% | 13.4% |
| $1,000-$9,999 | 2758 | 16.3% | $2,794,910 | 11.9% | 13.6% |
| $10,000+ | 1382 | 8.2% | $19,135,856 | 81.2% | 14.8% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 16,940 | 16,940 | yes |
| claims: plan mix | 16,940 | 16,940 | yes |
| claims: plan performance | 16,940 | 16,940 | yes |
| claims: age bands | 16,940 | 16,940 | yes |
| claims: cost per member | 16,940 | 16,940 | yes |
| billed $: monthly view | 42,205,194.7 | 42,205,194.7 | yes |
| allowed $: monthly view | 32,189,388.78 | 32,189,388.78 | yes |
| paid $: monthly view | 23,560,096.49 | 23,560,096.49 | yes |
| paid $: age bands | 23,560,096.49 | 23,560,096.49 | yes |
| billed $: waterfall components | 42,205,194.7 | 42,205,194.7 | yes |
| paid $: waterfall | 23,560,096.49 | 23,560,096.49 | yes |
| denied claims: monthly view | 2,299 | 2,299 | yes |
| denied claims: reasons | 2,299 | 2,299 | yes |
| denial follow-up: matchable denials | 2,299 | 2,299 | yes |
| denial follow-up: 30-day eligible denials | 2,089 | 2,089 | yes |
| denial follow-up: matches within 30 days | 301 | 301 | yes |
| claims by status: adjusted | 1,664 | 1,664 | yes |
| claims by status: denied | 2,299 | 2,299 | yes |
| claims by status: paid | 12,977 | 12,977 | yes |
| paid $ by status: adjusted | 2,737,834.85 | 2,737,834.85 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 20,822,261.64 | 20,822,261.64 | yes |
| denial follow-up: EPO eligible denials | 533 | 533 | yes |
| denial follow-up: EPO matches within 30 days | 90 | 90 | yes |
| denial follow-up: HDHP eligible denials | 506 | 506 | yes |
| denial follow-up: HDHP matches within 30 days | 70 | 70 | yes |
| denial follow-up: HMO eligible denials | 536 | 536 | yes |
| denial follow-up: HMO matches within 30 days | 74 | 74 | yes |
| denial follow-up: PPO eligible denials | 514 | 514 | yes |
| denial follow-up: PPO matches within 30 days | 67 | 67 | yes |
| duplicate denials with nothing paid on the service key | 31 | 31 | yes |
| stop-loss $25,000: watch list above | 310 | 310 | yes |
| stop-loss $25,000: plan split members | 1,999 | 1,999 | yes |
| stop-loss $25,000: plan split above | 310 | 310 | yes |
| stop-loss $25,000: plan split $ above | 4,197,443.35 | 4,197,443.35 | yes |
| stop-loss $25,000: duplicate what-if above | 310 | 310 | yes |
| stop-loss $25,000: procedure breakdown above | 310 | 310 | yes |
| stop-loss $25,000: lookback members | 1,999 | 1,999 | yes |
| stop-loss $25,000: lookback above by latest | 310 | 310 | yes |
| stop-loss $50,000: watch list above | 44 | 44 | yes |
| stop-loss $50,000: plan split members | 1,999 | 1,999 | yes |
| stop-loss $50,000: plan split above | 44 | 44 | yes |
| stop-loss $50,000: plan split $ above | 570,462.08 | 570,462.08 | yes |
| stop-loss $50,000: duplicate what-if above | 44 | 44 | yes |
| stop-loss $50,000: procedure breakdown above | 44 | 44 | yes |
| stop-loss $50,000: lookback members | 1,999 | 1,999 | yes |
| stop-loss $50,000: lookback above by latest | 44 | 44 | yes |
| out-of-pocket 2025: members | 55 | 55 | yes |
| out-of-pocket 2025: cost share $ | 4,817.14 | 4,817.14 | yes |
| out-of-pocket 2025: above $3,000 | 0 | 0 | yes |
| out-of-pocket 2025: above $6,000 | 0 | 0 | yes |
| out-of-pocket 2025: above $9,000 | 0 | 0 | yes |
| out-of-pocket 2026: members | 1,999 | 1,999 | yes |
| out-of-pocket 2026: cost share $ | 4,259,196.64 | 4,259,196.64 | yes |
| out-of-pocket 2026: above $3,000 | 535 | 535 | yes |
| out-of-pocket 2026: above $6,000 | 221 | 221 | yes |
| out-of-pocket 2026: above $9,000 | 71 | 71 | yes |
| out-of-pocket watch: members | 101 | 101 | yes |
| out-of-pocket by plan: members | 1,999 | 1,999 | yes |
| out-of-pocket by plan: above | 221 | 221 | yes |
| out-of-pocket crossing months: above by latest date | 221 | 221 | yes |
| out-of-pocket $3,000 / $25,000 before: members above | 310 | 310 | yes |
| out-of-pocket $3,000 / $25,000 before: $ above | 4,197,443.35 | 4,197,443.35 | yes |
| out-of-pocket $3,000 / $25,000 after: members above | 351 | 351 | yes |
| out-of-pocket $3,000 / $25,000 after: $ above | 5,437,625.96 | 5,437,625.96 | yes |
| out-of-pocket $3,000 / $50,000 before: members above | 44 | 44 | yes |
| out-of-pocket $3,000 / $50,000 before: $ above | 570,462.08 | 570,462.08 | yes |
| out-of-pocket $3,000 / $50,000 after: members above | 60 | 60 | yes |
| out-of-pocket $3,000 / $50,000 after: $ above | 961,035.46 | 961,035.46 | yes |
| out-of-pocket $6,000 / $25,000 before: members above | 310 | 310 | yes |
| out-of-pocket $6,000 / $25,000 before: $ above | 4,197,443.35 | 4,197,443.35 | yes |
| out-of-pocket $6,000 / $25,000 after: members above | 316 | 316 | yes |
| out-of-pocket $6,000 / $25,000 after: $ above | 4,737,761.45 | 4,737,761.45 | yes |
| out-of-pocket $6,000 / $50,000 before: members above | 44 | 44 | yes |
| out-of-pocket $6,000 / $50,000 before: $ above | 570,462.08 | 570,462.08 | yes |
| out-of-pocket $6,000 / $50,000 after: members above | 54 | 54 | yes |
| out-of-pocket $6,000 / $50,000 after: $ above | 808,379.24 | 808,379.24 | yes |
| out-of-pocket $9,000 / $25,000 before: members above | 310 | 310 | yes |
| out-of-pocket $9,000 / $25,000 before: $ above | 4,197,443.35 | 4,197,443.35 | yes |
| out-of-pocket $9,000 / $25,000 after: members above | 310 | 310 | yes |
| out-of-pocket $9,000 / $25,000 after: $ above | 4,392,872.79 | 4,392,872.79 | yes |
| out-of-pocket $9,000 / $50,000 before: members above | 44 | 44 | yes |
| out-of-pocket $9,000 / $50,000 before: $ above | 570,462.08 | 570,462.08 | yes |
| out-of-pocket $9,000 / $50,000 after: members above | 46 | 46 | yes |
| out-of-pocket $9,000 / $50,000 after: $ above | 693,926.48 | 693,926.48 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 11803 |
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
| HDHP | 471 | 4090 | 8.68 | $13,162 |
| HMO | 509 | 4339 | 8.52 | $11,667 |
| PPO | 504 | 4171 | 8.28 | $11,212 |
| EPO | 515 | 4340 | 8.43 | $11,207 |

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
| out-of-network provider | 491 | 36 | 78 | 15.89% |
| not medically necessary | 482 | 60 | 56 | 11.62% |
| missing prior authorization | 460 | 43 | 75 | 16.30% |
| timely filing exceeded | 436 | 39 | 58 | 13.30% |
| duplicate claim | 220 | 32 | 34 | 15.45% |
| All reasons | 2,089 | 210 | 301 | 14.41% |

The 301 matched denials point to 294 distinct nearest paid member/procedure/date keys. 7 of those keys match more than one denial, covering 14 denials. A key is a grouping of service records, not a claim link or a count of visits.

28 matched denials had more than one distinct candidate paid date within 30 days. The nearest date is used for timing; that choice does not identify which paid claim, if any, relates to the denial.

### By plan of the denied claim

Same eligible denials, split by the plan on the denied claim. The later match may carry a different plan. Reason and month mix can differ between plans, so do not read a gap as a plan effect. The 95% Wilson interval treats denials as independent, but members can have several, so it is likely narrower than it should be. Overlapping intervals do not show that plans are the same.

| Plan | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible | 95% interval |
| --- | ---: | ---: | ---: | ---: | ---: |
| EPO | 533 | 55 | 90 | 16.89% | 13.9% to 20.3% |
| HDHP | 506 | 49 | 70 | 13.83% | 11.1% to 17.1% |
| HMO | 536 | 60 | 74 | 13.81% | 11.1% to 17.0% |
| PPO | 514 | 46 | 67 | 13.04% | 10.4% to 16.2% |

### Cumulative matches on the same eligible denials

All rows use the same 30-day eligible cohort. The shorter windows do not add recent denials. A match at day 7 also counts at day 14 and day 30, so do not add the rows.

| Days after denied service | Eligible denials | Denials with later paid match | Share of eligible |
| ---: | ---: | ---: | ---: |
| 7 | 2,089 | 89 | 4.26% |
| 14 | 2,089 | 162 | 7.75% |
| 30 | 2,089 | 301 | 14.41% |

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
| 2026-10 | 797 | 0 | 135 | 16.94% |
| 2026-11 | 658 | 0 | 69 | 10.49% |
| 2026-12 | 0 | 210 | 0 | n/a |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 1177 | $29,267,806 | $22,603,342 | 77.2% |
| 99213 | 1502 | $179,906 | $138,971 | 77.2% |
| 70450 | 1485 | $972,690 | $751,810 | 77.3% |
| 43239 | 1531 | $3,189,542 | $2,472,517 | 77.5% |
| 99285 | 1533 | $1,621,270 | $1,257,373 | 77.5% |
| 99214 | 1469 | $247,852 | $192,242 | 77.6% |

## Paid-amount concentration

Share of total paid (16940 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 170 | 17.3% |
| top 5% | 847 | 65.9% |
| top 10% | 1694 | 85.2% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Stop-loss sensitivity by service year

Paid dollars above a per-member attachment point, adding up each member's claims within one service calendar year. Illustrative synthetic data: not a quote, contract terms or a forecast. A year's months with claims and latest service date do not show the year is complete.

| Service year | Months with claims | Latest service date | Members | Attachment | Members above | Paid above | Share of year's paid |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 2025 | 2 | 2025-12-30 | 60 | $10,000 | 1 | $7,067 | 19.9% |
| 2025 | 2 | 2025-12-30 | 60 | $25,000 | 0 | $0 | 0.0% |
| 2025 | 2 | 2025-12-30 | 60 | $50,000 | 0 | $0 | 0.0% |
| 2026 | 12 | 2026-12-30 | 1999 | $10,000 | 807 | $12,664,151 | 53.8% |
| 2026 | 12 | 2026-12-30 | 1999 | $25,000 | 310 | $4,197,443 | 17.8% |
| 2026 | 12 | 2026-12-30 | 1999 | $50,000 | 44 | $570,462 | 2.4% |

## Stop-loss watch list

![Paid per member with attachment lines](member_paid_distribution.png)

Members by paid dollars in service year 2026, latest stored service date 2026-12-30. Approaching means at least 50% of the attachment but not above it. Illustrative synthetic data: not contract terms, and it does not predict who will cross. Member list: `python scripts/query.py stopwatch --csv`.

| Attachment | Members above | Members approaching |
| --- | ---: | ---: |
| $25,000 | 310 | 455 |
| $50,000 | 44 | 266 |

## Out-of-pocket limit screen

![Cost share per member with limit lines](cost_share_distribution.png)

Each member's cost share (allowed minus paid on non-denied claims) added up within a service year and compared with hypothetical annual limits. The synthetic generator applies no deductible or limit, so a member above one is not an adjudication error. Denied claims are left out. A year may be only partly covered. Not plan terms. Command: `python scripts/query.py oopscreen`.

| Service year | Members | Limit | Members above | Cost share above limit | Largest member cost share |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2025 | 55 | $3,000 | 0 | $0 | $1,755 |
| 2025 | 55 | $6,000 | 0 | $0 | $1,755 |
| 2025 | 55 | $9,000 | 0 | $0 | $1,755 |
| 2026 | 1999 | $3,000 | 535 | $1,677,853 | $25,978 |
| 2026 | 1999 | $6,000 | 221 | $591,485 | $25,978 |
| 2026 | 1999 | $9,000 | 71 | $195,447 | $25,978 |

### Members above the limit by plan

Service year 2026, hypothetical $6,000 limit, with a 95% interval. The generator applies no plan design, so differences between plan types here are not benefit effects, and overlapping intervals are weak evidence of any difference. No enrollment data.

| Plan | Members with a non-denied claim | Above limit | Share above (95% interval) |
| --- | ---: | ---: | ---: |
| EPO | 515 | 49 | 9.5% (7.3% to 12.4%) |
| HDHP | 471 | 48 | 10.2% (7.8% to 13.3%) |
| HMO | 509 | 63 | 12.4% (9.8% to 15.5%) |
| PPO | 504 | 61 | 12.1% (9.5% to 15.2%) |

### Members close to the limit

Service year 2026: 101 members have cost share of at least 80% of a hypothetical $6,000 limit and are not above it. Being close does not predict crossing. Member list: `python scripts/query.py oopwatch --csv`.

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
| 2026-10 | 54 | 100 |
| 2026-11 | 92 | 192 |
| 2026-12 | 29 | 221 |

## Out-of-pocket limit and stop-loss together

Service year 2026. What if the plan had absorbed cost share above a hypothetical out-of-pocket limit? That amount is added to each member's paid dollars, then compared with the stop-loss attachments. It assumes every such dollar counts toward the attachment, which a real contract may not. Synthetic data; not plan or contract terms.

| Limit | Attachment | Members above: as paid | Members above: with limit | Dollars above: as paid | Dollars above: with limit |
| ---: | ---: | ---: | ---: | ---: | ---: |
| $3,000 | $25,000 | 310 | 351 | $4,197,443 | $5,437,626 |
| $3,000 | $50,000 | 44 | 60 | $570,462 | $961,035 |
| $6,000 | $25,000 | 310 | 316 | $4,197,443 | $4,737,761 |
| $6,000 | $50,000 | 44 | 54 | $570,462 | $808,379 |
| $9,000 | $25,000 | 310 | 310 | $4,197,443 | $4,392,873 |
| $9,000 | $50,000 | 44 | 46 | $570,462 | $693,926 |

## Members above an attachment by plan

Service year 2026. Share of members with a claim whose paid dollars are above the attachment, with a 95% interval. Overlapping intervals are weak evidence of a real difference between plans. There is no enrollment data, so this is not a rate per enrolled member. Synthetic data; illustrative attachments.

| Attachment | Plan | Members with claims | Above | Share above (95% interval) | Paid above |
| --- | --- | ---: | ---: | ---: | ---: |
| $25,000 | EPO | 515 | 67 | 13.0% (10.4% to 16.2%) | $881,774 |
| $25,000 | HDHP | 471 | 86 | 18.3% (15.0% to 22.0%) | $1,190,488 |
| $25,000 | HMO | 509 | 75 | 14.7% (11.9% to 18.1%) | $1,011,475 |
| $25,000 | PPO | 504 | 82 | 16.3% (13.3% to 19.7%) | $1,113,707 |
| $50,000 | EPO | 515 | 8 | 1.6% (0.8% to 3.0%) | $88,238 |
| $50,000 | HDHP | 471 | 14 | 3.0% (1.8% to 4.9%) | $222,456 |
| $50,000 | HMO | 509 | 11 | 2.2% (1.2% to 3.8%) | $143,257 |
| $50,000 | PPO | 504 | 11 | 2.2% (1.2% to 3.9%) | $116,511 |

## Who ended up above the attachment

Members grouped by paid dollars for service through 2026-10-31, then checked for service through 2026-12-30. Approaching means at least 50% of the attachment but not above it. This looks back by service date: claims for early dates were also added later, so it is not what a watch list would have shown then, and the shares are not a forecast. Synthetic data.

| Attachment | Position at cutoff | Members | Above by latest date | Share |
| --- | --- | ---: | ---: | ---: |
| $25,000 | above | 154 | 154 | 100.0% |
| $25,000 | approaching | 334 | 84 | 25.1% |
| $25,000 | below | 1496 | 71 | 4.7% |
| $25,000 | no claim yet | 15 | 1 | 6.7% |
| $50,000 | above | 13 | 13 | 100.0% |
| $50,000 | approaching | 141 | 18 | 12.8% |
| $50,000 | below | 1830 | 13 | 0.7% |
| $50,000 | no claim yet | 15 | 0 | 0.0% |

## Stop-loss what-if: later paid repeats

Service year 2026, with and without later paid claims that follow an earlier paid claim on the same member, procedure and service date. Check these before counting the dollars toward an attachment. Repeat services can be legitimate, so the second column is not a corrected figure. Synthetic data; illustrative attachments.

| Attachment | Members above | Above without repeats | Paid above | Paid above without repeats |
| --- | ---: | ---: | ---: | ---: |
| $25,000 | 310 | 299 | $4,197,443 | $3,876,956 |
| $50,000 | 44 | 38 | $570,462 | $470,993 |

Above $25,000 only with those claims: MBR-0257, MBR-0598, MBR-1150, MBR-0076, MBR-1012, MBR-0115, MBR-0458, MBR-1705, MBR-1305, MBR-0573 and 1 more.

Above $50,000 only with those claims: MBR-1973, MBR-1155, MBR-0371, MBR-1695, MBR-0743, MBR-0200.

## New above an attachment with the latest batch

Members who are above the attachment in service year 2026 only once batch CLM-61231-B02 is counted. A batch can carry back-dated service, so new means new to this store, not newly incurred. Synthetic data; illustrative attachments, not a notification rule.

| Attachment | Member | Paid before batch | Added by batch | Paid now |
| --- | --- | ---: | ---: | ---: |
| $25,000 | none | - | - | - |
| $50,000 | MBR-1461 | $45,722 | $12,084 | $57,806 |

## What the dollars are for members above the attachment

Members above $50,000 paid in service year 2026: 44, with $2,770,462 paid in total (all of it, not only the part above the attachment). The group is picked by paid dollars, so costly procedures are expected to lead it. It does not show why anyone crossed. Top five procedures, synthetic data.

| Procedure | Paid for this group | Share of group's paid | Share of everyone else's paid | Members in group with it |
| --- | ---: | ---: | ---: | ---: |
| 27447 | $2,651,955 | 95.7% | 79.3% | 44 |
| 43239 | $63,878 | 2.3% | 9.7% | 31 |
| 99285 | $27,067 | 1.0% | 5.0% | 25 |
| 70450 | $14,101 | 0.5% | 3.0% | 21 |
| 99214 | $3,701 | 0.1% | 0.8% | 22 |

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 542 | 43239 (13%), 99285 (11%), 99213 (11%) |
| out-of-network provider | 527 | 80053 (12%), 43239 (11%), 70450 (11%) |
| missing prior authorization | 503 | 85025 (12%), 99213 (11%), 43239 (11%) |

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
| 27447 | 1382 | $24,902 | $19,135,856 | 14.8% |
| 43239 | 1793 | $2,076 | $2,090,249 | 14.6% |
| 99285 | 1766 | $1,051 | $1,066,716 | 13.2% |
| 70450 | 1702 | $653 | $639,850 | 12.8% |
| 99214 | 1694 | $169 | $163,349 | 13.3% |

## Member utilization

1981 of 1999 synthetic members have 3+ claims and account for 99.8% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1200 | 21 | $21,984 |
| MBR-1601 | 19 | $46,215 |
| MBR-0220 | 19 | $27,042 |
| MBR-1025 | 18 | $86,078 |
| MBR-0246 | 18 | $61,814 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 588 | not medically necessary | 138 |
| HDHP | 555 | out-of-network provider | 128 |
| HMO | 596 | not medically necessary | 143 |
| PPO | 560 | not medically necessary | 141 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 4340 | 13.6% | 12.6% to 14.6% | no |
| HMO | 4339 | 13.7% | 12.7% to 14.8% | no |
| PPO | 4171 | 13.4% | 12.4% to 14.5% | no |
| HDHP | 4090 | 13.6% | 12.6% to 14.6% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $254 | $1,535 | $1,612 | $1,653 | $1,429 | $1,596 |
| HDHP | $319 | $1,811 | $1,684 | $1,847 | $1,663 | $1,933 |
| HMO | $280 | $1,749 | $1,737 | $1,508 | $1,612 | $1,538 |
| PPO | $258 | $1,362 | $1,586 | $1,357 | $1,738 | $1,748 |

## Denial rate: plan x age band

![Denial rate by plan and age band](denial_matrix.png)

Overall 13.6%. The widest gap between two cells with 30+ claims is 5.1 points. With this many cells some gaps arrive by chance, and plan and age are synthetic labels that the generator does not use to decide denials: prompts to look, not findings.

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.6%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

![Procedure denial rates](procedure_denial_intervals.png)

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1798 | 13.5% | 12.0% to 15.1% | no |
| 43239 | 1793 | 14.6% | 13.1% to 16.3% | no |
| 99285 | 1766 | 13.2% | 11.7% to 14.8% | no |
| 99213 | 1742 | 13.8% | 12.2% to 15.5% | no |
| 80053 | 1713 | 13.3% | 11.8% to 15.0% | no |
| 70450 | 1702 | 12.8% | 11.2% to 14.4% | no |
| 99214 | 1694 | 13.3% | 11.8% to 15.0% | no |
| 85025 | 1681 | 13.7% | 12.2% to 15.5% | no |
| 97110 | 1669 | 12.9% | 11.4% to 14.6% | no |
| 27447 | 1382 | 14.8% | 13.1% to 16.8% | no |

## Denial-reason mix by procedure

Among 2299 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 34.229, df = 36, p = 0.553, Cramer's V = 0.061. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1531 | 22.5% | 15.5% | $1,615 |
| 27447 | 1177 | 22.8% | 15.3% | $19,204 |
| 93000 | 1556 | 22.3% | 15.3% | $78 |
| 99285 | 1533 | 22.4% | 15.2% | $820 |
| 99213 | 1502 | 22.8% | 15.2% | $93 |
| 97110 | 1453 | 22.4% | 15.1% | $93 |
| 99214 | 1469 | 22.4% | 15.0% | $131 |
| 85025 | 1450 | 22.3% | 15.0% | $41 |
| 80053 | 1485 | 22.1% | 15.0% | $62 |
| 70450 | 1485 | 22.7% | 14.9% | $506 |

## Member denial experience

Members with 3+ claims (1981). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 635 | 32.0% |
| 1 denial | 711 | 35.9% |
| 2+ denials | 635 | 32.0% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 3024 | 384 | 12.7% | out-of-network provider |
| 18-29 | 2644 | 348 | 13.2% | missing prior authorization |
| 30-44 | 2772 | 364 | 13.1% | out-of-network provider |
| 45-59 | 2787 | 390 | 14.0% | not medically necessary |
| 60-74 | 2895 | 388 | 13.4% | not medically necessary |
| 75+ | 2818 | 425 | 15.1% | missing prior authorization |

## Denial-reason shift, latest two ended months

Each reason's share of all claims, 2026-10 (5,561 claims) to 2026-11 (4,897 claims), with a 95% interval for the change. Several reasons are tested at once without adjustment and claims from one member are treated as independent, so read an interval that excludes zero as a prompt to look, not a finding. Synthetic data.

| Reason | 2026-10 | 2026-11 | Change (points) | 95% interval (points) |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 190 (3.42%) | 116 (2.37%) | -1.05 | -1.69 to -0.40 |
| duplicate claim | 79 (1.42%) | 97 (1.98%) | +0.56 | +0.06 to +1.07 |
| timely filing exceeded | 149 (2.68%) | 154 (3.14%) | +0.47 | -0.18 to +1.12 |
| out-of-network provider | 195 (3.51%) | 150 (3.06%) | -0.44 | -1.13 to +0.25 |
| not medically necessary | 184 (3.31%) | 141 (2.88%) | -0.43 | -1.09 to +0.24 |

## What moved paid dollars, latest two ended months

![Paid change bridge](paid_change_bridge.png)

Paid went from $7,295,233 on 5,561 claims (2026-10) to $7,141,938 on 4,897 claims (2026-11). The three parts add up to the change (rounding aside). Synthetic data: monthly claim volume follows how batches were generated and months differ in length, so do not read volume as utilization.

| Part | Paid dollars |
| --- | ---: |
| Claim volume | -$871,073 |
| Procedure mix | $664,212 |
| Paid per claim within procedure (includes denial changes) | $53,566 |
| Total change | -$153,295 |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +505.9% | +477.6% | +1.42 pp |
| 2026-10 | +42.1% | +34.2% | +1.00 pp |
| 2026-11 | -11.9% | -2.1% | -0.90 pp |

## Potential duplicate services

485 groups share a member, procedure and service date (review queue, not a quality failure).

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

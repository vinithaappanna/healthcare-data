# Healthcare Data - claims pipeline report

Generated 2026-12-30 18:52 UTC. All data is synthetic - no real member, patient or plan information.

**16700 claims** in store. Billed $41,717,706, paid $23,298,187, denied 2267 overall.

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
| 2026-10 | 5484 | $13,147,148 | $9,967,790 | $7,197,464 | 14.4% |
| 2026-11 | 4811 | $12,647,092 | $9,647,602 | $7,073,395 | 13.4% |
| 2026-12 | 1491 | $3,923,053 | $2,956,625 | $2,071,604 | 13.4% |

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
| 2026-10 (largest) | 5484 | 32.8% | 31 / 31 |
| 2026-11 | 4811 | 28.8% | 30 / 30 |
| 2026-12 | 1491 | 8.9% | 30 / 31 |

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
| 2026-10 | generated | 3879 | 71.2% | 14.6% |
| 2026-10 | regenerated | 1571 | 28.8% | 12.0% |
| 2026-11 | generated | 3770 | 78.7% | 13.7% |
| 2026-11 | regenerated | 1022 | 21.3% | 10.6% |
| 2026-12 | generated | 1491 | 100.0% | 13.4% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2949 | $2,537 | $4,290,577 | 13.1% |
| J06.9 | Acute upper respiratory infection | 2883 | $2,493 | $4,048,319 | 13.7% |
| Z00.00 | General adult medical exam | 2248 | $3,090 | $3,923,619 | 14.3% |
| M54.5 | Low back pain | 2928 | $2,331 | $3,922,165 | 13.5% |
| E11.9 | Type 2 diabetes without complications | 2822 | $2,349 | $3,644,644 | 13.4% |
| R51 | Headache | 2870 | $2,316 | $3,468,864 | 13.7% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| I10 | 2949 | 13.1% | 11.9% to 14.3% | no |
| M54.5 | 2928 | 13.5% | 12.3% to 14.8% | no |
| J06.9 | 2883 | 13.7% | 12.5% to 15.0% | no |
| R51 | 2870 | 13.7% | 12.4% to 15.0% | no |
| E11.9 | 2822 | 13.4% | 12.2% to 14.7% | no |
| Z00.00 | 2248 | 14.3% | 12.9% to 15.8% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 43239 | 337 | 15.1% | $395,173 |
| J06.9 | 93000 | 328 | 12.2% | $18,855 |
| R51 | 80053 | 325 | 11.7% | $15,429 |
| M54.5 | 80053 | 318 | 14.1% | $14,016 |
| I10 | 93000 | 317 | 15.1% | $17,991 |
| R51 | 93000 | 317 | 12.3% | $18,148 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 12797 | 76.6% | $31,448,103 | $20,587,976 |
| adjusted | 1636 | 9.8% | $4,156,016 | $2,710,211 |
| denied | 2267 | 13.6% | $6,113,586 | $0 |

## Leading denial reason by month

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 522 | missing prior authorization | 26.1% |
| 2026-10 | 789 | out-of-network provider | 24.2% |
| 2026-11 | 644 | timely filing exceeded | 23.3% |
| 2026-12 | 200 | not medically necessary | 27.5% |

## Denial reasons

- not medically necessary (531)
- out-of-network provider (520)
- missing prior authorization (501)
- timely filing exceeded (470)
- duplicate claim (245)

## Plan mix

- EPO: 4282
- HMO: 4277
- PPO: 4106
- HDHP: 4035

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 4282 | 13.6% | 54.2% |
| HMO | 4277 | 13.7% | 55.0% |
| PPO | 4106 | 13.4% | 55.8% |
| HDHP | 4035 | 13.6% | 58.4% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 3554 | 22.6% | 16.1% |
| HMO | 3690 | 23.0% | 15.6% |
| EPO | 3701 | 23.0% | 15.0% |
| HDHP | 3488 | 22.4% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $6,113,586.49 | 14.6% |
| Network discount | $8,101,072.68 | 19.4% |
| Member share | $4,204,859.76 | 10.1% |
| Plan paid | $23,298,186.84 | 55.9% |
| Total billed | $41,717,705.77 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 4106 | $148.62 | $2,543.94 | $32,522.16 |
| HMO | 4277 | $148.90 | $2,680.48 | $32,445.40 |
| HDHP | 4035 | $152.72 | $2,723.19 | $32,268.39 |
| EPO | 4282 | $148.30 | $2,606.67 | $32,235.78 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 16700 claims: chi2 = 0.143, df = 3, p = 0.9862. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 16700 claims: chi2 = 9.185, df = 5, p = 0.1019. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1999 members with claims: mean 8.354, variance 8.714, variance-to-mean ratio 1.043. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.45 | 1.52x |
| CLM-61118-B03-000014 | 85025 | 79.58 | 52.45 | 1.52x |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.45 | 1.52x |
| CLM-61121-B09-000026 | 85025 | 79.64 | 52.45 | 1.52x |
| CLM-61126-B01-000009 | 85025 | 79.83 | 52.45 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 4282 | 13.6% | 1,808,639.15 | 17.3% |
| HMO | 4277 | 13.7% | 1,641,808.99 | 15.3% |
| PPO | 4106 | 13.4% | 1,415,108.19 | 14.1% |
| HDHP | 4035 | 13.6% | 1,248,030.16 | 11.9% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 971 | 42.8% | 2,913,255.60 |
| clinical review | 531 | 23.4% | 1,314,269.98 |
| network / coverage | 520 | 22.9% | 1,373,734.36 |
| billing error | 245 | 10.8% | 512,326.55 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 12797 | 12797 | 84.9% | 77.5% |
| adjusted | 1636 | 1636 | 84.8% | 78.0% |
| denied | 2267 | 2023 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 binomial standard errors from the rate across all claims with valid service dates. Cells under 20 claims contribute to that overall rate but are not screened. The screen treats claims as independent and does not adjust for testing many cells. Flags are prompts to investigate, not findings. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 501 | $1,481,961 | 24.2% | $2,958 |
| timely filing exceeded | 470 | $1,431,294 | 23.4% | $3,045 |
| out-of-network provider | 520 | $1,373,734 | 22.5% | $2,642 |
| not medically necessary | 531 | $1,314,270 | 21.5% | $2,475 |
| duplicate claim | 245 | $512,327 | 8.4% | $2,091 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 476 (506 later claims)
- Later claims denied as duplicate: 245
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
| 2 claims | 18 | 0.9% | $42,669 | 0.2% |
| 3 claims | 41 | 2.1% | $185,755 | 0.8% |
| 4+ claims | 1936 | 96.9% | $23,054,116 | 99.0% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 4827 | 28.9% | $187,609 | 0.8% | 13.5% |
| $100-$999 | 7786 | 46.6% | $1,420,037 | 6.1% | 13.4% |
| $1,000-$9,999 | 2719 | 16.3% | $2,755,183 | 11.8% | 13.7% |
| $10,000+ | 1368 | 8.2% | $18,935,358 | 81.3% | 14.8% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 16,700 | 16,700 | yes |
| claims: plan mix | 16,700 | 16,700 | yes |
| claims: plan performance | 16,700 | 16,700 | yes |
| claims: age bands | 16,700 | 16,700 | yes |
| claims: cost per member | 16,700 | 16,700 | yes |
| billed $: monthly view | 41,717,705.77 | 41,717,705.77 | yes |
| allowed $: monthly view | 31,809,445.1 | 31,809,445.1 | yes |
| paid $: monthly view | 23,298,186.84 | 23,298,186.84 | yes |
| paid $: age bands | 23,298,186.84 | 23,298,186.84 | yes |
| billed $: waterfall components | 41,717,705.77 | 41,717,705.77 | yes |
| paid $: waterfall | 23,298,186.84 | 23,298,186.84 | yes |
| denied claims: monthly view | 2,267 | 2,267 | yes |
| denied claims: reasons | 2,267 | 2,267 | yes |
| denial follow-up: matchable denials | 2,267 | 2,267 | yes |
| denial follow-up: 30-day eligible denials | 2,067 | 2,067 | yes |
| denial follow-up: matches within 30 days | 297 | 297 | yes |
| claims by status: adjusted | 1,636 | 1,636 | yes |
| claims by status: denied | 2,267 | 2,267 | yes |
| claims by status: paid | 12,797 | 12,797 | yes |
| paid $ by status: adjusted | 2,710,211.0 | 2,710,211.0 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 20,587,975.84 | 20,587,975.84 | yes |
| denial follow-up: EPO eligible denials | 528 | 528 | yes |
| denial follow-up: EPO matches within 30 days | 89 | 89 | yes |
| denial follow-up: HDHP eligible denials | 501 | 501 | yes |
| denial follow-up: HDHP matches within 30 days | 68 | 68 | yes |
| denial follow-up: HMO eligible denials | 529 | 529 | yes |
| denial follow-up: HMO matches within 30 days | 73 | 73 | yes |
| denial follow-up: PPO eligible denials | 509 | 509 | yes |
| denial follow-up: PPO matches within 30 days | 67 | 67 | yes |
| duplicate denials with nothing paid on the service key | 30 | 30 | yes |
| stop-loss $25,000: watch list above | 309 | 309 | yes |
| stop-loss $25,000: plan split members | 1,999 | 1,999 | yes |
| stop-loss $25,000: plan split above | 309 | 309 | yes |
| stop-loss $25,000: plan split $ above | 4,059,166.72 | 4,059,166.72 | yes |
| stop-loss $25,000: duplicate what-if above | 309 | 309 | yes |
| stop-loss $25,000: procedure breakdown above | 309 | 309 | yes |
| stop-loss $25,000: lookback members | 1,999 | 1,999 | yes |
| stop-loss $25,000: lookback above by latest | 309 | 309 | yes |
| stop-loss $50,000: watch list above | 40 | 40 | yes |
| stop-loss $50,000: plan split members | 1,999 | 1,999 | yes |
| stop-loss $50,000: plan split above | 40 | 40 | yes |
| stop-loss $50,000: plan split $ above | 521,252.7 | 521,252.7 | yes |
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
| out-of-pocket 2026: cost share $ | 4,200,042.62 | 4,200,042.62 | yes |
| out-of-pocket 2026: above $3,000 | 530 | 530 | yes |
| out-of-pocket 2026: above $6,000 | 216 | 216 | yes |
| out-of-pocket 2026: above $9,000 | 68 | 68 | yes |
| out-of-pocket watch: members | 101 | 101 | yes |
| out-of-pocket by plan: members | 1,999 | 1,999 | yes |
| out-of-pocket by plan: above | 216 | 216 | yes |
| out-of-pocket crossing months: above by latest date | 216 | 216 | yes |
| out-of-pocket $3,000 / $25,000 before: members above | 309 | 309 | yes |
| out-of-pocket $3,000 / $25,000 before: $ above | 4,059,166.72 | 4,059,166.72 | yes |
| out-of-pocket $3,000 / $25,000 after: members above | 349 | 349 | yes |
| out-of-pocket $3,000 / $25,000 after: $ above | 5,259,826.17 | 5,259,826.17 | yes |
| out-of-pocket $3,000 / $50,000 before: members above | 40 | 40 | yes |
| out-of-pocket $3,000 / $50,000 before: $ above | 521,252.7 | 521,252.7 | yes |
| out-of-pocket $3,000 / $50,000 after: members above | 56 | 56 | yes |
| out-of-pocket $3,000 / $50,000 after: $ above | 865,942.66 | 865,942.66 | yes |
| out-of-pocket $6,000 / $25,000 before: members above | 309 | 309 | yes |
| out-of-pocket $6,000 / $25,000 before: $ above | 4,059,166.72 | 4,059,166.72 | yes |
| out-of-pocket $6,000 / $25,000 after: members above | 315 | 315 | yes |
| out-of-pocket $6,000 / $25,000 after: $ above | 4,573,286.34 | 4,573,286.34 | yes |
| out-of-pocket $6,000 / $50,000 before: members above | 40 | 40 | yes |
| out-of-pocket $6,000 / $50,000 before: $ above | 521,252.7 | 521,252.7 | yes |
| out-of-pocket $6,000 / $50,000 after: members above | 50 | 50 | yes |
| out-of-pocket $6,000 / $50,000 after: $ above | 725,602.37 | 725,602.37 | yes |
| out-of-pocket $9,000 / $25,000 before: members above | 309 | 309 | yes |
| out-of-pocket $9,000 / $25,000 before: $ above | 4,059,166.72 | 4,059,166.72 | yes |
| out-of-pocket $9,000 / $25,000 after: members above | 309 | 309 | yes |
| out-of-pocket $9,000 / $25,000 after: $ above | 4,236,131.19 | 4,236,131.19 | yes |
| out-of-pocket $9,000 / $50,000 before: members above | 40 | 40 | yes |
| out-of-pocket $9,000 / $50,000 before: $ above | 521,252.7 | 521,252.7 | yes |
| out-of-pocket $9,000 / $50,000 after: members above | 42 | 42 | yes |
| out-of-pocket $9,000 / $50,000 after: $ above | 623,149.61 | 623,149.61 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 11563 |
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
| HDHP | 471 | 4035 | 8.57 | $13,005 |
| HMO | 509 | 4277 | 8.40 | $11,593 |
| PPO | 504 | 4106 | 8.15 | $11,104 |
| EPO | 515 | 4282 | 8.31 | $11,020 |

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
| out-of-network provider | 485 | 35 | 77 | 15.88% |
| not medically necessary | 476 | 55 | 54 | 11.34% |
| missing prior authorization | 458 | 43 | 75 | 16.38% |
| timely filing exceeded | 432 | 38 | 57 | 13.19% |
| duplicate claim | 216 | 29 | 34 | 15.74% |
| All reasons | 2,067 | 200 | 297 | 14.37% |

The 297 matched denials point to 290 distinct nearest paid member/procedure/date keys. 7 of those keys match more than one denial, covering 14 denials. A key is a grouping of service records, not a claim link or a count of visits.

28 matched denials had more than one distinct candidate paid date within 30 days. The nearest date is used for timing; that choice does not identify which paid claim, if any, relates to the denial.

### By plan of the denied claim

Same eligible denials, split by the plan on the denied claim. The later match may carry a different plan. Reason and month mix can differ between plans, so do not read a gap as a plan effect. The 95% Wilson interval treats denials as independent, but members can have several, so it is likely narrower than it should be. Overlapping intervals do not show that plans are the same.

| Plan | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible | 95% interval |
| --- | ---: | ---: | ---: | ---: | ---: |
| EPO | 528 | 53 | 89 | 16.86% | 13.9% to 20.3% |
| HDHP | 501 | 46 | 68 | 13.57% | 10.8% to 16.9% |
| HMO | 529 | 58 | 73 | 13.80% | 11.1% to 17.0% |
| PPO | 509 | 43 | 67 | 13.16% | 10.5% to 16.4% |

### Cumulative matches on the same eligible denials

All rows use the same 30-day eligible cohort. The shorter windows do not add recent denials. A match at day 7 also counts at day 14 and day 30, so do not add the rows.

| Days after denied service | Eligible denials | Denials with later paid match | Share of eligible |
| ---: | ---: | ---: | ---: |
| 7 | 2,067 | 87 | 4.21% |
| 14 | 2,067 | 159 | 7.69% |
| 30 | 2,067 | 297 | 14.37% |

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
| 2026-10 | 789 | 0 | 134 | 16.98% |
| 2026-11 | 644 | 0 | 66 | 10.25% |
| 2026-12 | 0 | 200 | 0 | n/a |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 1166 | $28,963,985 | $22,355,177 | 77.2% |
| 70450 | 1466 | $960,410 | $741,937 | 77.2% |
| 99213 | 1470 | $176,356 | $136,277 | 77.3% |
| 97110 | 1440 | $172,846 | $134,063 | 77.6% |
| 43239 | 1507 | $3,140,808 | $2,436,386 | 77.6% |
| 99214 | 1445 | $243,538 | $188,910 | 77.6% |

## Paid-amount concentration

Share of total paid (16700 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 167 | 17.2% |
| top 5% | 835 | 65.7% |
| top 10% | 1670 | 85.2% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Stop-loss sensitivity by service year

Paid dollars above a per-member attachment point, adding up each member's claims within one service calendar year. Illustrative synthetic data: not a quote, contract terms or a forecast. A year's months with claims and latest service date do not show the year is complete.

| Service year | Months with claims | Latest service date | Members | Attachment | Members above | Paid above | Share of year's paid |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 2025 | 2 | 2025-12-30 | 60 | $10,000 | 1 | $7,067 | 19.9% |
| 2025 | 2 | 2025-12-30 | 60 | $25,000 | 0 | $0 | 0.0% |
| 2025 | 2 | 2025-12-30 | 60 | $50,000 | 0 | $0 | 0.0% |
| 2026 | 12 | 2026-12-30 | 1999 | $10,000 | 802 | $12,468,741 | 53.6% |
| 2026 | 12 | 2026-12-30 | 1999 | $25,000 | 309 | $4,059,167 | 17.4% |
| 2026 | 12 | 2026-12-30 | 1999 | $50,000 | 40 | $521,253 | 2.2% |

## Stop-loss watch list

![Paid per member with attachment lines](member_paid_distribution.png)

Members by paid dollars in service year 2026, latest stored service date 2026-12-30. Approaching means at least 50% of the attachment but not above it. Illustrative synthetic data: not contract terms, and it does not predict who will cross. Member list: `python scripts/query.py stopwatch --csv`.

| Attachment | Members above | Members approaching |
| --- | ---: | ---: |
| $25,000 | 309 | 452 |
| $50,000 | 40 | 269 |

## Out-of-pocket limit screen

![Cost share per member with limit lines](cost_share_distribution.png)

Each member's cost share (allowed minus paid on non-denied claims) added up within a service year and compared with hypothetical annual limits. The synthetic generator applies no deductible or limit, so a member above one is not an adjudication error. Denied claims are left out. A year may be only partly covered. Not plan terms. Command: `python scripts/query.py oopscreen`.

| Service year | Members | Limit | Members above | Cost share above limit | Largest member cost share |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2025 | 55 | $3,000 | 0 | $0 | $1,755 |
| 2025 | 55 | $6,000 | 0 | $0 | $1,755 |
| 2025 | 55 | $9,000 | 0 | $0 | $1,755 |
| 2026 | 1999 | $3,000 | 530 | $1,637,313 | $25,978 |
| 2026 | 1999 | $6,000 | 216 | $564,870 | $25,978 |
| 2026 | 1999 | $9,000 | 68 | $176,982 | $25,978 |

### Members above the limit by plan

Service year 2026, hypothetical $6,000 limit, with a 95% interval. The generator applies no plan design, so differences between plan types here are not benefit effects, and overlapping intervals are weak evidence of any difference. No enrollment data.

| Plan | Members with a non-denied claim | Above limit | Share above (95% interval) |
| --- | ---: | ---: | ---: |
| EPO | 515 | 46 | 8.9% (6.8% to 11.7%) |
| HDHP | 471 | 47 | 10.0% (7.6% to 13.0%) |
| HMO | 509 | 62 | 12.2% (9.6% to 15.3%) |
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
| 2026-10 | 51 | 97 |
| 2026-11 | 91 | 188 |
| 2026-12 | 28 | 216 |

## Out-of-pocket limit and stop-loss together

Service year 2026. What if the plan had absorbed cost share above a hypothetical out-of-pocket limit? That amount is added to each member's paid dollars, then compared with the stop-loss attachments. It assumes every such dollar counts toward the attachment, which a real contract may not. Synthetic data; not plan or contract terms.

| Limit | Attachment | Members above: as paid | Members above: with limit | Dollars above: as paid | Dollars above: with limit |
| ---: | ---: | ---: | ---: | ---: | ---: |
| $3,000 | $25,000 | 309 | 349 | $4,059,167 | $5,259,826 |
| $3,000 | $50,000 | 40 | 56 | $521,253 | $865,943 |
| $6,000 | $25,000 | 309 | 315 | $4,059,167 | $4,573,286 |
| $6,000 | $50,000 | 40 | 50 | $521,253 | $725,602 |
| $9,000 | $25,000 | 309 | 309 | $4,059,167 | $4,236,131 |
| $9,000 | $50,000 | 40 | 42 | $521,253 | $623,150 |

## Members above an attachment by plan

Service year 2026. Share of members with a claim whose paid dollars are above the attachment, with a 95% interval. Overlapping intervals are weak evidence of a real difference between plans. There is no enrollment data, so this is not a rate per enrolled member. Synthetic data; illustrative attachments.

| Attachment | Plan | Members with claims | Above | Share above (95% interval) | Paid above |
| --- | --- | ---: | ---: | ---: | ---: |
| $25,000 | EPO | 515 | 67 | 13.0% (10.4% to 16.2%) | $828,807 |
| $25,000 | HDHP | 471 | 86 | 18.3% (15.0% to 22.0%) | $1,144,285 |
| $25,000 | HMO | 509 | 74 | 14.5% (11.7% to 17.9%) | $994,499 |
| $25,000 | PPO | 504 | 82 | 16.3% (13.3% to 19.7%) | $1,091,577 |
| $50,000 | EPO | 515 | 6 | 1.2% (0.5% to 2.5%) | $77,622 |
| $50,000 | HDHP | 471 | 13 | 2.8% (1.6% to 4.7%) | $189,603 |
| $50,000 | HMO | 509 | 11 | 2.2% (1.2% to 3.8%) | $141,937 |
| $50,000 | PPO | 504 | 10 | 2.0% (1.1% to 3.6%) | $112,090 |

## Who ended up above the attachment

Members grouped by paid dollars for service through 2026-10-31, then checked for service through 2026-12-30. Approaching means at least 50% of the attachment but not above it. This looks back by service date: claims for early dates were also added later, so it is not what a watch list would have shown then, and the shares are not a forecast. Synthetic data.

| Attachment | Position at cutoff | Members | Above by latest date | Share |
| --- | --- | ---: | ---: | ---: |
| $25,000 | above | 153 | 153 | 100.0% |
| $25,000 | approaching | 335 | 84 | 25.1% |
| $25,000 | below | 1495 | 71 | 4.7% |
| $25,000 | no claim yet | 16 | 1 | 6.2% |
| $50,000 | above | 11 | 11 | 100.0% |
| $50,000 | approaching | 142 | 18 | 12.7% |
| $50,000 | below | 1830 | 11 | 0.6% |
| $50,000 | no claim yet | 16 | 0 | 0.0% |

## Stop-loss what-if: later paid repeats

Service year 2026, with and without later paid claims that follow an earlier paid claim on the same member, procedure and service date. Check these before counting the dollars toward an attachment. Repeat services can be legitimate, so the second column is not a corrected figure. Synthetic data; illustrative attachments.

| Attachment | Members above | Above without repeats | Paid above | Paid above without repeats |
| --- | ---: | ---: | ---: | ---: |
| $25,000 | 309 | 298 | $4,059,167 | $3,739,924 |
| $50,000 | 40 | 34 | $521,253 | $423,434 |

Above $25,000 only with those claims: MBR-0257, MBR-0598, MBR-1150, MBR-0076, MBR-1012, MBR-0115, MBR-0458, MBR-1705, MBR-1305, MBR-0573 and 1 more.

Above $50,000 only with those claims: MBR-1973, MBR-1155, MBR-0371, MBR-1695, MBR-0743, MBR-0200.

## New above an attachment with the latest batch

Members who are above the attachment in service year 2026 only once batch CLM-61230-B03 is counted. A batch can carry back-dated service, so new means new to this store, not newly incurred. Synthetic data; illustrative attachments, not a notification rule.

| Attachment | Member | Paid before batch | Added by batch | Paid now |
| --- | --- | ---: | ---: | ---: |
| $25,000 | MBR-0996 | $17,880 | $14,374 | $32,255 |
| $25,000 | MBR-1788 | $5,430 | $20,949 | $26,379 |
| $25,000 | MBR-0018 | $24,478 | $708 | $25,186 |
| $50,000 | none | - | - | - |

## What the dollars are for members above the attachment

Members above $50,000 paid in service year 2026: 40, with $2,521,253 paid in total (all of it, not only the part above the attachment). The group is picked by paid dollars, so costly procedures are expected to lead it. It does not show why anyone crossed. Top five procedures, synthetic data.

| Procedure | Paid for this group | Share of group's paid | Share of everyone else's paid | Members in group with it |
| --- | ---: | ---: | ---: | ---: |
| 27447 | $2,416,551 | 95.8% | 79.6% | 40 |
| 43239 | $58,091 | 2.3% | 9.6% | 29 |
| 99285 | $22,905 | 0.9% | 5.0% | 23 |
| 70450 | $11,685 | 0.5% | 3.0% | 19 |
| 99214 | $3,471 | 0.1% | 0.8% | 21 |

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 531 | 43239 (13%), 99285 (12%), 99213 (11%) |
| out-of-network provider | 520 | 80053 (12%), 43239 (12%), 99285 (11%) |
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
| 27447 | 1368 | $24,882 | $18,935,358 | 14.8% |
| 43239 | 1765 | $2,077 | $2,059,759 | 14.6% |
| 99285 | 1747 | $1,051 | $1,053,689 | 13.3% |
| 70450 | 1676 | $653 | $631,547 | 12.5% |
| 99214 | 1667 | $169 | $160,533 | 13.3% |

## Member utilization

1977 of 1999 synthetic members have 3+ claims and account for 99.8% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1200 | 21 | $21,984 |
| MBR-1025 | 18 | $86,078 |
| MBR-1583 | 18 | $50,008 |
| MBR-0220 | 18 | $27,042 |
| MBR-1276 | 18 | $13,981 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 581 | not medically necessary | 136 |
| HDHP | 547 | out-of-network provider | 127 |
| HMO | 587 | not medically necessary | 141 |
| PPO | 552 | not medically necessary | 137 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 4282 | 13.6% | 12.6% to 14.6% | no |
| HMO | 4277 | 13.7% | 12.7% to 14.8% | no |
| PPO | 4106 | 13.4% | 12.4% to 14.5% | no |
| HDHP | 4035 | 13.6% | 12.5% to 14.6% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $255 | $1,533 | $1,610 | $1,654 | $1,400 | $1,601 |
| HDHP | $320 | $1,824 | $1,689 | $1,835 | $1,676 | $1,912 |
| HMO | $277 | $1,746 | $1,758 | $1,532 | $1,630 | $1,554 |
| PPO | $259 | $1,375 | $1,607 | $1,380 | $1,715 | $1,763 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.6%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1778 | 13.3% | 11.8% to 15.0% | no |
| 43239 | 1765 | 14.6% | 13.1% to 16.3% | no |
| 99285 | 1747 | 13.3% | 11.8% to 15.0% | no |
| 99213 | 1704 | 13.7% | 12.2% to 15.4% | no |
| 80053 | 1683 | 13.6% | 12.0% to 15.3% | no |
| 70450 | 1676 | 12.5% | 11.0% to 14.2% | no |
| 99214 | 1667 | 13.3% | 11.8% to 15.0% | no |
| 85025 | 1658 | 13.8% | 12.2% to 15.6% | no |
| 97110 | 1654 | 12.9% | 11.4% to 14.6% | no |
| 27447 | 1368 | 14.8% | 13.0% to 16.7% | no |

## Denial-reason mix by procedure

Among 2267 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 31.837, df = 36, p = 0.6669, Cramer's V = 0.0593. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1507 | 22.4% | 15.5% | $1,617 |
| 93000 | 1541 | 22.3% | 15.3% | $77 |
| 27447 | 1166 | 22.8% | 15.3% | $19,173 |
| 99213 | 1470 | 22.7% | 15.2% | $93 |
| 99285 | 1514 | 22.4% | 15.2% | $820 |
| 97110 | 1440 | 22.4% | 15.1% | $93 |
| 99214 | 1445 | 22.4% | 15.0% | $131 |
| 80053 | 1455 | 22.1% | 15.0% | $62 |
| 85025 | 1429 | 22.3% | 14.9% | $41 |
| 70450 | 1466 | 22.8% | 14.9% | $506 |

## Member denial experience

Members with 3+ claims (1977). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 636 | 32.2% |
| 1 denial | 723 | 36.6% |
| 2+ denials | 618 | 31.3% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2979 | 377 | 12.7% | out-of-network provider |
| 18-29 | 2605 | 342 | 13.1% | missing prior authorization |
| 30-44 | 2733 | 359 | 13.1% | out-of-network provider |
| 45-59 | 2743 | 386 | 14.1% | not medically necessary |
| 60-74 | 2858 | 383 | 13.4% | not medically necessary |
| 75+ | 2782 | 420 | 15.1% | missing prior authorization |

## Denial-reason shift, latest two ended months

Each reason's share of all claims, 2026-10 (5,484 claims) to 2026-11 (4,811 claims), with a 95% interval for the change. Several reasons are tested at once without adjustment and claims from one member are treated as independent, so read an interval that excludes zero as a prompt to look, not a finding. Synthetic data.

| Reason | 2026-10 | 2026-11 | Change (points) | 95% interval (points) |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 190 (3.46%) | 114 (2.37%) | -1.10 | -1.75 to -0.44 |
| duplicate claim | 77 (1.40%) | 95 (1.97%) | +0.57 | +0.07 to +1.09 |
| not medically necessary | 182 (3.32%) | 137 (2.85%) | -0.47 | -1.14 to +0.20 |
| out-of-network provider | 191 (3.48%) | 148 (3.08%) | -0.41 | -1.09 to +0.29 |
| timely filing exceeded | 149 (2.72%) | 150 (3.12%) | +0.40 | -0.25 to +1.06 |

## What moved paid dollars, latest two ended months

![Paid change bridge](paid_change_bridge.png)

Paid went from $7,197,464 on 5,484 claims (2026-10) to $7,073,395 on 4,811 claims (2026-11). The three parts add up to the change (rounding aside). Synthetic data: monthly claim volume follows how batches were generated and months differ in length, so do not read volume as utilization.

| Part | Paid dollars |
| --- | ---: |
| Claim volume | -$883,277 |
| Procedure mix | $656,255 |
| Paid per claim within procedure (includes denial changes) | $102,954 |
| Total change | -$124,069 |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +505.9% | +477.6% | +1.42 pp |
| 2026-10 | +40.1% | +32.4% | +1.05 pp |
| 2026-11 | -12.3% | -1.7% | -1.00 pp |

## Potential duplicate services

476 groups share a member, procedure and service date (review queue, not a quality failure).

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

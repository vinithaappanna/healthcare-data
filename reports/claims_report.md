# Healthcare Data - claims pipeline report

Generated 2026-12-28 06:44 UTC. All data is synthetic - no real member, patient or plan information.

**15980 claims** in store. Billed $40,073,803, paid $22,349,137, denied 2187 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table). 2026-12 is month to date (latest stored service date: 2026-12-27). Do not compare that total with a full month.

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
| 2026-10 | 5250 | $12,815,696 | $9,723,915 | $6,999,656 | 14.6% |
| 2026-11 | 4585 | $12,034,162 | $9,183,520 | $6,707,390 | 13.5% |
| 2026-12 | 1233 | $3,243,957 | $2,423,929 | $1,686,450 | 13.5% |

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
| 2026-09 | 3912 | 24.5% | 30 / 30 |
| 2026-10 (largest) | 5250 | 32.9% | 31 / 31 |
| 2026-11 | 4585 | 28.7% | 30 / 30 |
| 2026-12 | 1233 | 7.7% | 27 / 31 |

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
| 2026-10 | generated | 3645 | 69.9% | 14.9% |
| 2026-10 | regenerated | 1571 | 30.1% | 12.0% |
| 2026-11 | generated | 3544 | 77.6% | 13.9% |
| 2026-11 | regenerated | 1022 | 22.4% | 10.6% |
| 2026-12 | generated | 1233 | 100.0% | 13.5% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2822 | $2,550 | $4,141,978 | 13.1% |
| M54.5 | Low back pain | 2813 | $2,374 | $3,845,770 | 13.6% |
| Z00.00 | General adult medical exam | 2156 | $3,121 | $3,787,272 | 14.3% |
| J06.9 | Acute upper respiratory infection | 2760 | $2,457 | $3,777,731 | 14.1% |
| E11.9 | Type 2 diabetes without complications | 2704 | $2,354 | $3,498,622 | 13.5% |
| R51 | Headache | 2725 | $2,321 | $3,297,764 | 13.7% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| I10 | 2822 | 13.1% | 11.9% to 14.4% | no |
| M54.5 | 2813 | 13.6% | 12.4% to 14.9% | no |
| J06.9 | 2760 | 14.1% | 12.8% to 15.4% | no |
| R51 | 2725 | 13.7% | 12.5% to 15.1% | no |
| E11.9 | 2704 | 13.5% | 12.3% to 14.8% | no |
| Z00.00 | 2156 | 14.3% | 12.9% to 15.8% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 43239 | 315 | 14.9% | $370,898 |
| J06.9 | 93000 | 314 | 12.4% | $18,058 |
| R51 | 80053 | 306 | 11.8% | $14,545 |
| I10 | 93000 | 303 | 15.2% | $17,190 |
| M54.5 | 80053 | 303 | 13.9% | $13,326 |
| M54.5 | 99285 | 301 | 16.3% | $175,547 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 12246 | 76.6% | $30,271,428 | $19,825,077 |
| adjusted | 1547 | 9.7% | $3,870,295 | $2,524,061 |
| denied | 2187 | 13.7% | $5,932,080 | $0 |

## Leading denial reason by month

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 521 | missing prior authorization | 25.9% |
| 2026-10 | 766 | missing prior authorization | 24.3% |
| 2026-11 | 621 | out-of-network provider | 23.8% |
| 2026-12 | 167 | not medically necessary | 26.4% |

## Denial reasons

- out-of-network provider (509)
- not medically necessary (509)
- missing prior authorization (485)
- timely filing exceeded (454)
- duplicate claim (230)

## Plan mix

- HMO: 4109
- EPO: 4093
- PPO: 3930
- HDHP: 3848

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| HMO | 4109 | 13.9% | 55.0% |
| EPO | 4093 | 13.5% | 54.1% |
| PPO | 3930 | 13.7% | 55.5% |
| HDHP | 3848 | 13.6% | 58.4% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 3392 | 22.5% | 16.2% |
| HMO | 3537 | 22.9% | 15.6% |
| EPO | 3539 | 22.9% | 15.0% |
| HDHP | 3325 | 22.3% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $5,932,080.39 | 14.8% |
| Network discount | $7,743,854.21 | 19.3% |
| Member share | $4,048,731.17 | 10.1% |
| Plan paid | $22,349,137.44 | 55.8% |
| Total billed | $40,073,803.21 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 3930 | $148.62 | $2,548.32 | $32,600.25 |
| HMO | 4109 | $149.09 | $2,672.34 | $32,383.36 |
| HDHP | 3848 | $152.62 | $2,746.59 | $32,260.85 |
| EPO | 4093 | $148.14 | $2,596.67 | $31,970.65 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 15980 claims: chi2 = 0.299, df = 3, p = 0.9601. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 15980 claims: chi2 = 8.437, df = 5, p = 0.1338. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1999 members with claims: mean 7.994, variance 8.24, variance-to-mean ratio 1.031. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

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
| EPO | 4093 | 13.5% | 1,748,163.23 | 17.5% |
| HMO | 4109 | 13.9% | 1,585,746.64 | 15.4% |
| PPO | 3930 | 13.7% | 1,405,096.62 | 14.5% |
| HDHP | 3848 | 13.6% | 1,193,073.90 | 11.8% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 939 | 42.9% | 2,801,182.67 |
| clinical review | 509 | 23.3% | 1,257,003.17 |
| network / coverage | 509 | 23.3% | 1,367,951.03 |
| billing error | 230 | 10.5% | 505,943.52 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 12246 | 12246 | 84.9% | 77.5% |
| adjusted | 1547 | 1547 | 84.7% | 78.0% |
| denied | 2187 | 1958 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 binomial standard errors from the rate across all claims with valid service dates. Cells under 20 claims contribute to that overall rate but are not screened. The screen treats claims as independent and does not adjust for testing many cells. Flags are prompts to investigate, not findings. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 485 | $1,421,812 | 24.0% | $2,932 |
| timely filing exceeded | 454 | $1,379,371 | 23.2% | $3,038 |
| out-of-network provider | 509 | $1,367,951 | 23.1% | $2,688 |
| not medically necessary | 509 | $1,257,003 | 21.2% | $2,470 |
| duplicate claim | 230 | $505,944 | 8.5% | $2,200 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 454 (481 later claims)
- Later claims denied as duplicate: 230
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
| 4+ claims | 1922 | 96.2% | $22,029,353 | 98.6% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 4631 | 29.0% | $179,584 | 0.8% | 13.5% |
| $100-$999 | 7437 | 46.5% | $1,360,749 | 6.1% | 13.5% |
| $1,000-$9,999 | 2597 | 16.2% | $2,629,276 | 11.8% | 13.8% |
| $10,000+ | 1315 | 8.2% | $18,179,529 | 81.3% | 14.9% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 15,980 | 15,980 | yes |
| claims: plan mix | 15,980 | 15,980 | yes |
| claims: plan performance | 15,980 | 15,980 | yes |
| claims: age bands | 15,980 | 15,980 | yes |
| claims: cost per member | 15,980 | 15,980 | yes |
| billed $: monthly view | 40,073,803.21 | 40,073,803.21 | yes |
| allowed $: monthly view | 30,552,038.99 | 30,552,038.99 | yes |
| paid $: monthly view | 22,349,137.44 | 22,349,137.44 | yes |
| paid $: age bands | 22,349,137.44 | 22,349,137.44 | yes |
| billed $: waterfall components | 40,073,803.21 | 40,073,803.21 | yes |
| paid $: waterfall | 22,349,137.44 | 22,349,137.44 | yes |
| denied claims: monthly view | 2,187 | 2,187 | yes |
| denied claims: reasons | 2,187 | 2,187 | yes |
| denial follow-up: matchable denials | 2,187 | 2,187 | yes |
| denial follow-up: 30-day eligible denials | 1,981 | 1,981 | yes |
| denial follow-up: matches within 30 days | 268 | 268 | yes |
| claims by status: adjusted | 1,547 | 1,547 | yes |
| claims by status: denied | 2,187 | 2,187 | yes |
| claims by status: paid | 12,246 | 12,246 | yes |
| paid $ by status: adjusted | 2,524,060.72 | 2,524,060.72 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 19,825,076.72 | 19,825,076.72 | yes |
| denial follow-up: EPO eligible denials | 508 | 508 | yes |
| denial follow-up: EPO matches within 30 days | 80 | 80 | yes |
| denial follow-up: HDHP eligible denials | 475 | 475 | yes |
| denial follow-up: HDHP matches within 30 days | 60 | 60 | yes |
| denial follow-up: HMO eligible denials | 509 | 509 | yes |
| denial follow-up: HMO matches within 30 days | 64 | 64 | yes |
| denial follow-up: PPO eligible denials | 489 | 489 | yes |
| denial follow-up: PPO matches within 30 days | 64 | 64 | yes |
| duplicate denials with nothing paid on the service key | 29 | 29 | yes |
| stop-loss $25,000: watch list above | 289 | 289 | yes |
| stop-loss $25,000: plan split members | 1,999 | 1,999 | yes |
| stop-loss $25,000: plan split above | 289 | 289 | yes |
| stop-loss $25,000: plan split $ above | 3,720,250.24 | 3,720,250.24 | yes |
| stop-loss $25,000: procedure breakdown above | 289 | 289 | yes |
| stop-loss $25,000: lookback members | 1,999 | 1,999 | yes |
| stop-loss $25,000: lookback above by latest | 289 | 289 | yes |
| stop-loss $50,000: watch list above | 36 | 36 | yes |
| stop-loss $50,000: plan split members | 1,999 | 1,999 | yes |
| stop-loss $50,000: plan split above | 36 | 36 | yes |
| stop-loss $50,000: plan split $ above | 463,675.6 | 463,675.6 | yes |
| stop-loss $50,000: procedure breakdown above | 36 | 36 | yes |
| stop-loss $50,000: lookback members | 1,999 | 1,999 | yes |
| stop-loss $50,000: lookback above by latest | 36 | 36 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 10843 |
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
| HDHP | 471 | 3848 | 8.17 | $12,502 |
| HMO | 509 | 4109 | 8.07 | $11,138 |
| PPO | 504 | 3930 | 7.80 | $10,672 |
| EPO | 515 | 4093 | 7.95 | $10,510 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-1168 | 7 | 5 | 71.4% |
| MBR-0800 | 10 | 5 | 50.0% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-0296 | 12 | 5 | 41.7% |
| MBR-0961 | 12 | 5 | 41.7% |

## Later paid services after a denial: 30-day view

Latest stored service date: 2026-12-27. The table excludes denials less than 30 calendar days before that date. A match is a paid claim for the same member and procedure on a strictly later service date within 30 days.

Claims are not linked; an observed match could be a new visit, not a resubmission or recovery. The cutoff does not establish coverage or enrollment. Synthetic data only.

| Denial reason | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible |
| --- | ---: | ---: | ---: | ---: |
| out-of-network provider | 469 | 40 | 72 | 15.35% |
| not medically necessary | 462 | 47 | 46 | 9.96% |
| missing prior authorization | 440 | 45 | 67 | 15.23% |
| timely filing exceeded | 410 | 44 | 52 | 12.68% |
| duplicate claim | 200 | 30 | 31 | 15.50% |
| All reasons | 1,981 | 206 | 268 | 13.53% |

The 268 matched denials point to 262 distinct nearest paid member/procedure/date keys. 6 of those keys match more than one denial, covering 12 denials. A key is a grouping of service records, not a claim link or a count of visits.

24 matched denials had more than one distinct candidate paid date within 30 days. The nearest date is used for timing; that choice does not identify which paid claim, if any, relates to the denial.

### By plan of the denied claim

Same eligible denials, split by the plan on the denied claim. The later match may carry a different plan. Reason and month mix can differ between plans, so do not read a gap as a plan effect. The 95% Wilson interval treats denials as independent, but members can have several, so it is likely narrower than it should be. Overlapping intervals do not show that plans are the same.

| Plan | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible | 95% interval |
| --- | ---: | ---: | ---: | ---: | ---: |
| EPO | 508 | 46 | 80 | 15.75% | 12.8% to 19.2% |
| HDHP | 475 | 48 | 60 | 12.63% | 9.9% to 15.9% |
| HMO | 509 | 63 | 64 | 12.57% | 10.0% to 15.7% |
| PPO | 489 | 49 | 64 | 13.09% | 10.4% to 16.4% |

### Cumulative matches on the same eligible denials

All rows use the same 30-day eligible cohort. The shorter windows do not add recent denials. A match at day 7 also counts at day 14 and day 30, so do not add the rows.

| Days after denied service | Eligible denials | Denials with later paid match | Share of eligible |
| ---: | ---: | ---: | ---: |
| 7 | 1,981 | 78 | 3.94% |
| 14 | 1,981 | 144 | 7.27% |
| 30 | 1,981 | 268 | 13.53% |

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
| 2026-10 | 766 | 0 | 120 | 15.67% |
| 2026-11 | 582 | 39 | 56 | 9.62% |
| 2026-12 | 0 | 167 | 0 | n/a |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 70450 | 1406 | $922,548 | $712,424 | 77.2% |
| 99213 | 1405 | $168,755 | $130,358 | 77.2% |
| 27447 | 1119 | $27,799,958 | $21,478,376 | 77.3% |
| 99214 | 1374 | $231,136 | $179,161 | 77.5% |
| 97110 | 1357 | $163,031 | $126,448 | 77.6% |
| 99285 | 1447 | $1,530,400 | $1,187,442 | 77.6% |

## Paid-amount concentration

Share of total paid (15980 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 160 | 17.2% |
| top 5% | 799 | 65.6% |
| top 10% | 1598 | 85.2% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Stop-loss sensitivity by service year

Paid dollars above a per-member attachment point, adding up each member's claims within one service calendar year. Illustrative synthetic data: not a quote, contract terms or a forecast. A year's months with claims and latest service date do not show the year is complete.

| Service year | Months with claims | Latest service date | Members | Attachment | Members above | Paid above | Share of year's paid |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 2025 | 2 | 2025-12-30 | 60 | $10,000 | 1 | $7,067 | 19.9% |
| 2025 | 2 | 2025-12-30 | 60 | $25,000 | 0 | $0 | 0.0% |
| 2025 | 2 | 2025-12-30 | 60 | $50,000 | 0 | $0 | 0.0% |
| 2026 | 12 | 2026-12-27 | 1999 | $10,000 | 783 | $11,800,629 | 52.9% |
| 2026 | 12 | 2026-12-27 | 1999 | $25,000 | 289 | $3,720,250 | 16.7% |
| 2026 | 12 | 2026-12-27 | 1999 | $50,000 | 36 | $463,676 | 2.1% |

## Stop-loss watch list

![Paid per member with attachment lines](member_paid_distribution.png)

Members by paid dollars in service year 2026, latest stored service date 2026-12-27. Approaching means at least 50% of the attachment but not above it. Illustrative synthetic data: not contract terms, and it does not predict who will cross. Member list: `python scripts/query.py stopwatch --csv`.

| Attachment | Members above | Members approaching |
| --- | ---: | ---: |
| $25,000 | 289 | 453 |
| $50,000 | 36 | 253 |

## Members above an attachment by plan

Service year 2026. Share of members with a claim whose paid dollars are above the attachment, with a 95% interval. Overlapping intervals are weak evidence of a real difference between plans. There is no enrollment data, so this is not a rate per enrolled member. Synthetic data; illustrative attachments.

| Attachment | Plan | Members with claims | Above | Share above (95% interval) | Paid above |
| --- | --- | ---: | ---: | ---: | ---: |
| $25,000 | EPO | 515 | 64 | 12.4% (9.9% to 15.6%) | $774,796 |
| $25,000 | HDHP | 471 | 81 | 17.2% (14.1% to 20.9%) | $1,012,117 |
| $25,000 | HMO | 509 | 69 | 13.6% (10.9% to 16.8%) | $924,029 |
| $25,000 | PPO | 504 | 75 | 14.9% (12.0% to 18.3%) | $1,009,308 |
| $50,000 | EPO | 515 | 5 | 1.0% (0.4% to 2.3%) | $50,001 |
| $50,000 | HDHP | 471 | 11 | 2.3% (1.3% to 4.1%) | $163,701 |
| $50,000 | HMO | 509 | 10 | 2.0% (1.1% to 3.6%) | $139,270 |
| $50,000 | PPO | 504 | 10 | 2.0% (1.1% to 3.6%) | $110,704 |

## Who ended up above the attachment

Members grouped by paid dollars for service through 2026-10-31, then checked for service through 2026-12-27. Approaching means at least 50% of the attachment but not above it. This looks back by service date: claims for early dates were also added later, so it is not what a watch list would have shown then, and the shares are not a forecast. Synthetic data.

| Attachment | Position at cutoff | Members | Above by latest date | Share |
| --- | --- | ---: | ---: | ---: |
| $25,000 | above | 148 | 148 | 100.0% |
| $25,000 | approaching | 337 | 74 | 22.0% |
| $25,000 | below | 1497 | 66 | 4.4% |
| $25,000 | no claim yet | 17 | 1 | 5.9% |
| $50,000 | above | 11 | 11 | 100.0% |
| $50,000 | approaching | 137 | 16 | 11.7% |
| $50,000 | below | 1834 | 9 | 0.5% |
| $50,000 | no claim yet | 17 | 0 | 0.0% |

## New above an attachment with the latest batch

Members who are above the attachment in service year 2026 only once batch CLM-61228-B01 is counted. A batch can carry back-dated service, so new means new to this store, not newly incurred. Synthetic data; illustrative attachments, not a notification rule.

| Attachment | Member | Paid before batch | Added by batch | Paid now |
| --- | --- | ---: | ---: | ---: |
| $25,000 | none | - | - | - |
| $50,000 | none | - | - | - |

## What the dollars are for members above the attachment

Members above $50,000 paid in service year 2026: 36, with $2,263,676 paid in total (all of it, not only the part above the attachment). The group is picked by paid dollars, so costly procedures are expected to lead it. It does not show why anyone crossed. Top five procedures, synthetic data.

| Procedure | Paid for this group | Share of group's paid | Share of everyone else's paid | Members in group with it |
| --- | ---: | ---: | ---: | ---: |
| 27447 | $2,178,686 | 96.2% | 79.7% | 36 |
| 43239 | $44,967 | 2.0% | 9.5% | 24 |
| 99285 | $20,260 | 0.9% | 4.9% | 22 |
| 70450 | $9,879 | 0.4% | 3.0% | 16 |
| 99214 | $3,247 | 0.1% | 0.7% | 20 |

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 509 | 43239 (13%), 99285 (12%), 99213 (11%) |
| out-of-network provider | 509 | 80053 (12%), 43239 (11%), 99285 (11%) |
| missing prior authorization | 485 | 85025 (12%), 99213 (12%), 43239 (11%) |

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
| 27447 | 1315 | $24,887 | $18,179,529 | 14.9% |
| 43239 | 1688 | $2,075 | $1,967,675 | 14.7% |
| 99285 | 1672 | $1,051 | $1,007,023 | 13.5% |
| 70450 | 1612 | $654 | $606,774 | 12.8% |
| 99214 | 1590 | $168 | $152,192 | 13.6% |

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
| EPO | 554 | missing prior authorization | 131 |
| HDHP | 523 | out-of-network provider | 125 |
| HMO | 572 | not medically necessary | 135 |
| PPO | 538 | not medically necessary | 135 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| HMO | 4109 | 13.9% | 12.9% to 15.0% | no |
| EPO | 4093 | 13.5% | 12.5% to 14.6% | no |
| PPO | 3930 | 13.7% | 12.7% to 14.8% | no |
| HDHP | 3848 | 13.6% | 12.5% to 14.7% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $254 | $1,553 | $1,556 | $1,604 | $1,419 | $1,646 |
| HDHP | $318 | $1,831 | $1,723 | $1,814 | $1,690 | $1,945 |
| HMO | $274 | $1,805 | $1,750 | $1,516 | $1,625 | $1,530 |
| PPO | $257 | $1,386 | $1,652 | $1,388 | $1,708 | $1,750 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.7%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1693 | 13.5% | 11.9% to 15.2% | no |
| 43239 | 1688 | 14.7% | 13.1% to 16.5% | no |
| 99285 | 1672 | 13.5% | 11.9% to 15.2% | no |
| 99213 | 1630 | 13.8% | 12.2% to 15.6% | no |
| 80053 | 1614 | 13.4% | 11.9% to 15.2% | no |
| 70450 | 1612 | 12.8% | 11.2% to 14.5% | no |
| 85025 | 1603 | 13.7% | 12.1% to 15.5% | no |
| 99214 | 1590 | 13.6% | 12.0% to 15.4% | no |
| 97110 | 1563 | 13.2% | 11.6% to 14.9% | no |
| 27447 | 1315 | 14.9% | 13.1% to 16.9% | no |

## Denial-reason mix by procedure

Among 2187 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 32.389, df = 36, p = 0.6411, Cramer's V = 0.0608. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1440 | 22.3% | 15.4% | $1,616 |
| 93000 | 1465 | 22.3% | 15.4% | $77 |
| 27447 | 1119 | 22.7% | 15.4% | $19,194 |
| 99213 | 1405 | 22.8% | 15.2% | $93 |
| 99285 | 1447 | 22.4% | 15.2% | $821 |
| 99214 | 1374 | 22.5% | 15.0% | $130 |
| 97110 | 1357 | 22.4% | 15.0% | $93 |
| 85025 | 1383 | 22.2% | 15.0% | $41 |
| 80053 | 1397 | 22.1% | 14.9% | $62 |
| 70450 | 1406 | 22.8% | 14.8% | $507 |

## Member denial experience

Members with 3+ claims (1970). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 657 | 33.4% |
| 1 denial | 725 | 36.8% |
| 2+ denials | 588 | 29.8% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2839 | 362 | 12.8% | out-of-network provider |
| 18-29 | 2494 | 327 | 13.1% | missing prior authorization |
| 30-44 | 2617 | 352 | 13.5% | out-of-network provider |
| 45-59 | 2633 | 370 | 14.1% | out-of-network provider |
| 60-74 | 2733 | 371 | 13.6% | not medically necessary |
| 75+ | 2664 | 405 | 15.2% | missing prior authorization |

## Denial-reason shift, latest two ended months

Each reason's share of all claims, 2026-10 (5,250 claims) to 2026-11 (4,585 claims), with a 95% interval for the change. Several reasons are tested at once without adjustment and claims from one member are treated as independent, so read an interval that excludes zero as a prompt to look, not a finding. Synthetic data.

| Reason | 2026-10 | 2026-11 | Change (points) | 95% interval (points) |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 186 (3.54%) | 108 (2.36%) | -1.19 | -1.86 to -0.52 |
| not medically necessary | 177 (3.37%) | 131 (2.86%) | -0.51 | -1.20 to +0.18 |
| duplicate claim | 75 (1.43%) | 89 (1.94%) | +0.51 | +0.00 to +1.04 |
| timely filing exceeded | 145 (2.76%) | 145 (3.16%) | +0.40 | -0.27 to +1.08 |
| out-of-network provider | 183 (3.49%) | 148 (3.23%) | -0.26 | -0.97 to +0.46 |

## What moved paid dollars, latest two ended months

Paid went from $6,999,656 on 5,250 claims (2026-10) to $6,707,390 on 4,585 claims (2026-11). The three parts add up to the change (rounding aside). Synthetic data: monthly claim volume follows how batches were generated and months differ in length, so do not read volume as utilization.

| Part | Paid dollars |
| --- | ---: |
| Claim volume | -$886,623 |
| Procedure mix | $536,319 |
| Paid per claim within procedure (includes denial changes) | $58,038 |
| Total change | -$292,266 |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +505.6% | +477.6% | +1.40 pp |
| 2026-10 | +34.2% | +28.8% | +1.27 pp |
| 2026-11 | -12.7% | -4.2% | -1.05 pp |

## Potential duplicate services

454 groups share a member, procedure and service date (review queue, not a quality failure).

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

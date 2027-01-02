# Healthcare Data - claims pipeline report

Generated 2027-01-02 01:56 UTC. All data is synthetic - no real member, patient or plan information.

**17360 claims** in store. Billed $43,443,737, paid $24,265,143, denied 2348 overall.

Stop-loss and out-of-pocket year views show service year 2026. 2027 has 2 claim(s) with service dates through 2027-01-01 and takes over once stored dates reach April 1, 2027.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table). 2026-10 to 2026-12 can still gain claims from later batches; 2027-01 is month to date (latest stored service date: 2027-01-01). Do not compare those totals with a full month. Marked \* below.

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
| 2026-10\* | 5691 | $13,700,897 | $10,396,325 | $7,549,070 | 14.2% |
| 2026-11\* | 5046 | $13,168,129 | $10,048,479 | $7,360,944 | 13.4% |
| 2026-12\* | 1707 | $4,572,146 | $3,427,269 | $2,397,506 | 13.4% |
| 2027-01\* | 2 | $2,154 | $1,971 | $1,898 | 0.0% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%. The date count shows calendar dates with at least one stored claim, not extract completeness or enrollment. Claims with invalid service dates are counted separately and included in the share denominator.

| Month | Claims | Share | Dates with claims / calendar days |
| --- | ---: | ---: | ---: |
| 2025-11 | 18 | 0.1% | 9 / 30 |
| 2025-12 | 44 | 0.2% | 23 / 31 |
| 2026-01 | 31 | 0.2% | 20 / 31 |
| 2026-02 | 32 | 0.2% | 18 / 28 |
| 2026-03 | 45 | 0.3% | 24 / 31 |
| 2026-04 | 48 | 0.3% | 25 / 30 |
| 2026-05 | 43 | 0.2% | 26 / 31 |
| 2026-06 | 46 | 0.3% | 22 / 30 |
| 2026-07 | 47 | 0.3% | 24 / 31 |
| 2026-08 | 646 | 3.7% | 29 / 31 |
| 2026-09 | 3914 | 22.6% | 30 / 30 |
| 2026-10 (largest) | 5691 | 32.8% | 31 / 31 |
| 2026-11 | 5046 | 29.1% | 30 / 30 |
| 2026-12 | 1707 | 9.8% | 31 / 31 |
| 2027-01 | 2 | 0.0% | 1 / 31 |

## Service months by data origin

Claims and denial rate per month split by data-origin family (months under 30 claims omitted). Origins differ in base rate, so a change in a monthly rate can come from the mix of batches rather than from time. The mix shifts a lot across these months. Historical rows are preserved as ingested.

Excluded claims: 0 with invalid service dates, 117 tagged based on denial outcome, and 19 in months below the volume floor.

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
| 2026-10 | generated | 4086 | 72.2% | 14.4% |
| 2026-10 | regenerated | 1571 | 27.8% | 12.0% |
| 2026-11 | generated | 4005 | 79.7% | 13.7% |
| 2026-11 | regenerated | 1022 | 20.3% | 10.6% |
| 2026-12 | generated | 1707 | 100.0% | 13.4% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 3037 | $2,528 | $4,383,812 | 13.0% |
| J06.9 | Acute upper respiratory infection | 2999 | $2,492 | $4,230,397 | 13.6% |
| M54.5 | Low back pain | 3045 | $2,361 | $4,111,889 | 13.6% |
| Z00.00 | General adult medical exam | 2351 | $3,049 | $4,061,452 | 14.0% |
| E11.9 | Type 2 diabetes without complications | 2948 | $2,357 | $3,852,209 | 13.4% |
| R51 | Headache | 2980 | $2,344 | $3,625,384 | 13.7% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.5%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 3045 | 13.6% | 12.5% to 14.9% | no |
| I10 | 3037 | 13.0% | 11.9% to 14.2% | no |
| J06.9 | 2999 | 13.6% | 12.5% to 14.9% | no |
| R51 | 2980 | 13.7% | 12.5% to 14.9% | no |
| E11.9 | 2948 | 13.4% | 12.2% to 14.6% | no |
| Z00.00 | 2351 | 14.0% | 12.6% to 15.4% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 43239 | 348 | 14.9% | $406,694 |
| J06.9 | 93000 | 337 | 12.5% | $19,406 |
| I10 | 99214 | 334 | 11.7% | $32,960 |
| R51 | 80053 | 332 | 11.5% | $15,796 |
| M54.5 | 80053 | 331 | 13.9% | $14,633 |
| R51 | 93000 | 329 | 12.5% | $18,861 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 13295 | 76.6% | $32,740,778 | $21,439,348 |
| adjusted | 1717 | 9.9% | $4,333,971 | $2,825,795 |
| denied | 2348 | 13.5% | $6,368,988 | $0 |

## Leading denial reason by month

![Denied billed dollars by month](denied_dollars_by_month.png)

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 522 | missing prior authorization | 26.1% |
| 2026-10 | 811 | out-of-network provider | 24.4% |
| 2026-11 | 674 | out-of-network provider | 23.2% |
| 2026-12 | 229 | not medically necessary | 28.0% |

## Denial reasons

- not medically necessary (550)
- out-of-network provider (537)
- missing prior authorization (512)
- timely filing exceeded (489)
- duplicate claim (260)

## Plan mix

- HMO: 4461
- EPO: 4443
- PPO: 4268
- HDHP: 4188

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| HMO | 4461 | 13.6% | 55.0% |
| EPO | 4443 | 13.5% | 54.1% |
| PPO | 4268 | 13.4% | 55.7% |
| HDHP | 4188 | 13.6% | 58.5% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 3697 | 22.4% | 16.1% |
| HMO | 3853 | 23.1% | 15.6% |
| EPO | 3845 | 23.0% | 15.0% |
| HDHP | 3617 | 22.5% | 14.5% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $6,368,987.81 | 14.7% |
| Network discount | $8,429,332.10 | 19.4% |
| Member share | $4,380,274.47 | 10.1% |
| Plan paid | $24,265,142.89 | 55.9% |
| Total billed | $43,443,737.27 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 4268 | $149.03 | $2,604.78 | $32,817.01 |
| HDHP | 4188 | $152.88 | $2,746.59 | $32,471.32 |
| HMO | 4461 | $148.90 | $2,644.70 | $32,381.70 |
| EPO | 4443 | $148.23 | $2,593.28 | $32,187.67 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 17360 claims: chi2 = 0.179, df = 3, p = 0.981. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 17360 claims: chi2 = 7.943, df = 5, p = 0.1594. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1999 members with claims: mean 8.684, variance 9.182, variance-to-mean ratio 1.057. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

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
| EPO | 4443 | 13.5% | 1,867,721.57 | 17.3% |
| HMO | 4461 | 13.6% | 1,682,141.29 | 15.3% |
| PPO | 4268 | 13.4% | 1,535,668.61 | 14.4% |
| HDHP | 4188 | 13.6% | 1,283,456.34 | 11.7% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 1001 | 42.6% | 2,978,778.93 |
| clinical review | 550 | 23.4% | 1,366,401.85 |
| network / coverage | 537 | 22.9% | 1,469,984.59 |
| billing error | 260 | 11.1% | 553,822.44 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 13295 | 13295 | 84.9% | 77.4% |
| adjusted | 1717 | 1717 | 84.8% | 78.0% |
| denied | 2348 | 2089 | 0.0% | 77.1% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 binomial standard errors from the rate across all claims with valid service dates. Cells under 20 claims contribute to that overall rate but are not screened. The screen treats claims as independent and does not adjust for testing many cells. Flags are prompts to investigate, not findings. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 512 | $1,503,633 | 23.6% | $2,937 |
| timely filing exceeded | 489 | $1,475,146 | 23.2% | $3,017 |
| out-of-network provider | 537 | $1,469,985 | 23.1% | $2,737 |
| not medically necessary | 550 | $1,366,402 | 21.4% | $2,484 |
| duplicate claim | 260 | $553,822 | 8.7% | $2,130 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 502 (535 later claims)
- Later claims denied as duplicate: 260
- Later claims still paid: 258 ($489,951 to review)
- Claims denied as duplicate with no matching original: 0
- Of the later paid claims, 226 ($458,418) follow an earlier paid claim in the group; 32 ($31,534) have no earlier paid claim, so they are not a second payment in this store
- Duplicate denials where no claim on that member/procedure/date has any paid amount: 33 claims in 32 groups ($96,270 billed)

The last line includes single-claim groups counted above, so do not add them. It is a prompt to check the denial, not evidence it was wrong: an original could sit outside this store. Billed is not an amount owed.

What else is on those service keys (one row per group):

| Other claims in the group | Groups |
| --- | ---: |
| out-of-network provider | 10 |
| timely filing exceeded | 9 |
| missing prior authorization | 7 |
| not medically necessary | 6 |

An earlier denial for another reason may explain a repeat being marked duplicate. These claims are not linked, and claim order here does not show which came first.

Which to look at first: later paid claims that follow an earlier paid claim, by whether the billed amount matches one of those earlier claims. A match is a stronger reason to check, not proof. A different amount does not clear a claim. The synthetic generator copies billed and diagnosis into its deliberate repeats, so this split is not a real-world duplicate rate.

| Compared with earlier paid claims | Later paid claims | Paid to review |
| --- | ---: | ---: |
| same billed and diagnosis | 120 | $238,133 |
| different billed | 106 | $220,285 |

Where the later paid dollars sit, by procedure. Later means a higher claim ID in the same group. Paid is what to review, not a confirmed overpayment. Claim list: `python scripts/query.py duppaid --csv`.

| Procedure | Later paid claims | Paid to review | Share of paid to review |
| --- | ---: | ---: | ---: |
| 27447 | 25 | $418,220 | 85.4% |
| 43239 | 20 | $25,534 | 5.2% |
| 99285 | 30 | $20,371 | 4.2% |
| 70450 | 34 | $14,631 | 3.0% |
| 99214 | 25 | $2,875 | 0.6% |
| 97110 | 28 | $2,277 | 0.5% |
| 93000 | 25 | $1,974 | 0.4% |
| 99213 | 21 | $1,843 | 0.4% |
| 80053 | 26 | $1,325 | 0.3% |
| 85025 | 24 | $902 | 0.2% |

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 2 | 0.1% | $13,763 | 0.1% |
| 2 claims | 13 | 0.7% | $30,674 | 0.1% |
| 3 claims | 40 | 2.0% | $144,168 | 0.6% |
| 4+ claims | 1944 | 97.2% | $24,076,537 | 99.2% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 5004 | 28.8% | $194,804 | 0.8% | 13.2% |
| $100-$999 | 8106 | 46.7% | $1,475,334 | 6.1% | 13.4% |
| $1,000-$9,999 | 2827 | 16.3% | $2,867,594 | 11.8% | 13.7% |
| $10,000+ | 1423 | 8.2% | $19,727,411 | 81.3% | 14.8% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 17,360 | 17,360 | yes |
| claims: plan mix | 17,360 | 17,360 | yes |
| claims: plan performance | 17,360 | 17,360 | yes |
| claims: age bands | 17,360 | 17,360 | yes |
| claims: cost per member | 17,360 | 17,360 | yes |
| billed $: monthly view | 43,443,737.27 | 43,443,737.27 | yes |
| allowed $: monthly view | 33,111,472.84 | 33,111,472.84 | yes |
| paid $: monthly view | 24,265,142.89 | 24,265,142.89 | yes |
| paid $: age bands | 24,265,142.89 | 24,265,142.89 | yes |
| billed $: waterfall components | 43,443,737.27 | 43,443,737.27 | yes |
| paid $: waterfall | 24,265,142.89 | 24,265,142.89 | yes |
| denied claims: monthly view | 2,348 | 2,348 | yes |
| denied claims: reasons | 2,348 | 2,348 | yes |
| denial follow-up: matchable denials | 2,348 | 2,348 | yes |
| denial follow-up: 30-day eligible denials | 2,150 | 2,150 | yes |
| denial follow-up: matches within 30 days | 309 | 309 | yes |
| claims by status: adjusted | 1,717 | 1,717 | yes |
| claims by status: denied | 2,348 | 2,348 | yes |
| claims by status: paid | 13,295 | 13,295 | yes |
| paid $ by status: adjusted | 2,825,794.99 | 2,825,794.99 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 21,439,347.9 | 21,439,347.9 | yes |
| denial follow-up: EPO eligible denials | 549 | 549 | yes |
| denial follow-up: EPO matches within 30 days | 93 | 93 | yes |
| denial follow-up: HDHP eligible denials | 523 | 523 | yes |
| denial follow-up: HDHP matches within 30 days | 72 | 72 | yes |
| denial follow-up: HMO eligible denials | 553 | 553 | yes |
| denial follow-up: HMO matches within 30 days | 77 | 77 | yes |
| denial follow-up: PPO eligible denials | 525 | 525 | yes |
| denial follow-up: PPO matches within 30 days | 67 | 67 | yes |
| duplicate denials with nothing paid on the service key | 33 | 33 | yes |
| stop-loss $25,000: watch list above | 325 | 325 | yes |
| stop-loss $25,000: plan split members | 1,999 | 1,999 | yes |
| stop-loss $25,000: plan split above | 325 | 325 | yes |
| stop-loss $25,000: plan split $ above | 4,417,638.48 | 4,417,638.48 | yes |
| stop-loss $25,000: duplicate what-if above | 325 | 325 | yes |
| stop-loss $25,000: procedure breakdown above | 325 | 325 | yes |
| stop-loss $25,000: lookback members | 1,999 | 1,999 | yes |
| stop-loss $25,000: lookback above by latest | 325 | 325 | yes |
| stop-loss $50,000: watch list above | 46 | 46 | yes |
| stop-loss $50,000: plan split members | 1,999 | 1,999 | yes |
| stop-loss $50,000: plan split above | 46 | 46 | yes |
| stop-loss $50,000: plan split $ above | 595,944.04 | 595,944.04 | yes |
| stop-loss $50,000: duplicate what-if above | 46 | 46 | yes |
| stop-loss $50,000: procedure breakdown above | 46 | 46 | yes |
| stop-loss $50,000: lookback members | 1,999 | 1,999 | yes |
| stop-loss $50,000: lookback above by latest | 46 | 46 | yes |
| out-of-pocket 2025: members | 55 | 55 | yes |
| out-of-pocket 2025: cost share $ | 4,817.14 | 4,817.14 | yes |
| out-of-pocket 2025: above $3,000 | 0 | 0 | yes |
| out-of-pocket 2025: above $6,000 | 0 | 0 | yes |
| out-of-pocket 2025: above $9,000 | 0 | 0 | yes |
| out-of-pocket 2026: members | 1,999 | 1,999 | yes |
| out-of-pocket 2026: cost share $ | 4,375,384.66 | 4,375,384.66 | yes |
| out-of-pocket 2026: above $3,000 | 546 | 546 | yes |
| out-of-pocket 2026: above $6,000 | 230 | 230 | yes |
| out-of-pocket 2026: above $9,000 | 73 | 73 | yes |
| out-of-pocket 2027: members | 2 | 2 | yes |
| out-of-pocket 2027: cost share $ | 72.67 | 72.67 | yes |
| out-of-pocket 2027: above $3,000 | 0 | 0 | yes |
| out-of-pocket 2027: above $6,000 | 0 | 0 | yes |
| out-of-pocket 2027: above $9,000 | 0 | 0 | yes |
| out-of-pocket watch: members | 107 | 107 | yes |
| out-of-pocket by plan: members | 1,999 | 1,999 | yes |
| out-of-pocket by plan: above | 230 | 230 | yes |
| out-of-pocket crossing months: above by latest date | 230 | 230 | yes |
| out-of-pocket $3,000 / $25,000 before: members above | 325 | 325 | yes |
| out-of-pocket $3,000 / $25,000 before: $ above | 4,417,638.48 | 4,417,638.48 | yes |
| out-of-pocket $3,000 / $25,000 after: members above | 364 | 364 | yes |
| out-of-pocket $3,000 / $25,000 after: $ above | 5,721,738.0 | 5,721,738.0 | yes |
| out-of-pocket $3,000 / $50,000 before: members above | 46 | 46 | yes |
| out-of-pocket $3,000 / $50,000 before: $ above | 595,944.04 | 595,944.04 | yes |
| out-of-pocket $3,000 / $50,000 after: members above | 63 | 63 | yes |
| out-of-pocket $3,000 / $50,000 after: $ above | 1,004,105.44 | 1,004,105.44 | yes |
| out-of-pocket $6,000 / $25,000 before: members above | 325 | 325 | yes |
| out-of-pocket $6,000 / $25,000 before: $ above | 4,417,638.48 | 4,417,638.48 | yes |
| out-of-pocket $6,000 / $25,000 after: members above | 331 | 331 | yes |
| out-of-pocket $6,000 / $25,000 after: $ above | 4,987,495.61 | 4,987,495.61 | yes |
| out-of-pocket $6,000 / $50,000 before: members above | 46 | 46 | yes |
| out-of-pocket $6,000 / $50,000 before: $ above | 595,944.04 | 595,944.04 | yes |
| out-of-pocket $6,000 / $50,000 after: members above | 56 | 56 | yes |
| out-of-pocket $6,000 / $50,000 after: $ above | 843,723.16 | 843,723.16 | yes |
| out-of-pocket $9,000 / $25,000 before: members above | 325 | 325 | yes |
| out-of-pocket $9,000 / $25,000 before: $ above | 4,417,638.48 | 4,417,638.48 | yes |
| out-of-pocket $9,000 / $25,000 after: members above | 325 | 325 | yes |
| out-of-pocket $9,000 / $25,000 after: $ above | 4,622,558.22 | 4,622,558.22 | yes |
| out-of-pocket $9,000 / $50,000 before: members above | 46 | 46 | yes |
| out-of-pocket $9,000 / $50,000 before: $ above | 595,944.04 | 595,944.04 | yes |
| out-of-pocket $9,000 / $50,000 after: members above | 48 | 48 | yes |
| out-of-pocket $9,000 / $50,000 after: $ above | 723,242.51 | 723,242.51 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 12223 |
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
| HDHP | 471 | 4188 | 8.89 | $13,587 |
| HMO | 509 | 4461 | 8.76 | $11,917 |
| PPO | 504 | 4268 | 8.47 | $11,820 |
| EPO | 515 | 4443 | 8.63 | $11,346 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0825 | 7 | 5 | 71.4% |
| MBR-1168 | 8 | 5 | 62.5% |
| MBR-0800 | 11 | 5 | 45.5% |
| MBR-0296 | 12 | 5 | 41.7% |
| MBR-0961 | 12 | 5 | 41.7% |

## Later paid services after a denial: 30-day view

Latest stored service date: 2027-01-01. The table excludes denials less than 30 calendar days before that date. A match is a paid claim for the same member and procedure on a strictly later service date within 30 days.

Claims are not linked; an observed match could be a new visit, not a resubmission or recovery. The cutoff does not establish coverage or enrollment. Synthetic data only.

| Denial reason | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible |
| --- | ---: | ---: | ---: | ---: |
| out-of-network provider | 508 | 29 | 79 | 15.55% |
| not medically necessary | 494 | 56 | 58 | 11.74% |
| missing prior authorization | 469 | 43 | 75 | 15.99% |
| timely filing exceeded | 446 | 43 | 61 | 13.68% |
| duplicate claim | 233 | 27 | 36 | 15.45% |
| All reasons | 2,150 | 198 | 309 | 14.37% |

The 309 matched denials point to 302 distinct nearest paid member/procedure/date keys. 7 of those keys match more than one denial, covering 14 denials. A key is a grouping of service records, not a claim link or a count of visits.

29 matched denials had more than one distinct candidate paid date within 30 days. The nearest date is used for timing; that choice does not identify which paid claim, if any, relates to the denial.

### By plan of the denied claim

Same eligible denials, split by the plan on the denied claim. The later match may carry a different plan. Reason and month mix can differ between plans, so do not read a gap as a plan effect. The 95% Wilson interval treats denials as independent, but members can have several, so it is likely narrower than it should be. Overlapping intervals do not show that plans are the same.

| Plan | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible | 95% interval |
| --- | ---: | ---: | ---: | ---: | ---: |
| EPO | 549 | 49 | 93 | 16.94% | 14.0% to 20.3% |
| HDHP | 523 | 48 | 72 | 13.77% | 11.1% to 17.0% |
| HMO | 553 | 55 | 77 | 13.92% | 11.3% to 17.1% |
| PPO | 525 | 46 | 67 | 12.76% | 10.2% to 15.9% |

### Cumulative matches on the same eligible denials

All rows use the same 30-day eligible cohort. The shorter windows do not add recent denials. A match at day 7 also counts at day 14 and day 30, so do not add the rows.

| Days after denied service | Eligible denials | Denials with later paid match | Share of eligible |
| ---: | ---: | ---: | ---: |
| 7 | 2,150 | 92 | 4.28% |
| 14 | 2,150 | 165 | 7.67% |
| 30 | 2,150 | 309 | 14.37% |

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
| 2026-09 | 522 | 0 | 92 | 17.62% |
| 2026-10 | 811 | 0 | 140 | 17.26% |
| 2026-11 | 674 | 0 | 71 | 10.53% |
| 2026-12 | 31 | 198 | 0 | 0.00% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 1213 | $30,166,765 | $23,291,281 | 77.2% |
| 70450 | 1520 | $995,500 | $768,863 | 77.2% |
| 99213 | 1550 | $185,848 | $143,584 | 77.3% |
| 99214 | 1507 | $254,428 | $197,197 | 77.5% |
| 43239 | 1574 | $3,278,238 | $2,541,833 | 77.5% |
| 97110 | 1488 | $178,802 | $138,701 | 77.6% |

## Paid-amount concentration

Share of total paid (17360 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 174 | 17.3% |
| top 5% | 868 | 65.7% |
| top 10% | 1736 | 85.2% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Stop-loss sensitivity by service year

Paid dollars above a per-member attachment point, adding up each member's claims within one service calendar year. Illustrative synthetic data: not a quote, contract terms or a forecast. A year's months with claims and latest service date do not show the year is complete.

| Service year | Months with claims | Latest service date | Members | Attachment | Members above | Paid above | Share of year's paid |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 2025 | 2 | 2025-12-30 | 60 | $10,000 | 1 | $7,067 | 19.9% |
| 2025 | 2 | 2025-12-30 | 60 | $25,000 | 0 | $0 | 0.0% |
| 2025 | 2 | 2025-12-30 | 60 | $50,000 | 0 | $0 | 0.0% |
| 2026 | 12 | 2026-12-31 | 1999 | $10,000 | 827 | $13,165,598 | 54.3% |
| 2026 | 12 | 2026-12-31 | 1999 | $25,000 | 325 | $4,417,638 | 18.2% |
| 2026 | 12 | 2026-12-31 | 1999 | $50,000 | 46 | $595,944 | 2.5% |
| 2027 | 1 | 2027-01-01 | 2 | not shown (too few members or nothing paid) | | | |

## Stop-loss watch list

![Paid per member with attachment lines](member_paid_distribution.png)

Members by paid dollars in service year 2026, latest stored service date 2026-12-31. Approaching means at least 50% of the attachment but not above it. Illustrative synthetic data: not contract terms, and it does not predict who will cross. Member list: `python scripts/query.py stopwatch --csv`.

| Attachment | Members above | Members approaching |
| --- | ---: | ---: |
| $25,000 | 325 | 459 |
| $50,000 | 46 | 279 |

## Out-of-pocket limit screen

![Cost share per member with limit lines](cost_share_distribution.png)

Each member's cost share (allowed minus paid on non-denied claims) added up within a service year and compared with hypothetical annual limits. The synthetic generator applies no deductible or limit, so a member above one is not an adjudication error. Denied claims are left out. A year may be only partly covered. Not plan terms. Command: `python scripts/query.py oopscreen`.

| Service year | Members | Limit | Members above | Cost share above limit | Largest member cost share |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2025 | 55 | $3,000 | 0 | $0 | $1,755 |
| 2025 | 55 | $6,000 | 0 | $0 | $1,755 |
| 2025 | 55 | $9,000 | 0 | $0 | $1,755 |
| 2026 | 1999 | $3,000 | 546 | $1,743,538 | $25,978 |
| 2026 | 1999 | $6,000 | 230 | $619,092 | $25,978 |
| 2026 | 1999 | $9,000 | 73 | $205,027 | $25,978 |
| 2027 | 2 | $3,000 | 0 | $0 | $58 |
| 2027 | 2 | $6,000 | 0 | $0 | $58 |
| 2027 | 2 | $9,000 | 0 | $0 | $58 |

### Members above the limit by plan

Service year 2026, hypothetical $6,000 limit, with a 95% interval. The generator applies no plan design, so differences between plan types here are not benefit effects, and overlapping intervals are weak evidence of any difference. No enrollment data.

| Plan | Members with a non-denied claim | Above limit | Share above (95% interval) |
| --- | ---: | ---: | ---: |
| EPO | 515 | 49 | 9.5% (7.3% to 12.4%) |
| HDHP | 471 | 50 | 10.6% (8.1% to 13.7%) |
| HMO | 509 | 64 | 12.6% (10.0% to 15.7%) |
| PPO | 504 | 67 | 13.3% (10.6% to 16.5%) |

### Members close to the limit

Service year 2026: 107 members have cost share of at least 80% of a hypothetical $6,000 limit and are not above it. Being close does not predict crossing. Member list: `python scripts/query.py oopwatch --csv`.

### When members went above the limit

Service year 2026, hypothetical $6,000 limit, cost share added in service-date order through 2026-12-31. Early months are sparse backfill and the latest month may be partial, so the monthly counts are not a seasonal pattern or a forecast.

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
| 2026-10 | 58 | 104 |
| 2026-11 | 92 | 196 |
| 2026-12 | 34 | 230 |

## Out-of-pocket limit and stop-loss together

Service year 2026. What if the plan had absorbed cost share above a hypothetical out-of-pocket limit? That amount is added to each member's paid dollars, then compared with the stop-loss attachments. It assumes every such dollar counts toward the attachment, which a real contract may not. Synthetic data; not plan or contract terms.

| Limit | Attachment | Members above: as paid | Members above: with limit | Dollars above: as paid | Dollars above: with limit |
| ---: | ---: | ---: | ---: | ---: | ---: |
| $3,000 | $25,000 | 325 | 364 | $4,417,638 | $5,721,738 |
| $3,000 | $50,000 | 46 | 63 | $595,944 | $1,004,105 |
| $6,000 | $25,000 | 325 | 331 | $4,417,638 | $4,987,496 |
| $6,000 | $50,000 | 46 | 56 | $595,944 | $843,723 |
| $9,000 | $25,000 | 325 | 325 | $4,417,638 | $4,622,558 |
| $9,000 | $50,000 | 46 | 48 | $595,944 | $723,243 |

## Members above an attachment by plan

Service year 2026. Share of members with a claim whose paid dollars are above the attachment, with a 95% interval. Overlapping intervals are weak evidence of a real difference between plans. There is no enrollment data, so this is not a rate per enrolled member. Synthetic data; illustrative attachments.

| Attachment | Plan | Members with claims | Above | Share above (95% interval) | Paid above |
| --- | --- | ---: | ---: | ---: | ---: |
| $25,000 | EPO | 515 | 68 | 13.2% (10.6% to 16.4%) | $902,173 |
| $25,000 | HDHP | 471 | 93 | 19.7% (16.4% to 23.6%) | $1,258,551 |
| $25,000 | HMO | 509 | 76 | 14.9% (12.1% to 18.3%) | $1,041,702 |
| $25,000 | PPO | 504 | 88 | 17.5% (14.4% to 21.0%) | $1,215,213 |
| $50,000 | EPO | 515 | 8 | 1.6% (0.8% to 3.0%) | $89,144 |
| $50,000 | HDHP | 471 | 14 | 3.0% (1.8% to 4.9%) | $222,492 |
| $50,000 | HMO | 509 | 12 | 2.4% (1.4% to 4.1%) | $147,323 |
| $50,000 | PPO | 504 | 12 | 2.4% (1.4% to 4.1%) | $136,985 |

## Who ended up above the attachment

Members grouped by paid dollars for service through 2026-10-31, then checked for service through 2026-12-31. Approaching means at least 50% of the attachment but not above it. This looks back by service date: claims for early dates were also added later, so it is not what a watch list would have shown then, and the shares are not a forecast. Synthetic data.

| Attachment | Position at cutoff | Members | Above by latest date | Share |
| --- | --- | ---: | ---: | ---: |
| $25,000 | above | 158 | 158 | 100.0% |
| $25,000 | approaching | 337 | 88 | 26.1% |
| $25,000 | below | 1491 | 78 | 5.2% |
| $25,000 | no claim yet | 13 | 1 | 7.7% |
| $50,000 | above | 14 | 14 | 100.0% |
| $50,000 | approaching | 144 | 19 | 13.2% |
| $50,000 | below | 1828 | 13 | 0.7% |
| $50,000 | no claim yet | 13 | 0 | 0.0% |

## Stop-loss what-if: later paid repeats

Service year 2026, with and without later paid claims that follow an earlier paid claim on the same member, procedure and service date. Check these before counting the dollars toward an attachment. Repeat services can be legitimate, so the second column is not a corrected figure. Synthetic data; illustrative attachments.

| Attachment | Members above | Above without repeats | Paid above | Paid above without repeats |
| --- | ---: | ---: | ---: | ---: |
| $25,000 | 325 | 315 | $4,417,638 | $4,075,731 |
| $50,000 | 46 | 39 | $595,944 | $492,437 |

Above $25,000 only with those claims: MBR-1585, MBR-0257, MBR-1150, MBR-0076, MBR-1012, MBR-0115, MBR-0458, MBR-1705, MBR-1305, MBR-0573.

Above $50,000 only with those claims: MBR-1973, MBR-1155, MBR-0371, MBR-1695, MBR-0743, MBR-0200, MBR-0598.

## New above an attachment with the latest batch

Members who are above the attachment in service year 2026 only once batch CLM-70101-B05 is counted. A batch can carry back-dated service, so new means new to this store, not newly incurred. Synthetic data; illustrative attachments, not a notification rule.

| Attachment | Member | Paid before batch | Added by batch | Paid now |
| --- | --- | ---: | ---: | ---: |
| $25,000 | none | - | - | - |
| $50,000 | none | - | - | - |

## What the dollars are for members above the attachment

Members above $50,000 paid in service year 2026: 46, with $2,895,944 paid in total (all of it, not only the part above the attachment). The group is picked by paid dollars, so costly procedures are expected to lead it. It does not show why anyone crossed. Top five procedures, synthetic data.

| Procedure | Paid for this group | Share of group's paid | Share of everyone else's paid | Members in group with it |
| --- | ---: | ---: | ---: | ---: |
| 27447 | $2,769,660 | 95.6% | 79.4% | 46 |
| 43239 | $67,064 | 2.3% | 9.7% | 32 |
| 99285 | $30,794 | 1.1% | 5.0% | 28 |
| 70450 | $14,496 | 0.5% | 3.0% | 21 |
| 99214 | $3,701 | 0.1% | 0.8% | 22 |

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 550 | 43239 (13%), 99285 (12%), 99213 (11%) |
| out-of-network provider | 537 | 80053 (12%), 43239 (11%), 70450 (11%) |
| missing prior authorization | 512 | 85025 (12%), 99213 (11%), 43239 (11%) |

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
| 27447 | 1423 | $24,916 | $19,727,411 | 14.8% |
| 43239 | 1842 | $2,075 | $2,148,632 | 14.5% |
| 99285 | 1809 | $1,051 | $1,091,654 | 13.3% |
| 70450 | 1744 | $653 | $654,160 | 12.8% |
| 99214 | 1739 | $169 | $167,559 | 13.3% |

## Member utilization

1984 of 1999 synthetic members have 3+ claims and account for 99.8% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1200 | 22 | $22,071 |
| MBR-0784 | 19 | $49,103 |
| MBR-1601 | 19 | $46,215 |
| MBR-0220 | 19 | $27,042 |
| MBR-1276 | 19 | $14,078 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 598 | not medically necessary | 140 |
| HDHP | 571 | out-of-network provider | 131 |
| HMO | 608 | not medically necessary | 144 |
| PPO | 571 | not medically necessary | 143 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| HMO | 4461 | 13.6% | 12.7% to 14.7% | no |
| EPO | 4443 | 13.5% | 12.5% to 14.5% | no |
| PPO | 4268 | 13.4% | 12.4% to 14.4% | no |
| HDHP | 4188 | 13.6% | 12.6% to 14.7% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $256 | $1,533 | $1,605 | $1,619 | $1,412 | $1,574 |
| HDHP | $317 | $1,777 | $1,796 | $1,842 | $1,693 | $1,911 |
| HMO | $283 | $1,764 | $1,724 | $1,490 | $1,577 | $1,542 |
| PPO | $260 | $1,442 | $1,630 | $1,442 | $1,770 | $1,754 |

## Denial rate: plan x age band

![Denial rate by plan and age band](denial_matrix.png)

Overall 13.5%. The widest gap between two cells with 30+ claims is 4.7 points. With this many cells some gaps arrive by chance, and plan and age are synthetic labels that the generator does not use to decide denials: prompts to look, not findings.

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.5%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

![Procedure denial rates](procedure_denial_intervals.png)

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.5%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 43239 | 1842 | 14.5% | 13.0% to 16.2% | no |
| 93000 | 1834 | 13.5% | 12.0% to 15.1% | no |
| 99285 | 1809 | 13.3% | 11.8% to 15.0% | no |
| 99213 | 1793 | 13.6% | 12.0% to 15.2% | no |
| 70450 | 1744 | 12.8% | 11.4% to 14.5% | no |
| 80053 | 1744 | 13.2% | 11.7% to 14.9% | no |
| 99214 | 1739 | 13.3% | 11.8% to 15.0% | no |
| 85025 | 1724 | 13.5% | 12.0% to 15.2% | no |
| 97110 | 1708 | 12.9% | 11.4% to 14.5% | no |
| 27447 | 1423 | 14.8% | 13.0% to 16.7% | no |

## Denial-reason mix by procedure

Among 2348 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 33.882, df = 36, p = 0.5697, Cramer's V = 0.0601. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1574 | 22.5% | 15.5% | $1,615 |
| 93000 | 1587 | 22.2% | 15.4% | $78 |
| 27447 | 1213 | 22.8% | 15.3% | $19,201 |
| 97110 | 1488 | 22.4% | 15.2% | $93 |
| 99213 | 1550 | 22.7% | 15.1% | $93 |
| 99285 | 1568 | 22.4% | 15.1% | $820 |
| 99214 | 1507 | 22.5% | 15.0% | $131 |
| 80053 | 1514 | 22.1% | 15.0% | $62 |
| 85025 | 1491 | 22.3% | 15.0% | $41 |
| 70450 | 1520 | 22.8% | 14.9% | $506 |

## Member denial experience

Members with 3+ claims (1984). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 622 | 31.4% |
| 1 denial | 705 | 35.5% |
| 2+ denials | 657 | 33.1% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 3110 | 398 | 12.8% | out-of-network provider |
| 18-29 | 2710 | 360 | 13.3% | missing prior authorization |
| 30-44 | 2831 | 368 | 13.0% | out-of-network provider |
| 45-59 | 2856 | 397 | 13.9% | not medically necessary |
| 60-74 | 2961 | 392 | 13.2% | not medically necessary |
| 75+ | 2892 | 433 | 15.0% | missing prior authorization |

## Denial-reason shift, latest two ended months

Each reason's share of all claims, 2026-11 (5,046 claims) to 2026-12 (1,707 claims), with a 95% interval for the change. Several reasons are tested at once without adjustment and claims from one member are treated as independent, so read an interval that excludes zero as a prompt to look, not a finding. Synthetic data.

**2026-12 can still gain claims from later batches**, so its counts and these changes are provisional.

| Reason | 2026-11 | 2026-12 | Change (points) | 95% interval (points) |
| --- | ---: | ---: | ---: | ---: |
| out-of-network provider | 156 (3.09%) | 37 (2.17%) | -0.92 | -1.71 to -0.00 |
| not medically necessary | 143 (2.83%) | 64 (3.75%) | +0.92 | -0.03 to +2.01 |
| missing prior authorization | 118 (2.34%) | 47 (2.75%) | +0.41 | -0.40 to +1.38 |
| timely filing exceeded | 156 (3.09%) | 46 (2.69%) | -0.40 | -1.24 to +0.59 |
| duplicate claim | 101 (2.00%) | 35 (2.05%) | +0.05 | -0.66 to +0.91 |

## What moved paid dollars, latest two ended months

![Paid change bridge](paid_change_bridge.png)

**2026-12 can still gain claims from later batches through 2027-03-30.** A drop against 2026-11 may only be incomplete data.

Paid went from $7,360,944 on 5,046 claims (2026-11) to $2,397,506 on 1,707 claims (2026-12). The three parts add up to the change (rounding aside). Synthetic data: monthly claim volume follows how batches were generated and months differ in length, so do not read volume as utilization.

| Part | Paid dollars |
| --- | ---: |
| Claim volume | -$4,870,827 |
| Procedure mix | $63,052 |
| Paid per claim within procedure (includes denial changes) | -$155,662 |
| Total change | -$4,963,438 |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

\* This month can still gain claims from later batches, so its changes are provisional and a drop may only be incomplete data.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +505.9% | +477.6% | +1.42 pp |
| 2026-10\* | +45.4% | +38.9% | +0.91 pp |
| 2026-11\* | -11.3% | -2.5% | -0.89 pp |
| 2026-12\* | -66.2% | -67.4% | +0.06 pp |

## Potential duplicate services

502 groups share a member, procedure and service date (review queue, not a quality failure).

| Member | Procedure | Date | Claims | Paid |
| --- | --- | --- | ---: | ---: |
| MBR-1973 | 27447 | 2026-10-13 | 3 | $55,302 |
| MBR-0743 | 27447 | 2026-08-29 | 2 | $54,807 |
| MBR-1155 | 27447 | 2026-11-03 | 2 | $43,752 |
| MBR-1733 | 27447 | 2026-10-01 | 2 | $42,544 |
| MBR-1585 | 27447 | 2026-12-30 | 2 | $41,778 |

## Cost by age band

![Average paid by age band](age_band_costs.png)

![Monthly billed vs paid](monthly_financials.png)

![Denial rate by service month](monthly_denial_rate.png)

![Denial reasons](denial_reasons.png)

Synthetic data generated by `healthdata.claims.ClaimGenerator`. Codes, plan types and payment rules are illustrative examples, not authoritative coding or adjudication logic. Not medical, financial or insurance advice.

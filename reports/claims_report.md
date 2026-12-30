# Healthcare Data - claims pipeline report

Generated 2026-12-30 03:48 UTC. All data is synthetic - no real member, patient or plan information.

**16520 claims** in store. Billed $41,326,203, paid $23,089,551, denied 2247 overall.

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
| 2026-10 | 5434 | $13,101,941 | $9,932,544 | $7,169,531 | 14.5% |
| 2026-11 | 4751 | $12,460,761 | $9,500,122 | $6,979,449 | 13.4% |
| 2026-12 | 1421 | $3,763,088 | $2,839,306 | $1,984,848 | 13.3% |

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
| 2026-09 | 3914 | 23.7% | 30 / 30 |
| 2026-10 (largest) | 5434 | 32.9% | 31 / 31 |
| 2026-11 | 4751 | 28.8% | 30 / 30 |
| 2026-12 | 1421 | 8.6% | 28 / 31 |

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
| 2026-10 | generated | 3829 | 70.9% | 14.7% |
| 2026-10 | regenerated | 1571 | 29.1% | 12.0% |
| 2026-11 | generated | 3710 | 78.4% | 13.8% |
| 2026-11 | regenerated | 1022 | 21.6% | 10.6% |
| 2026-12 | generated | 1421 | 100.0% | 13.3% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2920 | $2,537 | $4,254,474 | 13.1% |
| J06.9 | Acute upper respiratory infection | 2853 | $2,486 | $3,990,515 | 13.8% |
| Z00.00 | General adult medical exam | 2230 | $3,111 | $3,918,608 | 14.3% |
| M54.5 | Low back pain | 2896 | $2,352 | $3,912,276 | 13.6% |
| E11.9 | Type 2 diabetes without complications | 2790 | $2,344 | $3,588,617 | 13.5% |
| R51 | Headache | 2831 | $2,309 | $3,425,061 | 13.6% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| I10 | 2920 | 13.1% | 11.9% to 14.3% | no |
| M54.5 | 2896 | 13.6% | 12.4% to 14.9% | no |
| J06.9 | 2853 | 13.8% | 12.6% to 15.1% | no |
| R51 | 2831 | 13.6% | 12.4% to 14.9% | no |
| E11.9 | 2790 | 13.5% | 12.3% to 14.8% | no |
| Z00.00 | 2230 | 14.3% | 12.9% to 15.8% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 43239 | 331 | 15.1% | $388,636 |
| J06.9 | 93000 | 325 | 12.3% | $18,703 |
| R51 | 80053 | 319 | 11.9% | $15,111 |
| M54.5 | 80053 | 313 | 14.1% | $13,823 |
| I10 | 93000 | 312 | 15.4% | $17,665 |
| I10 | 99214 | 312 | 11.9% | $30,838 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 12654 | 76.6% | $31,171,753 | $20,410,287 |
| adjusted | 1619 | 9.8% | $4,099,724 | $2,679,264 |
| denied | 2247 | 13.6% | $6,054,726 | $0 |

## Leading denial reason by month

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 522 | missing prior authorization | 26.1% |
| 2026-10 | 786 | out-of-network provider | 24.3% |
| 2026-11 | 638 | timely filing exceeded | 23.4% |
| 2026-12 | 189 | not medically necessary | 27.5% |

## Denial reasons

- not medically necessary (523)
- out-of-network provider (518)
- missing prior authorization (497)
- timely filing exceeded (465)
- duplicate claim (244)

## Plan mix

- EPO: 4235
- HMO: 4235
- PPO: 4065
- HDHP: 3985

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 4235 | 13.6% | 54.1% |
| HMO | 4235 | 13.8% | 55.1% |
| PPO | 4065 | 13.4% | 55.8% |
| HDHP | 3985 | 13.6% | 58.5% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 3519 | 22.5% | 16.1% |
| HMO | 3650 | 23.0% | 15.6% |
| EPO | 3659 | 23.0% | 14.9% |
| HDHP | 3445 | 22.4% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $6,054,726.27 | 14.6% |
| Network discount | $8,019,547.86 | 19.4% |
| Member share | $4,162,377.84 | 10.1% |
| Plan paid | $23,089,550.95 | 55.9% |
| Total billed | $41,326,202.92 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 4065 | $148.64 | $2,559.80 | $32,562.18 |
| HMO | 4235 | $148.83 | $2,668.04 | $32,409.21 |
| HDHP | 3985 | $152.72 | $2,723.19 | $32,314.99 |
| EPO | 4235 | $148.36 | $2,610.44 | $32,127.11 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 16520 claims: chi2 = 0.27, df = 3, p = 0.9655. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 16520 claims: chi2 = 9.409, df = 5, p = 0.0938. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1999 members with claims: mean 8.264, variance 8.653, variance-to-mean ratio 1.047. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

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
| EPO | 4235 | 13.6% | 1,805,959.55 | 17.4% |
| HMO | 4235 | 13.8% | 1,609,128.73 | 15.2% |
| PPO | 4065 | 13.4% | 1,413,525.21 | 14.1% |
| HDHP | 3985 | 13.6% | 1,226,112.78 | 11.8% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 962 | 42.8% | 2,858,531.74 |
| clinical review | 523 | 23.3% | 1,311,442.72 |
| network / coverage | 518 | 23.1% | 1,373,175.84 |
| billing error | 244 | 10.9% | 511,575.97 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 12654 | 12654 | 84.9% | 77.5% |
| adjusted | 1619 | 1619 | 84.8% | 78.0% |
| denied | 2247 | 2004 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 binomial standard errors from the rate across all claims with valid service dates. Cells under 20 claims contribute to that overall rate but are not screened. The screen treats claims as independent and does not adjust for testing many cells. Flags are prompts to investigate, not findings. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 497 | $1,448,546 | 23.9% | $2,915 |
| timely filing exceeded | 465 | $1,409,986 | 23.3% | $3,032 |
| out-of-network provider | 518 | $1,373,176 | 22.7% | $2,651 |
| not medically necessary | 523 | $1,311,443 | 21.7% | $2,508 |
| duplicate claim | 244 | $511,576 | 8.5% | $2,097 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 470 (500 later claims)
- Later claims denied as duplicate: 244
- Later claims still paid: 239 ($464,414 to review)
- Claims denied as duplicate with no matching original: 0
- Of the later paid claims, 210 ($433,688) follow an earlier paid claim in the group; 29 ($30,726) have no earlier paid claim, so they are not a second payment in this store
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
| same billed and diagnosis | 106 | $214,724 |
| different billed | 104 | $218,964 |

Where the later paid dollars sit, by procedure. Later means a higher claim ID in the same group. Paid is what to review, not a confirmed overpayment. Claim list: `python scripts/query.py duppaid --csv`.

| Procedure | Later paid claims | Paid to review | Share of paid to review |
| --- | ---: | ---: | ---: |
| 27447 | 24 | $398,318 | 85.8% |
| 43239 | 18 | $23,045 | 5.0% |
| 99285 | 27 | $18,369 | 4.0% |
| 70450 | 34 | $14,631 | 3.2% |
| 99214 | 22 | $2,530 | 0.5% |
| 97110 | 25 | $2,011 | 0.4% |
| 93000 | 25 | $1,974 | 0.4% |
| 99213 | 15 | $1,342 | 0.3% |
| 80053 | 25 | $1,292 | 0.3% |
| 85025 | 24 | $902 | 0.2% |

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 5 | 0.2% | $15,735 | 0.1% |
| 2 claims | 18 | 0.9% | $56,816 | 0.2% |
| 3 claims | 47 | 2.4% | $223,644 | 1.0% |
| 4+ claims | 1929 | 96.5% | $22,793,355 | 98.7% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 4781 | 28.9% | $185,704 | 0.8% | 13.5% |
| $100-$999 | 7696 | 46.6% | $1,404,498 | 6.1% | 13.4% |
| $1,000-$9,999 | 2687 | 16.3% | $2,717,629 | 11.8% | 13.8% |
| $10,000+ | 1356 | 8.2% | $18,781,720 | 81.3% | 14.8% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 16,520 | 16,520 | yes |
| claims: plan mix | 16,520 | 16,520 | yes |
| claims: plan performance | 16,520 | 16,520 | yes |
| claims: age bands | 16,520 | 16,520 | yes |
| claims: cost per member | 16,520 | 16,520 | yes |
| billed $: monthly view | 41,326,202.92 | 41,326,202.92 | yes |
| allowed $: monthly view | 31,509,399.99 | 31,509,399.99 | yes |
| paid $: monthly view | 23,089,550.95 | 23,089,550.95 | yes |
| paid $: age bands | 23,089,550.95 | 23,089,550.95 | yes |
| billed $: waterfall components | 41,326,202.92 | 41,326,202.92 | yes |
| paid $: waterfall | 23,089,550.95 | 23,089,550.95 | yes |
| denied claims: monthly view | 2,247 | 2,247 | yes |
| denied claims: reasons | 2,247 | 2,247 | yes |
| denial follow-up: matchable denials | 2,247 | 2,247 | yes |
| denial follow-up: 30-day eligible denials | 2,029 | 2,029 | yes |
| denial follow-up: matches within 30 days | 288 | 288 | yes |
| claims by status: adjusted | 1,619 | 1,619 | yes |
| claims by status: denied | 2,247 | 2,247 | yes |
| claims by status: paid | 12,654 | 12,654 | yes |
| paid $ by status: adjusted | 2,679,263.96 | 2,679,263.96 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 20,410,286.99 | 20,410,286.99 | yes |
| denial follow-up: EPO eligible denials | 523 | 523 | yes |
| denial follow-up: EPO matches within 30 days | 87 | 87 | yes |
| denial follow-up: HDHP eligible denials | 487 | 487 | yes |
| denial follow-up: HDHP matches within 30 days | 66 | 66 | yes |
| denial follow-up: HMO eligible denials | 522 | 522 | yes |
| denial follow-up: HMO matches within 30 days | 70 | 70 | yes |
| denial follow-up: PPO eligible denials | 497 | 497 | yes |
| denial follow-up: PPO matches within 30 days | 65 | 65 | yes |
| duplicate denials with nothing paid on the service key | 30 | 30 | yes |
| stop-loss $25,000: watch list above | 304 | 304 | yes |
| stop-loss $25,000: plan split members | 1,999 | 1,999 | yes |
| stop-loss $25,000: plan split above | 304 | 304 | yes |
| stop-loss $25,000: plan split $ above | 3,973,849.41 | 3,973,849.41 | yes |
| stop-loss $25,000: duplicate what-if above | 304 | 304 | yes |
| stop-loss $25,000: procedure breakdown above | 304 | 304 | yes |
| stop-loss $25,000: lookback members | 1,999 | 1,999 | yes |
| stop-loss $25,000: lookback above by latest | 304 | 304 | yes |
| stop-loss $50,000: watch list above | 39 | 39 | yes |
| stop-loss $50,000: plan split members | 1,999 | 1,999 | yes |
| stop-loss $50,000: plan split above | 39 | 39 | yes |
| stop-loss $50,000: plan split $ above | 502,800.0 | 502,800.0 | yes |
| stop-loss $50,000: duplicate what-if above | 39 | 39 | yes |
| stop-loss $50,000: procedure breakdown above | 39 | 39 | yes |
| stop-loss $50,000: lookback members | 1,999 | 1,999 | yes |
| stop-loss $50,000: lookback above by latest | 39 | 39 | yes |
| out-of-pocket 2025: members | 55 | 55 | yes |
| out-of-pocket 2025: cost share $ | 4,817.14 | 4,817.14 | yes |
| out-of-pocket 2025: above $3,000 | 0 | 0 | yes |
| out-of-pocket 2025: above $6,000 | 0 | 0 | yes |
| out-of-pocket 2025: above $9,000 | 0 | 0 | yes |
| out-of-pocket 2026: members | 1,999 | 1,999 | yes |
| out-of-pocket 2026: cost share $ | 4,157,560.7 | 4,157,560.7 | yes |
| out-of-pocket 2026: above $3,000 | 527 | 527 | yes |
| out-of-pocket 2026: above $6,000 | 213 | 213 | yes |
| out-of-pocket 2026: above $9,000 | 65 | 65 | yes |
| out-of-pocket by plan: members | 1,999 | 1,999 | yes |
| out-of-pocket by plan: above | 213 | 213 | yes |
| out-of-pocket crossing months: above by latest date | 213 | 213 | yes |
| out-of-pocket $3,000 / $25,000 before: members above | 304 | 304 | yes |
| out-of-pocket $3,000 / $25,000 before: $ above | 3,973,849.41 | 3,973,849.41 | yes |
| out-of-pocket $3,000 / $25,000 after: members above | 344 | 344 | yes |
| out-of-pocket $3,000 / $25,000 after: $ above | 5,148,946.86 | 5,148,946.86 | yes |
| out-of-pocket $3,000 / $50,000 before: members above | 39 | 39 | yes |
| out-of-pocket $3,000 / $50,000 before: $ above | 502,800.0 | 502,800.0 | yes |
| out-of-pocket $3,000 / $50,000 after: members above | 54 | 54 | yes |
| out-of-pocket $3,000 / $50,000 after: $ above | 841,133.81 | 841,133.81 | yes |
| out-of-pocket $6,000 / $25,000 before: members above | 304 | 304 | yes |
| out-of-pocket $6,000 / $25,000 before: $ above | 3,973,849.41 | 3,973,849.41 | yes |
| out-of-pocket $6,000 / $25,000 after: members above | 310 | 310 | yes |
| out-of-pocket $6,000 / $25,000 after: $ above | 4,475,327.54 | 4,475,327.54 | yes |
| out-of-pocket $6,000 / $50,000 before: members above | 39 | 39 | yes |
| out-of-pocket $6,000 / $50,000 before: $ above | 502,800.0 | 502,800.0 | yes |
| out-of-pocket $6,000 / $50,000 after: members above | 49 | 49 | yes |
| out-of-pocket $6,000 / $50,000 after: $ above | 704,153.24 | 704,153.24 | yes |
| out-of-pocket $9,000 / $25,000 before: members above | 304 | 304 | yes |
| out-of-pocket $9,000 / $25,000 before: $ above | 3,973,849.41 | 3,973,849.41 | yes |
| out-of-pocket $9,000 / $25,000 after: members above | 304 | 304 | yes |
| out-of-pocket $9,000 / $25,000 after: $ above | 4,149,759.17 | 4,149,759.17 | yes |
| out-of-pocket $9,000 / $50,000 before: members above | 39 | 39 | yes |
| out-of-pocket $9,000 / $50,000 before: $ above | 502,800.0 | 502,800.0 | yes |
| out-of-pocket $9,000 / $50,000 after: members above | 41 | 41 | yes |
| out-of-pocket $9,000 / $50,000 after: $ above | 604,185.45 | 604,185.45 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 11383 |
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
| HDHP | 471 | 3985 | 8.46 | $12,868 |
| HMO | 509 | 4235 | 8.32 | $11,447 |
| PPO | 504 | 4065 | 8.07 | $11,081 |
| EPO | 515 | 4235 | 8.22 | $10,907 |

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

Latest stored service date: 2026-12-28. The table excludes denials less than 30 calendar days before that date. A match is a paid claim for the same member and procedure on a strictly later service date within 30 days.

Claims are not linked; an observed match could be a new visit, not a resubmission or recovery. The cutoff does not establish coverage or enrollment. Synthetic data only.

| Denial reason | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible |
| --- | ---: | ---: | ---: | ---: |
| out-of-network provider | 479 | 39 | 74 | 15.45% |
| not medically necessary | 469 | 54 | 52 | 11.09% |
| missing prior authorization | 449 | 48 | 72 | 16.04% |
| timely filing exceeded | 420 | 45 | 56 | 13.33% |
| duplicate claim | 212 | 32 | 34 | 16.04% |
| All reasons | 2,029 | 218 | 288 | 14.19% |

The 288 matched denials point to 281 distinct nearest paid member/procedure/date keys. 7 of those keys match more than one denial, covering 14 denials. A key is a grouping of service records, not a claim link or a count of visits.

28 matched denials had more than one distinct candidate paid date within 30 days. The nearest date is used for timing; that choice does not identify which paid claim, if any, relates to the denial.

### By plan of the denied claim

Same eligible denials, split by the plan on the denied claim. The later match may carry a different plan. Reason and month mix can differ between plans, so do not read a gap as a plan effect. The 95% Wilson interval treats denials as independent, but members can have several, so it is likely narrower than it should be. Overlapping intervals do not show that plans are the same.

| Plan | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible | 95% interval |
| --- | ---: | ---: | ---: | ---: | ---: |
| EPO | 523 | 53 | 87 | 16.63% | 13.7% to 20.1% |
| HDHP | 487 | 53 | 66 | 13.55% | 10.8% to 16.9% |
| HMO | 522 | 63 | 70 | 13.41% | 10.8% to 16.6% |
| PPO | 497 | 49 | 65 | 13.08% | 10.4% to 16.3% |

### Cumulative matches on the same eligible denials

All rows use the same 30-day eligible cohort. The shorter windows do not add recent denials. A match at day 7 also counts at day 14 and day 30, so do not add the rows.

| Days after denied service | Eligible denials | Denials with later paid match | Share of eligible |
| ---: | ---: | ---: | ---: |
| 7 | 2,029 | 83 | 4.09% |
| 14 | 2,029 | 154 | 7.59% |
| 30 | 2,029 | 288 | 14.19% |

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
| 2026-09 | 522 | 0 | 90 | 17.24% |
| 2026-10 | 786 | 0 | 131 | 16.67% |
| 2026-11 | 609 | 29 | 61 | 10.02% |
| 2026-12 | 0 | 189 | 0 | n/a |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 1156 | $28,716,164 | $22,169,464 | 77.2% |
| 70450 | 1451 | $951,216 | $734,575 | 77.2% |
| 99213 | 1453 | $174,414 | $134,725 | 77.2% |
| 99214 | 1428 | $240,699 | $186,673 | 77.5% |
| 99285 | 1493 | $1,578,820 | $1,224,418 | 77.5% |
| 97110 | 1423 | $170,975 | $132,601 | 77.6% |

## Paid-amount concentration

Share of total paid (16520 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 166 | 17.3% |
| top 5% | 826 | 65.6% |
| top 10% | 1652 | 85.2% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Stop-loss sensitivity by service year

Paid dollars above a per-member attachment point, adding up each member's claims within one service calendar year. Illustrative synthetic data: not a quote, contract terms or a forecast. A year's months with claims and latest service date do not show the year is complete.

| Service year | Months with claims | Latest service date | Members | Attachment | Members above | Paid above | Share of year's paid |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 2025 | 2 | 2025-12-30 | 60 | $10,000 | 1 | $7,067 | 19.9% |
| 2025 | 2 | 2025-12-30 | 60 | $25,000 | 0 | $0 | 0.0% |
| 2025 | 2 | 2025-12-30 | 60 | $50,000 | 0 | $0 | 0.0% |
| 2026 | 12 | 2026-12-28 | 1999 | $10,000 | 798 | $12,322,479 | 53.4% |
| 2026 | 12 | 2026-12-28 | 1999 | $25,000 | 304 | $3,973,849 | 17.2% |
| 2026 | 12 | 2026-12-28 | 1999 | $50,000 | 39 | $502,800 | 2.2% |

## Stop-loss watch list

![Paid per member with attachment lines](member_paid_distribution.png)

Members by paid dollars in service year 2026, latest stored service date 2026-12-28. Approaching means at least 50% of the attachment but not above it. Illustrative synthetic data: not contract terms, and it does not predict who will cross. Member list: `python scripts/query.py stopwatch --csv`.

| Attachment | Members above | Members approaching |
| --- | ---: | ---: |
| $25,000 | 304 | 453 |
| $50,000 | 39 | 265 |

## Out-of-pocket limit screen

![Cost share per member with limit lines](cost_share_distribution.png)

Each member's cost share (allowed minus paid on non-denied claims) added up within a service year and compared with hypothetical annual limits. The synthetic generator applies no deductible or limit, so a member above one is not an adjudication error. Denied claims are left out. A year may be only partly covered. Not plan terms. Command: `python scripts/query.py oopscreen`.

| Service year | Members | Limit | Members above | Cost share above limit | Largest member cost share |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2025 | 55 | $3,000 | 0 | $0 | $1,755 |
| 2025 | 55 | $6,000 | 0 | $0 | $1,755 |
| 2025 | 55 | $9,000 | 0 | $0 | $1,755 |
| 2026 | 1999 | $3,000 | 527 | $1,613,234 | $25,975 |
| 2026 | 1999 | $6,000 | 213 | $552,612 | $25,975 |
| 2026 | 1999 | $9,000 | 65 | $175,919 | $25,975 |

### Members above the limit by plan

Service year 2026, hypothetical $6,000 limit, with a 95% interval. The generator applies no plan design, so differences between plan types here are not benefit effects, and overlapping intervals are weak evidence of any difference. No enrollment data.

| Plan | Members with a non-denied claim | Above limit | Share above (95% interval) |
| --- | ---: | ---: | ---: |
| EPO | 515 | 45 | 8.7% (6.6% to 11.5%) |
| HDHP | 471 | 45 | 9.6% (7.2% to 12.5%) |
| HMO | 509 | 62 | 12.2% (9.6% to 15.3%) |
| PPO | 504 | 61 | 12.1% (9.5% to 15.2%) |

### When members went above the limit

Service year 2026, hypothetical $6,000 limit, cost share added in service-date order through 2026-12-28. Early months are sparse backfill and the latest month may be partial, so the monthly counts are not a seasonal pattern or a forecast.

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
| 2026-11 | 89 | 186 |
| 2026-12 | 27 | 213 |

## Out-of-pocket limit and stop-loss together

Service year 2026. What if the plan had absorbed cost share above a hypothetical out-of-pocket limit? That amount is added to each member's paid dollars, then compared with the stop-loss attachments. It assumes every such dollar counts toward the attachment, which a real contract may not. Synthetic data; not plan or contract terms.

| Limit | Attachment | Members above: as paid | Members above: with limit | Dollars above: as paid | Dollars above: with limit |
| ---: | ---: | ---: | ---: | ---: | ---: |
| $3,000 | $25,000 | 304 | 344 | $3,973,849 | $5,148,947 |
| $3,000 | $50,000 | 39 | 54 | $502,800 | $841,134 |
| $6,000 | $25,000 | 304 | 310 | $3,973,849 | $4,475,328 |
| $6,000 | $50,000 | 39 | 49 | $502,800 | $704,153 |
| $9,000 | $25,000 | 304 | 304 | $3,973,849 | $4,149,759 |
| $9,000 | $50,000 | 39 | 41 | $502,800 | $604,185 |

## Members above an attachment by plan

Service year 2026. Share of members with a claim whose paid dollars are above the attachment, with a 95% interval. Overlapping intervals are weak evidence of a real difference between plans. There is no enrollment data, so this is not a rate per enrolled member. Synthetic data; illustrative attachments.

| Attachment | Plan | Members with claims | Above | Share above (95% interval) | Paid above |
| --- | --- | ---: | ---: | ---: | ---: |
| $25,000 | EPO | 515 | 66 | 12.8% (10.2% to 16.0%) | $826,359 |
| $25,000 | HDHP | 471 | 85 | 18.0% (14.8% to 21.8%) | $1,098,794 |
| $25,000 | HMO | 509 | 71 | 13.9% (11.2% to 17.2%) | $961,995 |
| $25,000 | PPO | 504 | 82 | 16.3% (13.3% to 19.7%) | $1,086,702 |
| $50,000 | EPO | 515 | 6 | 1.2% (0.5% to 2.5%) | $77,622 |
| $50,000 | HDHP | 471 | 12 | 2.5% (1.5% to 4.4%) | $172,621 |
| $50,000 | HMO | 509 | 11 | 2.2% (1.2% to 3.8%) | $141,201 |
| $50,000 | PPO | 504 | 10 | 2.0% (1.1% to 3.6%) | $111,356 |

## Who ended up above the attachment

Members grouped by paid dollars for service through 2026-10-31, then checked for service through 2026-12-28. Approaching means at least 50% of the attachment but not above it. This looks back by service date: claims for early dates were also added later, so it is not what a watch list would have shown then, and the shares are not a forecast. Synthetic data.

| Attachment | Position at cutoff | Members | Above by latest date | Share |
| --- | --- | ---: | ---: | ---: |
| $25,000 | above | 152 | 152 | 100.0% |
| $25,000 | approaching | 336 | 81 | 24.1% |
| $25,000 | below | 1494 | 70 | 4.7% |
| $25,000 | no claim yet | 17 | 1 | 5.9% |
| $50,000 | above | 11 | 11 | 100.0% |
| $50,000 | approaching | 141 | 18 | 12.8% |
| $50,000 | below | 1830 | 10 | 0.5% |
| $50,000 | no claim yet | 17 | 0 | 0.0% |

## Stop-loss what-if: later paid repeats

Service year 2026, with and without later paid claims that follow an earlier paid claim on the same member, procedure and service date. Check these before counting the dollars toward an attachment. Repeat services can be legitimate, so the second column is not a corrected figure. Synthetic data; illustrative attachments.

| Attachment | Members above | Above without repeats | Paid above | Paid above without repeats |
| --- | ---: | ---: | ---: | ---: |
| $25,000 | 304 | 293 | $3,973,849 | $3,654,694 |
| $50,000 | 39 | 33 | $502,800 | $405,098 |

Above $25,000 only with those claims: MBR-0257, MBR-0598, MBR-1150, MBR-0076, MBR-1012, MBR-0115, MBR-0458, MBR-1705, MBR-1305, MBR-0573 and 1 more.

Above $50,000 only with those claims: MBR-1973, MBR-1155, MBR-0371, MBR-1695, MBR-0743, MBR-0200.

## New above an attachment with the latest batch

Members who are above the attachment in service year 2026 only once batch CLM-61229-B05 is counted. A batch can carry back-dated service, so new means new to this store, not newly incurred. Synthetic data; illustrative attachments, not a notification rule.

| Attachment | Member | Paid before batch | Added by batch | Paid now |
| --- | --- | ---: | ---: | ---: |
| $25,000 | MBR-1747 | $21,012 | $15,918 | $36,931 |
| $25,000 | MBR-0770 | $18,618 | $15,522 | $34,140 |
| $25,000 | MBR-1204 | $24,335 | $8,493 | $32,828 |
| $25,000 | MBR-0041 | $14,124 | $15,046 | $29,170 |
| $50,000 | none | - | - | - |

## What the dollars are for members above the attachment

Members above $50,000 paid in service year 2026: 39, with $2,452,800 paid in total (all of it, not only the part above the attachment). The group is picked by paid dollars, so costly procedures are expected to lead it. It does not show why anyone crossed. Top five procedures, synthetic data.

| Procedure | Paid for this group | Share of group's paid | Share of everyone else's paid | Members in group with it |
| --- | ---: | ---: | ---: | ---: |
| 27447 | $2,355,896 | 96.0% | 79.6% | 39 |
| 43239 | $52,321 | 2.1% | 9.6% | 26 |
| 99285 | $22,171 | 0.9% | 4.9% | 23 |
| 70450 | $10,892 | 0.4% | 3.0% | 17 |
| 99214 | $3,471 | 0.1% | 0.8% | 21 |

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 523 | 43239 (13%), 99285 (12%), 99213 (11%) |
| out-of-network provider | 518 | 43239 (12%), 80053 (12%), 99285 (11%) |
| missing prior authorization | 497 | 85025 (12%), 99213 (11%), 43239 (11%) |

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
| 27447 | 1356 | $24,881 | $18,781,720 | 14.8% |
| 43239 | 1745 | $2,075 | $2,032,156 | 14.7% |
| 99285 | 1722 | $1,052 | $1,039,427 | 13.3% |
| 70450 | 1660 | $653 | $625,278 | 12.6% |
| 99214 | 1649 | $169 | $158,648 | 13.4% |

## Member utilization

1976 of 1999 synthetic members have 3+ claims and account for 99.7% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1200 | 21 | $21,984 |
| MBR-1583 | 18 | $50,008 |
| MBR-0220 | 18 | $27,042 |
| MBR-1276 | 18 | $13,981 |
| MBR-1025 | 17 | $86,035 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 576 | missing prior authorization | 135 |
| HDHP | 540 | out-of-network provider | 126 |
| HMO | 585 | not medically necessary | 141 |
| PPO | 546 | not medically necessary | 135 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 4235 | 13.6% | 12.6% to 14.7% | no |
| HMO | 4235 | 13.8% | 12.8% to 14.9% | no |
| PPO | 4065 | 13.4% | 12.4% to 14.5% | no |
| HDHP | 3985 | 13.6% | 12.5% to 14.6% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $254 | $1,524 | $1,587 | $1,659 | $1,415 | $1,614 |
| HDHP | $320 | $1,826 | $1,706 | $1,802 | $1,690 | $1,929 |
| HMO | $276 | $1,745 | $1,749 | $1,520 | $1,619 | $1,564 |
| PPO | $260 | $1,389 | $1,620 | $1,390 | $1,729 | $1,776 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.6%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1759 | 13.4% | 11.9% to 15.1% | no |
| 43239 | 1745 | 14.7% | 13.1% to 16.5% | no |
| 99285 | 1722 | 13.3% | 11.8% to 15.0% | no |
| 99213 | 1684 | 13.7% | 12.2% to 15.4% | no |
| 80053 | 1667 | 13.6% | 12.0% to 15.3% | no |
| 70450 | 1660 | 12.6% | 11.1% to 14.3% | no |
| 99214 | 1649 | 13.4% | 11.8% to 15.1% | no |
| 85025 | 1643 | 13.8% | 12.2% to 15.5% | no |
| 97110 | 1635 | 13.0% | 11.4% to 14.7% | no |
| 27447 | 1356 | 14.8% | 13.0% to 16.7% | no |

## Denial-reason mix by procedure

Among 2247 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 31.024, df = 36, p = 0.7041, Cramer's V = 0.0588. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1488 | 22.4% | 15.5% | $1,615 |
| 93000 | 1523 | 22.3% | 15.3% | $77 |
| 27447 | 1156 | 22.8% | 15.3% | $19,178 |
| 99213 | 1453 | 22.8% | 15.2% | $93 |
| 99285 | 1493 | 22.4% | 15.1% | $820 |
| 97110 | 1423 | 22.4% | 15.1% | $93 |
| 99214 | 1428 | 22.4% | 15.0% | $131 |
| 85025 | 1417 | 22.3% | 15.0% | $41 |
| 80053 | 1441 | 22.1% | 14.9% | $62 |
| 70450 | 1451 | 22.8% | 14.9% | $506 |

## Member denial experience

Members with 3+ claims (1976). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 643 | 32.5% |
| 1 denial | 723 | 36.6% |
| 2+ denials | 610 | 30.9% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2944 | 374 | 12.7% | out-of-network provider |
| 18-29 | 2569 | 338 | 13.2% | missing prior authorization |
| 30-44 | 2710 | 357 | 13.2% | out-of-network provider |
| 45-59 | 2718 | 384 | 14.1% | not medically necessary |
| 60-74 | 2822 | 376 | 13.3% | not medically necessary |
| 75+ | 2757 | 418 | 15.2% | missing prior authorization |

## Denial-reason shift, latest two ended months

Each reason's share of all claims, 2026-10 (5,434 claims) to 2026-11 (4,751 claims), with a 95% interval for the change. Several reasons are tested at once without adjustment and claims from one member are treated as independent, so read an interval that excludes zero as a prompt to look, not a finding. Synthetic data.

| Reason | 2026-10 | 2026-11 | Change (points) | 95% interval (points) |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 189 (3.48%) | 112 (2.36%) | -1.12 | -1.77 to -0.47 |
| duplicate claim | 77 (1.42%) | 95 (2.00%) | +0.58 | +0.08 to +1.10 |
| not medically necessary | 180 (3.31%) | 134 (2.82%) | -0.49 | -1.16 to +0.18 |
| out-of-network provider | 191 (3.51%) | 148 (3.12%) | -0.40 | -1.09 to +0.30 |
| timely filing exceeded | 149 (2.74%) | 149 (3.14%) | +0.39 | -0.26 to +1.06 |

## What moved paid dollars, latest two ended months

Paid went from $7,169,531 on 5,434 claims (2026-10) to $6,979,449 on 4,751 claims (2026-11). The three parts add up to the change (rounding aside). Synthetic data: monthly claim volume follows how batches were generated and months differ in length, so do not read volume as utilization.

| Part | Paid dollars |
| --- | ---: |
| Claim volume | -$901,139 |
| Procedure mix | $603,507 |
| Paid per claim within procedure (includes denial changes) | $107,550 |
| Total change | -$190,082 |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +505.9% | +477.6% | +1.42 pp |
| 2026-10 | +38.8% | +31.9% | +1.13 pp |
| 2026-11 | -12.6% | -2.6% | -1.04 pp |

## Potential duplicate services

470 groups share a member, procedure and service date (review queue, not a quality failure).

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

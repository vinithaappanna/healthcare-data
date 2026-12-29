# Healthcare Data - claims pipeline report

Generated 2026-12-29 02:45 UTC. All data is synthetic - no real member, patient or plan information.

**16220 claims** in store. Billed $40,631,634, paid $22,651,312, denied 2215 overall.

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
| 2026-10 | 5328 | $12,950,306 | $9,822,252 | $7,078,574 | 14.5% |
| 2026-11 | 4661 | $12,200,599 | $9,313,543 | $6,814,000 | 13.5% |
| 2026-12 | 1317 | $3,480,316 | $2,603,826 | $1,803,016 | 13.6% |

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
| 2026-09 | 3914 | 24.1% | 30 / 30 |
| 2026-10 (largest) | 5328 | 32.9% | 31 / 31 |
| 2026-11 | 4661 | 28.7% | 30 / 30 |
| 2026-12 | 1317 | 8.1% | 28 / 31 |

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
| 2026-10 | generated | 3723 | 70.3% | 14.8% |
| 2026-10 | regenerated | 1571 | 29.7% | 12.0% |
| 2026-11 | generated | 3620 | 78.0% | 13.8% |
| 2026-11 | regenerated | 1022 | 22.0% | 10.6% |
| 2026-12 | generated | 1317 | 100.0% | 13.6% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2876 | $2,541 | $4,211,958 | 13.1% |
| M54.5 | Low back pain | 2843 | $2,368 | $3,860,070 | 13.5% |
| Z00.00 | General adult medical exam | 2187 | $3,134 | $3,859,696 | 14.4% |
| J06.9 | Acute upper respiratory infection | 2802 | $2,450 | $3,833,953 | 13.9% |
| E11.9 | Type 2 diabetes without complications | 2738 | $2,344 | $3,505,585 | 13.5% |
| R51 | Headache | 2774 | $2,327 | $3,380,051 | 13.7% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| I10 | 2876 | 13.1% | 11.9% to 14.4% | no |
| M54.5 | 2843 | 13.5% | 12.3% to 14.8% | no |
| J06.9 | 2802 | 13.9% | 12.7% to 15.2% | no |
| R51 | 2774 | 13.7% | 12.5% to 15.0% | no |
| E11.9 | 2738 | 13.5% | 12.2% to 14.8% | no |
| Z00.00 | 2187 | 14.4% | 13.0% to 15.9% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 43239 | 321 | 15.3% | $376,534 |
| J06.9 | 93000 | 320 | 12.2% | $18,469 |
| R51 | 80053 | 314 | 11.8% | $14,906 |
| I10 | 93000 | 309 | 15.5% | $17,469 |
| M54.5 | 80053 | 306 | 13.7% | $13,544 |
| I10 | 99214 | 304 | 11.5% | $30,104 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 12426 | 76.6% | $30,703,816 | $20,101,960 |
| adjusted | 1579 | 9.7% | $3,913,368 | $2,549,352 |
| denied | 2215 | 13.7% | $6,014,450 | $0 |

## Leading denial reason by month

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 522 | missing prior authorization | 26.1% |
| 2026-10 | 775 | missing prior authorization | 24.3% |
| 2026-11 | 627 | out-of-network provider | 23.6% |
| 2026-12 | 179 | not medically necessary | 27.4% |

## Denial reasons

- not medically necessary (516)
- out-of-network provider (513)
- missing prior authorization (490)
- timely filing exceeded (460)
- duplicate claim (236)

## Plan mix

- HMO: 4173
- EPO: 4157
- PPO: 3981
- HDHP: 3909

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| HMO | 4173 | 13.9% | 55.0% |
| EPO | 4157 | 13.6% | 54.0% |
| PPO | 3981 | 13.6% | 55.5% |
| HDHP | 3909 | 13.5% | 58.5% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 3439 | 22.6% | 16.2% |
| HMO | 3594 | 23.0% | 15.5% |
| EPO | 3591 | 23.0% | 14.9% |
| HDHP | 3381 | 22.4% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $6,014,450.19 | 14.8% |
| Network discount | $7,864,212.36 | 19.4% |
| Member share | $4,101,658.95 | 10.1% |
| Plan paid | $22,651,312.50 | 55.8% |
| Total billed | $40,631,634.00 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 3981 | $148.61 | $2,545.72 | $32,544.78 |
| HMO | 4173 | $148.88 | $2,669.06 | $32,381.32 |
| HDHP | 3909 | $152.88 | $2,736.02 | $32,283.47 |
| EPO | 4157 | $148.14 | $2,615.51 | $32,024.83 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 16220 claims: chi2 = 0.254, df = 3, p = 0.9684. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 16220 claims: chi2 = 9.718, df = 5, p = 0.0836. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1999 members with claims: mean 8.114, variance 8.472, variance-to-mean ratio 1.044. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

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
| EPO | 4157 | 13.6% | 1,802,376.71 | 17.6% |
| HMO | 4173 | 13.9% | 1,606,614.42 | 15.4% |
| PPO | 3981 | 13.6% | 1,410,041.40 | 14.4% |
| HDHP | 3909 | 13.5% | 1,195,417.66 | 11.7% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 950 | 42.9% | 2,854,549.15 |
| clinical review | 516 | 23.3% | 1,281,257.43 |
| network / coverage | 513 | 23.2% | 1,370,282.66 |
| billing error | 236 | 10.7% | 508,360.95 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 12426 | 12426 | 84.9% | 77.5% |
| adjusted | 1579 | 1579 | 84.8% | 78.0% |
| denied | 2215 | 1980 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 binomial standard errors from the rate across all claims with valid service dates. Cells under 20 claims contribute to that overall rate but are not screened. The screen treats claims as independent and does not adjust for testing many cells. Flags are prompts to investigate, not findings. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 490 | $1,446,965 | 24.1% | $2,953 |
| timely filing exceeded | 460 | $1,407,584 | 23.4% | $3,060 |
| out-of-network provider | 513 | $1,370,283 | 22.8% | $2,671 |
| not medically necessary | 516 | $1,281,257 | 21.3% | $2,483 |
| duplicate claim | 236 | $508,361 | 8.5% | $2,154 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 460 (488 later claims)
- Later claims denied as duplicate: 236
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
| 2 claims | 23 | 1.1% | $85,786 | 0.4% |
| 3 claims | 44 | 2.2% | $211,406 | 0.9% |
| 4+ claims | 1927 | 96.4% | $22,338,386 | 98.6% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 4705 | 29.0% | $182,730 | 0.8% | 13.4% |
| $100-$999 | 7547 | 46.5% | $1,379,343 | 6.1% | 13.5% |
| $1,000-$9,999 | 2634 | 16.2% | $2,663,426 | 11.8% | 13.9% |
| $10,000+ | 1334 | 8.2% | $18,425,813 | 81.3% | 14.9% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 16,220 | 16,220 | yes |
| claims: plan mix | 16,220 | 16,220 | yes |
| claims: plan performance | 16,220 | 16,220 | yes |
| claims: age bands | 16,220 | 16,220 | yes |
| claims: cost per member | 16,220 | 16,220 | yes |
| billed $: monthly view | 40,631,634.0 | 40,631,634.0 | yes |
| allowed $: monthly view | 30,977,049.46 | 30,977,049.46 | yes |
| paid $: monthly view | 22,651,312.5 | 22,651,312.5 | yes |
| paid $: age bands | 22,651,312.5 | 22,651,312.5 | yes |
| billed $: waterfall components | 40,631,634.0 | 40,631,634.0 | yes |
| paid $: waterfall | 22,651,312.5 | 22,651,312.5 | yes |
| denied claims: monthly view | 2,215 | 2,215 | yes |
| denied claims: reasons | 2,215 | 2,215 | yes |
| denial follow-up: matchable denials | 2,215 | 2,215 | yes |
| denial follow-up: 30-day eligible denials | 2,008 | 2,008 | yes |
| denial follow-up: matches within 30 days | 280 | 280 | yes |
| claims by status: adjusted | 1,579 | 1,579 | yes |
| claims by status: denied | 2,215 | 2,215 | yes |
| claims by status: paid | 12,426 | 12,426 | yes |
| paid $ by status: adjusted | 2,549,352.39 | 2,549,352.39 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 20,101,960.11 | 20,101,960.11 | yes |
| denial follow-up: EPO eligible denials | 518 | 518 | yes |
| denial follow-up: EPO matches within 30 days | 84 | 84 | yes |
| denial follow-up: HDHP eligible denials | 478 | 478 | yes |
| denial follow-up: HDHP matches within 30 days | 63 | 63 | yes |
| denial follow-up: HMO eligible denials | 518 | 518 | yes |
| denial follow-up: HMO matches within 30 days | 69 | 69 | yes |
| denial follow-up: PPO eligible denials | 494 | 494 | yes |
| denial follow-up: PPO matches within 30 days | 64 | 64 | yes |
| duplicate denials with nothing paid on the service key | 30 | 30 | yes |
| stop-loss $25,000: watch list above | 293 | 293 | yes |
| stop-loss $25,000: plan split members | 1,999 | 1,999 | yes |
| stop-loss $25,000: plan split above | 293 | 293 | yes |
| stop-loss $25,000: plan split $ above | 3,881,566.08 | 3,881,566.08 | yes |
| stop-loss $25,000: duplicate what-if above | 293 | 293 | yes |
| stop-loss $25,000: procedure breakdown above | 293 | 293 | yes |
| stop-loss $25,000: lookback members | 1,999 | 1,999 | yes |
| stop-loss $25,000: lookback above by latest | 293 | 293 | yes |
| stop-loss $50,000: watch list above | 39 | 39 | yes |
| stop-loss $50,000: plan split members | 1,999 | 1,999 | yes |
| stop-loss $50,000: plan split above | 39 | 39 | yes |
| stop-loss $50,000: plan split $ above | 501,556.3 | 501,556.3 | yes |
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
| out-of-pocket 2026: cost share $ | 4,096,841.81 | 4,096,841.81 | yes |
| out-of-pocket 2026: above $3,000 | 518 | 518 | yes |
| out-of-pocket 2026: above $6,000 | 208 | 208 | yes |
| out-of-pocket 2026: above $9,000 | 65 | 65 | yes |
| out-of-pocket $3,000 / $25,000 before: members above | 293 | 293 | yes |
| out-of-pocket $3,000 / $25,000 before: $ above | 3,881,566.08 | 3,881,566.08 | yes |
| out-of-pocket $3,000 / $25,000 after: members above | 331 | 331 | yes |
| out-of-pocket $3,000 / $25,000 after: $ above | 5,027,098.26 | 5,027,098.26 | yes |
| out-of-pocket $3,000 / $50,000 before: members above | 39 | 39 | yes |
| out-of-pocket $3,000 / $50,000 before: $ above | 501,556.3 | 501,556.3 | yes |
| out-of-pocket $3,000 / $50,000 after: members above | 54 | 54 | yes |
| out-of-pocket $3,000 / $50,000 after: $ above | 839,517.59 | 839,517.59 | yes |
| out-of-pocket $6,000 / $25,000 before: members above | 293 | 293 | yes |
| out-of-pocket $6,000 / $25,000 before: $ above | 3,881,566.08 | 3,881,566.08 | yes |
| out-of-pocket $6,000 / $25,000 after: members above | 298 | 298 | yes |
| out-of-pocket $6,000 / $25,000 after: $ above | 4,377,226.68 | 4,377,226.68 | yes |
| out-of-pocket $6,000 / $50,000 before: members above | 39 | 39 | yes |
| out-of-pocket $6,000 / $50,000 before: $ above | 501,556.3 | 501,556.3 | yes |
| out-of-pocket $6,000 / $50,000 after: members above | 49 | 49 | yes |
| out-of-pocket $6,000 / $50,000 after: $ above | 702,537.02 | 702,537.02 | yes |
| out-of-pocket $9,000 / $25,000 before: members above | 293 | 293 | yes |
| out-of-pocket $9,000 / $25,000 before: $ above | 3,881,566.08 | 3,881,566.08 | yes |
| out-of-pocket $9,000 / $25,000 after: members above | 293 | 293 | yes |
| out-of-pocket $9,000 / $25,000 after: $ above | 4,057,014.78 | 4,057,014.78 | yes |
| out-of-pocket $9,000 / $50,000 before: members above | 39 | 39 | yes |
| out-of-pocket $9,000 / $50,000 before: $ above | 501,556.3 | 501,556.3 | yes |
| out-of-pocket $9,000 / $50,000 after: members above | 41 | 41 | yes |
| out-of-pocket $9,000 / $50,000 after: $ above | 602,788.53 | 602,788.53 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 11083 |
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
| HDHP | 471 | 3909 | 8.30 | $12,696 |
| HMO | 509 | 4173 | 8.20 | $11,248 |
| PPO | 504 | 3981 | 7.90 | $10,763 |
| EPO | 515 | 4157 | 8.07 | $10,721 |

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
| out-of-network provider | 474 | 39 | 72 | 15.19% |
| not medically necessary | 465 | 51 | 49 | 10.54% |
| missing prior authorization | 445 | 45 | 70 | 15.73% |
| timely filing exceeded | 416 | 44 | 55 | 13.22% |
| duplicate claim | 208 | 28 | 34 | 16.35% |
| All reasons | 2,008 | 207 | 280 | 13.94% |

The 280 matched denials point to 273 distinct nearest paid member/procedure/date keys. 7 of those keys match more than one denial, covering 14 denials. A key is a grouping of service records, not a claim link or a count of visits.

25 matched denials had more than one distinct candidate paid date within 30 days. The nearest date is used for timing; that choice does not identify which paid claim, if any, relates to the denial.

### By plan of the denied claim

Same eligible denials, split by the plan on the denied claim. The later match may carry a different plan. Reason and month mix can differ between plans, so do not read a gap as a plan effect. The 95% Wilson interval treats denials as independent, but members can have several, so it is likely narrower than it should be. Overlapping intervals do not show that plans are the same.

| Plan | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible | 95% interval |
| --- | ---: | ---: | ---: | ---: | ---: |
| EPO | 518 | 48 | 84 | 16.22% | 13.3% to 19.6% |
| HDHP | 478 | 50 | 63 | 13.18% | 10.4% to 16.5% |
| HMO | 518 | 61 | 69 | 13.32% | 10.7% to 16.5% |
| PPO | 494 | 48 | 64 | 12.96% | 10.3% to 16.2% |

### Cumulative matches on the same eligible denials

All rows use the same 30-day eligible cohort. The shorter windows do not add recent denials. A match at day 7 also counts at day 14 and day 30, so do not add the rows.

| Days after denied service | Eligible denials | Denials with later paid match | Share of eligible |
| ---: | ---: | ---: | ---: |
| 7 | 2,008 | 80 | 3.98% |
| 14 | 2,008 | 151 | 7.52% |
| 30 | 2,008 | 280 | 13.94% |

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
| 2026-10 | 775 | 0 | 126 | 16.26% |
| 2026-11 | 599 | 28 | 59 | 9.85% |
| 2026-12 | 0 | 179 | 0 | n/a |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 1135 | $28,190,664 | $21,768,231 | 77.2% |
| 70450 | 1425 | $934,358 | $721,774 | 77.2% |
| 99213 | 1425 | $171,183 | $132,253 | 77.3% |
| 97110 | 1386 | $166,364 | $129,018 | 77.5% |
| 99214 | 1400 | $235,791 | $182,854 | 77.5% |
| 99285 | 1466 | $1,550,420 | $1,203,102 | 77.6% |

## Paid-amount concentration

Share of total paid (16220 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 163 | 17.3% |
| top 5% | 811 | 65.6% |
| top 10% | 1622 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Stop-loss sensitivity by service year

Paid dollars above a per-member attachment point, adding up each member's claims within one service calendar year. Illustrative synthetic data: not a quote, contract terms or a forecast. A year's months with claims and latest service date do not show the year is complete.

| Service year | Months with claims | Latest service date | Members | Attachment | Members above | Paid above | Share of year's paid |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 2025 | 2 | 2025-12-30 | 60 | $10,000 | 1 | $7,067 | 19.9% |
| 2025 | 2 | 2025-12-30 | 60 | $25,000 | 0 | $0 | 0.0% |
| 2025 | 2 | 2025-12-30 | 60 | $50,000 | 0 | $0 | 0.0% |
| 2026 | 12 | 2026-12-28 | 1999 | $10,000 | 788 | $12,028,176 | 53.2% |
| 2026 | 12 | 2026-12-28 | 1999 | $25,000 | 293 | $3,881,566 | 17.2% |
| 2026 | 12 | 2026-12-28 | 1999 | $50,000 | 39 | $501,556 | 2.2% |

## Stop-loss watch list

![Paid per member with attachment lines](member_paid_distribution.png)

Members by paid dollars in service year 2026, latest stored service date 2026-12-28. Approaching means at least 50% of the attachment but not above it. Illustrative synthetic data: not contract terms, and it does not predict who will cross. Member list: `python scripts/query.py stopwatch --csv`.

| Attachment | Members above | Members approaching |
| --- | ---: | ---: |
| $25,000 | 293 | 453 |
| $50,000 | 39 | 254 |

## Out-of-pocket limit screen

Each member's cost share (allowed minus paid on non-denied claims) added up within a service year and compared with hypothetical annual limits. The synthetic generator applies no deductible or limit, so a member above one is not an adjudication error. Denied claims are left out. A year may be only partly covered. Not plan terms. Command: `python scripts/query.py oopscreen`.

| Service year | Members | Limit | Members above | Cost share above limit | Largest member cost share |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2025 | 55 | $3,000 | 0 | $0 | $1,755 |
| 2025 | 55 | $6,000 | 0 | $0 | $1,755 |
| 2025 | 55 | $9,000 | 0 | $0 | $1,755 |
| 2026 | 1998 | $3,000 | 518 | $1,586,858 | $25,964 |
| 2026 | 1998 | $6,000 | 208 | $546,004 | $25,964 |
| 2026 | 1998 | $9,000 | 65 | $175,458 | $25,964 |

## Out-of-pocket limit and stop-loss together

Service year 2026. What if the plan had absorbed cost share above a hypothetical out-of-pocket limit? That amount is added to each member's paid dollars, then compared with the stop-loss attachments. It assumes every such dollar counts toward the attachment, which a real contract may not. Synthetic data; not plan or contract terms.

| Limit | Attachment | Members above: as paid | Members above: with limit | Dollars above: as paid | Dollars above: with limit |
| ---: | ---: | ---: | ---: | ---: | ---: |
| $3,000 | $25,000 | 293 | 331 | $3,881,566 | $5,027,098 |
| $3,000 | $50,000 | 39 | 54 | $501,556 | $839,518 |
| $6,000 | $25,000 | 293 | 298 | $3,881,566 | $4,377,227 |
| $6,000 | $50,000 | 39 | 49 | $501,556 | $702,537 |
| $9,000 | $25,000 | 293 | 293 | $3,881,566 | $4,057,015 |
| $9,000 | $50,000 | 39 | 41 | $501,556 | $602,789 |

## Members above an attachment by plan

Service year 2026. Share of members with a claim whose paid dollars are above the attachment, with a 95% interval. Overlapping intervals are weak evidence of a real difference between plans. There is no enrollment data, so this is not a rate per enrolled member. Synthetic data; illustrative attachments.

| Attachment | Plan | Members with claims | Above | Share above (95% interval) | Paid above |
| --- | --- | ---: | ---: | ---: | ---: |
| $25,000 | EPO | 515 | 65 | 12.6% (10.0% to 15.8%) | $813,900 |
| $25,000 | HDHP | 471 | 82 | 17.4% (14.3% to 21.1%) | $1,084,408 |
| $25,000 | HMO | 509 | 70 | 13.8% (11.0% to 17.0%) | $947,410 |
| $25,000 | PPO | 504 | 76 | 15.1% (12.2% to 18.5%) | $1,035,848 |
| $50,000 | EPO | 515 | 6 | 1.2% (0.5% to 2.5%) | $77,413 |
| $50,000 | HDHP | 471 | 12 | 2.5% (1.5% to 4.4%) | $172,428 |
| $50,000 | HMO | 509 | 11 | 2.2% (1.2% to 3.8%) | $140,562 |
| $50,000 | PPO | 504 | 10 | 2.0% (1.1% to 3.6%) | $111,154 |

## Who ended up above the attachment

Members grouped by paid dollars for service through 2026-10-31, then checked for service through 2026-12-28. Approaching means at least 50% of the attachment but not above it. This looks back by service date: claims for early dates were also added later, so it is not what a watch list would have shown then, and the shares are not a forecast. Synthetic data.

| Attachment | Position at cutoff | Members | Above by latest date | Share |
| --- | --- | ---: | ---: | ---: |
| $25,000 | above | 150 | 150 | 100.0% |
| $25,000 | approaching | 337 | 75 | 22.3% |
| $25,000 | below | 1495 | 67 | 4.5% |
| $25,000 | no claim yet | 17 | 1 | 5.9% |
| $50,000 | above | 11 | 11 | 100.0% |
| $50,000 | approaching | 139 | 18 | 12.9% |
| $50,000 | below | 1832 | 10 | 0.5% |
| $50,000 | no claim yet | 17 | 0 | 0.0% |

## Stop-loss what-if: later paid repeats

Service year 2026, with and without later paid claims that follow an earlier paid claim on the same member, procedure and service date. Check these before counting the dollars toward an attachment. Repeat services can be legitimate, so the second column is not a corrected figure. Synthetic data; illustrative attachments.

| Attachment | Members above | Above without repeats | Paid above | Paid above without repeats |
| --- | ---: | ---: | ---: | ---: |
| $25,000 | 293 | 282 | $3,881,566 | $3,563,402 |
| $50,000 | 39 | 33 | $501,556 | $404,592 |

Above $25,000 only with those claims: MBR-0257, MBR-0598, MBR-1150, MBR-0076, MBR-1012, MBR-0115, MBR-0458, MBR-1705, MBR-1305, MBR-0573 and 1 more.

Above $50,000 only with those claims: MBR-1973, MBR-1155, MBR-0371, MBR-1695, MBR-0743, MBR-0200.

## New above an attachment with the latest batch

Members who are above the attachment in service year 2026 only once batch CLM-61228-B05 is counted. A batch can carry back-dated service, so new means new to this store, not newly incurred. Synthetic data; illustrative attachments, not a notification rule.

| Attachment | Member | Paid before batch | Added by batch | Paid now |
| --- | --- | ---: | ---: | ---: |
| $25,000 | MBR-1312 | $17,155 | $12,090 | $29,246 |
| $50,000 | MBR-1709 | $37,687 | $21,040 | $58,727 |
| $50,000 | MBR-0744 | $44,814 | $11,660 | $56,474 |

## What the dollars are for members above the attachment

Members above $50,000 paid in service year 2026: 39, with $2,451,556 paid in total (all of it, not only the part above the attachment). The group is picked by paid dollars, so costly procedures are expected to lead it. It does not show why anyone crossed. Top five procedures, synthetic data.

| Procedure | Paid for this group | Share of group's paid | Share of everyone else's paid | Members in group with it |
| --- | ---: | ---: | ---: | ---: |
| 27447 | $2,355,896 | 96.1% | 79.6% | 39 |
| 43239 | $52,321 | 2.1% | 9.6% | 26 |
| 99285 | $22,171 | 0.9% | 4.9% | 23 |
| 70450 | $10,332 | 0.4% | 3.0% | 17 |
| 99214 | $3,354 | 0.1% | 0.8% | 21 |

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 516 | 43239 (13%), 99285 (12%), 99213 (11%) |
| out-of-network provider | 513 | 43239 (12%), 80053 (12%), 99285 (11%) |
| missing prior authorization | 490 | 85025 (12%), 99213 (11%), 43239 (11%) |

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
| 27447 | 1334 | $24,875 | $18,425,813 | 14.9% |
| 43239 | 1712 | $2,075 | $1,991,716 | 14.8% |
| 99285 | 1692 | $1,052 | $1,020,860 | 13.4% |
| 70450 | 1632 | $653 | $614,399 | 12.7% |
| 99214 | 1617 | $169 | $155,324 | 13.4% |

## Member utilization

1971 of 1999 synthetic members have 3+ claims and account for 99.6% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1200 | 19 | $21,113 |
| MBR-1583 | 18 | $50,008 |
| MBR-0220 | 18 | $27,042 |
| MBR-1276 | 18 | $13,981 |
| MBR-1709 | 17 | $58,727 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 566 | missing prior authorization | 132 |
| HDHP | 528 | out-of-network provider | 125 |
| HMO | 579 | not medically necessary | 138 |
| PPO | 542 | not medically necessary | 135 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| HMO | 4173 | 13.9% | 12.9% to 15.0% | no |
| EPO | 4157 | 13.6% | 12.6% to 14.7% | no |
| PPO | 3981 | 13.6% | 12.6% to 14.7% | no |
| HDHP | 3909 | 13.5% | 12.5% to 14.6% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $254 | $1,557 | $1,555 | $1,645 | $1,430 | $1,622 |
| HDHP | $322 | $1,848 | $1,729 | $1,826 | $1,667 | $1,941 |
| HMO | $274 | $1,775 | $1,736 | $1,487 | $1,628 | $1,549 |
| PPO | $255 | $1,381 | $1,629 | $1,405 | $1,711 | $1,724 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.7%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1720 | 13.5% | 12.0% to 15.2% | no |
| 43239 | 1712 | 14.8% | 13.2% to 16.6% | no |
| 99285 | 1692 | 13.4% | 11.8% to 15.1% | no |
| 99213 | 1653 | 13.8% | 12.2% to 15.5% | no |
| 80053 | 1638 | 13.4% | 11.9% to 15.2% | no |
| 70450 | 1632 | 12.7% | 11.2% to 14.4% | no |
| 85025 | 1626 | 13.7% | 12.1% to 15.4% | no |
| 99214 | 1617 | 13.4% | 11.8% to 15.2% | no |
| 97110 | 1596 | 13.2% | 11.6% to 14.9% | no |
| 27447 | 1334 | 14.9% | 13.1% to 16.9% | no |

## Denial-reason mix by procedure

Among 2215 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 31.707, df = 36, p = 0.673, Cramer's V = 0.0598. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1458 | 22.4% | 15.4% | $1,615 |
| 27447 | 1135 | 22.8% | 15.3% | $19,179 |
| 93000 | 1488 | 22.2% | 15.3% | $77 |
| 99213 | 1425 | 22.7% | 15.2% | $93 |
| 99285 | 1466 | 22.4% | 15.2% | $821 |
| 99214 | 1400 | 22.4% | 15.1% | $131 |
| 97110 | 1386 | 22.4% | 15.0% | $93 |
| 85025 | 1404 | 22.3% | 15.0% | $41 |
| 80053 | 1418 | 22.1% | 15.0% | $62 |
| 70450 | 1425 | 22.8% | 14.9% | $507 |

## Member denial experience

Members with 3+ claims (1971). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 650 | 33.0% |
| 1 denial | 724 | 36.7% |
| 2+ denials | 597 | 30.3% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2888 | 366 | 12.7% | out-of-network provider |
| 18-29 | 2521 | 332 | 13.2% | missing prior authorization |
| 30-44 | 2657 | 355 | 13.4% | out-of-network provider |
| 45-59 | 2673 | 378 | 14.1% | out-of-network provider |
| 60-74 | 2775 | 371 | 13.4% | not medically necessary |
| 75+ | 2706 | 413 | 15.3% | missing prior authorization |

## Denial-reason shift, latest two ended months

Each reason's share of all claims, 2026-10 (5,328 claims) to 2026-11 (4,661 claims), with a 95% interval for the change. Several reasons are tested at once without adjustment and claims from one member are treated as independent, so read an interval that excludes zero as a prompt to look, not a finding. Synthetic data.

| Reason | 2026-10 | 2026-11 | Change (points) | 95% interval (points) |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 188 (3.53%) | 109 (2.34%) | -1.19 | -1.85 to -0.53 |
| duplicate claim | 76 (1.43%) | 92 (1.97%) | +0.55 | +0.04 to +1.07 |
| not medically necessary | 178 (3.34%) | 132 (2.83%) | -0.51 | -1.19 to +0.18 |
| timely filing exceeded | 147 (2.76%) | 146 (3.13%) | +0.37 | -0.29 to +1.05 |
| out-of-network provider | 186 (3.49%) | 148 (3.18%) | -0.32 | -1.02 to +0.40 |

## What moved paid dollars, latest two ended months

Paid went from $7,078,574 on 5,328 claims (2026-10) to $6,814,000 on 4,661 claims (2026-11). The three parts add up to the change (rounding aside). Synthetic data: monthly claim volume follows how batches were generated and months differ in length, so do not read volume as utilization.

| Part | Paid dollars |
| --- | ---: |
| Claim volume | -$886,150 |
| Procedure mix | $547,080 |
| Paid per claim within procedure (includes denial changes) | $74,496 |
| Total change | -$264,574 |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +505.9% | +477.6% | +1.42 pp |
| 2026-10 | +36.1% | +30.2% | +1.21 pp |
| 2026-11 | -12.5% | -3.7% | -1.09 pp |

## Potential duplicate services

460 groups share a member, procedure and service date (review queue, not a quality failure).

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

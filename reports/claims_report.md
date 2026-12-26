# Healthcare Data - claims pipeline report

Generated 2026-12-26 19:38 UTC. All data is synthetic - no real member, patient or plan information.

**15560 claims** in store. Billed $39,193,108, paid $21,829,765, denied 2139 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table). 2026-12 is month to date (latest stored service date: 2026-12-26). Do not compare that total with a full month.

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
| 2026-09 | 3904 | $9,390,000 | $7,224,137 | $5,432,781 | 13.3% |
| 2026-10 | 5110 | $12,525,877 | $9,509,745 | $6,827,429 | 14.7% |
| 2026-11 | 4446 | $11,734,044 | $8,948,067 | $6,518,877 | 13.6% |
| 2026-12 | 1100 | $2,977,866 | $2,222,203 | $1,531,132 | 13.8% |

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
| 2026-08 | 646 | 4.2% | 29 / 31 |
| 2026-09 | 3904 | 25.1% | 30 / 30 |
| 2026-10 (largest) | 5110 | 32.8% | 31 / 31 |
| 2026-11 | 4446 | 28.6% | 30 / 30 |
| 2026-12 | 1100 | 7.1% | 26 / 31 |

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
| 2026-09 | generated | 2306 | 59.8% | 12.9% |
| 2026-09 | regenerated | 1553 | 40.2% | 11.5% |
| 2026-10 | generated | 3505 | 69.0% | 15.0% |
| 2026-10 | regenerated | 1571 | 30.9% | 12.0% |
| 2026-11 | generated | 3405 | 76.9% | 14.1% |
| 2026-11 | regenerated | 1022 | 23.1% | 10.6% |
| 2026-12 | generated | 1100 | 100.0% | 13.8% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2753 | $2,560 | $4,050,985 | 13.2% |
| M54.5 | Low back pain | 2748 | $2,391 | $3,778,020 | 13.5% |
| Z00.00 | General adult medical exam | 2106 | $3,128 | $3,694,656 | 14.3% |
| J06.9 | Acute upper respiratory infection | 2699 | $2,449 | $3,685,120 | 14.1% |
| E11.9 | Type 2 diabetes without complications | 2615 | $2,384 | $3,420,014 | 13.7% |
| R51 | Headache | 2639 | $2,327 | $3,200,970 | 13.9% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.8%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| I10 | 2753 | 13.2% | 12.0% to 14.5% | no |
| M54.5 | 2748 | 13.5% | 12.3% to 14.8% | no |
| J06.9 | 2699 | 14.1% | 12.8% to 15.4% | no |
| R51 | 2639 | 13.9% | 12.6% to 15.3% | no |
| E11.9 | 2615 | 13.7% | 12.4% to 15.0% | no |
| Z00.00 | 2106 | 14.3% | 12.9% to 15.8% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 306 | 12.4% | $17,657 |
| R51 | 43239 | 304 | 15.1% | $359,140 |
| M54.5 | 80053 | 298 | 13.8% | $13,111 |
| R51 | 80053 | 295 | 11.5% | $14,022 |
| I10 | 93000 | 294 | 15.3% | $16,708 |
| M54.5 | 93000 | 292 | 12.3% | $16,811 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 11928 | 76.7% | $29,613,111 | $19,396,152 |
| adjusted | 1493 | 9.6% | $3,737,662 | $2,433,613 |
| denied | 2139 | 13.8% | $5,842,335 | $0 |

## Leading denial reason by month

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 520 | missing prior authorization | 26.0% |
| 2026-10 | 749 | missing prior authorization | 24.6% |
| 2026-11 | 606 | out-of-network provider | 23.6% |
| 2026-12 | 152 | not medically necessary | 27.6% |

## Denial reasons

- not medically necessary (501)
- out-of-network provider (492)
- missing prior authorization (476)
- timely filing exceeded (446)
- duplicate claim (224)

## Plan mix

- HMO: 3997
- EPO: 3986
- PPO: 3839
- HDHP: 3738

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| HMO | 3997 | 13.9% | 55.0% |
| EPO | 3986 | 13.8% | 53.8% |
| PPO | 3839 | 13.8% | 55.5% |
| HDHP | 3738 | 13.5% | 58.4% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 3311 | 22.5% | 16.2% |
| HMO | 3440 | 22.9% | 15.6% |
| EPO | 3438 | 23.0% | 15.2% |
| HDHP | 3232 | 22.2% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $5,842,334.95 | 14.9% |
| Network discount | $7,554,127.78 | 19.3% |
| Member share | $3,966,880.74 | 10.1% |
| Plan paid | $21,829,764.92 | 55.7% |
| Total billed | $39,193,108.39 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 3839 | $148.58 | $2,550.61 | $32,590.46 |
| HMO | 3997 | $149.25 | $2,685.76 | $32,426.23 |
| HDHP | 3738 | $152.88 | $2,746.59 | $32,393.95 |
| EPO | 3986 | $148.19 | $2,604.47 | $32,113.20 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 15560 claims: chi2 = 0.259, df = 3, p = 0.9675. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 15560 claims: chi2 = 8.987, df = 5, p = 0.1096. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1999 members with claims: mean 7.784, variance 8.049, variance-to-mean ratio 1.034. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.34 | 1.53x |
| CLM-61126-B01-000009 | 85025 | 79.83 | 52.34 | 1.53x |
| CLM-61208-B04-000046 | 85025 | 79.86 | 52.34 | 1.53x |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.34 | 1.52x |
| CLM-61117-B05-000050 | 85025 | 79.30 | 52.34 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 3986 | 13.8% | 1,726,436.88 | 17.6% |
| HMO | 3997 | 13.9% | 1,558,075.97 | 15.4% |
| PPO | 3839 | 13.8% | 1,376,535.01 | 14.5% |
| HDHP | 3738 | 13.5% | 1,181,287.09 | 12.0% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 922 | 43.1% | 2,775,205.52 |
| clinical review | 501 | 23.4% | 1,226,339.54 |
| network / coverage | 492 | 23.0% | 1,337,414.36 |
| billing error | 224 | 10.5% | 503,375.53 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 11928 | 11928 | 84.9% | 77.5% |
| adjusted | 1493 | 1493 | 84.8% | 78.0% |
| denied | 2139 | 1916 | 0.0% | 77.1% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 binomial standard errors from the rate across all claims with valid service dates. Cells under 20 claims contribute to that overall rate but are not screened. The screen treats claims as independent and does not adjust for testing many cells. Flags are prompts to investigate, not findings. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 476 | $1,418,129 | 24.3% | $2,979 |
| timely filing exceeded | 446 | $1,357,076 | 23.2% | $3,043 |
| out-of-network provider | 492 | $1,337,414 | 22.9% | $2,718 |
| not medically necessary | 501 | $1,226,340 | 21.0% | $2,448 |
| duplicate claim | 224 | $503,376 | 8.6% | $2,247 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 445 (472 later claims)
- Later claims denied as duplicate: 224
- Later claims still paid: 231 ($422,710 to review)
- Claims denied as duplicate with no matching original: 0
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

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 5 | 0.2% | $15,735 | 0.1% |
| 2 claims | 31 | 1.6% | $122,001 | 0.6% |
| 3 claims | 60 | 3.0% | $204,243 | 0.9% |
| 4+ claims | 1903 | 95.2% | $21,487,785 | 98.4% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 4501 | 28.9% | $174,221 | 0.8% | 13.6% |
| $100-$999 | 7250 | 46.6% | $1,323,031 | 6.1% | 13.6% |
| $1,000-$9,999 | 2522 | 16.2% | $2,556,492 | 11.7% | 13.9% |
| $10,000+ | 1287 | 8.3% | $17,776,021 | 81.4% | 15.0% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 15,560 | 15,560 | yes |
| claims: plan mix | 15,560 | 15,560 | yes |
| claims: plan performance | 15,560 | 15,560 | yes |
| claims: age bands | 15,560 | 15,560 | yes |
| claims: cost per member | 15,560 | 15,560 | yes |
| billed $: monthly view | 39,193,108.39 | 39,193,108.39 | yes |
| allowed $: monthly view | 29,881,932.92 | 29,881,932.92 | yes |
| paid $: monthly view | 21,829,764.92 | 21,829,764.92 | yes |
| paid $: age bands | 21,829,764.92 | 21,829,764.92 | yes |
| billed $: waterfall components | 39,193,108.39 | 39,193,108.39 | yes |
| paid $: waterfall | 21,829,764.92 | 21,829,764.92 | yes |
| denied claims: monthly view | 2,139 | 2,139 | yes |
| denied claims: reasons | 2,139 | 2,139 | yes |
| denial follow-up: matchable denials | 2,139 | 2,139 | yes |
| denial follow-up: 30-day eligible denials | 1,935 | 1,935 | yes |
| denial follow-up: matches within 30 days | 260 | 260 | yes |
| claims by status: adjusted | 1,493 | 1,493 | yes |
| claims by status: denied | 2,139 | 2,139 | yes |
| claims by status: paid | 11,928 | 11,928 | yes |
| paid $ by status: adjusted | 2,433,612.67 | 2,433,612.67 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 19,396,152.25 | 19,396,152.25 | yes |
| denial follow-up: EPO eligible denials | 498 | 498 | yes |
| denial follow-up: EPO matches within 30 days | 79 | 79 | yes |
| denial follow-up: HDHP eligible denials | 462 | 462 | yes |
| denial follow-up: HDHP matches within 30 days | 57 | 57 | yes |
| denial follow-up: HMO eligible denials | 494 | 494 | yes |
| denial follow-up: HMO matches within 30 days | 62 | 62 | yes |
| denial follow-up: PPO eligible denials | 481 | 481 | yes |
| denial follow-up: PPO matches within 30 days | 62 | 62 | yes |
| duplicate denials with nothing paid on the service key | 29 | 29 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 10423 |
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
| HDHP | 471 | 3738 | 7.94 | $12,171 |
| HMO | 509 | 3997 | 7.85 | $10,914 |
| PPO | 504 | 3839 | 7.62 | $10,467 |
| EPO | 515 | 3986 | 7.74 | $10,227 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-1168 | 7 | 5 | 71.4% |
| MBR-0800 | 10 | 5 | 50.0% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-0150 | 12 | 5 | 41.7% |
| MBR-0296 | 12 | 5 | 41.7% |

## Later paid services after a denial: 30-day view

Latest stored service date: 2026-12-26. The table excludes denials less than 30 calendar days before that date. A match is a paid claim for the same member and procedure on a strictly later service date within 30 days.

Claims are not linked; an observed match could be a new visit, not a resubmission or recovery. The cutoff does not establish coverage or enrollment. Synthetic data only.

| Denial reason | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible |
| --- | ---: | ---: | ---: | ---: |
| not medically necessary | 455 | 46 | 46 | 10.11% |
| out-of-network provider | 451 | 41 | 67 | 14.86% |
| missing prior authorization | 431 | 45 | 64 | 14.85% |
| timely filing exceeded | 402 | 44 | 52 | 12.94% |
| duplicate claim | 196 | 28 | 31 | 15.82% |
| All reasons | 1,935 | 204 | 260 | 13.44% |

The 260 matched denials point to 254 distinct nearest paid member/procedure/date keys. 6 of those keys match more than one denial, covering 12 denials. A key is a grouping of service records, not a claim link or a count of visits.

21 matched denials had more than one distinct candidate paid date within 30 days. The nearest date is used for timing; that choice does not identify which paid claim, if any, relates to the denial.

### By plan of the denied claim

Same eligible denials, split by the plan on the denied claim. The later match may carry a different plan. Reason and month mix can differ between plans, so do not read a gap as a plan effect. The 95% Wilson interval treats denials as independent, but members can have several, so it is likely narrower than it should be. Overlapping intervals do not show that plans are the same.

| Plan | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible | 95% interval |
| --- | ---: | ---: | ---: | ---: | ---: |
| EPO | 498 | 50 | 79 | 15.86% | 12.9% to 19.3% |
| HDHP | 462 | 44 | 57 | 12.34% | 9.7% to 15.7% |
| HMO | 494 | 63 | 62 | 12.55% | 9.9% to 15.8% |
| PPO | 481 | 47 | 62 | 12.89% | 10.2% to 16.2% |

### Cumulative matches on the same eligible denials

All rows use the same 30-day eligible cohort. The shorter windows do not add recent denials. A match at day 7 also counts at day 14 and day 30, so do not add the rows.

| Days after denied service | Eligible denials | Denials with later paid match | Share of eligible |
| ---: | ---: | ---: | ---: |
| 7 | 1,935 | 76 | 3.93% |
| 14 | 1,935 | 138 | 7.13% |
| 30 | 1,935 | 260 | 13.44% |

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
| 2026-09 | 520 | 0 | 84 | 16.15% |
| 2026-10 | 749 | 0 | 117 | 15.62% |
| 2026-11 | 554 | 52 | 53 | 9.57% |
| 2026-12 | 0 | 152 | 0 | n/a |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 70450 | 1368 | $897,404 | $692,973 | 77.2% |
| 99213 | 1367 | $164,164 | $126,849 | 77.3% |
| 27447 | 1094 | $27,186,605 | $21,014,478 | 77.3% |
| 99214 | 1339 | $225,299 | $174,683 | 77.5% |
| 99285 | 1398 | $1,476,561 | $1,145,248 | 77.6% |
| 97110 | 1318 | $158,705 | $123,128 | 77.6% |

## Paid-amount concentration

Share of total paid (15560 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 156 | 17.2% |
| top 5% | 778 | 65.5% |
| top 10% | 1556 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Stop-loss sensitivity by service year

Paid dollars above a per-member attachment point, adding up each member's claims within one service calendar year. Illustrative synthetic data: not a quote, contract terms or a forecast. A year's months with claims and latest service date do not show the year is complete.

| Service year | Months with claims | Latest service date | Members | Attachment | Members above | Paid above | Share of year's paid |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 2025 | 2 | 2025-12-30 | 60 | $10,000 | 1 | $7,067 | 19.9% |
| 2025 | 2 | 2025-12-30 | 60 | $25,000 | 0 | $0 | 0.0% |
| 2025 | 2 | 2025-12-30 | 60 | $50,000 | 0 | $0 | 0.0% |
| 2026 | 12 | 2026-12-26 | 1999 | $10,000 | 771 | $11,458,698 | 52.6% |
| 2026 | 12 | 2026-12-26 | 1999 | $25,000 | 280 | $3,524,166 | 16.2% |
| 2026 | 12 | 2026-12-26 | 1999 | $50,000 | 33 | $407,325 | 1.9% |

## Stop-loss watch list

![Paid per member with attachment lines](member_paid_distribution.png)

Members by paid dollars in service year 2026, latest stored service date 2026-12-26. Approaching means at least 50% of the attachment but not above it. Illustrative synthetic data: not contract terms, and it does not predict who will cross. Member list: `python scripts/query.py stopwatch --csv`.

| Attachment | Members above | Members approaching |
| --- | ---: | ---: |
| $25,000 | 280 | 449 |
| $50,000 | 33 | 247 |

## What the dollars are for members above the attachment

Members above $50,000 paid in service year 2026: 33, with $2,057,325 paid in total (all of it, not only the part above the attachment). The group is picked by paid dollars, so costly procedures are expected to lead it. It does not show why anyone crossed. Top five procedures, synthetic data.

| Procedure | Paid for this group | Share of group's paid | Share of everyone else's paid | Members in group with it |
| --- | ---: | ---: | ---: | ---: |
| 27447 | $1,978,971 | 96.2% | 80.0% | 33 |
| 43239 | $42,319 | 2.1% | 9.5% | 22 |
| 99285 | $18,930 | 0.9% | 4.8% | 20 |
| 70450 | $8,280 | 0.4% | 2.9% | 14 |
| 99214 | $3,022 | 0.1% | 0.7% | 20 |

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 501 | 43239 (13%), 99285 (12%), 93000 (11%) |
| out-of-network provider | 492 | 99285 (11%), 43239 (11%), 93000 (11%) |
| missing prior authorization | 476 | 85025 (12%), 99213 (11%), 70450 (11%) |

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
| 27447 | 1287 | $24,901 | $17,776,021 | 15.0% |
| 43239 | 1645 | $2,076 | $1,919,524 | 14.6% |
| 99285 | 1619 | $1,050 | $971,430 | 13.7% |
| 70450 | 1568 | $654 | $590,051 | 12.8% |
| 99214 | 1553 | $168 | $148,390 | 13.8% |

## Member utilization

1963 of 1999 synthetic members have 3+ claims and account for 99.4% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1583 | 18 | $50,008 |
| MBR-0220 | 18 | $27,042 |
| MBR-0784 | 17 | $47,846 |
| MBR-1200 | 17 | $20,954 |
| MBR-1276 | 17 | $13,931 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 548 | missing prior authorization | 130 |
| HDHP | 506 | out-of-network provider | 119 |
| HMO | 557 | not medically necessary | 132 |
| PPO | 528 | not medically necessary | 132 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| HMO | 3997 | 13.9% | 12.9% to 15.0% | no |
| EPO | 3986 | 13.8% | 12.7% to 14.8% | no |
| PPO | 3839 | 13.8% | 12.7% to 14.9% | no |
| HDHP | 3738 | 13.5% | 12.5% to 14.7% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $256 | $1,586 | $1,508 | $1,581 | $1,457 | $1,639 |
| HDHP | $319 | $1,854 | $1,729 | $1,811 | $1,701 | $1,939 |
| HMO | $270 | $1,763 | $1,811 | $1,515 | $1,645 | $1,552 |
| PPO | $251 | $1,409 | $1,664 | $1,371 | $1,695 | $1,781 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.8%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.8%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1649 | 13.6% | 12.0% to 15.3% | no |
| 43239 | 1645 | 14.6% | 13.0% to 16.4% | no |
| 99285 | 1619 | 13.7% | 12.1% to 15.4% | no |
| 99213 | 1585 | 13.8% | 12.2% to 15.5% | no |
| 80053 | 1573 | 13.2% | 11.6% to 14.9% | no |
| 70450 | 1568 | 12.8% | 11.2% to 14.5% | no |
| 85025 | 1560 | 14.0% | 12.3% to 15.8% | no |
| 99214 | 1553 | 13.8% | 12.2% to 15.6% | no |
| 97110 | 1521 | 13.4% | 11.7% to 15.2% | no |
| 27447 | 1287 | 15.0% | 13.2% to 17.1% | no |

## Denial-reason mix by procedure

Among 2139 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 32.459, df = 36, p = 0.6378, Cramer's V = 0.0616. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 1094 | 22.7% | 15.4% | $19,209 |
| 43239 | 1404 | 22.3% | 15.4% | $1,616 |
| 93000 | 1425 | 22.3% | 15.4% | $77 |
| 99213 | 1367 | 22.7% | 15.2% | $93 |
| 99285 | 1398 | 22.4% | 15.2% | $819 |
| 99214 | 1339 | 22.5% | 15.0% | $130 |
| 97110 | 1318 | 22.4% | 15.0% | $93 |
| 85025 | 1342 | 22.2% | 14.9% | $41 |
| 80053 | 1366 | 22.1% | 14.9% | $62 |
| 70450 | 1368 | 22.8% | 14.8% | $507 |

## Member denial experience

Members with 3+ claims (1963). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 663 | 33.8% |
| 1 denial | 731 | 37.2% |
| 2+ denials | 569 | 29.0% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2769 | 354 | 12.8% | out-of-network provider |
| 18-29 | 2408 | 315 | 13.1% | missing prior authorization |
| 30-44 | 2549 | 339 | 13.3% | out-of-network provider |
| 45-59 | 2561 | 367 | 14.3% | not medically necessary |
| 60-74 | 2671 | 368 | 13.8% | not medically necessary |
| 75+ | 2602 | 396 | 15.2% | missing prior authorization |

## Denial-reason shift, latest two ended months

Each reason's share of all claims, 2026-10 (5,110 claims) to 2026-11 (4,446 claims), with a 95% interval for the change. Several reasons are tested at once without adjustment and claims from one member are treated as independent, so read an interval that excludes zero as a prompt to look, not a finding. Synthetic data.

| Reason | 2026-10 | 2026-11 | Change (points) | 95% interval (points) |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 184 (3.60%) | 106 (2.38%) | -1.22 | -1.90 to -0.53 |
| not medically necessary | 174 (3.41%) | 128 (2.88%) | -0.53 | -1.23 to +0.18 |
| duplicate claim | 74 (1.45%) | 86 (1.93%) | +0.49 | -0.03 to +1.02 |
| timely filing exceeded | 143 (2.80%) | 143 (3.22%) | +0.42 | -0.27 to +1.12 |
| out-of-network provider | 174 (3.41%) | 143 (3.22%) | -0.19 | -0.91 to +0.54 |

## What moved paid dollars, latest two ended months

Paid went from $6,827,429 on 5,110 claims (2026-10) to $6,518,877 on 4,446 claims (2026-11). The three parts add up to the change (rounding aside). Synthetic data: monthly claim volume follows how batches were generated and months differ in length, so do not read volume as utilization.

| Part | Paid dollars |
| --- | ---: |
| Claim volume | -$887,165 |
| Procedure mix | $510,941 |
| Paid per claim within procedure (includes denial changes) | $67,672 |
| Total change | -$308,552 |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +504.3% | +477.2% | +1.40 pp |
| 2026-10 | +30.9% | +25.7% | +1.34 pp |
| 2026-11 | -13.0% | -4.5% | -1.03 pp |

## Potential duplicate services

445 groups share a member, procedure and service date (review queue, not a quality failure).

| Member | Procedure | Date | Claims | Paid |
| --- | --- | --- | ---: | ---: |
| MBR-1973 | 27447 | 2026-10-13 | 3 | $55,302 |
| MBR-0743 | 27447 | 2026-08-29 | 2 | $54,807 |
| MBR-0327 | 27447 | 2026-11-03 | 2 | $40,452 |
| MBR-0257 | 27447 | 2026-11-30 | 2 | $40,181 |
| MBR-1833 | 27447 | 2026-10-10 | 2 | $38,295 |

## Cost by age band

![Average paid by age band](age_band_costs.png)

![Monthly billed vs paid](monthly_financials.png)

![Denial reasons](denial_reasons.png)

Synthetic data generated by `healthdata.claims.ClaimGenerator`. Codes, plan types and payment rules are illustrative examples, not authoritative coding or adjudication logic. Not medical, financial or insurance advice.

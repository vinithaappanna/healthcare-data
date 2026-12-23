# Healthcare Data - claims pipeline report

Generated 2026-12-23 21:30 UTC. All data is synthetic - no real member, patient or plan information.

**14720 claims** in store. Billed $36,862,362, paid $20,611,724, denied 2006 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table). 2026-12 is month to date (latest stored service date: 2026-12-23). Do not compare that total with a full month.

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
| 2026-09 | 3855 | $9,236,164 | $7,102,404 | $5,373,467 | 13.3% |
| 2026-10 | 4851 | $11,931,141 | $9,059,290 | $6,470,864 | 14.7% |
| 2026-11 | 4158 | $11,018,201 | $8,412,034 | $6,191,188 | 13.4% |
| 2026-12 | 856 | $2,111,536 | $1,569,833 | $1,056,658 | 13.4% |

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
| 2026-08 | 646 | 4.4% | 29 / 31 |
| 2026-09 | 3855 | 26.2% | 30 / 30 |
| 2026-10 (largest) | 4851 | 33.0% | 31 / 31 |
| 2026-11 | 4158 | 28.2% | 30 / 30 |
| 2026-12 | 856 | 5.8% | 23 / 31 |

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
| 2026-09 | generated | 2257 | 59.2% | 12.8% |
| 2026-09 | regenerated | 1553 | 40.8% | 11.5% |
| 2026-10 | generated | 3246 | 67.4% | 15.1% |
| 2026-10 | regenerated | 1571 | 32.6% | 12.0% |
| 2026-11 | generated | 3117 | 75.3% | 13.8% |
| 2026-11 | regenerated | 1022 | 24.7% | 10.6% |
| 2026-12 | generated | 856 | 100.0% | 13.4% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2605 | $2,552 | $3,804,550 | 13.2% |
| M54.5 | Low back pain | 2597 | $2,352 | $3,542,433 | 13.3% |
| Z00.00 | General adult medical exam | 1988 | $3,124 | $3,516,518 | 14.0% |
| J06.9 | Acute upper respiratory infection | 2544 | $2,432 | $3,416,824 | 14.1% |
| E11.9 | Type 2 diabetes without complications | 2477 | $2,374 | $3,252,068 | 13.2% |
| R51 | Headache | 2509 | $2,323 | $3,079,331 | 14.0% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| I10 | 2605 | 13.2% | 12.0% to 14.6% | no |
| M54.5 | 2597 | 13.3% | 12.1% to 14.7% | no |
| J06.9 | 2544 | 14.1% | 12.8% to 15.5% | no |
| R51 | 2509 | 14.0% | 12.7% to 15.4% | no |
| E11.9 | 2477 | 13.2% | 11.9% to 14.6% | no |
| Z00.00 | 1988 | 14.0% | 12.6% to 15.6% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 295 | 12.2% | $17,099 |
| R51 | 43239 | 291 | 15.5% | $342,995 |
| R51 | 80053 | 280 | 11.4% | $13,229 |
| I10 | 93000 | 279 | 15.0% | $15,811 |
| M54.5 | 93000 | 278 | 12.2% | $16,111 |
| R51 | 93000 | 278 | 13.3% | $15,751 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 11298 | 76.8% | $28,038,975 | $18,363,192 |
| adjusted | 1416 | 9.6% | $3,465,267 | $2,248,531 |
| denied | 2006 | 13.6% | $5,358,120 | $0 |

## Leading denial reason by month

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 511 | missing prior authorization | 26.0% |
| 2026-10 | 711 | missing prior authorization | 24.8% |
| 2026-11 | 557 | timely filing exceeded | 23.9% |
| 2026-12 | 115 | not medically necessary | 28.7% |

## Denial reasons

- not medically necessary (470)
- out-of-network provider (464)
- missing prior authorization (446)
- timely filing exceeded (421)
- duplicate claim (205)

## Plan mix

- EPO: 3774
- HMO: 3763
- PPO: 3640
- HDHP: 3543

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3774 | 13.8% | 53.4% |
| HMO | 3763 | 13.7% | 56.0% |
| PPO | 3640 | 13.5% | 55.6% |
| HDHP | 3543 | 13.5% | 58.6% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 3148 | 22.4% | 16.2% |
| HMO | 3246 | 22.9% | 15.6% |
| EPO | 3255 | 23.2% | 15.3% |
| HDHP | 3065 | 22.3% | 14.5% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $5,358,120.34 | 14.5% |
| Network discount | $7,144,188.25 | 19.4% |
| Member share | $3,748,330.16 | 10.2% |
| Plan paid | $20,611,723.53 | 55.9% |
| Total billed | $36,862,362.28 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 3640 | $148.94 | $2,604.64 | $32,589.37 |
| HMO | 3763 | $148.70 | $2,646.61 | $32,458.81 |
| HDHP | 3543 | $152.88 | $2,691.29 | $32,211.51 |
| EPO | 3774 | $146.94 | $2,576.75 | $32,116.48 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 14720 claims: chi2 = 0.183, df = 3, p = 0.9802. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 14720 claims: chi2 = 9.131, df = 5, p = 0.104. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1999 members with claims: mean 7.364, variance 7.585, variance-to-mean ratio 1.03. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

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
| EPO | 3774 | 13.8% | 1,624,187.93 | 17.9% |
| PPO | 3640 | 13.5% | 1,335,097.26 | 14.5% |
| HMO | 3763 | 13.7% | 1,313,063.51 | 14.1% |
| HDHP | 3543 | 13.5% | 1,085,771.64 | 11.8% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 867 | 43.2% | 2,568,452.34 |
| clinical review | 470 | 23.4% | 1,132,820.11 |
| network / coverage | 464 | 23.1% | 1,227,759.03 |
| billing error | 205 | 10.2% | 429,088.86 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 11298 | 11298 | 84.9% | 77.5% |
| adjusted | 1416 | 1416 | 84.7% | 78.0% |
| denied | 2006 | 1802 | 0.0% | 77.1% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 binomial standard errors from the rate across all claims with valid service dates. Cells under 20 claims contribute to that overall rate but are not screened. The screen treats claims as independent and does not adjust for testing many cells. Flags are prompts to investigate, not findings. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 446 | $1,289,614 | 24.1% | $2,892 |
| timely filing exceeded | 421 | $1,278,839 | 23.9% | $3,038 |
| out-of-network provider | 464 | $1,227,759 | 22.9% | $2,646 |
| not medically necessary | 470 | $1,132,820 | 21.1% | $2,410 |
| duplicate claim | 205 | $429,089 | 8.0% | $2,093 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 416 (441 later claims)
- Later claims denied as duplicate: 205
- Later claims still paid: 220 ($419,545 to review)
- Claims denied as duplicate with no matching original: 0
- Duplicate denials where no claim on that member/procedure/date has any paid amount: 26 claims in 25 groups ($33,837 billed)

The last line includes single-claim groups counted above, so do not add them. It is a prompt to check the denial, not evidence it was wrong: an original could sit outside this store. Billed is not an amount owed.

What else is on those service keys (one row per group):

| Other claims in the group | Groups |
| --- | ---: |
| out-of-network provider | 9 |
| timely filing exceeded | 7 |
| missing prior authorization | 6 |
| not medically necessary | 3 |

An earlier denial for another reason may explain a repeat being marked duplicate. These claims are not linked, and claim order here does not show which came first.

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 7 | 0.4% | $17,459 | 0.1% |
| 2 claims | 42 | 2.1% | $144,028 | 0.7% |
| 3 claims | 78 | 3.9% | $295,852 | 1.4% |
| 4+ claims | 1872 | 93.7% | $20,154,384 | 97.8% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 4269 | 29.0% | $165,206 | 0.8% | 13.5% |
| $100-$999 | 6848 | 46.5% | $1,249,270 | 6.1% | 13.5% |
| $1,000-$9,999 | 2394 | 16.3% | $2,426,705 | 11.8% | 13.8% |
| $10,000+ | 1209 | 8.2% | $16,770,542 | 81.4% | 14.6% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 14,720 | 14,720 | yes |
| claims: plan mix | 14,720 | 14,720 | yes |
| claims: plan performance | 14,720 | 14,720 | yes |
| claims: age bands | 14,720 | 14,720 | yes |
| claims: cost per member | 14,720 | 14,720 | yes |
| billed $: monthly view | 36,862,362.28 | 36,862,362.28 | yes |
| allowed $: monthly view | 28,121,341.39 | 28,121,341.39 | yes |
| paid $: monthly view | 20,611,723.53 | 20,611,723.53 | yes |
| paid $: age bands | 20,611,723.53 | 20,611,723.53 | yes |
| billed $: waterfall components | 36,862,362.28 | 36,862,362.28 | yes |
| paid $: waterfall | 20,611,723.53 | 20,611,723.53 | yes |
| denied claims: monthly view | 2,006 | 2,006 | yes |
| denied claims: reasons | 2,006 | 2,006 | yes |
| denial follow-up: matchable denials | 2,006 | 2,006 | yes |
| denial follow-up: 30-day eligible denials | 1,808 | 1,808 | yes |
| denial follow-up: matches within 30 days | 236 | 236 | yes |
| claims by status: adjusted | 1,416 | 1,416 | yes |
| claims by status: denied | 2,006 | 2,006 | yes |
| claims by status: paid | 11,298 | 11,298 | yes |
| paid $ by status: adjusted | 2,248,531.12 | 2,248,531.12 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 18,363,192.41 | 18,363,192.41 | yes |
| duplicate denials with nothing paid on the service key | 26 | 26 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 9583 |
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
| HDHP | 471 | 3543 | 7.52 | $11,470 |
| HMO | 509 | 3763 | 7.39 | $10,280 |
| PPO | 504 | 3640 | 7.22 | $10,153 |
| EPO | 515 | 3774 | 7.33 | $9,437 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-1168 | 7 | 5 | 71.4% |
| MBR-0800 | 10 | 5 | 50.0% |
| MBR-0296 | 11 | 5 | 45.5% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-0150 | 12 | 5 | 41.7% |

## Later paid services after a denial: 30-day view

Latest stored service date: 2026-12-23. The table excludes denials less than 30 calendar days before that date. A match is a paid claim for the same member and procedure on a strictly later service date within 30 days.

Claims are not linked; an observed match could be a new visit, not a resubmission or recovery. The cutoff does not establish coverage or enrollment. Synthetic data only.

| Denial reason | Eligible denials | Recent denials excluded | Denials with later paid match | Share of eligible |
| --- | ---: | ---: | ---: | ---: |
| not medically necessary | 426 | 44 | 45 | 10.56% |
| out-of-network provider | 423 | 41 | 61 | 14.42% |
| missing prior authorization | 408 | 38 | 59 | 14.46% |
| timely filing exceeded | 377 | 44 | 44 | 11.67% |
| duplicate claim | 174 | 31 | 27 | 15.52% |
| All reasons | 1,808 | 198 | 236 | 13.05% |

The 236 matched denials point to 230 distinct nearest paid member/procedure/date keys. 6 of those keys match more than one denial, covering 12 denials. A key is a grouping of service records, not a claim link or a count of visits.

19 matched denials had more than one distinct candidate paid date within 30 days. The nearest date is used for timing; that choice does not identify which paid claim, if any, relates to the denial.

### Cumulative matches on the same eligible denials

All rows use the same 30-day eligible cohort. The shorter windows do not add recent denials. A match at day 7 also counts at day 14 and day 30, so do not add the rows.

| Days after denied service | Eligible denials | Denials with later paid match | Share of eligible |
| ---: | ---: | ---: | ---: |
| 7 | 1,808 | 69 | 3.82% |
| 14 | 1,808 | 127 | 7.02% |
| 30 | 1,808 | 236 | 13.05% |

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
| 2026-09 | 511 | 0 | 76 | 14.87% |
| 2026-10 | 711 | 0 | 109 | 15.33% |
| 2026-11 | 474 | 83 | 45 | 9.49% |
| 2026-12 | 0 | 115 | 0 | n/a |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 70450 | 1288 | $846,925 | $653,902 | 77.2% |
| 27447 | 1033 | $25,664,215 | $19,826,709 | 77.2% |
| 99213 | 1297 | $155,706 | $120,293 | 77.3% |
| 97110 | 1252 | $150,466 | $116,722 | 77.6% |
| 99214 | 1266 | $212,665 | $165,064 | 77.6% |
| 43239 | 1333 | $2,769,390 | $2,151,789 | 77.7% |

## Paid-amount concentration

Share of total paid (14720 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 148 | 17.3% |
| top 5% | 736 | 65.5% |
| top 10% | 1472 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 470 | 43239 (13%), 99285 (12%), 99214 (11%) |
| out-of-network provider | 464 | 93000 (12%), 99285 (11%), 80053 (11%) |
| missing prior authorization | 446 | 85025 (12%), 70450 (11%), 99213 (11%) |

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
| 27447 | 1209 | $24,896 | $16,770,542 | 14.6% |
| 43239 | 1560 | $2,073 | $1,819,122 | 14.5% |
| 99285 | 1530 | $1,052 | $922,563 | 13.6% |
| 70450 | 1473 | $655 | $556,622 | 12.6% |
| 99214 | 1469 | $168 | $140,348 | 13.8% |

## Member utilization

1950 of 1999 synthetic members have 3+ claims and account for 99.2% of paid dollars.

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
| EPO | 519 | missing prior authorization | 124 |
| HDHP | 478 | out-of-network provider | 112 |
| HMO | 517 | not medically necessary | 125 |
| PPO | 492 | not medically necessary | 121 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3774 | 13.8% | 12.7% to 14.9% | no |
| HMO | 3763 | 13.7% | 12.7% to 14.9% | no |
| PPO | 3640 | 13.5% | 12.4% to 14.7% | no |
| HDHP | 3543 | 13.5% | 12.4% to 14.7% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $247 | $1,508 | $1,498 | $1,637 | $1,363 | $1,587 |
| HDHP | $324 | $1,836 | $1,667 | $1,845 | $1,725 | $1,916 |
| HMO | $271 | $1,740 | $1,747 | $1,580 | $1,731 | $1,494 |
| PPO | $252 | $1,418 | $1,767 | $1,380 | $1,762 | $1,795 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.6%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1574 | 13.5% | 11.9% to 15.3% | no |
| 43239 | 1560 | 14.5% | 12.9% to 16.4% | no |
| 99285 | 1530 | 13.6% | 12.0% to 15.4% | no |
| 99213 | 1496 | 13.3% | 11.7% to 15.1% | no |
| 85025 | 1484 | 13.8% | 12.2% to 15.7% | no |
| 80053 | 1480 | 13.3% | 11.7% to 15.1% | no |
| 70450 | 1473 | 12.6% | 11.0% to 14.3% | no |
| 99214 | 1469 | 13.8% | 12.2% to 15.7% | no |
| 97110 | 1445 | 13.4% | 11.7% to 15.2% | no |
| 27447 | 1209 | 14.6% | 12.7% to 16.7% | no |

## Denial-reason mix by procedure

Among 2006 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 29.916, df = 36, p = 0.7524, Cramer's V = 0.0611. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1333 | 22.3% | 15.5% | $1,614 |
| 27447 | 1033 | 22.8% | 15.4% | $19,193 |
| 93000 | 1361 | 22.3% | 15.4% | $77 |
| 99213 | 1297 | 22.7% | 15.3% | $93 |
| 99285 | 1322 | 22.3% | 15.2% | $823 |
| 97110 | 1252 | 22.4% | 15.0% | $93 |
| 80053 | 1283 | 22.1% | 15.0% | $62 |
| 99214 | 1266 | 22.4% | 15.0% | $130 |
| 85025 | 1279 | 22.2% | 15.0% | $41 |
| 70450 | 1288 | 22.8% | 14.9% | $508 |

## Member denial experience

Members with 3+ claims (1950). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 701 | 35.9% |
| 1 denial | 728 | 37.3% |
| 2+ denials | 521 | 26.7% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2648 | 341 | 12.9% | out-of-network provider |
| 18-29 | 2285 | 295 | 12.9% | missing prior authorization |
| 30-44 | 2406 | 316 | 13.1% | out-of-network provider |
| 45-59 | 2398 | 338 | 14.1% | out-of-network provider |
| 60-74 | 2533 | 341 | 13.5% | not medically necessary |
| 75+ | 2450 | 375 | 15.3% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +496.8% | +470.9% | +1.34 pp |
| 2026-10 | +25.8% | +20.4% | +1.40 pp |
| 2026-11 | -14.3% | -4.3% | -1.26 pp |

## Potential duplicate services

416 groups share a member, procedure and service date (review queue, not a quality failure).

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

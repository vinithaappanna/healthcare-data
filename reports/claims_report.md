# Healthcare Data - claims pipeline report

Generated 2026-12-03 20:14 UTC. All data is synthetic - no real member, patient or plan information.

**8900 claims** in store. Billed $21,718,564, paid $12,347,324, denied 1186 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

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
| 2026-09 | 2844 | $6,628,234 | $5,092,424 | $3,870,197 | 13.3% |
| 2026-10 | 2847 | $6,843,553 | $5,198,827 | $3,750,997 | 14.3% |
| 2026-11 | 2194 | $5,660,585 | $4,346,364 | $3,193,972 | 13.0% |
| 2026-12 | 15 | $20,871 | $16,631 | $12,612 | 33.3% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.2% |
| 2025-12 | 44 | 0.5% |
| 2026-01 | 31 | 0.4% |
| 2026-02 | 32 | 0.4% |
| 2026-03 | 45 | 0.5% |
| 2026-04 | 48 | 0.5% |
| 2026-05 | 43 | 0.5% |
| 2026-06 | 46 | 0.5% |
| 2026-07 | 47 | 0.5% |
| 2026-08 | 646 | 7.3% |
| 2026-09 | 2844 | 32.0% |
| 2026-10 (largest) | 2847 | 32.0% |
| 2026-11 | 2194 | 24.6% |
| 2026-12 | 15 | 0.2% |

## Service months by data origin

Claims and denial rate per month split by data-origin family (months under 30 claims omitted). Origins differ in base rate, so a change in a monthly rate can come from the mix of batches rather than from time. The mix shifts a lot across these months. Historical rows are preserved as ingested.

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
| 2026-09 | generated | 1246 | 44.5% | 12.4% |
| 2026-09 | regenerated | 1553 | 55.5% | 11.5% |
| 2026-10 | generated | 1242 | 44.1% | 14.9% |
| 2026-10 | regenerated | 1571 | 55.9% | 12.0% |
| 2026-11 | generated | 1153 | 53.0% | 13.7% |
| 2026-11 | regenerated | 1022 | 47.0% | 10.6% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1571 | $2,538 | $2,313,298 | 12.3% |
| R51 | Headache | 1570 | $2,477 | $2,092,740 | 13.6% |
| J06.9 | Acute upper respiratory infection | 1564 | $2,314 | $2,043,512 | 14.0% |
| Z00.00 | General adult medical exam | 1153 | $3,021 | $2,034,216 | 13.7% |
| M54.5 | Low back pain | 1554 | $2,193 | $2,000,966 | 13.1% |
| E11.9 | Type 2 diabetes without complications | 1488 | $2,239 | $1,862,592 | 13.3% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 194 | 13.4% | $11,143 |
| R51 | 80053 | 188 | 11.7% | $8,744 |
| R51 | 93000 | 186 | 10.2% | $10,842 |
| M54.5 | 85025 | 175 | 14.3% | $5,354 |
| R51 | 43239 | 175 | 17.7% | $198,942 |
| M54.5 | 99285 | 174 | 17.8% | $101,608 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 6845 | 76.9% | $16,467,261 | $10,816,065 |
| adjusted | 869 | 9.8% | $2,359,849 | $1,531,259 |
| denied | 1186 | 13.3% | $2,891,455 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 377 | missing prior authorization | 27.1% |
| 2026-10 | 407 | missing prior authorization | 27.0% |
| 2026-11 | 285 | out-of-network provider | 24.9% |

## Denial reasons

- missing prior authorization (282)
- out-of-network provider (277)
- not medically necessary (276)
- timely filing exceeded (261)
- duplicate claim (90)

## Plan mix

- EPO: 2269
- HMO: 2238
- HDHP: 2198
- PPO: 2195

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2269 | 13.8% | 55.2% |
| HMO | 2238 | 13.5% | 56.4% |
| HDHP | 2198 | 13.3% | 59.9% |
| PPO | 2195 | 12.8% | 55.5% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 1915 | 22.7% | 16.0% |
| EPO | 1957 | 23.5% | 15.2% |
| HMO | 1937 | 22.8% | 15.1% |
| HDHP | 1905 | 21.9% | 14.5% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $2,891,454.78 | 13.3% |
| Network discount | $4,267,454.86 | 19.7% |
| Member share | $2,212,330.65 | 10.2% |
| Plan paid | $12,347,323.97 | 56.9% |
| Total billed | $21,718,564.26 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2198 | $148.16 | $2,679.89 | $32,704.28 |
| PPO | 2195 | $150.57 | $2,587.89 | $32,656.46 |
| HMO | 2238 | $148.91 | $2,566.86 | $31,998.64 |
| EPO | 2269 | $145.81 | $2,536.84 | $31,278.56 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 8900 claims: chi2 = 1.001, df = 3, p = 0.8011. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 8900 claims: chi2 = 11.374, df = 5, p = 0.0444. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1972 members with claims: mean 4.513, variance 4.44, variance-to-mean ratio 0.984. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61120-B11-000031 | 80053 | 119.76 | 78.45 | 1.53x |
| CLM-61125-B09-000034 | 80053 | 119.92 | 78.45 | 1.53x |
| CLM-00007-000110 | 80053 | 119.06 | 78.45 | 1.52x |
| CLM-61118-B03-000014 | 85025 | 79.58 | 52.52 | 1.52x |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.52 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| PPO | 2195 | 12.8% | 787,500.01 | 14.5% |
| EPO | 2269 | 13.8% | 776,468.73 | 14.8% |
| HMO | 2238 | 13.5% | 715,243.03 | 13.9% |
| HDHP | 2198 | 13.3% | 612,243.01 | 10.4% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 543 | 45.8% | 1,444,010.86 |
| network / coverage | 277 | 23.4% | 625,836.02 |
| clinical review | 276 | 23.3% | 644,169.95 |
| billing error | 90 | 7.6% | 177,437.95 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 6845 | 6845 | 84.9% | 77.5% |
| adjusted | 869 | 869 | 84.6% | 78.1% |
| denied | 1186 | 1097 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 282 | $723,309 | 25.0% | $2,565 |
| timely filing exceeded | 261 | $720,702 | 24.9% | $2,761 |
| not medically necessary | 276 | $644,170 | 22.3% | $2,334 |
| out-of-network provider | 277 | $625,836 | 21.6% | $2,259 |
| duplicate claim | 90 | $177,438 | 6.1% | $1,972 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 220 (232 later claims)
- Later claims denied as duplicate: 90
- Later claims still paid: 130 ($238,798 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 115 | 5.8% | $124,193 | 1.0% |
| 2 claims | 238 | 12.1% | $604,088 | 4.9% |
| 3 claims | 321 | 16.3% | $1,146,130 | 9.3% |
| 4+ claims | 1298 | 65.8% | $10,472,912 | 84.8% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2616 | 29.4% | $101,713 | 0.8% | 13.2% |
| $100-$999 | 4144 | 46.6% | $761,213 | 6.2% | 13.3% |
| $1,000-$9,999 | 1427 | 16.0% | $1,431,424 | 11.6% | 13.7% |
| $10,000+ | 713 | 8.0% | $10,052,973 | 81.4% | 13.3% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 8,900 | 8,900 | yes |
| claims: plan mix | 8,900 | 8,900 | yes |
| claims: plan performance | 8,900 | 8,900 | yes |
| claims: age bands | 8,900 | 8,900 | yes |
| claims: cost per member | 8,900 | 8,900 | yes |
| paid $: monthly view | 12,347,323.97 | 12,347,323.97 | yes |
| paid $: age bands | 12,347,320.55 | 12,347,323.97 | yes |
| denied claims: reasons | 1,186 | 1,186 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 3763 |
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
| HDHP | 467 | 2198 | 4.71 | $7,542 |
| PPO | 498 | 2195 | 4.41 | $6,076 |
| HMO | 501 | 2238 | 4.47 | $5,787 |
| EPO | 506 | 2269 | 4.48 | $5,733 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-1168 | 5 | 4 | 80.0% |
| MBR-0093 | 6 | 4 | 66.7% |
| MBR-0203 | 7 | 4 | 57.1% |
| MBR-0296 | 8 | 4 | 50.0% |
| MBR-1416 | 8 | 4 | 50.0% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 791 | $1,635,016 | $1,262,106 | 77.2% |
| 27447 | 618 | $15,325,209 | $11,848,673 | 77.3% |
| 99214 | 779 | $130,983 | $101,373 | 77.4% |
| 93000 | 840 | $83,509 | $64,649 | 77.4% |
| 85025 | 778 | $41,036 | $31,778 | 77.4% |
| 99213 | 783 | $93,937 | $72,790 | 77.5% |

## Paid-amount concentration

Share of total paid (8900 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 89 | 17.6% |
| top 5% | 445 | 66.1% |
| top 10% | 890 | 85.4% |

Gini coefficient of paid per claim: **0.873** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 282 | 70450 (13%), 85025 (12%), 97110 (12%) |
| out-of-network provider | 277 | 80053 (13%), 93000 (13%), 99285 (13%) |
| not medically necessary | 276 | 43239 (15%), 99285 (12%), 93000 (12%) |

## Data quality gates

13 of 13 checks passed on this run.

| Check | Issues | Result |
| --- | ---: | --- |
| amount consistency | 0 | pass |
| denial reasons | 0 | pass |
| one member per claim | 0 | pass |
| billed within procedure range | 0 | pass |
| known diagnosis codes | 0 | pass |
| service dates | 0 | pass |
| member consistency | 0 | pass |
| age plausibility | 0 | pass |
| duplicate denials supported | 0 | pass |
| service month concentration | 0 | pass |
| status vocabulary and ids | 0 | pass |
| data origin tags | 0 | pass |
| repair tag provenance | 0 | pass |

## Top procedures by paid amount

| Code | Claims | Avg billed | Paid | Denial rate |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 713 | $24,797 | $10,052,973 | 13.3% |
| 43239 | 924 | $2,056 | $1,065,781 | 14.4% |
| 99285 | 933 | $1,054 | $563,409 | 13.3% |
| 70450 | 880 | $654 | $334,565 | 12.5% |
| 99214 | 893 | $168 | $86,175 | 12.8% |

## Member utilization

1619 of 1972 synthetic members have 3+ claims and account for 94.1% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1200 | 13 | $20,128 |
| MBR-0297 | 13 | $4,937 |
| MBR-0407 | 13 | $3,540 |
| MBR-0187 | 12 | $38,857 |
| MBR-1067 | 11 | $13,850 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 312 | not medically necessary | 78 |
| HDHP | 293 | missing prior authorization | 77 |
| HMO | 301 | not medically necessary | 75 |
| PPO | 280 | missing prior authorization | 68 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2269 | 13.8% | 12.4% to 15.2% | no |
| HMO | 2238 | 13.5% | 12.1% to 14.9% | no |
| HDHP | 2198 | 13.3% | 12.0% to 14.8% | no |
| PPO | 2195 | 12.8% | 11.4% to 14.2% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $228 | $1,378 | $1,231 | $1,660 | $1,585 | $1,688 |
| HDHP | $338 | $1,981 | $1,800 | $1,485 | $1,837 | $2,213 |
| HMO | $261 | $1,788 | $1,471 | $1,646 | $1,473 | $1,368 |
| PPO | $255 | $1,378 | $1,735 | $1,448 | $1,680 | $1,668 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.3%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1619). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 821 | 50.7% |
| 1 denial | 548 | 33.9% |
| 2+ denials | 250 | 15.4% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1551 | 184 | 11.9% | missing prior authorization |
| 18-29 | 1371 | 172 | 12.6% | not medically necessary |
| 30-44 | 1478 | 199 | 13.5% | out-of-network provider |
| 45-59 | 1458 | 190 | 13.0% | out-of-network provider |
| 60-74 | 1537 | 204 | 13.3% | not medically necessary |
| 75+ | 1505 | 237 | 15.8% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +340.2% | +311.2% | +1.34 pp |
| 2026-10 | +0.1% | -3.1% | +1.04 pp |
| 2026-11 | -22.9% | -14.8% | -1.31 pp |

## Potential duplicate services

220 groups share a member, procedure and service date (review queue, not a quality failure).

| Member | Procedure | Date | Claims | Paid |
| --- | --- | --- | ---: | ---: |
| MBR-1973 | 27447 | 2026-10-13 | 3 | $55,302 |
| MBR-0743 | 27447 | 2026-08-29 | 2 | $54,807 |
| MBR-0327 | 27447 | 2026-11-03 | 2 | $40,452 |
| MBR-0076 | 27447 | 2026-10-19 | 2 | $35,616 |
| MBR-0200 | 27447 | 2026-11-02 | 2 | $35,600 |

## Cost by age band

![Average paid by age band](age_band_costs.png)

![Monthly billed vs paid](monthly_financials.png)

![Denial reasons](denial_reasons.png)

Synthetic data generated by `healthdata.claims.ClaimGenerator`. Codes, plan types and payment rules are illustrative examples, not authoritative coding or adjudication logic. Not medical, financial or insurance advice.

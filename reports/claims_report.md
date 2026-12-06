# Healthcare Data - claims pipeline report

Generated 2026-12-06 03:21 UTC. All data is synthetic - no real member, patient or plan information.

**9620 claims** in store. Billed $23,153,651, paid $13,085,948, denied 1292 overall.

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
| 2026-09 | 3030 | $7,148,107 | $5,481,556 | $4,168,042 | 13.3% |
| 2026-10 | 3100 | $7,208,678 | $5,479,386 | $3,926,668 | 14.3% |
| 2026-11 | 2435 | $6,144,837 | $4,721,672 | $3,431,268 | 13.4% |
| 2026-12 | 55 | $86,706 | $68,572 | $40,425 | 18.2% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.2% |
| 2025-12 | 44 | 0.5% |
| 2026-01 | 31 | 0.3% |
| 2026-02 | 32 | 0.3% |
| 2026-03 | 45 | 0.5% |
| 2026-04 | 48 | 0.5% |
| 2026-05 | 43 | 0.4% |
| 2026-06 | 46 | 0.5% |
| 2026-07 | 47 | 0.5% |
| 2026-08 | 646 | 6.7% |
| 2026-09 | 3030 | 31.5% |
| 2026-10 (largest) | 3100 | 32.2% |
| 2026-11 | 2435 | 25.3% |
| 2026-12 | 55 | 0.6% |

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
| 2026-09 | generated | 1432 | 48.0% | 12.6% |
| 2026-09 | regenerated | 1553 | 52.0% | 11.5% |
| 2026-10 | generated | 1495 | 48.8% | 14.7% |
| 2026-10 | regenerated | 1571 | 51.2% | 12.0% |
| 2026-11 | generated | 1394 | 57.7% | 14.2% |
| 2026-11 | regenerated | 1022 | 42.3% | 10.6% |
| 2026-12 | generated | 55 | 100.0% | 18.2% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1679 | $2,477 | $2,382,767 | 12.3% |
| J06.9 | Acute upper respiratory infection | 1692 | $2,358 | $2,220,608 | 14.4% |
| R51 | Headache | 1697 | $2,379 | $2,189,988 | 14.1% |
| Z00.00 | General adult medical exam | 1253 | $3,001 | $2,158,283 | 13.8% |
| M54.5 | Low back pain | 1688 | $2,161 | $2,123,055 | 13.1% |
| E11.9 | Type 2 diabetes without complications | 1611 | $2,211 | $2,011,245 | 13.0% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 202 | 12.9% | $11,686 |
| R51 | 93000 | 202 | 11.4% | $11,647 |
| R51 | 80053 | 200 | 12.0% | $9,318 |
| M54.5 | 85025 | 191 | 14.1% | $5,794 |
| J06.9 | 99285 | 189 | 12.7% | $112,174 |
| R51 | 43239 | 189 | 17.5% | $216,069 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 7388 | 76.8% | $17,549,085 | $11,503,550 |
| adjusted | 940 | 9.8% | $2,443,509 | $1,582,398 |
| denied | 1292 | 13.4% | $3,161,057 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 403 | missing prior authorization | 27.3% |
| 2026-10 | 442 | missing prior authorization | 27.2% |
| 2026-11 | 325 | timely filing exceeded | 24.9% |
| 2026-12 | 10 | timely filing exceeded | 30.0% |

## Denial reasons

- missing prior authorization (305)
- out-of-network provider (298)
- not medically necessary (297)
- timely filing exceeded (284)
- duplicate claim (108)

## Plan mix

- EPO: 2458
- HMO: 2434
- HDHP: 2364
- PPO: 2364

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2458 | 13.8% | 54.6% |
| HMO | 2434 | 13.7% | 56.2% |
| HDHP | 2364 | 13.3% | 59.9% |
| PPO | 2364 | 12.9% | 55.1% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2060 | 22.7% | 16.3% |
| EPO | 2118 | 23.6% | 15.3% |
| HMO | 2100 | 22.8% | 15.2% |
| HDHP | 2050 | 22.1% | 14.4% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $3,161,056.95 | 13.7% |
| Network discount | $4,546,751.63 | 19.6% |
| Member share | $2,359,894.69 | 10.2% |
| Plan paid | $13,085,947.90 | 56.5% |
| Total billed | $23,153,651.17 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2364 | $150.16 | $2,663.98 | $32,653.53 |
| PPO | 2364 | $149.63 | $2,565.66 | $32,465.85 |
| HMO | 2434 | $148.52 | $2,568.94 | $31,920.91 |
| EPO | 2458 | $144.97 | $2,491.26 | $31,233.16 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 9620 claims: chi2 = 1.227, df = 3, p = 0.7465. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 9620 claims: chi2 = 10.03, df = 5, p = 0.0744. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1983 members with claims: mean 4.851, variance 4.928, variance-to-mean ratio 1.016. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61120-B11-000031 | 80053 | 119.76 | 77.95 | 1.54x |
| CLM-61125-B09-000034 | 80053 | 119.92 | 77.95 | 1.54x |
| CLM-61203-B07-000026 | 80053 | 119.68 | 77.95 | 1.54x |
| CLM-61205-B03-000009 | 80053 | 119.73 | 77.95 | 1.54x |
| CLM-00007-000110 | 80053 | 119.06 | 77.95 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 2458 | 13.8% | 869,520.26 | 15.6% |
| PPO | 2364 | 12.9% | 858,412.76 | 14.8% |
| HMO | 2434 | 13.7% | 792,133.66 | 14.3% |
| HDHP | 2364 | 13.3% | 640,990.27 | 10.3% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 589 | 45.6% | 1,571,046.67 |
| network / coverage | 298 | 23.1% | 755,392.86 |
| clinical review | 297 | 23.0% | 650,999.28 |
| billing error | 108 | 8.4% | 183,618.14 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 7388 | 7388 | 84.9% | 77.5% |
| adjusted | 940 | 940 | 84.5% | 78.1% |
| denied | 1292 | 1185 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 284 | $809,041 | 25.6% | $2,849 |
| missing prior authorization | 305 | $762,005 | 24.1% | $2,498 |
| out-of-network provider | 298 | $755,393 | 23.9% | $2,535 |
| not medically necessary | 297 | $650,999 | 20.6% | $2,192 |
| duplicate claim | 108 | $183,618 | 5.8% | $1,700 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 248 (261 later claims)
- Later claims denied as duplicate: 108
- Later claims still paid: 141 ($251,354 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 88 | 4.4% | $93,055 | 0.7% |
| 2 claims | 209 | 10.5% | $514,813 | 3.9% |
| 3 claims | 287 | 14.5% | $1,162,123 | 8.9% |
| 4+ claims | 1399 | 70.5% | $11,315,957 | 86.5% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2832 | 29.4% | $109,986 | 0.8% | 13.3% |
| $100-$999 | 4471 | 46.5% | $816,002 | 6.2% | 13.6% |
| $1,000-$9,999 | 1562 | 16.2% | $1,583,632 | 12.1% | 13.1% |
| $10,000+ | 755 | 7.8% | $10,576,328 | 80.8% | 13.8% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 9,620 | 9,620 | yes |
| claims: plan mix | 9,620 | 9,620 | yes |
| claims: plan performance | 9,620 | 9,620 | yes |
| claims: age bands | 9,620 | 9,620 | yes |
| claims: cost per member | 9,620 | 9,620 | yes |
| paid $: monthly view | 13,085,947.9 | 13,085,947.9 | yes |
| paid $: age bands | 13,085,947.22 | 13,085,947.9 | yes |
| denied claims: reasons | 1,292 | 1,292 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 4483 |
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
| HDHP | 468 | 2364 | 5.05 | $7,975 |
| PPO | 502 | 2364 | 4.71 | $6,356 |
| HMO | 505 | 2434 | 4.82 | $6,167 |
| EPO | 508 | 2458 | 4.84 | $6,001 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0150 | 8 | 5 | 62.5% |
| MBR-1168 | 6 | 4 | 66.7% |
| MBR-0093 | 7 | 4 | 57.1% |
| MBR-0296 | 8 | 4 | 50.0% |
| MBR-0203 | 9 | 4 | 44.4% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 651 | $16,164,925 | $12,480,042 | 77.2% |
| 99214 | 839 | $140,996 | $108,933 | 77.3% |
| 43239 | 874 | $1,810,441 | $1,400,194 | 77.3% |
| 99213 | 845 | $101,539 | $78,537 | 77.3% |
| 93000 | 915 | $90,962 | $70,497 | 77.5% |
| 85025 | 840 | $44,259 | $34,319 | 77.5% |

## Paid-amount concentration

Share of total paid (9620 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 97 | 17.9% |
| top 5% | 481 | 66.8% |
| top 10% | 962 | 85.1% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 305 | 85025 (12%), 70450 (12%), 97110 (11%) |
| out-of-network provider | 298 | 93000 (13%), 99285 (13%), 80053 (12%) |
| not medically necessary | 297 | 43239 (14%), 93000 (11%), 99285 (11%) |

## Data quality gates

14 of 14 checks passed on this run.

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
| plan and age vocabulary | 0 | pass |
| data origin tags | 0 | pass |
| repair tag provenance | 0 | pass |

## Top procedures by paid amount

| Code | Claims | Avg billed | Paid | Denial rate |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 755 | $24,837 | $10,576,328 | 13.8% |
| 43239 | 1014 | $2,062 | $1,181,247 | 13.8% |
| 99285 | 1009 | $1,057 | $615,873 | 13.0% |
| 70450 | 943 | $654 | $355,716 | 12.9% |
| 99214 | 971 | $168 | $92,639 | 13.6% |

## Member utilization

1686 of 1983 synthetic members have 3+ claims and account for 95.3% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1200 | 13 | $20,128 |
| MBR-0297 | 13 | $4,937 |
| MBR-0407 | 13 | $3,540 |
| MBR-0187 | 12 | $38,857 |
| MBR-0220 | 12 | $26,131 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 340 | not medically necessary | 83 |
| HDHP | 314 | missing prior authorization | 80 |
| HMO | 334 | not medically necessary | 81 |
| PPO | 304 | missing prior authorization | 74 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2458 | 13.8% | 12.5% to 15.2% | no |
| HMO | 2434 | 13.7% | 12.4% to 15.2% | no |
| HDHP | 2364 | 13.3% | 12.0% to 14.7% | no |
| PPO | 2364 | 12.9% | 11.6% to 14.3% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $236 | $1,329 | $1,194 | $1,627 | $1,524 | $1,620 |
| HDHP | $321 | $1,908 | $1,843 | $1,537 | $1,839 | $2,080 |
| HMO | $274 | $1,749 | $1,484 | $1,567 | $1,501 | $1,351 |
| PPO | $255 | $1,357 | $1,650 | $1,398 | $1,665 | $1,662 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.4%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1686). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 829 | 49.2% |
| 1 denial | 568 | 33.7% |
| 2+ denials | 289 | 17.1% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1687 | 202 | 12.0% | missing prior authorization |
| 18-29 | 1489 | 189 | 12.7% | not medically necessary |
| 30-44 | 1585 | 210 | 13.2% | missing prior authorization |
| 45-59 | 1572 | 209 | 13.3% | out-of-network provider |
| 60-74 | 1660 | 230 | 13.9% | not medically necessary |
| 75+ | 1627 | 252 | 15.5% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +369.0% | +342.9% | +1.38 pp |
| 2026-10 | +2.3% | -5.8% | +0.96 pp |
| 2026-11 | -21.4% | -12.6% | -0.91 pp |

## Potential duplicate services

248 groups share a member, procedure and service date (review queue, not a quality failure).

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

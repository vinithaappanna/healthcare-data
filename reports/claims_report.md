# Healthcare Data - claims pipeline report

Generated 2026-12-06 13:28 UTC. All data is synthetic - no real member, patient or plan information.

**9740 claims** in store. Billed $23,495,135, paid $13,296,019, denied 1306 overall.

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
| 2026-09 | 3058 | $7,278,241 | $5,578,230 | $4,245,766 | 13.3% |
| 2026-10 | 3133 | $7,241,129 | $5,501,185 | $3,943,858 | 14.2% |
| 2026-11 | 2492 | $6,323,503 | $4,866,533 | $3,546,264 | 13.3% |
| 2026-12 | 57 | $86,940 | $68,776 | $40,585 | 17.5% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.2% |
| 2025-12 | 44 | 0.4% |
| 2026-01 | 31 | 0.3% |
| 2026-02 | 32 | 0.3% |
| 2026-03 | 45 | 0.5% |
| 2026-04 | 48 | 0.5% |
| 2026-05 | 43 | 0.4% |
| 2026-06 | 46 | 0.5% |
| 2026-07 | 47 | 0.5% |
| 2026-08 | 646 | 6.6% |
| 2026-09 | 3058 | 31.4% |
| 2026-10 (largest) | 3133 | 32.2% |
| 2026-11 | 2492 | 25.6% |
| 2026-12 | 57 | 0.6% |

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
| 2026-09 | generated | 1460 | 48.5% | 12.5% |
| 2026-09 | regenerated | 1553 | 51.5% | 11.5% |
| 2026-10 | generated | 1528 | 49.3% | 14.7% |
| 2026-10 | regenerated | 1571 | 50.7% | 12.0% |
| 2026-11 | generated | 1451 | 58.7% | 14.1% |
| 2026-11 | regenerated | 1022 | 41.3% | 10.6% |
| 2026-12 | generated | 57 | 100.0% | 17.5% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1703 | $2,481 | $2,422,683 | 12.2% |
| J06.9 | Acute upper respiratory infection | 1715 | $2,367 | $2,269,673 | 14.4% |
| R51 | Headache | 1720 | $2,388 | $2,233,480 | 14.0% |
| Z00.00 | General adult medical exam | 1266 | $2,977 | $2,164,037 | 13.7% |
| M54.5 | Low back pain | 1708 | $2,139 | $2,124,495 | 13.2% |
| E11.9 | Type 2 diabetes without complications | 1628 | $2,261 | $2,081,651 | 13.0% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 204 | 11.8% | $9,514 |
| R51 | 93000 | 204 | 11.3% | $11,778 |
| J06.9 | 93000 | 202 | 12.9% | $11,686 |
| M54.5 | 85025 | 196 | 14.3% | $5,938 |
| R51 | 43239 | 193 | 17.1% | $223,350 |
| J06.9 | 99285 | 192 | 12.5% | $114,868 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 7478 | 76.8% | $17,847,472 | $11,695,736 |
| adjusted | 956 | 9.8% | $2,478,886 | $1,600,283 |
| denied | 1306 | 13.4% | $3,168,777 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 406 | missing prior authorization | 27.1% |
| 2026-10 | 446 | missing prior authorization | 27.4% |
| 2026-11 | 332 | timely filing exceeded | 24.7% |
| 2026-12 | 10 | timely filing exceeded | 30.0% |

## Denial reasons

- missing prior authorization (307)
- out-of-network provider (300)
- not medically necessary (299)
- timely filing exceeded (288)
- duplicate claim (112)

## Plan mix

- EPO: 2486
- HMO: 2461
- PPO: 2408
- HDHP: 2385

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2486 | 13.7% | 54.7% |
| HMO | 2461 | 13.8% | 56.5% |
| PPO | 2408 | 12.8% | 55.1% |
| HDHP | 2385 | 13.3% | 59.8% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2101 | 22.7% | 16.4% |
| HMO | 2121 | 22.5% | 15.3% |
| EPO | 2145 | 23.6% | 15.3% |
| HDHP | 2067 | 22.2% | 14.5% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $3,168,776.64 | 13.5% |
| Network discount | $4,620,834.45 | 19.7% |
| Member share | $2,409,504.30 | 10.3% |
| Plan paid | $13,296,019.46 | 56.6% |
| Total billed | $23,495,134.85 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2385 | $150.27 | $2,671.24 | $32,653.53 |
| PPO | 2408 | $149.45 | $2,543.23 | $32,343.76 |
| HMO | 2461 | $148.52 | $2,580.08 | $31,996.31 |
| EPO | 2486 | $145.01 | $2,493.80 | $31,232.74 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 9740 claims: chi2 = 1.468, df = 3, p = 0.6897. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 9740 claims: chi2 = 10.523, df = 5, p = 0.0617. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1984 members with claims: mean 4.909, variance 5.005, variance-to-mean ratio 1.02. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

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
| EPO | 2486 | 13.7% | 869,691.15 | 15.5% |
| PPO | 2408 | 12.8% | 861,340.03 | 14.7% |
| HMO | 2461 | 13.8% | 792,744.21 | 13.9% |
| HDHP | 2385 | 13.3% | 645,001.25 | 10.2% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 595 | 45.6% | 1,575,702.67 |
| network / coverage | 300 | 23.0% | 755,470.16 |
| clinical review | 299 | 22.9% | 651,101.51 |
| billing error | 112 | 8.6% | 186,502.30 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 7478 | 7478 | 84.9% | 77.5% |
| adjusted | 956 | 956 | 84.5% | 78.0% |
| denied | 1306 | 1195 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 288 | $813,507 | 25.7% | $2,825 |
| missing prior authorization | 307 | $762,196 | 24.1% | $2,483 |
| out-of-network provider | 300 | $755,470 | 23.8% | $2,518 |
| not medically necessary | 299 | $651,102 | 20.5% | $2,178 |
| duplicate claim | 112 | $186,502 | 5.9% | $1,665 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 253 (267 later claims)
- Later claims denied as duplicate: 112
- Later claims still paid: 143 ($251,429 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 82 | 4.1% | $94,072 | 0.7% |
| 2 claims | 207 | 10.4% | $537,926 | 4.0% |
| 3 claims | 280 | 14.1% | $1,121,760 | 8.4% |
| 4+ claims | 1415 | 71.3% | $11,542,262 | 86.8% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2873 | 29.5% | $111,618 | 0.8% | 13.3% |
| $100-$999 | 4520 | 46.4% | $825,165 | 6.2% | 13.6% |
| $1,000-$9,999 | 1582 | 16.2% | $1,607,215 | 12.1% | 13.1% |
| $10,000+ | 765 | 7.8% | $10,752,022 | 80.9% | 13.6% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 9,740 | 9,740 | yes |
| claims: plan mix | 9,740 | 9,740 | yes |
| claims: plan performance | 9,740 | 9,740 | yes |
| claims: age bands | 9,740 | 9,740 | yes |
| claims: cost per member | 9,740 | 9,740 | yes |
| paid $: monthly view | 13,296,019.46 | 13,296,019.46 | yes |
| paid $: age bands | 13,296,020.13 | 13,296,019.46 | yes |
| denied claims: reasons | 1,306 | 1,306 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 4603 |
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
| HDHP | 468 | 2385 | 5.10 | $8,059 |
| PPO | 502 | 2408 | 4.80 | $6,433 |
| HMO | 505 | 2461 | 4.87 | $6,380 |
| EPO | 509 | 2486 | 4.88 | $6,037 |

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
| 27447 | 661 | $16,447,001 | $12,699,205 | 77.2% |
| 99214 | 845 | $142,059 | $109,814 | 77.3% |
| 43239 | 885 | $1,836,432 | $1,420,803 | 77.4% |
| 99213 | 856 | $102,939 | $79,654 | 77.4% |
| 93000 | 924 | $91,807 | $71,165 | 77.5% |
| 70450 | 834 | $549,119 | $425,745 | 77.5% |

## Paid-amount concentration

Share of total paid (9740 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 98 | 17.8% |
| top 5% | 487 | 66.7% |
| top 10% | 974 | 85.1% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 307 | 85025 (13%), 70450 (12%), 97110 (11%) |
| out-of-network provider | 300 | 93000 (13%), 99285 (13%), 80053 (12%) |
| not medically necessary | 299 | 43239 (14%), 85025 (11%), 93000 (11%) |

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
| 27447 | 765 | $24,881 | $10,752,022 | 13.6% |
| 43239 | 1027 | $2,065 | $1,198,461 | 13.8% |
| 99285 | 1020 | $1,058 | $623,453 | 13.0% |
| 70450 | 957 | $654 | $361,052 | 12.8% |
| 99214 | 978 | $168 | $93,363 | 13.6% |

## Member utilization

1695 of 1984 synthetic members have 3+ claims and account for 95.2% of paid dollars.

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
| EPO | 341 | not medically necessary | 83 |
| HDHP | 318 | missing prior authorization | 80 |
| HMO | 340 | not medically necessary | 83 |
| PPO | 307 | missing prior authorization | 75 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2486 | 13.7% | 12.4% to 15.1% | no |
| HMO | 2461 | 13.8% | 12.5% to 15.2% | no |
| PPO | 2408 | 12.8% | 11.5% to 14.1% | no |
| HDHP | 2385 | 13.3% | 12.0% to 14.8% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $233 | $1,364 | $1,183 | $1,604 | $1,508 | $1,620 |
| HDHP | $319 | $1,932 | $1,835 | $1,516 | $1,824 | $2,121 |
| HMO | $272 | $1,777 | $1,561 | $1,555 | $1,499 | $1,438 |
| PPO | $258 | $1,379 | $1,635 | $1,383 | $1,638 | $1,658 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.4%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1695). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 826 | 48.7% |
| 1 denial | 577 | 34.0% |
| 2+ denials | 292 | 17.2% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1711 | 207 | 12.1% | missing prior authorization |
| 18-29 | 1508 | 189 | 12.5% | not medically necessary |
| 30-44 | 1603 | 211 | 13.2% | out-of-network provider |
| 45-59 | 1595 | 212 | 13.3% | out-of-network provider |
| 60-74 | 1681 | 231 | 13.7% | not medically necessary |
| 75+ | 1642 | 256 | 15.6% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +373.4% | +351.1% | +1.36 pp |
| 2026-10 | +2.5% | -7.1% | +0.96 pp |
| 2026-11 | -20.5% | -10.1% | -0.92 pp |

## Potential duplicate services

253 groups share a member, procedure and service date (review queue, not a quality failure).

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

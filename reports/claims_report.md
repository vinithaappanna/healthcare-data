# Healthcare Data - claims pipeline report

Generated 2026-12-09 21:34 UTC. All data is synthetic - no real member, patient or plan information.

**10700 claims** in store. Billed $26,214,066, paid $14,754,108, denied 1435 overall.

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
| 2026-09 | 3266 | $7,838,957 | $6,010,366 | $4,531,715 | 13.3% |
| 2026-10 | 3485 | $8,240,364 | $6,270,697 | $4,478,317 | 14.2% |
| 2026-11 | 2807 | $7,234,641 | $5,551,155 | $4,076,329 | 13.2% |
| 2026-12 | 142 | $334,783 | $256,457 | $148,202 | 16.2% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.2% |
| 2025-12 | 44 | 0.4% |
| 2026-01 | 31 | 0.3% |
| 2026-02 | 32 | 0.3% |
| 2026-03 | 45 | 0.4% |
| 2026-04 | 48 | 0.4% |
| 2026-05 | 43 | 0.4% |
| 2026-06 | 46 | 0.4% |
| 2026-07 | 47 | 0.4% |
| 2026-08 | 646 | 6.0% |
| 2026-09 | 3266 | 30.5% |
| 2026-10 (largest) | 3485 | 32.6% |
| 2026-11 | 2807 | 26.2% |
| 2026-12 | 142 | 1.3% |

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
| 2026-09 | generated | 1668 | 51.8% | 12.6% |
| 2026-09 | regenerated | 1553 | 48.2% | 11.5% |
| 2026-10 | generated | 1880 | 54.5% | 14.6% |
| 2026-10 | regenerated | 1571 | 45.5% | 12.0% |
| 2026-11 | generated | 1766 | 63.3% | 13.8% |
| 2026-11 | regenerated | 1022 | 36.7% | 10.6% |
| 2026-12 | generated | 142 | 100.0% | 16.2% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1891 | $2,506 | $2,719,653 | 12.3% |
| J06.9 | Acute upper respiratory infection | 1857 | $2,409 | $2,478,514 | 14.4% |
| Z00.00 | General adult medical exam | 1405 | $3,044 | $2,448,371 | 13.7% |
| R51 | Headache | 1874 | $2,411 | $2,444,089 | 13.8% |
| M54.5 | Low back pain | 1883 | $2,177 | $2,382,866 | 13.1% |
| E11.9 | Type 2 diabetes without complications | 1790 | $2,296 | $2,280,615 | 13.4% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 225 | 12.0% | $10,432 |
| R51 | 93000 | 223 | 11.7% | $12,811 |
| R51 | 43239 | 214 | 16.4% | $247,377 |
| M54.5 | 85025 | 212 | 13.2% | $6,494 |
| M54.5 | 43239 | 207 | 15.0% | $230,487 |
| J06.9 | 93000 | 206 | 12.6% | $12,034 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 8223 | 76.8% | $19,962,942 | $13,076,128 |
| adjusted | 1042 | 9.7% | $2,614,330 | $1,677,980 |
| denied | 1435 | 13.4% | $3,636,794 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 433 | missing prior authorization | 26.6% |
| 2026-10 | 496 | missing prior authorization | 26.6% |
| 2026-11 | 371 | out-of-network provider | 25.3% |
| 2026-12 | 23 | not medically necessary | 26.1% |

## Denial reasons

- out-of-network provider (341)
- missing prior authorization (328)
- not medically necessary (325)
- timely filing exceeded (313)
- duplicate claim (128)

## Plan mix

- EPO: 2740
- HMO: 2722
- PPO: 2645
- HDHP: 2593

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2740 | 13.9% | 54.4% |
| HMO | 2722 | 13.6% | 55.9% |
| PPO | 2645 | 12.6% | 55.4% |
| HDHP | 2593 | 13.5% | 59.2% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2311 | 22.6% | 16.3% |
| HMO | 2351 | 22.6% | 15.6% |
| EPO | 2359 | 23.7% | 15.3% |
| HDHP | 2244 | 22.3% | 14.4% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $3,636,793.90 | 13.9% |
| Network discount | $5,143,845.77 | 19.6% |
| Member share | $2,679,317.74 | 10.2% |
| Plan paid | $14,754,108.26 | 56.3% |
| Total billed | $26,214,065.67 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2593 | $150.45 | $2,675.62 | $32,465.47 |
| HMO | 2722 | $149.32 | $2,620.08 | $32,382.95 |
| PPO | 2645 | $149.15 | $2,537.11 | $32,286.58 |
| EPO | 2740 | $145.44 | $2,534.19 | $31,430.79 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 10700 claims: chi2 = 2.091, df = 3, p = 0.5537. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 10700 claims: chi2 = 12.054, df = 5, p = 0.0341. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1992 members with claims: mean 5.371, variance 5.605, variance-to-mean ratio 1.043. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61125-B09-000034 | 80053 | 119.92 | 78.10 | 1.54x |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.38 | 1.53x |
| CLM-61120-B08-000041 | 80053 | 119.15 | 78.10 | 1.53x |
| CLM-61120-B09-000001 | 80053 | 119.59 | 78.10 | 1.53x |
| CLM-61120-B10-000020 | 80053 | 119.28 | 78.10 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 2740 | 13.9% | 1,001,277.92 | 15.8% |
| HMO | 2722 | 13.6% | 950,296.40 | 14.4% |
| PPO | 2645 | 12.6% | 933,390.72 | 14.6% |
| HDHP | 2593 | 13.5% | 751,828.86 | 10.9% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 641 | 44.7% | 1,838,488.25 |
| network / coverage | 341 | 23.8% | 813,490.77 |
| clinical review | 325 | 22.7% | 772,180.12 |
| billing error | 128 | 8.9% | 212,634.76 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 8223 | 8223 | 84.9% | 77.5% |
| adjusted | 1042 | 1042 | 84.6% | 78.0% |
| denied | 1435 | 1308 | 0.0% | 77.4% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 313 | $937,740 | 25.8% | $2,996 |
| missing prior authorization | 328 | $900,749 | 24.8% | $2,746 |
| out-of-network provider | 341 | $813,491 | 22.4% | $2,386 |
| not medically necessary | 325 | $772,180 | 21.2% | $2,376 |
| duplicate claim | 128 | $212,635 | 5.9% | $1,661 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 283 (303 later claims)
- Later claims denied as duplicate: 128
- Later claims still paid: 160 ($291,603 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 55 | 2.8% | $86,394 | 0.6% |
| 2 claims | 154 | 7.7% | $414,657 | 2.8% |
| 3 claims | 251 | 12.6% | $932,920 | 6.3% |
| 4+ claims | 1532 | 76.9% | $13,320,137 | 90.3% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3134 | 29.3% | $121,891 | 0.8% | 13.3% |
| $100-$999 | 4971 | 46.5% | $908,238 | 6.2% | 13.4% |
| $1,000-$9,999 | 1739 | 16.2% | $1,756,986 | 11.9% | 13.5% |
| $10,000+ | 856 | 8.0% | $11,966,994 | 81.1% | 13.9% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 10,700 | 10,700 | yes |
| claims: plan mix | 10,700 | 10,700 | yes |
| claims: plan performance | 10,700 | 10,700 | yes |
| claims: age bands | 10,700 | 10,700 | yes |
| claims: cost per member | 10,700 | 10,700 | yes |
| paid $: monthly view | 14,754,108.26 | 14,754,108.26 | yes |
| paid $: age bands | 14,754,110.26 | 14,754,108.26 | yes |
| denied claims: reasons | 1,435 | 1,435 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 5563 |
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
| HDHP | 470 | 2593 | 5.52 | $8,653 |
| HMO | 506 | 2722 | 5.38 | $7,279 |
| PPO | 503 | 2645 | 5.26 | $7,058 |
| EPO | 513 | 2740 | 5.34 | $6,733 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0150 | 9 | 5 | 55.6% |
| MBR-1168 | 6 | 4 | 66.7% |
| MBR-0093 | 7 | 4 | 57.1% |
| MBR-0296 | 8 | 4 | 50.0% |
| MBR-0827 | 8 | 4 | 50.0% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 737 | $18,327,231 | $14,140,295 | 77.1% |
| 99214 | 919 | $154,396 | $119,263 | 77.2% |
| 43239 | 971 | $2,010,744 | $1,555,695 | 77.4% |
| 70450 | 924 | $607,990 | $470,839 | 77.4% |
| 93000 | 1002 | $100,025 | $77,544 | 77.5% |
| 99213 | 947 | $113,658 | $88,106 | 77.5% |

## Paid-amount concentration

Share of total paid (10700 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 107 | 17.4% |
| top 5% | 535 | 66.1% |
| top 10% | 1070 | 85.2% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 341 | 99285 (13%), 93000 (13%), 80053 (11%) |
| missing prior authorization | 328 | 70450 (12%), 85025 (12%), 43239 (11%) |
| not medically necessary | 325 | 43239 (14%), 99285 (11%), 85025 (11%) |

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
| 27447 | 856 | $24,898 | $11,966,994 | 13.9% |
| 43239 | 1132 | $2,063 | $1,313,132 | 14.2% |
| 99285 | 1117 | $1,055 | $678,629 | 13.2% |
| 70450 | 1057 | $654 | $399,170 | 12.6% |
| 99214 | 1064 | $168 | $101,301 | 13.6% |

## Member utilization

1783 of 1992 synthetic members have 3+ claims and account for 96.6% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-0297 | 14 | $4,998 |
| MBR-0963 | 13 | $48,128 |
| MBR-0187 | 13 | $40,104 |
| MBR-0220 | 13 | $26,164 |
| MBR-1200 | 13 | $20,128 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 381 | out-of-network provider | 93 |
| HDHP | 349 | missing prior authorization | 86 |
| HMO | 371 | not medically necessary | 87 |
| PPO | 334 | out-of-network provider | 82 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2740 | 13.9% | 12.7% to 15.2% | no |
| HMO | 2722 | 13.6% | 12.4% to 15.0% | no |
| PPO | 2645 | 12.6% | 11.4% to 14.0% | no |
| HDHP | 2593 | 13.5% | 12.2% to 14.8% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $238 | $1,472 | $1,310 | $1,602 | $1,439 | $1,597 |
| HDHP | $321 | $1,867 | $1,875 | $1,639 | $1,729 | $2,042 |
| HMO | $265 | $1,934 | $1,723 | $1,539 | $1,480 | $1,432 |
| PPO | $255 | $1,338 | $1,716 | $1,284 | $1,702 | $1,667 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.4%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1783). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 827 | 46.4% |
| 1 denial | 622 | 34.9% |
| 2+ denials | 334 | 18.7% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1874 | 228 | 12.2% | out-of-network provider |
| 18-29 | 1668 | 206 | 12.3% | out-of-network provider |
| 30-44 | 1755 | 227 | 12.9% | out-of-network provider |
| 45-59 | 1764 | 240 | 13.6% | out-of-network provider |
| 60-74 | 1822 | 251 | 13.8% | not medically necessary |
| 75+ | 1817 | 283 | 15.6% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +405.6% | +381.5% | +1.34 pp |
| 2026-10 | +6.7% | -1.2% | +0.97 pp |
| 2026-11 | -19.4% | -9.0% | -1.01 pp |

## Potential duplicate services

283 groups share a member, procedure and service date (review queue, not a quality failure).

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

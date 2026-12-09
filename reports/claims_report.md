# Healthcare Data - claims pipeline report

Generated 2026-12-09 06:32 UTC. All data is synthetic - no real member, patient or plan information.

**10520 claims** in store. Billed $25,589,678, paid $14,414,581, denied 1410 overall.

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
| 2026-09 | 3236 | $7,737,823 | $5,935,495 | $4,471,435 | 13.3% |
| 2026-10 | 3408 | $7,959,496 | $6,059,461 | $4,309,296 | 14.1% |
| 2026-11 | 2748 | $7,091,964 | $5,442,160 | $3,987,918 | 13.3% |
| 2026-12 | 128 | $235,074 | $181,764 | $126,386 | 15.6% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.2% |
| 2025-12 | 44 | 0.4% |
| 2026-01 | 31 | 0.3% |
| 2026-02 | 32 | 0.3% |
| 2026-03 | 45 | 0.4% |
| 2026-04 | 48 | 0.5% |
| 2026-05 | 43 | 0.4% |
| 2026-06 | 46 | 0.4% |
| 2026-07 | 47 | 0.4% |
| 2026-08 | 646 | 6.1% |
| 2026-09 | 3236 | 30.8% |
| 2026-10 (largest) | 3408 | 32.4% |
| 2026-11 | 2748 | 26.1% |
| 2026-12 | 128 | 1.2% |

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
| 2026-09 | generated | 1638 | 51.3% | 12.7% |
| 2026-09 | regenerated | 1553 | 48.7% | 11.5% |
| 2026-10 | generated | 1803 | 53.4% | 14.4% |
| 2026-10 | regenerated | 1571 | 46.6% | 12.0% |
| 2026-11 | generated | 1707 | 62.5% | 14.0% |
| 2026-11 | regenerated | 1022 | 37.5% | 10.6% |
| 2026-12 | generated | 128 | 100.0% | 15.6% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1856 | $2,481 | $2,635,503 | 12.2% |
| J06.9 | Acute upper respiratory infection | 1835 | $2,388 | $2,445,110 | 14.4% |
| Z00.00 | General adult medical exam | 1378 | $3,052 | $2,426,728 | 13.7% |
| R51 | Headache | 1842 | $2,400 | $2,386,865 | 13.8% |
| M54.5 | Low back pain | 1847 | $2,146 | $2,296,060 | 13.1% |
| E11.9 | Type 2 diabetes without complications | 1762 | $2,279 | $2,224,315 | 13.3% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 222 | 12.2% | $10,295 |
| R51 | 93000 | 219 | 11.9% | $12,534 |
| R51 | 43239 | 210 | 16.2% | $244,431 |
| M54.5 | 85025 | 207 | 13.5% | $6,308 |
| J06.9 | 93000 | 205 | 12.7% | $12,000 |
| J06.9 | 99285 | 204 | 12.8% | $123,028 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 8078 | 76.8% | $19,422,655 | $12,739,704 |
| adjusted | 1031 | 9.8% | $2,609,084 | $1,674,877 |
| denied | 1411 | 13.4% | $3,557,940 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 431 | missing prior authorization | 26.7% |
| 2026-10 | 482 | missing prior authorization | 26.8% |
| 2026-11 | 366 | out-of-network provider | 24.9% |
| 2026-12 | 20 | duplicate claim | 25.0% |

## Denial reasons

- out-of-network provider (331)
- missing prior authorization (325)
- not medically necessary (319)
- timely filing exceeded (310)
- duplicate claim (126)

## Plan mix

- EPO: 2690
- HMO: 2676
- PPO: 2593
- HDHP: 2561

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2690 | 14.0% | 54.5% |
| HMO | 2676 | 13.6% | 55.9% |
| PPO | 2593 | 12.6% | 55.3% |
| HDHP | 2561 | 13.4% | 59.4% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2267 | 22.6% | 16.2% |
| HMO | 2311 | 22.6% | 15.5% |
| EPO | 2314 | 23.5% | 15.4% |
| HDHP | 2217 | 22.3% | 14.4% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $3,557,939.83 | 13.9% |
| Network discount | $5,005,073.35 | 19.6% |
| Member share | $2,612,084.12 | 10.2% |
| Plan paid | $14,414,581.04 | 56.3% |
| Total billed | $25,589,678.34 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2561 | $150.28 | $2,669.84 | $32,502.91 |
| HMO | 2676 | $149.14 | $2,629.61 | $32,381.22 |
| PPO | 2593 | $149.12 | $2,531.50 | $32,378.64 |
| EPO | 2690 | $145.44 | $2,527.63 | $31,232.68 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 10520 claims: chi2 = 2.436, df = 3, p = 0.487. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 10520 claims: chi2 = 11.933, df = 5, p = 0.0357. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1990 members with claims: mean 5.286, variance 5.467, variance-to-mean ratio 1.034. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61120-B09-000001 | 80053 | 119.59 | 78.21 | 1.53x |
| CLM-61120-B10-000020 | 80053 | 119.28 | 78.21 | 1.53x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 78.21 | 1.53x |
| CLM-61123-B06-000045 | 80053 | 119.45 | 78.21 | 1.53x |
| CLM-61123-B10-000003 | 80053 | 119.47 | 78.21 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 2690 | 14.0% | 964,338.45 | 15.8% |
| HMO | 2676 | 13.6% | 946,916.95 | 14.5% |
| PPO | 2593 | 12.6% | 926,728.45 | 14.8% |
| HDHP | 2561 | 13.4% | 719,955.98 | 10.7% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 635 | 45.0% | 1,832,411.68 |
| network / coverage | 331 | 23.5% | 805,724.67 |
| clinical review | 319 | 22.6% | 708,052.30 |
| billing error | 126 | 8.9% | 211,751.18 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 8078 | 8078 | 84.9% | 77.5% |
| adjusted | 1031 | 1031 | 84.7% | 78.0% |
| denied | 1411 | 1286 | 0.0% | 77.4% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 310 | $933,389 | 26.2% | $3,011 |
| missing prior authorization | 325 | $899,022 | 25.3% | $2,766 |
| out-of-network provider | 331 | $805,725 | 22.7% | $2,434 |
| not medically necessary | 319 | $708,052 | 19.9% | $2,220 |
| duplicate claim | 126 | $211,751 | 5.9% | $1,681 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 279 (298 later claims)
- Later claims denied as duplicate: 126
- Later claims still paid: 158 ($291,454 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 60 | 3.0% | $88,662 | 0.6% |
| 2 claims | 162 | 8.1% | $439,880 | 3.0% |
| 3 claims | 253 | 12.7% | $955,299 | 6.6% |
| 4+ claims | 1515 | 76.1% | $12,930,740 | 89.7% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3092 | 29.4% | $120,283 | 0.8% | 13.4% |
| $100-$999 | 4881 | 46.4% | $893,232 | 6.2% | 13.4% |
| $1,000-$9,999 | 1711 | 16.3% | $1,736,575 | 12.0% | 13.2% |
| $10,000+ | 836 | 8.0% | $11,664,491 | 80.9% | 14.0% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 10,520 | 10,520 | yes |
| claims: plan mix | 10,520 | 10,520 | yes |
| claims: plan performance | 10,520 | 10,520 | yes |
| claims: age bands | 10,520 | 10,520 | yes |
| claims: cost per member | 10,520 | 10,520 | yes |
| paid $: monthly view | 14,414,581.04 | 14,414,581.04 | yes |
| paid $: age bands | 14,414,606.97 | 14,414,581.04 | yes |
| denied claims: reasons | 1,411 | 1,411 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 5383 |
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
| HDHP | 469 | 2561 | 5.46 | $8,510 |
| HMO | 506 | 2676 | 5.29 | $7,194 |
| PPO | 502 | 2593 | 5.17 | $6,874 |
| EPO | 513 | 2690 | 5.24 | $6,496 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0150 | 8 | 5 | 62.5% |
| MBR-1168 | 6 | 4 | 66.7% |
| MBR-0093 | 7 | 4 | 57.1% |
| MBR-0296 | 8 | 4 | 50.0% |
| MBR-0827 | 8 | 4 | 50.0% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 719 | $17,841,330 | $13,777,748 | 77.2% |
| 99214 | 901 | $151,446 | $117,191 | 77.4% |
| 43239 | 960 | $1,988,931 | $1,539,593 | 77.4% |
| 99213 | 929 | $111,536 | $86,431 | 77.5% |
| 70450 | 906 | $596,027 | $461,922 | 77.5% |
| 93000 | 985 | $98,075 | $76,114 | 77.6% |

## Paid-amount concentration

Share of total paid (10520 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 106 | 17.7% |
| top 5% | 526 | 66.3% |
| top 10% | 1052 | 85.1% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 331 | 93000 (13%), 99285 (13%), 80053 (11%) |
| missing prior authorization | 325 | 85025 (12%), 70450 (12%), 43239 (11%) |
| not medically necessary | 319 | 43239 (14%), 85025 (11%), 93000 (11%) |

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
| 27447 | 836 | $24,841 | $11,664,491 | 14.0% |
| 43239 | 1117 | $2,063 | $1,299,058 | 14.1% |
| 99285 | 1097 | $1,055 | $669,561 | 13.0% |
| 70450 | 1035 | $654 | $391,611 | 12.5% |
| 99214 | 1044 | $168 | $99,638 | 13.7% |

## Member utilization

1768 of 1990 synthetic members have 3+ claims and account for 96.3% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-0297 | 14 | $4,998 |
| MBR-0187 | 13 | $40,104 |
| MBR-0220 | 13 | $26,164 |
| MBR-1200 | 13 | $20,128 |
| MBR-0407 | 13 | $3,540 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 376 | out-of-network provider | 92 |
| HDHP | 344 | missing prior authorization | 85 |
| HMO | 365 | timely filing exceeded | 87 |
| PPO | 326 | missing prior authorization | 78 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2690 | 14.0% | 12.7% to 15.3% | no |
| HMO | 2676 | 13.6% | 12.4% to 15.0% | no |
| PPO | 2593 | 12.6% | 11.3% to 13.9% | no |
| HDHP | 2561 | 13.4% | 12.2% to 14.8% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $239 | $1,415 | $1,207 | $1,630 | $1,454 | $1,590 |
| HDHP | $317 | $1,853 | $1,890 | $1,611 | $1,744 | $1,991 |
| HMO | $267 | $1,908 | $1,744 | $1,562 | $1,483 | $1,446 |
| PPO | $256 | $1,300 | $1,667 | $1,307 | $1,705 | $1,653 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.4%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1768). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 827 | 46.8% |
| 1 denial | 617 | 34.9% |
| 2+ denials | 324 | 18.3% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1845 | 226 | 12.2% | missing prior authorization |
| 18-29 | 1639 | 202 | 12.3% | out-of-network provider |
| 30-44 | 1725 | 224 | 13.0% | out-of-network provider |
| 45-59 | 1734 | 232 | 13.4% | out-of-network provider |
| 60-74 | 1792 | 248 | 13.8% | not medically necessary |
| 75+ | 1785 | 279 | 15.6% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +400.9% | +375.1% | +1.40 pp |
| 2026-10 | +5.3% | -3.6% | +0.82 pp |
| 2026-11 | -19.4% | -7.5% | -0.82 pp |

## Potential duplicate services

279 groups share a member, procedure and service date (review queue, not a quality failure).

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

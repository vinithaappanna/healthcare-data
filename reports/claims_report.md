# Healthcare Data - claims pipeline report

Generated 2026-12-09 16:33 UTC. All data is synthetic - no real member, patient or plan information.

**10640 claims** in store. Billed $25,999,049, paid $14,643,278, denied 1426 overall.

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
| 2026-09 | 3255 | $7,804,937 | $5,988,256 | $4,514,058 | 13.3% |
| 2026-10 | 3456 | $8,146,090 | $6,200,442 | $4,422,463 | 14.2% |
| 2026-11 | 2791 | $7,179,061 | $5,504,010 | $4,039,568 | 13.2% |
| 2026-12 | 138 | $303,640 | $233,473 | $147,643 | 15.9% |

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
| 2026-08 | 646 | 6.1% |
| 2026-09 | 3255 | 30.6% |
| 2026-10 (largest) | 3456 | 32.5% |
| 2026-11 | 2791 | 26.2% |
| 2026-12 | 138 | 1.3% |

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
| 2026-09 | generated | 1657 | 51.6% | 12.7% |
| 2026-09 | regenerated | 1553 | 48.4% | 11.5% |
| 2026-10 | generated | 1851 | 54.1% | 14.5% |
| 2026-10 | regenerated | 1571 | 45.9% | 12.0% |
| 2026-11 | generated | 1750 | 63.1% | 13.8% |
| 2026-11 | regenerated | 1022 | 36.9% | 10.6% |
| 2026-12 | generated | 138 | 100.0% | 15.9% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1881 | $2,501 | $2,698,305 | 12.3% |
| J06.9 | Acute upper respiratory infection | 1849 | $2,400 | $2,477,277 | 14.3% |
| Z00.00 | General adult medical exam | 1396 | $3,060 | $2,445,673 | 13.8% |
| R51 | Headache | 1860 | $2,412 | $2,426,353 | 13.8% |
| M54.5 | Low back pain | 1872 | $2,179 | $2,367,900 | 13.1% |
| E11.9 | Type 2 diabetes without complications | 1782 | $2,256 | $2,227,770 | 13.3% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 223 | 12.1% | $10,334 |
| R51 | 93000 | 222 | 11.7% | $12,739 |
| R51 | 43239 | 214 | 16.4% | $247,377 |
| M54.5 | 85025 | 209 | 13.4% | $6,388 |
| M54.5 | 43239 | 206 | 15.0% | $228,952 |
| J06.9 | 93000 | 205 | 12.7% | $12,000 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 8176 | 76.8% | $19,786,043 | $12,966,133 |
| adjusted | 1038 | 9.8% | $2,613,313 | $1,677,145 |
| denied | 1426 | 13.4% | $3,599,693 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 433 | missing prior authorization | 26.6% |
| 2026-10 | 491 | missing prior authorization | 26.9% |
| 2026-11 | 368 | out-of-network provider | 25.0% |
| 2026-12 | 22 | duplicate claim | 22.7% |

## Denial reasons

- out-of-network provider (335)
- missing prior authorization (328)
- not medically necessary (323)
- timely filing exceeded (312)
- duplicate claim (128)

## Plan mix

- EPO: 2721
- HMO: 2712
- PPO: 2625
- HDHP: 2582

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2721 | 14.0% | 54.6% |
| HMO | 2712 | 13.6% | 55.9% |
| PPO | 2625 | 12.5% | 55.3% |
| HDHP | 2582 | 13.5% | 59.2% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2297 | 22.6% | 16.2% |
| HMO | 2343 | 22.7% | 15.5% |
| EPO | 2341 | 23.5% | 15.3% |
| HDHP | 2233 | 22.3% | 14.5% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $3,599,692.87 | 13.9% |
| Network discount | $5,100,300.42 | 19.6% |
| Member share | $2,655,778.01 | 10.2% |
| Plan paid | $14,643,277.97 | 56.3% |
| Total billed | $25,999,049.27 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2582 | $150.68 | $2,678.27 | $32,478.34 |
| HMO | 2712 | $149.14 | $2,620.08 | $32,358.94 |
| PPO | 2625 | $148.95 | $2,537.11 | $32,317.49 |
| EPO | 2721 | $145.56 | $2,528.80 | $31,345.35 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 10640 claims: chi2 = 2.731, df = 3, p = 0.435. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 10640 claims: chi2 = 12.156, df = 5, p = 0.0327. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1991 members with claims: mean 5.344, variance 5.593, variance-to-mean ratio 1.047. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61125-B09-000034 | 80053 | 119.92 | 78.10 | 1.54x |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.37 | 1.53x |
| CLM-61120-B08-000041 | 80053 | 119.15 | 78.10 | 1.53x |
| CLM-61120-B09-000001 | 80053 | 119.59 | 78.10 | 1.53x |
| CLM-61120-B10-000020 | 80053 | 119.28 | 78.10 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 2721 | 14.0% | 971,066.82 | 15.6% |
| HMO | 2712 | 13.6% | 949,117.55 | 14.5% |
| PPO | 2625 | 12.5% | 927,679.64 | 14.6% |
| HDHP | 2582 | 13.5% | 751,828.86 | 10.9% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 640 | 44.9% | 1,837,206.83 |
| network / coverage | 335 | 23.5% | 808,595.60 |
| clinical review | 323 | 22.7% | 741,255.68 |
| billing error | 128 | 9.0% | 212,634.76 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 8176 | 8176 | 84.9% | 77.5% |
| adjusted | 1038 | 1038 | 84.6% | 78.0% |
| denied | 1426 | 1299 | 0.0% | 77.4% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 312 | $936,458 | 26.0% | $3,001 |
| missing prior authorization | 328 | $900,749 | 25.0% | $2,746 |
| out-of-network provider | 335 | $808,596 | 22.5% | $2,414 |
| not medically necessary | 323 | $741,256 | 20.6% | $2,295 |
| duplicate claim | 128 | $212,635 | 5.9% | $1,661 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 282 (302 later claims)
- Later claims denied as duplicate: 128
- Later claims still paid: 160 ($291,603 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 58 | 2.9% | $86,662 | 0.6% |
| 2 claims | 156 | 7.8% | $419,029 | 2.9% |
| 3 claims | 251 | 12.6% | $973,879 | 6.7% |
| 4+ claims | 1526 | 76.6% | $13,163,708 | 89.9% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3118 | 29.3% | $121,231 | 0.8% | 13.3% |
| $100-$999 | 4943 | 46.5% | $904,016 | 6.2% | 13.4% |
| $1,000-$9,999 | 1730 | 16.3% | $1,751,179 | 12.0% | 13.3% |
| $10,000+ | 849 | 8.0% | $11,866,852 | 81.0% | 13.9% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 10,640 | 10,640 | yes |
| claims: plan mix | 10,640 | 10,640 | yes |
| claims: plan performance | 10,640 | 10,640 | yes |
| claims: age bands | 10,640 | 10,640 | yes |
| claims: cost per member | 10,640 | 10,640 | yes |
| paid $: monthly view | 14,643,277.97 | 14,643,277.97 | yes |
| paid $: age bands | 14,643,256.53 | 14,643,277.97 | yes |
| denied claims: reasons | 1,426 | 1,426 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 5503 |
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
| HDHP | 469 | 2582 | 5.51 | $8,662 |
| HMO | 506 | 2712 | 5.36 | $7,233 |
| PPO | 503 | 2625 | 5.22 | $6,995 |
| EPO | 513 | 2721 | 5.30 | $6,632 |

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
| 27447 | 731 | $18,166,360 | $14,018,537 | 77.2% |
| 99214 | 914 | $153,470 | $118,625 | 77.3% |
| 43239 | 968 | $2,004,017 | $1,550,718 | 77.4% |
| 70450 | 919 | $604,749 | $468,384 | 77.5% |
| 99213 | 939 | $112,745 | $87,354 | 77.5% |
| 93000 | 996 | $99,324 | $77,005 | 77.5% |

## Paid-amount concentration

Share of total paid (10640 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 107 | 17.6% |
| top 5% | 532 | 66.2% |
| top 10% | 1064 | 85.1% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 335 | 93000 (13%), 99285 (13%), 80053 (11%) |
| missing prior authorization | 328 | 70450 (12%), 85025 (12%), 43239 (11%) |
| not medically necessary | 323 | 43239 (14%), 99285 (11%), 85025 (11%) |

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
| 27447 | 849 | $24,879 | $11,866,852 | 13.9% |
| 43239 | 1128 | $2,062 | $1,308,588 | 14.2% |
| 99285 | 1111 | $1,055 | $676,831 | 13.1% |
| 70450 | 1051 | $654 | $397,088 | 12.6% |
| 99214 | 1059 | $168 | $100,823 | 13.7% |

## Member utilization

1777 of 1991 synthetic members have 3+ claims and account for 96.5% of paid dollars.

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
| EPO | 380 | out-of-network provider | 93 |
| HDHP | 349 | missing prior authorization | 86 |
| HMO | 369 | not medically necessary | 87 |
| PPO | 328 | missing prior authorization | 78 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2721 | 14.0% | 12.7% to 15.3% | no |
| HMO | 2712 | 13.6% | 12.4% to 14.9% | no |
| PPO | 2625 | 12.5% | 11.3% to 13.8% | no |
| HDHP | 2582 | 13.5% | 12.2% to 14.9% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $239 | $1,444 | $1,289 | $1,619 | $1,445 | $1,562 |
| HDHP | $318 | $1,880 | $1,875 | $1,639 | $1,729 | $2,052 |
| HMO | $265 | $1,885 | $1,730 | $1,543 | $1,488 | $1,439 |
| PPO | $255 | $1,319 | $1,690 | $1,293 | $1,713 | $1,676 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.4%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1777). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 825 | 46.4% |
| 1 denial | 624 | 35.1% |
| 2+ denials | 328 | 18.5% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1863 | 227 | 12.2% | missing prior authorization |
| 18-29 | 1657 | 204 | 12.3% | out-of-network provider |
| 30-44 | 1745 | 226 | 13.0% | out-of-network provider |
| 45-59 | 1755 | 238 | 13.6% | out-of-network provider |
| 60-74 | 1813 | 249 | 13.7% | not medically necessary |
| 75+ | 1807 | 282 | 15.6% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +403.9% | +379.6% | +1.38 pp |
| 2026-10 | +6.2% | -2.0% | +0.91 pp |
| 2026-11 | -19.2% | -8.7% | -1.02 pp |

## Potential duplicate services

282 groups share a member, procedure and service date (review queue, not a quality failure).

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

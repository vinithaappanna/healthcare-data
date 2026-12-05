# Healthcare Data - claims pipeline report

Generated 2026-12-05 12:19 UTC. All data is synthetic - no real member, patient or plan information.

**9440 claims** in store. Billed $22,840,267, paid $12,902,624, denied 1263 overall.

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
| 2026-09 | 2994 | $7,042,012 | $5,399,193 | $4,097,682 | 13.3% |
| 2026-10 | 3032 | $7,111,362 | $5,404,985 | $3,864,526 | 14.3% |
| 2026-11 | 2372 | $6,066,530 | $4,660,257 | $3,397,414 | 13.1% |
| 2026-12 | 42 | $55,041 | $46,180 | $23,456 | 23.8% |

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
| 2026-05 | 43 | 0.5% |
| 2026-06 | 46 | 0.5% |
| 2026-07 | 47 | 0.5% |
| 2026-08 | 646 | 6.8% |
| 2026-09 | 2994 | 31.7% |
| 2026-10 (largest) | 3032 | 32.1% |
| 2026-11 | 2372 | 25.1% |
| 2026-12 | 42 | 0.4% |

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
| 2026-09 | generated | 1396 | 47.3% | 12.5% |
| 2026-09 | regenerated | 1553 | 52.7% | 11.5% |
| 2026-10 | generated | 1427 | 47.6% | 14.9% |
| 2026-10 | regenerated | 1571 | 52.4% | 12.0% |
| 2026-11 | generated | 1331 | 56.6% | 13.8% |
| 2026-11 | regenerated | 1022 | 43.4% | 10.6% |
| 2026-12 | generated | 42 | 100.0% | 23.8% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1641 | $2,506 | $2,353,595 | 12.4% |
| R51 | Headache | 1659 | $2,420 | $2,177,126 | 14.0% |
| J06.9 | Acute upper respiratory infection | 1659 | $2,341 | $2,166,877 | 14.2% |
| Z00.00 | General adult medical exam | 1238 | $3,032 | $2,154,183 | 13.9% |
| M54.5 | Low back pain | 1662 | $2,150 | $2,076,756 | 12.9% |
| E11.9 | Type 2 diabetes without complications | 1581 | $2,215 | $1,974,087 | 13.0% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 201 | 12.9% | $11,582 |
| R51 | 93000 | 198 | 11.1% | $11,349 |
| R51 | 80053 | 197 | 12.2% | $9,170 |
| M54.5 | 85025 | 191 | 14.1% | $5,794 |
| J06.9 | 99285 | 185 | 13.0% | $109,543 |
| R51 | 43239 | 185 | 17.3% | $211,999 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 7254 | 76.8% | $17,296,589 | $11,340,222 |
| adjusted | 922 | 9.8% | $2,412,371 | $1,562,401 |
| denied | 1264 | 13.4% | $3,131,307 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 397 | missing prior authorization | 26.7% |
| 2026-10 | 434 | missing prior authorization | 27.2% |
| 2026-11 | 311 | out-of-network provider | 24.8% |
| 2026-12 | 10 | timely filing exceeded | 30.0% |

## Denial reasons

- missing prior authorization (298)
- out-of-network provider (294)
- not medically necessary (292)
- timely filing exceeded (277)
- duplicate claim (103)

## Plan mix

- EPO: 2408
- HMO: 2374
- PPO: 2332
- HDHP: 2326

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2408 | 13.7% | 54.5% |
| HMO | 2374 | 13.7% | 56.2% |
| PPO | 2332 | 12.8% | 55.0% |
| HDHP | 2326 | 13.4% | 59.8% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2033 | 22.7% | 16.3% |
| EPO | 2079 | 23.6% | 15.4% |
| HMO | 2050 | 22.7% | 15.2% |
| HDHP | 2014 | 22.1% | 14.4% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $3,131,306.63 | 13.7% |
| Network discount | $4,477,831.32 | 19.6% |
| Member share | $2,328,505.34 | 10.2% |
| Plan paid | $12,902,623.73 | 56.5% |
| Total billed | $22,840,267.02 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2326 | $149.80 | $2,682.16 | $32,653.53 |
| PPO | 2332 | $149.44 | $2,545.36 | $32,562.09 |
| HMO | 2374 | $148.32 | $2,574.18 | $31,994.99 |
| EPO | 2408 | $144.88 | $2,501.53 | $31,233.92 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 9440 claims: chi2 = 0.941, df = 3, p = 0.8154. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 9440 claims: chi2 = 9.52, df = 5, p = 0.09. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1981 members with claims: mean 4.765, variance 4.775, variance-to-mean ratio 1.002. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61125-B09-000034 | 80053 | 119.92 | 78.04 | 1.54x |
| CLM-00007-000110 | 80053 | 119.06 | 78.04 | 1.53x |
| CLM-61120-B08-000041 | 80053 | 119.15 | 78.04 | 1.53x |
| CLM-61120-B09-000001 | 80053 | 119.59 | 78.04 | 1.53x |
| CLM-61120-B10-000020 | 80053 | 119.28 | 78.04 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 2408 | 13.7% | 864,980.60 | 15.7% |
| PPO | 2332 | 12.8% | 857,263.90 | 15.0% |
| HMO | 2374 | 13.7% | 768,273.96 | 14.2% |
| HDHP | 2326 | 13.4% | 640,788.17 | 10.3% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 575 | 45.5% | 1,545,356.34 |
| network / coverage | 294 | 23.3% | 754,185.34 |
| clinical review | 292 | 23.1% | 649,229.00 |
| billing error | 103 | 8.2% | 182,535.95 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 7254 | 7254 | 84.9% | 77.4% |
| adjusted | 922 | 922 | 84.5% | 78.1% |
| denied | 1264 | 1162 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 277 | $785,662 | 25.1% | $2,836 |
| missing prior authorization | 298 | $759,694 | 24.3% | $2,549 |
| out-of-network provider | 294 | $754,185 | 24.1% | $2,565 |
| not medically necessary | 292 | $649,229 | 20.7% | $2,223 |
| duplicate claim | 103 | $182,536 | 5.8% | $1,772 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 240 (253 later claims)
- Later claims denied as duplicate: 103
- Later claims still paid: 138 ($249,835 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 95 | 4.8% | $94,680 | 0.7% |
| 2 claims | 210 | 10.6% | $516,146 | 4.0% |
| 3 claims | 297 | 15.0% | $1,194,645 | 9.3% |
| 4+ claims | 1379 | 69.6% | $11,097,152 | 86.0% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2786 | 29.5% | $108,513 | 0.8% | 13.1% |
| $100-$999 | 4383 | 46.4% | $799,421 | 6.2% | 13.5% |
| $1,000-$9,999 | 1525 | 16.2% | $1,541,567 | 11.9% | 13.4% |
| $10,000+ | 746 | 7.9% | $10,453,123 | 81.0% | 13.8% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 9,440 | 9,440 | yes |
| claims: plan mix | 9,440 | 9,440 | yes |
| claims: plan performance | 9,440 | 9,440 | yes |
| claims: age bands | 9,440 | 9,440 | yes |
| claims: cost per member | 9,440 | 9,440 | yes |
| paid $: monthly view | 12,902,623.73 | 12,902,623.73 | yes |
| paid $: age bands | 12,902,622.95 | 12,902,623.73 | yes |
| denied claims: reasons | 1,264 | 1,264 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 4303 |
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
| HDHP | 468 | 2326 | 4.97 | $7,939 |
| PPO | 502 | 2332 | 4.65 | $6,262 |
| HMO | 505 | 2374 | 4.70 | $6,026 |
| EPO | 506 | 2408 | 4.76 | $5,930 |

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
| 27447 | 643 | $15,971,222 | $12,336,753 | 77.2% |
| 99214 | 825 | $138,639 | $107,095 | 77.2% |
| 43239 | 853 | $1,767,024 | $1,366,284 | 77.3% |
| 99213 | 831 | $99,792 | $77,183 | 77.3% |
| 93000 | 897 | $88,977 | $68,926 | 77.5% |
| 99285 | 854 | $907,565 | $703,158 | 77.5% |

## Paid-amount concentration

Share of total paid (9440 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 95 | 17.8% |
| top 5% | 472 | 66.6% |
| top 10% | 944 | 85.2% |

Gini coefficient of paid per claim: **0.873** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 298 | 70450 (12%), 85025 (12%), 97110 (12%) |
| out-of-network provider | 294 | 93000 (13%), 99285 (13%), 80053 (12%) |
| not medically necessary | 292 | 43239 (14%), 99285 (12%), 93000 (11%) |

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
| 27447 | 746 | $24,848 | $10,453,123 | 13.8% |
| 43239 | 992 | $2,062 | $1,153,215 | 14.0% |
| 99285 | 984 | $1,056 | $596,320 | 13.2% |
| 70450 | 922 | $654 | $348,969 | 12.8% |
| 99214 | 952 | $168 | $91,103 | 13.3% |

## Member utilization

1676 of 1981 synthetic members have 3+ claims and account for 95.3% of paid dollars.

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
| EPO | 329 | not medically necessary | 81 |
| HDHP | 312 | missing prior authorization | 79 |
| HMO | 324 | not medically necessary | 80 |
| PPO | 299 | missing prior authorization | 73 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2408 | 13.7% | 12.3% to 15.1% | no |
| HMO | 2374 | 13.7% | 12.3% to 15.1% | no |
| PPO | 2332 | 12.8% | 11.5% to 14.2% | no |
| HDHP | 2326 | 13.4% | 12.1% to 14.9% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $234 | $1,324 | $1,172 | $1,644 | $1,546 | $1,648 |
| HDHP | $324 | $1,952 | $1,855 | $1,549 | $1,859 | $2,104 |
| HMO | $274 | $1,743 | $1,490 | $1,583 | $1,495 | $1,340 |
| PPO | $247 | $1,374 | $1,660 | $1,404 | $1,645 | $1,647 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.4%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1676). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 830 | 49.5% |
| 1 denial | 571 | 34.1% |
| 2+ denials | 275 | 16.4% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1651 | 198 | 12.0% | missing prior authorization |
| 18-29 | 1448 | 181 | 12.5% | out-of-network provider |
| 30-44 | 1561 | 208 | 13.3% | missing prior authorization |
| 45-59 | 1551 | 207 | 13.4% | out-of-network provider |
| 60-74 | 1632 | 224 | 13.7% | not medically necessary |
| 75+ | 1597 | 246 | 15.4% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +363.5% | +335.4% | +1.34 pp |
| 2026-10 | +1.3% | -5.7% | +1.05 pp |
| 2026-11 | -21.8% | -12.1% | -1.20 pp |

## Potential duplicate services

240 groups share a member, procedure and service date (review queue, not a quality failure).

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

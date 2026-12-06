# Healthcare Data - claims pipeline report

Generated 2026-12-06 23:24 UTC. All data is synthetic - no real member, patient or plan information.

**9860 claims** in store. Billed $23,678,028, paid $13,411,340, denied 1320 overall.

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
| 2026-09 | 3084 | $7,347,284 | $5,630,976 | $4,289,430 | 13.2% |
| 2026-10 | 3182 | $7,285,145 | $5,535,106 | $3,972,005 | 14.2% |
| 2026-11 | 2521 | $6,383,009 | $4,915,134 | $3,585,447 | 13.3% |
| 2026-12 | 73 | $97,268 | $76,577 | $44,913 | 19.2% |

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
| 2026-09 | 3084 | 31.3% |
| 2026-10 (largest) | 3182 | 32.3% |
| 2026-11 | 2521 | 25.6% |
| 2026-12 | 73 | 0.7% |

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
| 2026-09 | generated | 1486 | 48.9% | 12.4% |
| 2026-09 | regenerated | 1553 | 51.1% | 11.5% |
| 2026-10 | generated | 1577 | 50.1% | 14.6% |
| 2026-10 | regenerated | 1571 | 49.9% | 12.0% |
| 2026-11 | generated | 1480 | 59.2% | 14.1% |
| 2026-11 | regenerated | 1022 | 40.8% | 10.6% |
| 2026-12 | generated | 73 | 100.0% | 19.2% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1722 | $2,468 | $2,437,393 | 12.1% |
| J06.9 | Acute upper respiratory infection | 1733 | $2,377 | $2,307,516 | 14.4% |
| R51 | Headache | 1738 | $2,367 | $2,237,797 | 14.0% |
| Z00.00 | General adult medical exam | 1283 | $2,961 | $2,187,725 | 13.6% |
| M54.5 | Low back pain | 1733 | $2,140 | $2,155,564 | 13.2% |
| E11.9 | Type 2 diabetes without complications | 1651 | $2,234 | $2,085,346 | 13.2% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 211 | 11.8% | $9,740 |
| R51 | 93000 | 207 | 11.6% | $11,912 |
| J06.9 | 93000 | 203 | 12.8% | $11,786 |
| M54.5 | 85025 | 199 | 14.1% | $6,052 |
| J06.9 | 99285 | 195 | 12.3% | $117,334 |
| R51 | 43239 | 194 | 17.0% | $224,779 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 7571 | 76.8% | $18,016,075 | $11,806,129 |
| adjusted | 968 | 9.8% | $2,486,114 | $1,605,211 |
| denied | 1321 | 13.4% | $3,175,838 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 407 | missing prior authorization | 27.0% |
| 2026-10 | 452 | missing prior authorization | 27.0% |
| 2026-11 | 336 | timely filing exceeded | 25.0% |
| 2026-12 | 14 | duplicate claim | 21.4% |

## Denial reasons

- missing prior authorization (309)
- out-of-network provider (304)
- not medically necessary (302)
- timely filing exceeded (291)
- duplicate claim (115)

## Plan mix

- EPO: 2519
- HMO: 2491
- PPO: 2439
- HDHP: 2411

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2519 | 13.8% | 54.7% |
| HMO | 2491 | 13.7% | 56.7% |
| PPO | 2439 | 12.7% | 55.1% |
| HDHP | 2411 | 13.4% | 59.8% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2130 | 22.8% | 16.4% |
| EPO | 2172 | 23.6% | 15.4% |
| HMO | 2149 | 22.4% | 15.3% |
| HDHP | 2088 | 22.2% | 14.5% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $3,175,838.19 | 13.4% |
| Network discount | $4,658,668.81 | 19.7% |
| Member share | $2,432,180.21 | 10.3% |
| Plan paid | $13,411,340.49 | 56.6% |
| Total billed | $23,678,027.70 | 100.0% |

Unreconciled difference: $-0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2411 | $150.20 | $2,643.77 | $32,645.49 |
| PPO | 2439 | $149.25 | $2,539.29 | $32,295.85 |
| HMO | 2491 | $148.52 | $2,580.08 | $32,006.02 |
| EPO | 2519 | $144.93 | $2,489.99 | $31,221.67 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 9860 claims: chi2 = 1.662, df = 3, p = 0.6455. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 9860 claims: chi2 = 11.042, df = 5, p = 0.0506. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1984 members with claims: mean 4.97, variance 5.091, variance-to-mean ratio 1.024. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61120-B09-000001 | 80053 | 119.59 | 77.28 | 1.55x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 77.28 | 1.55x |
| CLM-61123-B06-000045 | 80053 | 119.45 | 77.28 | 1.55x |
| CLM-61123-B10-000003 | 80053 | 119.47 | 77.28 | 1.55x |
| CLM-61125-B09-000034 | 80053 | 119.92 | 77.28 | 1.55x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 2519 | 13.8% | 870,829.55 | 15.3% |
| PPO | 2439 | 12.7% | 863,674.91 | 14.7% |
| HMO | 2491 | 13.7% | 792,897.58 | 13.7% |
| HDHP | 2411 | 13.4% | 648,436.15 | 10.3% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 600 | 45.4% | 1,578,978.53 |
| network / coverage | 304 | 23.0% | 755,936.04 |
| clinical review | 302 | 22.9% | 654,051.62 |
| billing error | 115 | 8.7% | 186,872.00 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 7571 | 7571 | 84.9% | 77.5% |
| adjusted | 968 | 968 | 84.6% | 78.0% |
| denied | 1321 | 1207 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 291 | $813,841 | 25.6% | $2,797 |
| missing prior authorization | 309 | $765,137 | 24.1% | $2,476 |
| out-of-network provider | 304 | $755,936 | 23.8% | $2,487 |
| not medically necessary | 302 | $654,052 | 20.6% | $2,166 |
| duplicate claim | 115 | $186,872 | 5.9% | $1,625 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 257 (273 later claims)
- Later claims denied as duplicate: 115
- Later claims still paid: 146 ($251,553 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 77 | 3.9% | $92,175 | 0.7% |
| 2 claims | 201 | 10.1% | $543,587 | 4.0% |
| 3 claims | 276 | 13.9% | $1,010,781 | 7.5% |
| 4+ claims | 1430 | 72.1% | $11,764,797 | 87.7% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2911 | 29.5% | $113,132 | 0.8% | 13.2% |
| $100-$999 | 4580 | 46.5% | $835,828 | 6.2% | 13.6% |
| $1,000-$9,999 | 1598 | 16.2% | $1,622,661 | 12.1% | 13.1% |
| $10,000+ | 771 | 7.8% | $10,839,720 | 80.8% | 13.5% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 9,860 | 9,860 | yes |
| claims: plan mix | 9,860 | 9,860 | yes |
| claims: plan performance | 9,860 | 9,860 | yes |
| claims: age bands | 9,860 | 9,860 | yes |
| claims: cost per member | 9,860 | 9,860 | yes |
| paid $: monthly view | 13,411,340.49 | 13,411,340.49 | yes |
| paid $: age bands | 13,411,337.54 | 13,411,340.49 | yes |
| denied claims: reasons | 1,321 | 1,321 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 4723 |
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
| HDHP | 468 | 2411 | 5.15 | $8,071 |
| HMO | 505 | 2491 | 4.93 | $6,502 |
| PPO | 502 | 2439 | 4.86 | $6,467 |
| EPO | 509 | 2519 | 4.95 | $6,098 |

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
| 27447 | 667 | $16,580,763 | $12,804,817 | 77.2% |
| 99214 | 853 | $143,319 | $110,796 | 77.3% |
| 43239 | 894 | $1,853,615 | $1,433,833 | 77.3% |
| 99213 | 868 | $104,348 | $80,800 | 77.4% |
| 70450 | 849 | $558,961 | $433,278 | 77.5% |
| 93000 | 935 | $92,992 | $72,158 | 77.6% |

## Paid-amount concentration

Share of total paid (9860 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 99 | 17.8% |
| top 5% | 493 | 66.8% |
| top 10% | 986 | 85.1% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 309 | 85025 (13%), 70450 (12%), 97110 (11%) |
| out-of-network provider | 304 | 93000 (13%), 99285 (12%), 80053 (12%) |
| not medically necessary | 302 | 43239 (14%), 85025 (11%), 93000 (11%) |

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
| 27447 | 771 | $24,861 | $10,839,720 | 13.5% |
| 43239 | 1038 | $2,064 | $1,209,818 | 13.9% |
| 99285 | 1028 | $1,058 | $628,854 | 12.9% |
| 70450 | 974 | $654 | $367,271 | 12.8% |
| 99214 | 987 | $168 | $94,198 | 13.6% |

## Member utilization

1706 of 1984 synthetic members have 3+ claims and account for 95.3% of paid dollars.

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
| EPO | 347 | not medically necessary | 84 |
| HDHP | 323 | missing prior authorization | 81 |
| HMO | 342 | not medically necessary | 83 |
| PPO | 309 | missing prior authorization | 75 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2519 | 13.8% | 12.5% to 15.2% | no |
| HMO | 2491 | 13.7% | 12.4% to 15.1% | no |
| PPO | 2439 | 12.7% | 11.4% to 14.1% | no |
| HDHP | 2411 | 13.4% | 12.1% to 14.8% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $234 | $1,375 | $1,175 | $1,615 | $1,496 | $1,605 |
| HDHP | $318 | $1,906 | $1,826 | $1,493 | $1,804 | $2,102 |
| HMO | $272 | $1,800 | $1,601 | $1,560 | $1,485 | $1,431 |
| PPO | $258 | $1,361 | $1,622 | $1,374 | $1,644 | $1,631 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.4%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1706). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 828 | 48.5% |
| 1 denial | 583 | 34.2% |
| 2+ denials | 295 | 17.3% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1729 | 208 | 12.0% | missing prior authorization |
| 18-29 | 1538 | 191 | 12.4% | out-of-network provider |
| 30-44 | 1619 | 213 | 13.2% | out-of-network provider |
| 45-59 | 1613 | 214 | 13.3% | out-of-network provider |
| 60-74 | 1698 | 237 | 14.0% | not medically necessary |
| 75+ | 1663 | 258 | 15.5% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +377.4% | +355.8% | +1.28 pp |
| 2026-10 | +3.2% | -7.4% | +1.00 pp |
| 2026-11 | -20.8% | -9.7% | -0.87 pp |

## Potential duplicate services

257 groups share a member, procedure and service date (review queue, not a quality failure).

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

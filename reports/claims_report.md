# Healthcare Data - claims pipeline report

Generated 2026-12-09 11:33 UTC. All data is synthetic - no real member, patient or plan information.

**10580 claims** in store. Billed $25,694,849, paid $14,472,628, denied 1419 overall.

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
| 2026-09 | 3245 | $7,741,789 | $5,937,601 | $4,473,122 | 13.3% |
| 2026-10 | 3432 | $8,022,789 | $6,110,643 | $4,345,994 | 14.2% |
| 2026-11 | 2770 | $7,124,794 | $5,464,758 | $4,004,878 | 13.2% |
| 2026-12 | 133 | $240,156 | $184,980 | $129,088 | 15.8% |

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
| 2026-09 | 3245 | 30.7% |
| 2026-10 (largest) | 3432 | 32.4% |
| 2026-11 | 2770 | 26.2% |
| 2026-12 | 133 | 1.3% |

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
| 2026-09 | generated | 1647 | 51.5% | 12.7% |
| 2026-09 | regenerated | 1553 | 48.5% | 11.5% |
| 2026-10 | generated | 1827 | 53.8% | 14.6% |
| 2026-10 | regenerated | 1571 | 46.2% | 12.0% |
| 2026-11 | generated | 1729 | 62.8% | 13.9% |
| 2026-11 | regenerated | 1022 | 37.1% | 10.6% |
| 2026-12 | generated | 133 | 100.0% | 15.8% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1866 | $2,470 | $2,637,532 | 12.3% |
| J06.9 | Acute upper respiratory infection | 1844 | $2,391 | $2,458,643 | 14.3% |
| Z00.00 | General adult medical exam | 1388 | $3,032 | $2,428,523 | 13.7% |
| R51 | Headache | 1851 | $2,411 | $2,410,797 | 13.9% |
| M54.5 | Low back pain | 1859 | $2,145 | $2,310,327 | 13.1% |
| E11.9 | Type 2 diabetes without complications | 1772 | $2,268 | $2,226,806 | 13.3% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 223 | 12.1% | $10,334 |
| R51 | 93000 | 221 | 11.8% | $12,654 |
| R51 | 43239 | 212 | 16.5% | $245,402 |
| M54.5 | 85025 | 209 | 13.4% | $6,388 |
| J06.9 | 93000 | 205 | 12.7% | $12,000 |
| J06.9 | 99285 | 205 | 12.7% | $123,812 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 8125 | 76.8% | $19,516,066 | $12,795,630 |
| adjusted | 1035 | 9.8% | $2,613,073 | $1,676,998 |
| denied | 1420 | 13.4% | $3,565,710 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 432 | missing prior authorization | 26.6% |
| 2026-10 | 488 | missing prior authorization | 27.1% |
| 2026-11 | 367 | out-of-network provider | 24.8% |
| 2026-12 | 21 | duplicate claim | 23.8% |

## Denial reasons

- out-of-network provider (332)
- missing prior authorization (328)
- not medically necessary (322)
- timely filing exceeded (311)
- duplicate claim (127)

## Plan mix

- EPO: 2711
- HMO: 2692
- PPO: 2609
- HDHP: 2568

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2711 | 14.0% | 54.5% |
| HMO | 2692 | 13.6% | 55.9% |
| PPO | 2609 | 12.6% | 55.3% |
| HDHP | 2568 | 13.5% | 59.4% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2281 | 22.6% | 16.2% |
| HMO | 2325 | 22.6% | 15.5% |
| EPO | 2332 | 23.5% | 15.4% |
| HDHP | 2222 | 22.3% | 14.4% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $3,565,710.48 | 13.9% |
| Network discount | $5,029,014.45 | 19.6% |
| Member share | $2,627,496.21 | 10.2% |
| Plan paid | $14,472,627.95 | 56.3% |
| Total billed | $25,694,849.09 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2568 | $150.31 | $2,670.54 | $32,494.72 |
| HMO | 2692 | $149.22 | $2,623.68 | $32,380.71 |
| PPO | 2609 | $148.95 | $2,522.03 | $32,342.22 |
| EPO | 2711 | $145.32 | $2,527.55 | $31,233.88 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 10580 claims: chi2 = 2.458, df = 3, p = 0.4829. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 10580 claims: chi2 = 12.026, df = 5, p = 0.0344. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1991 members with claims: mean 5.314, variance 5.511, variance-to-mean ratio 1.037. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.38 | 1.53x |
| CLM-61120-B09-000001 | 80053 | 119.59 | 78.19 | 1.53x |
| CLM-61120-B10-000020 | 80053 | 119.28 | 78.19 | 1.53x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 78.19 | 1.53x |
| CLM-61123-B06-000045 | 80053 | 119.45 | 78.19 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 2711 | 14.0% | 968,179.93 | 15.7% |
| HMO | 2692 | 13.6% | 948,900.95 | 14.5% |
| PPO | 2609 | 12.6% | 927,679.64 | 14.8% |
| HDHP | 2568 | 13.5% | 720,949.96 | 10.7% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 639 | 45.0% | 1,834,319.94 |
| network / coverage | 332 | 23.4% | 807,843.59 |
| clinical review | 322 | 22.7% | 711,026.63 |
| billing error | 127 | 8.9% | 212,520.32 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 8125 | 8125 | 84.9% | 77.5% |
| adjusted | 1035 | 1035 | 84.7% | 78.0% |
| denied | 1420 | 1294 | 0.0% | 77.4% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 311 | $933,571 | 26.2% | $3,002 |
| missing prior authorization | 328 | $900,749 | 25.3% | $2,746 |
| out-of-network provider | 332 | $807,844 | 22.7% | $2,433 |
| not medically necessary | 322 | $711,027 | 19.9% | $2,208 |
| duplicate claim | 127 | $212,520 | 6.0% | $1,673 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 280 (299 later claims)
- Later claims denied as duplicate: 127
- Later claims still paid: 158 ($291,454 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 60 | 3.0% | $87,028 | 0.6% |
| 2 claims | 159 | 8.0% | $417,870 | 2.9% |
| 3 claims | 252 | 12.7% | $976,142 | 6.7% |
| 4+ claims | 1520 | 76.3% | $12,991,588 | 89.8% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3108 | 29.4% | $120,881 | 0.8% | 13.3% |
| $100-$999 | 4913 | 46.4% | $898,729 | 6.2% | 13.4% |
| $1,000-$9,999 | 1720 | 16.3% | $1,742,807 | 12.0% | 13.3% |
| $10,000+ | 839 | 7.9% | $11,710,210 | 80.9% | 14.0% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 10,580 | 10,580 | yes |
| claims: plan mix | 10,580 | 10,580 | yes |
| claims: plan performance | 10,580 | 10,580 | yes |
| claims: age bands | 10,580 | 10,580 | yes |
| claims: cost per member | 10,580 | 10,580 | yes |
| paid $: monthly view | 14,472,627.95 | 14,472,627.95 | yes |
| paid $: age bands | 14,472,618.67 | 14,472,627.95 | yes |
| denied claims: reasons | 1,420 | 1,420 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 5443 |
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
| HDHP | 469 | 2568 | 5.48 | $8,538 |
| HMO | 506 | 2692 | 5.32 | $7,200 |
| PPO | 503 | 2609 | 5.19 | $6,890 |
| EPO | 513 | 2711 | 5.28 | $6,548 |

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
| 27447 | 722 | $17,917,947 | $13,836,179 | 77.2% |
| 99214 | 907 | $152,377 | $117,833 | 77.3% |
| 43239 | 964 | $1,996,545 | $1,545,060 | 77.4% |
| 70450 | 912 | $600,120 | $464,790 | 77.5% |
| 99213 | 936 | $112,393 | $87,085 | 77.5% |
| 93000 | 989 | $98,435 | $76,397 | 77.6% |

## Paid-amount concentration

Share of total paid (10580 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 106 | 17.6% |
| top 5% | 529 | 66.4% |
| top 10% | 1058 | 85.1% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 332 | 93000 (13%), 99285 (13%), 80053 (11%) |
| missing prior authorization | 328 | 70450 (12%), 85025 (12%), 43239 (11%) |
| not medically necessary | 322 | 43239 (14%), 99285 (11%), 85025 (11%) |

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
| 27447 | 839 | $24,843 | $11,710,210 | 14.0% |
| 43239 | 1123 | $2,062 | $1,303,734 | 14.2% |
| 99285 | 1105 | $1,055 | $672,795 | 13.1% |
| 70450 | 1043 | $654 | $393,890 | 12.6% |
| 99214 | 1052 | $168 | $100,176 | 13.8% |

## Member utilization

1772 of 1991 synthetic members have 3+ claims and account for 96.5% of paid dollars.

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
| EPO | 379 | out-of-network provider | 93 |
| HDHP | 346 | missing prior authorization | 86 |
| HMO | 367 | not medically necessary | 87 |
| PPO | 328 | missing prior authorization | 78 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2711 | 14.0% | 12.7% to 15.3% | no |
| HMO | 2692 | 13.6% | 12.4% to 15.0% | no |
| PPO | 2609 | 12.6% | 11.3% to 13.9% | no |
| HDHP | 2568 | 13.5% | 12.2% to 14.8% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $239 | $1,409 | $1,247 | $1,620 | $1,451 | $1,566 |
| HDHP | $317 | $1,848 | $1,880 | $1,604 | $1,744 | $2,015 |
| HMO | $267 | $1,899 | $1,734 | $1,545 | $1,480 | $1,441 |
| PPO | $256 | $1,300 | $1,660 | $1,296 | $1,722 | $1,644 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.4%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1772). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 826 | 46.6% |
| 1 denial | 619 | 34.9% |
| 2+ denials | 327 | 18.4% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1853 | 226 | 12.2% | missing prior authorization |
| 18-29 | 1644 | 203 | 12.3% | out-of-network provider |
| 30-44 | 1737 | 225 | 13.0% | out-of-network provider |
| 45-59 | 1749 | 237 | 13.6% | out-of-network provider |
| 60-74 | 1797 | 248 | 13.8% | not medically necessary |
| 75+ | 1800 | 281 | 15.6% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +402.3% | +375.3% | +1.39 pp |
| 2026-10 | +5.8% | -2.8% | +0.91 pp |
| 2026-11 | -19.3% | -7.8% | -0.97 pp |

## Potential duplicate services

280 groups share a member, procedure and service date (review queue, not a quality failure).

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

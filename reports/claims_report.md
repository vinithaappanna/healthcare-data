# Healthcare Data - claims pipeline report

Generated 2026-12-10 02:34 UTC. All data is synthetic - no real member, patient or plan information.

**10760 claims** in store. Billed $26,374,969, paid $14,854,654, denied 1446 overall.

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
| 2026-09 | 3274 | $7,882,843 | $6,046,454 | $4,564,276 | 13.3% |
| 2026-10 | 3508 | $8,334,825 | $6,347,083 | $4,536,455 | 14.2% |
| 2026-11 | 2835 | $7,256,357 | $5,563,877 | $4,085,522 | 13.3% |
| 2026-12 | 143 | $335,623 | $257,217 | $148,855 | 16.1% |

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
| 2026-09 | 3274 | 30.4% |
| 2026-10 (largest) | 3508 | 32.6% |
| 2026-11 | 2835 | 26.4% |
| 2026-12 | 143 | 1.3% |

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
| 2026-09 | generated | 1676 | 51.9% | 12.7% |
| 2026-09 | regenerated | 1553 | 48.1% | 11.5% |
| 2026-10 | generated | 1903 | 54.8% | 14.6% |
| 2026-10 | regenerated | 1571 | 45.2% | 12.0% |
| 2026-11 | generated | 1794 | 63.7% | 13.9% |
| 2026-11 | regenerated | 1022 | 36.3% | 10.6% |
| 2026-12 | generated | 143 | 100.0% | 16.1% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1902 | $2,507 | $2,737,020 | 12.4% |
| J06.9 | Acute upper respiratory infection | 1868 | $2,400 | $2,480,274 | 14.5% |
| R51 | Headache | 1878 | $2,416 | $2,461,530 | 13.8% |
| Z00.00 | General adult medical exam | 1410 | $3,034 | $2,449,859 | 13.6% |
| M54.5 | Low back pain | 1901 | $2,205 | $2,442,495 | 13.0% |
| E11.9 | Type 2 diabetes without complications | 1801 | $2,286 | $2,283,477 | 13.4% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 225 | 12.0% | $10,432 |
| R51 | 93000 | 223 | 11.7% | $12,811 |
| R51 | 43239 | 214 | 16.4% | $247,377 |
| M54.5 | 85025 | 213 | 13.2% | $6,540 |
| M54.5 | 43239 | 210 | 14.8% | $235,248 |
| J06.9 | 99285 | 208 | 13.5% | $124,600 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 8263 | 76.8% | $20,105,051 | $13,172,672 |
| adjusted | 1050 | 9.8% | $2,620,487 | $1,681,982 |
| denied | 1447 | 13.5% | $3,649,431 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 436 | missing prior authorization | 26.6% |
| 2026-10 | 500 | missing prior authorization | 26.6% |
| 2026-11 | 376 | out-of-network provider | 25.0% |
| 2026-12 | 23 | not medically necessary | 26.1% |

## Denial reasons

- out-of-network provider (342)
- missing prior authorization (332)
- not medically necessary (329)
- timely filing exceeded (314)
- duplicate claim (130)

## Plan mix

- EPO: 2757
- HMO: 2736
- PPO: 2663
- HDHP: 2604

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2757 | 13.9% | 54.5% |
| HMO | 2736 | 13.6% | 56.1% |
| PPO | 2663 | 12.8% | 55.3% |
| HDHP | 2604 | 13.5% | 59.1% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2322 | 22.6% | 16.3% |
| HMO | 2365 | 22.6% | 15.7% |
| EPO | 2374 | 23.6% | 15.2% |
| HDHP | 2252 | 22.3% | 14.4% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $3,649,431.11 | 13.8% |
| Network discount | $5,171,444.24 | 19.6% |
| Member share | $2,699,439.57 | 10.2% |
| Plan paid | $14,854,654.25 | 56.3% |
| Total billed | $26,374,969.17 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2604 | $150.98 | $2,677.87 | $32,449.33 |
| HMO | 2736 | $149.38 | $2,629.61 | $32,382.50 |
| PPO | 2663 | $149.45 | $2,537.93 | $32,258.76 |
| EPO | 2757 | $145.81 | $2,536.82 | $31,414.74 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 10760 claims: chi2 = 1.453, df = 3, p = 0.6932. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 10760 claims: chi2 = 13.47, df = 5, p = 0.0194. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1992 members with claims: mean 5.402, variance 5.615, variance-to-mean ratio 1.039. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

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
| EPO | 2757 | 13.9% | 1,002,265.63 | 15.7% |
| HMO | 2736 | 13.6% | 950,296.40 | 14.2% |
| PPO | 2663 | 12.8% | 938,644.81 | 14.6% |
| HDHP | 2604 | 13.5% | 758,224.27 | 11.0% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 646 | 44.6% | 1,843,019.34 |
| network / coverage | 342 | 23.6% | 814,366.43 |
| clinical review | 329 | 22.7% | 774,058.28 |
| billing error | 130 | 9.0% | 217,987.06 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 8263 | 8263 | 84.9% | 77.5% |
| adjusted | 1050 | 1050 | 84.7% | 78.0% |
| denied | 1447 | 1318 | 0.0% | 77.4% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 314 | $938,347 | 25.7% | $2,988 |
| missing prior authorization | 332 | $904,672 | 24.8% | $2,725 |
| out-of-network provider | 342 | $814,366 | 22.3% | $2,381 |
| not medically necessary | 329 | $774,058 | 21.2% | $2,353 |
| duplicate claim | 130 | $217,987 | 6.0% | $1,677 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 286 (306 later claims)
- Later claims denied as duplicate: 130
- Later claims still paid: 161 ($306,718 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 54 | 2.7% | $85,588 | 0.6% |
| 2 claims | 151 | 7.6% | $414,153 | 2.8% |
| 3 claims | 246 | 12.3% | $885,848 | 6.0% |
| 4+ claims | 1541 | 77.4% | $13,469,066 | 90.7% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3145 | 29.2% | $122,455 | 0.8% | 13.2% |
| $100-$999 | 5003 | 46.5% | $913,709 | 6.2% | 13.5% |
| $1,000-$9,999 | 1751 | 16.3% | $1,767,775 | 11.9% | 13.5% |
| $10,000+ | 861 | 8.0% | $12,050,716 | 81.1% | 13.8% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 10,760 | 10,760 | yes |
| claims: plan mix | 10,760 | 10,760 | yes |
| claims: plan performance | 10,760 | 10,760 | yes |
| claims: age bands | 10,760 | 10,760 | yes |
| claims: cost per member | 10,760 | 10,760 | yes |
| paid $: monthly view | 14,854,654.25 | 14,854,654.25 | yes |
| paid $: age bands | 14,854,663.02 | 14,854,654.25 | yes |
| denied claims: reasons | 1,447 | 1,447 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 5623 |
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
| HDHP | 470 | 2604 | 5.54 | $8,660 |
| HMO | 506 | 2736 | 5.41 | $7,418 |
| PPO | 503 | 2663 | 5.29 | $7,069 |
| EPO | 513 | 2757 | 5.37 | $6,774 |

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
| 27447 | 742 | $18,451,140 | $14,241,971 | 77.2% |
| 99214 | 927 | $155,600 | $120,241 | 77.3% |
| 43239 | 976 | $2,020,987 | $1,563,666 | 77.4% |
| 70450 | 929 | $611,332 | $473,344 | 77.4% |
| 99213 | 949 | $113,941 | $88,331 | 77.5% |
| 93000 | 1007 | $100,488 | $77,909 | 77.5% |

## Paid-amount concentration

Share of total paid (10760 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 108 | 17.5% |
| top 5% | 538 | 66.0% |
| top 10% | 1076 | 85.2% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 342 | 99285 (13%), 93000 (13%), 80053 (11%) |
| missing prior authorization | 332 | 70450 (12%), 85025 (12%), 43239 (11%) |
| not medically necessary | 329 | 43239 (14%), 99285 (12%), 85025 (11%) |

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
| 27447 | 861 | $24,898 | $12,050,716 | 13.8% |
| 43239 | 1140 | $2,065 | $1,320,316 | 14.4% |
| 99285 | 1128 | $1,054 | $683,985 | 13.4% |
| 70450 | 1064 | $654 | $401,473 | 12.7% |
| 99214 | 1074 | $168 | $102,147 | 13.7% |

## Member utilization

1787 of 1992 synthetic members have 3+ claims and account for 96.6% of paid dollars.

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
| EPO | 383 | not medically necessary | 93 |
| HDHP | 352 | missing prior authorization | 88 |
| HMO | 371 | not medically necessary | 87 |
| PPO | 341 | out-of-network provider | 83 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2757 | 13.9% | 12.7% to 15.2% | no |
| HMO | 2736 | 13.6% | 12.3% to 14.9% | no |
| PPO | 2663 | 12.8% | 11.6% to 14.1% | no |
| HDHP | 2604 | 13.5% | 12.3% to 14.9% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $238 | $1,464 | $1,338 | $1,596 | $1,436 | $1,584 |
| HDHP | $321 | $1,857 | $1,871 | $1,635 | $1,729 | $2,016 |
| HMO | $265 | $1,924 | $1,754 | $1,534 | $1,534 | $1,467 |
| PPO | $257 | $1,330 | $1,710 | $1,282 | $1,692 | $1,654 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.5%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1787). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 826 | 46.2% |
| 1 denial | 620 | 34.7% |
| 2+ denials | 341 | 19.1% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1881 | 229 | 12.2% | out-of-network provider |
| 18-29 | 1680 | 207 | 12.3% | out-of-network provider |
| 30-44 | 1762 | 228 | 12.9% | out-of-network provider |
| 45-59 | 1770 | 242 | 13.7% | out-of-network provider |
| 60-74 | 1833 | 252 | 13.8% | not medically necessary |
| 75+ | 1834 | 289 | 15.8% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +406.8% | +384.9% | +1.40 pp |
| 2026-10 | +7.1% | -0.6% | +0.93 pp |
| 2026-11 | -19.2% | -9.9% | -0.99 pp |

## Potential duplicate services

286 groups share a member, procedure and service date (review queue, not a quality failure).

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

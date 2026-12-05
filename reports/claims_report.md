# Healthcare Data - claims pipeline report

Generated 2026-12-05 02:18 UTC. All data is synthetic - no real member, patient or plan information.

**9320 claims** in store. Billed $22,688,034, paid $12,817,737, denied 1245 overall.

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
| 2026-09 | 2957 | $6,966,448 | $5,336,854 | $4,050,903 | 13.3% |
| 2026-10 | 2990 | $7,090,510 | $5,389,864 | $3,853,705 | 14.3% |
| 2026-11 | 2340 | $6,031,979 | $4,632,762 | $3,371,672 | 13.1% |
| 2026-12 | 33 | $33,775 | $27,599 | $21,911 | 21.2% |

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
| 2026-08 | 646 | 6.9% |
| 2026-09 | 2957 | 31.7% |
| 2026-10 (largest) | 2990 | 32.1% |
| 2026-11 | 2340 | 25.1% |
| 2026-12 | 33 | 0.4% |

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
| 2026-09 | generated | 1359 | 46.7% | 12.6% |
| 2026-09 | regenerated | 1553 | 53.3% | 11.5% |
| 2026-10 | generated | 1385 | 46.9% | 14.8% |
| 2026-10 | regenerated | 1571 | 53.1% | 12.0% |
| 2026-11 | generated | 1299 | 56.0% | 13.8% |
| 2026-11 | regenerated | 1022 | 44.0% | 10.6% |
| 2026-12 | generated | 33 | 100.0% | 21.2% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1630 | $2,521 | $2,351,607 | 12.4% |
| R51 | Headache | 1637 | $2,448 | $2,173,589 | 13.8% |
| J06.9 | Acute upper respiratory infection | 1638 | $2,352 | $2,158,511 | 14.2% |
| Z00.00 | General adult medical exam | 1221 | $3,042 | $2,128,878 | 13.8% |
| M54.5 | Low back pain | 1635 | $2,178 | $2,070,243 | 13.0% |
| E11.9 | Type 2 diabetes without complications | 1559 | $2,208 | $1,934,909 | 13.1% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 200 | 13.0% | $11,489 |
| R51 | 80053 | 195 | 12.3% | $9,052 |
| R51 | 93000 | 192 | 9.9% | $11,124 |
| M54.5 | 85025 | 186 | 14.0% | $5,645 |
| R51 | 43239 | 185 | 17.3% | $211,999 |
| J06.9 | 99285 | 183 | 12.6% | $108,957 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 7162 | 76.8% | $17,172,803 | $11,258,425 |
| adjusted | 912 | 9.8% | $2,406,954 | $1,559,312 |
| denied | 1246 | 13.4% | $3,108,277 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 394 | missing prior authorization | 26.9% |
| 2026-10 | 427 | missing prior authorization | 27.4% |
| 2026-11 | 306 | out-of-network provider | 25.2% |

## Denial reasons

- missing prior authorization (296)
- out-of-network provider (291)
- not medically necessary (288)
- timely filing exceeded (273)
- duplicate claim (98)

## Plan mix

- EPO: 2377
- HMO: 2335
- PPO: 2305
- HDHP: 2303

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2377 | 13.7% | 54.5% |
| HMO | 2335 | 13.5% | 56.4% |
| PPO | 2305 | 12.8% | 54.9% |
| HDHP | 2303 | 13.4% | 59.8% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2009 | 22.7% | 16.2% |
| EPO | 2052 | 23.6% | 15.3% |
| HMO | 2019 | 22.7% | 15.2% |
| HDHP | 1994 | 22.1% | 14.4% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $3,108,276.83 | 13.7% |
| Network discount | $4,452,761.80 | 19.6% |
| Member share | $2,309,258.12 | 10.2% |
| Plan paid | $12,817,736.88 | 56.5% |
| Total billed | $22,688,033.63 | 100.0% |

Unreconciled difference: $-0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2303 | $149.57 | $2,691.29 | $32,653.53 |
| PPO | 2305 | $149.91 | $2,579.13 | $32,643.29 |
| HMO | 2335 | $148.40 | $2,578.35 | $31,998.94 |
| EPO | 2377 | $145.00 | $2,514.15 | $31,267.43 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 9320 claims: chi2 = 0.802, df = 3, p = 0.849. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 9320 claims: chi2 = 11.165, df = 5, p = 0.0482. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1980 members with claims: mean 4.707, variance 4.725, variance-to-mean ratio 1.004. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61125-B09-000034 | 80053 | 119.92 | 78.04 | 1.54x |
| CLM-00007-000110 | 80053 | 119.06 | 78.04 | 1.53x |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.38 | 1.53x |
| CLM-61120-B08-000041 | 80053 | 119.15 | 78.04 | 1.53x |
| CLM-61120-B09-000001 | 80053 | 119.59 | 78.04 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 2377 | 13.7% | 863,793.40 | 15.8% |
| PPO | 2305 | 12.8% | 856,204.99 | 15.1% |
| HMO | 2335 | 13.5% | 749,655.70 | 14.0% |
| HDHP | 2303 | 13.4% | 638,622.74 | 10.3% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 569 | 45.7% | 1,543,893.08 |
| network / coverage | 291 | 23.4% | 735,164.64 |
| clinical review | 288 | 23.1% | 647,834.47 |
| billing error | 98 | 7.9% | 181,384.64 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 7162 | 7162 | 84.9% | 77.5% |
| adjusted | 912 | 912 | 84.5% | 78.1% |
| denied | 1246 | 1149 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 273 | $784,467 | 25.2% | $2,874 |
| missing prior authorization | 296 | $759,426 | 24.4% | $2,566 |
| out-of-network provider | 291 | $735,165 | 23.6% | $2,526 |
| not medically necessary | 288 | $647,834 | 20.8% | $2,249 |
| duplicate claim | 98 | $181,385 | 5.8% | $1,851 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 234 (247 later claims)
- Later claims denied as duplicate: 98
- Later claims still paid: 137 ($249,772 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 102 | 5.1% | $95,843 | 0.8% |
| 2 claims | 215 | 10.9% | $536,173 | 4.2% |
| 3 claims | 307 | 15.5% | $1,204,381 | 9.4% |
| 4+ claims | 1356 | 68.5% | $10,981,340 | 85.7% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2745 | 29.4% | $106,731 | 0.8% | 13.2% |
| $100-$999 | 4327 | 46.4% | $790,912 | 6.2% | 13.4% |
| $1,000-$9,999 | 1506 | 16.2% | $1,520,757 | 11.9% | 13.5% |
| $10,000+ | 742 | 8.0% | $10,399,336 | 81.1% | 13.8% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 9,320 | 9,320 | yes |
| claims: plan mix | 9,320 | 9,320 | yes |
| claims: plan performance | 9,320 | 9,320 | yes |
| claims: age bands | 9,320 | 9,320 | yes |
| claims: cost per member | 9,320 | 9,320 | yes |
| paid $: monthly view | 12,817,736.88 | 12,817,736.88 | yes |
| paid $: age bands | 12,817,731.95 | 12,817,736.88 | yes |
| denied claims: reasons | 1,246 | 1,246 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 4183 |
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
| HDHP | 468 | 2303 | 4.92 | $7,884 |
| PPO | 502 | 2305 | 4.59 | $6,210 |
| HMO | 504 | 2335 | 4.63 | $6,011 |
| EPO | 506 | 2377 | 4.70 | $5,891 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0150 | 8 | 5 | 62.5% |
| MBR-0093 | 6 | 4 | 66.7% |
| MBR-1168 | 6 | 4 | 66.7% |
| MBR-0296 | 8 | 4 | 50.0% |
| MBR-0203 | 9 | 4 | 44.4% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 640 | $15,890,833 | $12,269,777 | 77.2% |
| 99214 | 818 | $137,522 | $106,216 | 77.2% |
| 43239 | 842 | $1,743,754 | $1,348,027 | 77.3% |
| 93000 | 886 | $87,964 | $68,073 | 77.4% |
| 99213 | 818 | $98,263 | $76,056 | 77.4% |
| 85025 | 813 | $42,863 | $33,216 | 77.5% |

## Paid-amount concentration

Share of total paid (9320 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 94 | 17.8% |
| top 5% | 466 | 66.3% |
| top 10% | 932 | 85.2% |

Gini coefficient of paid per claim: **0.873** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 296 | 70450 (12%), 85025 (12%), 97110 (12%) |
| out-of-network provider | 291 | 80053 (12%), 93000 (12%), 99285 (12%) |
| not medically necessary | 288 | 43239 (15%), 99285 (12%), 93000 (11%) |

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
| 27447 | 742 | $24,850 | $10,399,336 | 13.8% |
| 43239 | 981 | $2,061 | $1,138,013 | 14.2% |
| 99285 | 971 | $1,056 | $588,210 | 13.3% |
| 70450 | 909 | $654 | $345,532 | 12.5% |
| 99214 | 944 | $168 | $90,363 | 13.4% |

## Member utilization

1663 of 1980 synthetic members have 3+ claims and account for 95.1% of paid dollars.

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
| EPO | 325 | not medically necessary | 80 |
| HDHP | 309 | missing prior authorization | 79 |
| HMO | 316 | not medically necessary | 78 |
| PPO | 296 | missing prior authorization | 73 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2377 | 13.7% | 12.3% to 15.1% | no |
| HMO | 2335 | 13.5% | 12.2% to 15.0% | no |
| PPO | 2305 | 12.8% | 11.5% to 14.3% | no |
| HDHP | 2303 | 13.4% | 12.1% to 14.9% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $233 | $1,344 | $1,178 | $1,660 | $1,532 | $1,661 |
| HDHP | $326 | $1,955 | $1,858 | $1,508 | $1,877 | $2,152 |
| HMO | $269 | $1,764 | $1,500 | $1,607 | $1,520 | $1,363 |
| PPO | $252 | $1,383 | $1,682 | $1,404 | $1,608 | $1,661 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.4%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1663). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 831 | 50.0% |
| 1 denial | 561 | 33.7% |
| 2+ denials | 271 | 16.3% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1623 | 191 | 11.8% | missing prior authorization |
| 18-29 | 1432 | 178 | 12.4% | out-of-network provider |
| 30-44 | 1547 | 206 | 13.3% | out-of-network provider |
| 45-59 | 1535 | 205 | 13.4% | out-of-network provider |
| 60-74 | 1610 | 222 | 13.8% | not medically necessary |
| 75+ | 1573 | 244 | 15.5% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +357.7% | +330.4% | +1.40 pp |
| 2026-10 | +1.1% | -4.9% | +0.96 pp |
| 2026-11 | -21.7% | -12.5% | -1.20 pp |

## Potential duplicate services

234 groups share a member, procedure and service date (review queue, not a quality failure).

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

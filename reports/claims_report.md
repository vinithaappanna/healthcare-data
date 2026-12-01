# Healthcare Data - claims pipeline report

Generated 2026-12-01 13:07 UTC. All data is synthetic - no real member, patient or plan information.

**8180 claims** in store. Billed $20,119,427, paid $11,416,289, denied 1091 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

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
| 2026-09 | 2626 | $6,158,551 | $4,738,452 | $3,613,422 | 13.2% |
| 2026-10 | 2609 | $6,232,267 | $4,717,587 | $3,383,382 | 14.4% |
| 2026-11 | 1943 | $5,144,383 | $3,949,289 | $2,888,536 | 13.2% |
| 2026-12 | 2 | $18,904 | $15,131 | $11,403 | 0.0% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.2% |
| 2025-12 | 44 | 0.5% |
| 2026-01 | 31 | 0.4% |
| 2026-02 | 32 | 0.4% |
| 2026-03 | 45 | 0.5% |
| 2026-04 | 48 | 0.6% |
| 2026-05 | 43 | 0.5% |
| 2026-06 | 46 | 0.6% |
| 2026-07 | 47 | 0.6% |
| 2026-08 | 646 | 7.9% |
| 2026-09 (largest) | 2626 | 32.1% |
| 2026-10 | 2609 | 31.9% |
| 2026-11 | 1943 | 23.8% |
| 2026-12 | 2 | 0.0% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1436 | $2,572 | $2,112,390 | 12.5% |
| R51 | Headache | 1456 | $2,455 | $1,904,117 | 13.5% |
| Z00.00 | General adult medical exam | 1059 | $3,042 | $1,899,745 | 13.8% |
| J06.9 | Acute upper respiratory infection | 1434 | $2,349 | $1,885,385 | 14.0% |
| M54.5 | Low back pain | 1416 | $2,197 | $1,838,648 | 13.1% |
| E11.9 | Type 2 diabetes without complications | 1379 | $2,284 | $1,776,004 | 13.3% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 176 | 13.1% | $10,152 |
| R51 | 80053 | 174 | 12.1% | $8,041 |
| R51 | 93000 | 174 | 9.8% | $10,176 |
| R51 | 43239 | 164 | 17.1% | $187,818 |
| M54.5 | 80053 | 160 | 11.9% | $7,119 |
| M54.5 | 85025 | 160 | 14.4% | $4,910 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 6290 | 76.9% | $15,230,039 | $10,012,707 |
| adjusted | 798 | 9.8% | $2,184,687 | $1,403,582 |
| denied | 1092 | 13.4% | $2,704,700 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 348 | missing prior authorization | 27.3% |
| 2026-10 | 375 | missing prior authorization | 28.0% |
| 2026-11 | 257 | timely filing exceeded | 24.9% |

## Denial reasons

- missing prior authorization (263)
- not medically necessary (253)
- out-of-network provider (250)
- timely filing exceeded (249)
- duplicate claim (77)

## Plan mix

- EPO: 2088
- HMO: 2050
- HDHP: 2028
- PPO: 2014

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2088 | 13.9% | 54.3% |
| HMO | 2050 | 13.4% | 56.9% |
| HDHP | 2028 | 13.2% | 60.0% |
| PPO | 2014 | 12.8% | 55.4% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 1756 | 22.8% | 15.8% |
| EPO | 1797 | 23.9% | 15.3% |
| HMO | 1775 | 22.7% | 15.2% |
| HDHP | 1760 | 21.7% | 14.5% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $2,704,700.27 | 13.4% |
| Network discount | $3,955,442.01 | 19.7% |
| Member share | $2,042,995.48 | 10.2% |
| Plan paid | $11,416,288.89 | 56.7% |
| Total billed | $20,119,426.65 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2028 | $149.13 | $2,828.45 | $32,688.10 |
| PPO | 2014 | $151.05 | $2,544.65 | $32,671.86 |
| HMO | 2050 | $148.52 | $2,587.52 | $31,749.89 |
| EPO | 2088 | $145.12 | $2,528.49 | $31,252.12 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 8180 claims: chi2 = 1.168, df = 3, p = 0.7607. Plan is a synthetic label drawn independently of denial status, so a small p-value would point to a generator or data problem, not real plan behavior. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 8180 claims: chi2 = 9.421, df = 5, p = 0.0934. Age band is a synthetic label and denial status is generated independently of it, so a small p-value would point to a generator or data problem. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Claims per member: dispersion

Across 1962 members with claims: mean 4.169, variance 3.98, variance-to-mean ratio 0.954. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61120-B11-000031 | 80053 | 119.76 | 77.97 | 1.54x |
| CLM-61125-B09-000034 | 80053 | 119.92 | 77.97 | 1.54x |
| CLM-00007-000110 | 80053 | 119.06 | 77.97 | 1.53x |
| CLM-61120-B08-000041 | 80053 | 119.15 | 77.97 | 1.53x |
| CLM-61120-B09-000001 | 80053 | 119.59 | 77.97 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| PPO | 2014 | 12.8% | 752,256.72 | 14.8% |
| EPO | 2088 | 13.9% | 749,845.92 | 15.8% |
| HMO | 2050 | 13.4% | 622,557.82 | 13.3% |
| HDHP | 2028 | 13.2% | 580,039.81 | 10.3% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 512 | 46.9% | 1,346,892.15 |
| clinical review | 253 | 23.2% | 615,735.85 |
| network / coverage | 250 | 22.9% | 571,573.42 |
| billing error | 77 | 7.0% | 170,498.85 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 6290 | 6290 | 84.9% | 77.5% |
| adjusted | 798 | 798 | 84.6% | 78.0% |
| denied | 1092 | 1016 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 263 | $697,330 | 25.8% | $2,651 |
| timely filing exceeded | 249 | $649,563 | 24.0% | $2,609 |
| not medically necessary | 253 | $615,736 | 22.8% | $2,434 |
| out-of-network provider | 250 | $571,573 | 21.1% | $2,286 |
| duplicate claim | 77 | $170,499 | 6.3% | $2,214 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 196 (206 later claims)
- Later claims denied as duplicate: 77
- Later claims still paid: 117 ($219,496 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 148 | 7.5% | $198,878 | 1.7% |
| 2 claims | 285 | 14.5% | $616,155 | 5.4% |
| 3 claims | 366 | 18.6% | $1,406,597 | 12.3% |
| 4+ claims | 1163 | 59.3% | $9,194,659 | 80.5% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2400 | 29.3% | $93,388 | 0.8% | 13.1% |
| $100-$999 | 3806 | 46.5% | $692,617 | 6.1% | 13.4% |
| $1,000-$9,999 | 1312 | 16.0% | $1,316,168 | 11.5% | 13.7% |
| $10,000+ | 662 | 8.1% | $9,314,116 | 81.6% | 13.4% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 8,180 | 8,180 | yes |
| claims: plan mix | 8,180 | 8,180 | yes |
| claims: plan performance | 8,180 | 8,180 | yes |
| claims: age bands | 8,180 | 8,180 | yes |
| claims: cost per member | 8,180 | 8,180 | yes |
| paid $: monthly view | 11,416,288.89 | 11,416,288.89 | yes |
| paid $: age bands | 11,416,291.11 | 11,416,288.89 | yes |
| denied claims: reasons | 1,092 | 1,092 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 3043 |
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
| HDHP | 466 | 2028 | 4.35 | $7,209 |
| PPO | 495 | 2014 | 4.07 | $5,668 |
| HMO | 500 | 2050 | 4.10 | $5,334 |
| EPO | 501 | 2088 | 4.17 | $5,158 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0093 | 5 | 4 | 80.0% |
| MBR-1168 | 5 | 4 | 80.0% |
| MBR-0203 | 7 | 4 | 57.1% |
| MBR-0296 | 8 | 4 | 50.0% |
| MBR-0961 | 9 | 4 | 44.4% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 728 | $1,508,271 | $1,164,176 | 77.2% |
| 27447 | 573 | $14,202,098 | $10,974,010 | 77.3% |
| 99285 | 734 | $779,020 | $602,587 | 77.3% |
| 85025 | 707 | $37,562 | $29,063 | 77.4% |
| 99213 | 723 | $86,769 | $67,211 | 77.5% |
| 97110 | 671 | $80,623 | $62,457 | 77.5% |

## Paid-amount concentration

Share of total paid (8180 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 82 | 17.5% |
| top 5% | 409 | 65.7% |
| top 10% | 818 | 85.5% |

Gini coefficient of paid per claim: **0.873** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 263 | 70450 (13%), 85025 (12%), 97110 (12%) |
| not medically necessary | 253 | 43239 (15%), 99285 (13%), 93000 (12%) |
| out-of-network provider | 250 | 80053 (13%), 93000 (12%), 99285 (12%) |

## Data quality gates

12 of 12 checks passed on this run.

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
| data origin tags | 0 | pass |

## Top procedures by paid amount

| Code | Claims | Avg billed | Paid | Denial rate |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 662 | $24,793 | $9,314,116 | 13.4% |
| 43239 | 850 | $2,062 | $982,174 | 14.3% |
| 99285 | 850 | $1,054 | $510,334 | 13.7% |
| 70450 | 808 | $650 | $305,235 | 12.4% |
| 99214 | 825 | $169 | $79,478 | 13.1% |

## Member utilization

1529 of 1962 synthetic members have 3+ claims and account for 92.9% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-0187 | 12 | $38,857 |
| MBR-0407 | 12 | $3,409 |
| MBR-1200 | 12 | $1,453 |
| MBR-1067 | 11 | $13,850 |
| MBR-0297 | 11 | $4,897 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 291 | not medically necessary | 74 |
| HDHP | 268 | missing prior authorization | 70 |
| HMO | 275 | timely filing exceeded | 67 |
| PPO | 258 | missing prior authorization | 66 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2088 | 13.9% | 12.5% to 15.5% | no |
| HMO | 2050 | 13.4% | 12.0% to 15.0% | no |
| HDHP | 2028 | 13.2% | 11.8% to 14.8% | no |
| PPO | 2014 | 12.8% | 11.4% to 14.3% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $223 | $1,264 | $1,303 | $1,603 | $1,503 | $1,593 |
| HDHP | $344 | $2,038 | $1,759 | $1,549 | $1,903 | $2,410 |
| HMO | $263 | $1,848 | $1,582 | $1,611 | $1,410 | $1,338 |
| PPO | $258 | $1,318 | $1,782 | $1,505 | $1,677 | $1,700 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.4%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1529). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 797 | 52.1% |
| 1 denial | 516 | 33.8% |
| 2+ denials | 216 | 14.1% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1413 | 165 | 11.7% | missing prior authorization |
| 18-29 | 1256 | 163 | 13.0% | missing prior authorization |
| 30-44 | 1357 | 183 | 13.5% | not medically necessary |
| 45-59 | 1349 | 177 | 13.1% | out-of-network provider |
| 60-74 | 1422 | 189 | 13.3% | not medically necessary |
| 75+ | 1383 | 215 | 15.6% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +306.5% | +283.9% | +1.33 pp |
| 2026-10 | -0.7% | -6.4% | +1.12 pp |
| 2026-11 | -25.5% | -14.6% | -1.14 pp |

## Potential duplicate services

196 groups share a member, procedure and service date (review queue, not a quality failure).

| Member | Procedure | Date | Claims | Paid |
| --- | --- | --- | ---: | ---: |
| MBR-1973 | 27447 | 2026-10-13 | 3 | $55,302 |
| MBR-0743 | 27447 | 2026-08-29 | 2 | $54,807 |
| MBR-0076 | 27447 | 2026-10-19 | 2 | $35,616 |
| MBR-0200 | 27447 | 2026-11-02 | 2 | $35,600 |
| MBR-1150 | 27447 | 2026-08-30 | 2 | $33,395 |

## Cost by age band

![Average paid by age band](age_band_costs.png)

![Monthly billed vs paid](monthly_financials.png)

![Denial reasons](denial_reasons.png)

Synthetic data generated by `healthdata.claims.ClaimGenerator`. Codes, plan types and payment rules are illustrative examples, not authoritative coding or adjudication logic. Not medical, financial or insurance advice.

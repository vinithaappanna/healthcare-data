# Healthcare Data - claims pipeline report

Generated 2026-12-01 23:08 UTC. All data is synthetic - no real member, patient or plan information.

**8300 claims** in store. Billed $20,360,595, paid $11,587,737, denied 1102 overall.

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
| 2026-09 | 2658 | $6,212,077 | $4,782,562 | $3,646,724 | 13.2% |
| 2026-10 | 2654 | $6,398,915 | $4,858,035 | $3,508,481 | 14.3% |
| 2026-11 | 1986 | $5,165,378 | $3,964,956 | $2,901,583 | 13.1% |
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
| 2026-06 | 46 | 0.5% |
| 2026-07 | 47 | 0.6% |
| 2026-08 | 646 | 7.8% |
| 2026-09 (largest) | 2658 | 32.0% |
| 2026-10 | 2654 | 32.0% |
| 2026-11 | 1986 | 23.9% |
| 2026-12 | 2 | 0.0% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1463 | $2,571 | $2,165,532 | 12.3% |
| R51 | Headache | 1473 | $2,496 | $1,973,871 | 13.6% |
| J06.9 | Acute upper respiratory infection | 1453 | $2,347 | $1,916,406 | 13.9% |
| Z00.00 | General adult medical exam | 1073 | $3,007 | $1,902,795 | 13.7% |
| M54.5 | Low back pain | 1440 | $2,170 | $1,846,925 | 13.1% |
| E11.9 | Type 2 diabetes without complications | 1398 | $2,261 | $1,782,209 | 13.3% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 179 | 13.4% | $10,265 |
| R51 | 80053 | 176 | 12.5% | $8,100 |
| R51 | 93000 | 174 | 9.8% | $10,176 |
| R51 | 43239 | 165 | 17.0% | $189,328 |
| J06.9 | 99285 | 163 | 11.7% | $96,448 |
| M54.5 | 80053 | 162 | 11.7% | $7,194 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 6389 | 77.0% | $15,433,241 | $10,157,275 |
| adjusted | 808 | 9.7% | $2,218,176 | $1,430,462 |
| denied | 1103 | 13.3% | $2,709,178 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 352 | missing prior authorization | 27.3% |
| 2026-10 | 379 | missing prior authorization | 28.0% |
| 2026-11 | 260 | out-of-network provider | 24.6% |

## Denial reasons

- missing prior authorization (265)
- out-of-network provider (254)
- not medically necessary (254)
- timely filing exceeded (251)
- duplicate claim (79)

## Plan mix

- EPO: 2128
- HMO: 2081
- HDHP: 2052
- PPO: 2039

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2128 | 13.8% | 54.6% |
| HMO | 2081 | 13.4% | 57.1% |
| HDHP | 2052 | 13.1% | 60.1% |
| PPO | 2039 | 12.9% | 55.4% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 1776 | 22.7% | 15.9% |
| EPO | 1835 | 23.8% | 15.3% |
| HMO | 1803 | 22.5% | 15.1% |
| HDHP | 1783 | 21.7% | 14.5% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $2,709,178.21 | 13.3% |
| Network discount | $3,994,085.95 | 19.6% |
| Member share | $2,069,593.94 | 10.2% |
| Plan paid | $11,587,737.01 | 56.9% |
| Total billed | $20,360,595.11 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2052 | $149.13 | $2,812.26 | $32,756.35 |
| PPO | 2039 | $150.97 | $2,539.43 | $32,667.11 |
| HMO | 2081 | $148.93 | $2,580.08 | $31,819.30 |
| EPO | 2128 | $145.44 | $2,528.49 | $31,217.36 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 8300 claims: chi2 = 0.761, df = 3, p = 0.8587. Plan is a synthetic label drawn independently of denial status, so a small p-value would point to a generator or data problem, not real plan behavior. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 8300 claims: chi2 = 9.65, df = 5, p = 0.0858. Age band is a synthetic label and denial status is generated independently of it, so a small p-value would point to a generator or data problem. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Claims per member: dispersion

Across 1965 members with claims: mean 4.224, variance 4.084, variance-to-mean ratio 0.967. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61120-B11-000031 | 80053 | 119.76 | 78.00 | 1.54x |
| CLM-61125-B09-000034 | 80053 | 119.92 | 78.00 | 1.54x |
| CLM-00007-000110 | 80053 | 119.06 | 78.00 | 1.53x |
| CLM-61120-B08-000041 | 80053 | 119.15 | 78.00 | 1.53x |
| CLM-61120-B09-000001 | 80053 | 119.59 | 78.00 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| PPO | 2039 | 12.9% | 753,393.98 | 14.8% |
| EPO | 2128 | 13.8% | 750,834.54 | 15.4% |
| HMO | 2081 | 13.4% | 623,617.92 | 13.1% |
| HDHP | 2052 | 13.1% | 581,331.77 | 10.3% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 516 | 46.8% | 1,348,064.76 |
| clinical review | 254 | 23.0% | 615,824.25 |
| network / coverage | 254 | 23.0% | 573,350.44 |
| billing error | 79 | 7.2% | 171,938.76 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 6389 | 6389 | 84.9% | 77.5% |
| adjusted | 808 | 808 | 84.6% | 78.0% |
| denied | 1103 | 1025 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 265 | $697,594 | 25.8% | $2,632 |
| timely filing exceeded | 251 | $650,471 | 24.0% | $2,592 |
| not medically necessary | 254 | $615,824 | 22.7% | $2,424 |
| out-of-network provider | 254 | $573,350 | 21.2% | $2,257 |
| duplicate claim | 79 | $171,939 | 6.3% | $2,176 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 202 (213 later claims)
- Later claims denied as duplicate: 79
- Later claims still paid: 122 ($221,226 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 143 | 7.3% | $197,599 | 1.7% |
| 2 claims | 281 | 14.3% | $633,896 | 5.5% |
| 3 claims | 352 | 17.9% | $1,341,429 | 11.6% |
| 4+ claims | 1189 | 60.5% | $9,414,812 | 81.2% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2430 | 29.3% | $94,648 | 0.8% | 13.1% |
| $100-$999 | 3869 | 46.6% | $706,303 | 6.1% | 13.3% |
| $1,000-$9,999 | 1333 | 16.1% | $1,339,811 | 11.6% | 13.6% |
| $10,000+ | 668 | 8.1% | $9,446,976 | 81.5% | 13.3% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 8,300 | 8,300 | yes |
| claims: plan mix | 8,300 | 8,300 | yes |
| claims: plan performance | 8,300 | 8,300 | yes |
| claims: age bands | 8,300 | 8,300 | yes |
| claims: cost per member | 8,300 | 8,300 | yes |
| paid $: monthly view | 11,587,737.01 | 11,587,737.01 | yes |
| paid $: age bands | 11,587,741.82 | 11,587,737.01 | yes |
| denied claims: reasons | 1,103 | 1,103 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 3163 |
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
| HDHP | 467 | 2052 | 4.39 | $7,265 |
| PPO | 496 | 2039 | 4.11 | $5,669 |
| HMO | 500 | 2081 | 4.16 | $5,448 |
| EPO | 502 | 2128 | 4.24 | $5,297 |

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
| 43239 | 741 | $1,533,660 | $1,184,565 | 77.2% |
| 27447 | 579 | $14,381,414 | $11,126,625 | 77.4% |
| 99285 | 751 | $796,760 | $616,631 | 77.4% |
| 85025 | 720 | $38,239 | $29,598 | 77.4% |
| 97110 | 684 | $82,161 | $63,632 | 77.5% |
| 99213 | 731 | $87,901 | $68,093 | 77.5% |

## Paid-amount concentration

Share of total paid (8300 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 83 | 17.5% |
| top 5% | 415 | 65.9% |
| top 10% | 830 | 85.4% |

Gini coefficient of paid per claim: **0.873** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 265 | 70450 (13%), 85025 (12%), 97110 (12%) |
| not medically necessary | 254 | 43239 (15%), 99285 (13%), 93000 (12%) |
| out-of-network provider | 254 | 80053 (13%), 93000 (13%), 99285 (12%) |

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
| 27447 | 668 | $24,838 | $9,446,976 | 13.3% |
| 43239 | 864 | $2,059 | $999,878 | 14.2% |
| 99285 | 867 | $1,054 | $521,965 | 13.4% |
| 70450 | 822 | $650 | $310,033 | 12.5% |
| 99214 | 835 | $169 | $80,654 | 12.9% |

## Member utilization

1541 of 1965 synthetic members have 3+ claims and account for 92.8% of paid dollars.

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
| EPO | 293 | not medically necessary | 74 |
| HDHP | 269 | missing prior authorization | 70 |
| HMO | 278 | timely filing exceeded | 67 |
| PPO | 263 | missing prior authorization | 67 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2128 | 13.8% | 12.4% to 15.3% | no |
| HMO | 2081 | 13.4% | 12.0% to 14.9% | no |
| HDHP | 2052 | 13.1% | 11.7% to 14.6% | no |
| PPO | 2039 | 12.9% | 11.5% to 14.4% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $230 | $1,249 | $1,284 | $1,672 | $1,494 | $1,643 |
| HDHP | $342 | $2,017 | $1,802 | $1,538 | $1,883 | $2,391 |
| HMO | $267 | $1,835 | $1,555 | $1,597 | $1,461 | $1,391 |
| PPO | $254 | $1,295 | $1,760 | $1,500 | $1,661 | $1,692 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.3%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1541). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 804 | 52.2% |
| 1 denial | 517 | 33.6% |
| 2+ denials | 220 | 14.3% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1441 | 167 | 11.6% | missing prior authorization |
| 18-29 | 1275 | 165 | 12.9% | out-of-network provider |
| 30-44 | 1384 | 186 | 13.4% | not medically necessary |
| 45-59 | 1367 | 180 | 13.2% | out-of-network provider |
| 60-74 | 1438 | 189 | 13.1% | not medically necessary |
| 75+ | 1395 | 216 | 15.5% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +311.5% | +287.5% | +1.32 pp |
| 2026-10 | -0.1% | -3.8% | +1.04 pp |
| 2026-11 | -25.2% | -17.3% | -1.19 pp |

## Potential duplicate services

202 groups share a member, procedure and service date (review queue, not a quality failure).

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

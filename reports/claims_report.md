# Healthcare Data - claims pipeline report

Generated 2026-12-01 03:06 UTC. All data is synthetic - no real member, patient or plan information.

**8060 claims** in store. Billed $19,719,261, paid $11,162,356, denied 1079 overall.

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
| 2026-09 | 2586 | $6,105,369 | $4,699,066 | $3,580,970 | 13.2% |
| 2026-10 | 2573 | $6,076,444 | $4,586,366 | $3,276,474 | 14.5% |
| 2026-11 | 1901 | $4,972,126 | $3,824,667 | $2,785,366 | 13.3% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.2% |
| 2025-12 | 44 | 0.5% |
| 2026-01 | 31 | 0.4% |
| 2026-02 | 32 | 0.4% |
| 2026-03 | 45 | 0.6% |
| 2026-04 | 48 | 0.6% |
| 2026-05 | 43 | 0.5% |
| 2026-06 | 46 | 0.6% |
| 2026-07 | 47 | 0.6% |
| 2026-08 | 646 | 8.0% |
| 2026-09 (largest) | 2586 | 32.1% |
| 2026-10 | 2573 | 31.9% |
| 2026-11 | 1901 | 23.6% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1416 | $2,540 | $2,062,532 | 12.6% |
| Z00.00 | General adult medical exam | 1039 | $3,060 | $1,870,894 | 13.9% |
| R51 | Headache | 1434 | $2,443 | $1,862,916 | 13.3% |
| J06.9 | Acute upper respiratory infection | 1408 | $2,311 | $1,801,303 | 14.1% |
| M54.5 | Low back pain | 1392 | $2,182 | $1,790,278 | 13.2% |
| E11.9 | Type 2 diabetes without complications | 1371 | $2,296 | $1,774,433 | 13.4% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 174 | 13.2% | $10,083 |
| R51 | 80053 | 172 | 11.6% | $7,978 |
| R51 | 93000 | 172 | 9.3% | $10,144 |
| R51 | 43239 | 162 | 16.7% | $186,020 |
| M54.5 | 80053 | 160 | 11.9% | $7,119 |
| M54.5 | 85025 | 158 | 14.6% | $4,848 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 6194 | 76.8% | $14,921,334 | $9,804,571 |
| adjusted | 787 | 9.8% | $2,118,004 | $1,357,785 |
| denied | 1079 | 13.4% | $2,679,923 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 341 | missing prior authorization | 26.7% |
| 2026-10 | 373 | missing prior authorization | 28.1% |
| 2026-11 | 253 | timely filing exceeded | 25.3% |

## Denial reasons

- missing prior authorization (258)
- not medically necessary (251)
- out-of-network provider (248)
- timely filing exceeded (248)
- duplicate claim (74)

## Plan mix

- EPO: 2054
- HMO: 2020
- HDHP: 2003
- PPO: 1983

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2054 | 13.9% | 54.2% |
| HMO | 2020 | 13.5% | 56.6% |
| HDHP | 2003 | 13.2% | 60.0% |
| PPO | 1983 | 12.9% | 55.2% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 1728 | 22.9% | 15.8% |
| EPO | 1768 | 23.9% | 15.3% |
| HMO | 1747 | 23.1% | 15.1% |
| HDHP | 1738 | 21.7% | 14.5% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $2,679,923.05 | 13.6% |
| Network discount | $3,885,739.80 | 19.7% |
| Member share | $1,991,242.08 | 10.1% |
| Plan paid | $11,162,356.02 | 56.6% |
| Total billed | $19,719,260.95 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 1983 | $150.90 | $2,541.48 | $32,704.29 |
| HDHP | 2003 | $149.48 | $2,832.21 | $32,653.53 |
| HMO | 2020 | $148.12 | $2,555.78 | $31,765.91 |
| EPO | 2054 | $144.88 | $2,531.97 | $31,201.31 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 8060 claims: chi2 = 1.058, df = 3, p = 0.7872. Plan is a synthetic label drawn independently of denial status, so a small p-value would point to a generator or data problem, not real plan behavior. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 8060 claims: chi2 = 9.803, df = 5, p = 0.081. Age band is a synthetic label and denial status is generated independently of it, so a small p-value would point to a generator or data problem. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Claims per member: dispersion

Across 1961 members with claims: mean 4.11, variance 3.956, variance-to-mean ratio 0.963. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61120-B11-000031 | 80053 | 119.76 | 77.95 | 1.54x |
| CLM-61125-B09-000034 | 80053 | 119.92 | 77.95 | 1.54x |
| CLM-00007-000110 | 80053 | 119.06 | 77.95 | 1.53x |
| CLM-61120-B08-000041 | 80053 | 119.15 | 77.95 | 1.53x |
| CLM-61120-B09-000001 | 80053 | 119.59 | 77.95 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| PPO | 1983 | 12.9% | 749,855.29 | 15.1% |
| EPO | 2054 | 13.9% | 749,255.73 | 15.9% |
| HMO | 2020 | 13.5% | 603,776.07 | 13.4% |
| HDHP | 2003 | 13.2% | 577,035.96 | 10.4% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 506 | 46.9% | 1,343,608.86 |
| clinical review | 251 | 23.3% | 613,601.79 |
| network / coverage | 248 | 23.0% | 571,249.53 |
| billing error | 74 | 6.9% | 151,462.87 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 6194 | 6194 | 84.9% | 77.5% |
| adjusted | 787 | 787 | 84.6% | 77.9% |
| denied | 1079 | 1006 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 258 | $696,344 | 26.0% | $2,699 |
| timely filing exceeded | 248 | $647,265 | 24.1% | $2,610 |
| not medically necessary | 251 | $613,602 | 22.9% | $2,445 |
| out-of-network provider | 248 | $571,250 | 21.3% | $2,303 |
| duplicate claim | 74 | $151,463 | 5.7% | $2,047 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 193 (203 later claims)
- Later claims denied as duplicate: 74
- Later claims still paid: 117 ($219,496 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 159 | 8.1% | $202,165 | 1.8% |
| 2 claims | 294 | 15.0% | $624,418 | 5.6% |
| 3 claims | 370 | 18.9% | $1,424,812 | 12.8% |
| 4+ claims | 1138 | 58.0% | $8,910,961 | 79.8% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2371 | 29.4% | $92,285 | 0.8% | 13.2% |
| $100-$999 | 3745 | 46.5% | $678,191 | 6.1% | 13.4% |
| $1,000-$9,999 | 1297 | 16.1% | $1,302,545 | 11.7% | 13.7% |
| $10,000+ | 647 | 8.0% | $9,089,335 | 81.4% | 13.6% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 8,060 | 8,060 | yes |
| claims: plan mix | 8,060 | 8,060 | yes |
| claims: plan performance | 8,060 | 8,060 | yes |
| claims: age bands | 8,060 | 8,060 | yes |
| claims: cost per member | 8,060 | 8,060 | yes |
| paid $: monthly view | 11,162,356.02 | 11,162,356.02 | yes |
| paid $: age bands | 11,162,366.83 | 11,162,356.02 | yes |
| denied claims: reasons | 1,079 | 1,079 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 2923 |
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
| HDHP | 466 | 2003 | 4.30 | $7,125 |
| PPO | 494 | 1983 | 4.01 | $5,555 |
| EPO | 501 | 2054 | 4.10 | $5,098 |
| HMO | 500 | 2020 | 4.04 | $5,087 |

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
| 27447 | 559 | $13,871,990 | $10,703,594 | 77.2% |
| 43239 | 721 | $1,494,349 | $1,153,104 | 77.2% |
| 85025 | 701 | $37,246 | $28,808 | 77.3% |
| 99285 | 719 | $763,766 | $590,757 | 77.3% |
| 99213 | 715 | $85,792 | $66,455 | 77.5% |
| 97110 | 662 | $79,659 | $61,723 | 77.5% |

## Paid-amount concentration

Share of total paid (8060 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 81 | 17.7% |
| top 5% | 403 | 66.1% |
| top 10% | 806 | 85.4% |

Gini coefficient of paid per claim: **0.873** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 258 | 70450 (13%), 85025 (12%), 97110 (12%) |
| not medically necessary | 251 | 43239 (15%), 99285 (13%), 93000 (12%) |
| out-of-network provider | 248 | 80053 (13%), 93000 (12%), 99285 (12%) |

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
| 27447 | 647 | $24,828 | $9,089,335 | 13.6% |
| 43239 | 841 | $2,062 | $973,609 | 14.3% |
| 99285 | 835 | $1,055 | $500,455 | 13.9% |
| 70450 | 793 | $649 | $298,802 | 12.5% |
| 99214 | 808 | $168 | $77,711 | 13.0% |

## Member utilization

1508 of 1961 synthetic members have 3+ claims and account for 92.6% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-0187 | 12 | $38,857 |
| MBR-0407 | 12 | $3,409 |
| MBR-1200 | 12 | $1,453 |
| MBR-0297 | 11 | $4,897 |
| MBR-0844 | 11 | $3,866 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 286 | not medically necessary | 74 |
| HDHP | 265 | missing prior authorization | 68 |
| HMO | 273 | timely filing exceeded | 67 |
| PPO | 255 | missing prior authorization | 65 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2054 | 13.9% | 12.5% to 15.5% | no |
| HMO | 2020 | 13.5% | 12.1% to 15.1% | no |
| HDHP | 2003 | 13.2% | 11.8% to 14.8% | no |
| PPO | 1983 | 12.9% | 11.5% to 14.4% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $222 | $1,278 | $1,318 | $1,615 | $1,463 | $1,610 |
| HDHP | $345 | $2,066 | $1,733 | $1,513 | $1,927 | $2,425 |
| HMO | $264 | $1,769 | $1,593 | $1,472 | $1,380 | $1,304 |
| PPO | $261 | $1,326 | $1,746 | $1,520 | $1,636 | $1,692 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.4%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1508). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 788 | 52.2% |
| 1 denial | 509 | 33.8% |
| 2+ denials | 211 | 14.0% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1385 | 161 | 11.6% | missing prior authorization |
| 18-29 | 1238 | 161 | 13.0% | not medically necessary |
| 30-44 | 1334 | 182 | 13.6% | not medically necessary |
| 45-59 | 1333 | 174 | 13.1% | out-of-network provider |
| 60-74 | 1404 | 188 | 13.4% | not medically necessary |
| 75+ | 1366 | 213 | 15.6% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-05 | -10.4% | +48.8% | +3.30 pp |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +300.3% | +280.5% | +1.27 pp |
| 2026-10 | -0.5% | -8.5% | +1.31 pp |

## Potential duplicate services

193 groups share a member, procedure and service date (review queue, not a quality failure).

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

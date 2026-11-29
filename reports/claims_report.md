# Healthcare Data - claims pipeline report

Generated 2026-11-29 11:01 UTC. All data is synthetic - no real member, patient or plan information.

**7580 claims** in store. Billed $18,545,210, paid $10,535,879, denied 1003 overall.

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
| 2026-09 | 2419 | $5,809,429 | $4,463,676 | $3,382,491 | 13.1% |
| 2026-10 | 2424 | $5,660,858 | $4,265,921 | $3,141,795 | 14.3% |
| 2026-11 | 1737 | $4,509,602 | $3,463,540 | $2,492,047 | 13.2% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.2% |
| 2025-12 | 44 | 0.6% |
| 2026-01 | 31 | 0.4% |
| 2026-02 | 32 | 0.4% |
| 2026-03 | 45 | 0.6% |
| 2026-04 | 48 | 0.6% |
| 2026-05 | 43 | 0.6% |
| 2026-06 | 46 | 0.6% |
| 2026-07 | 47 | 0.6% |
| 2026-08 | 646 | 8.5% |
| 2026-09 | 2419 | 31.9% |
| 2026-10 (largest) | 2424 | 32.0% |
| 2026-11 | 1737 | 22.9% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1335 | $2,506 | $1,938,709 | 12.6% |
| R51 | Headache | 1357 | $2,506 | $1,824,665 | 13.1% |
| Z00.00 | General adult medical exam | 981 | $3,026 | $1,766,875 | 13.9% |
| J06.9 | Acute upper respiratory infection | 1326 | $2,332 | $1,714,927 | 13.8% |
| E11.9 | Type 2 diabetes without complications | 1285 | $2,278 | $1,656,679 | 13.5% |
| M54.5 | Low back pain | 1296 | $2,170 | $1,634,023 | 12.8% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 164 | 12.2% | $7,583 |
| J06.9 | 93000 | 160 | 13.8% | $9,197 |
| R51 | 93000 | 159 | 8.2% | $9,562 |
| M54.5 | 80053 | 153 | 11.1% | $6,849 |
| R51 | 43239 | 151 | 16.6% | $173,073 |
| I10 | 99214 | 147 | 8.8% | $14,686 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 5845 | 77.1% | $14,086,408 | $9,233,720 |
| adjusted | 731 | 9.6% | $2,040,331 | $1,302,159 |
| denied | 1004 | 13.2% | $2,418,471 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 317 | missing prior authorization | 26.2% |
| 2026-10 | 346 | missing prior authorization | 28.6% |
| 2026-11 | 229 | out-of-network provider | 24.4% |

## Denial reasons

- missing prior authorization (243)
- out-of-network provider (234)
- not medically necessary (233)
- timely filing exceeded (228)
- duplicate claim (66)

## Plan mix

- EPO: 1943
- HDHP: 1890
- HMO: 1889
- PPO: 1858

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 1943 | 13.7% | 55.5% |
| HDHP | 1890 | 13.2% | 60.1% |
| HMO | 1889 | 13.5% | 56.8% |
| PPO | 1858 | 12.6% | 54.4% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 1624 | 23.4% | 16.0% |
| HMO | 1634 | 23.0% | 15.3% |
| EPO | 1677 | 23.8% | 15.2% |
| HDHP | 1641 | 21.7% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $2,418,470.84 | 13.0% |
| Network discount | $3,695,859.81 | 19.9% |
| Member share | $1,895,000.58 | 10.2% |
| Plan paid | $10,535,878.94 | 56.8% |
| Total billed | $18,545,210.17 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 1890 | $149.59 | $2,834.45 | $32,718.07 |
| PPO | 1858 | $151.17 | $2,494.34 | $32,483.90 |
| HMO | 1889 | $147.53 | $2,495.62 | $31,993.47 |
| EPO | 1943 | $145.81 | $2,570.41 | $31,170.32 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 7580 claims: chi2 = 1.134, df = 3, p = 0.7688. Plan is a synthetic label drawn independently of denial status, so a small p-value would point to a generator or data problem, not real plan behavior. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 7580 claims: chi2 = 10.674, df = 5, p = 0.0582. Age band is a synthetic label and denial status is generated independently of it, so a small p-value would point to a generator or data problem. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Claims per member: dispersion

Across 1941 members with claims: mean 3.905, variance 3.671, variance-to-mean ratio 0.94. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61120-B09-000001 | 80053 | 119.59 | 77.34 | 1.55x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 77.34 | 1.55x |
| CLM-61125-B09-000034 | 80053 | 119.92 | 77.34 | 1.55x |
| CLM-00007-000110 | 80053 | 119.06 | 77.34 | 1.54x |
| CLM-61120-B08-000041 | 80053 | 119.15 | 77.34 | 1.54x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| PPO | 1858 | 12.6% | 708,746.22 | 15.4% |
| EPO | 1943 | 13.7% | 637,139.78 | 14.1% |
| HMO | 1889 | 13.5% | 543,630.92 | 12.9% |
| HDHP | 1890 | 13.2% | 528,953.92 | 10.2% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 471 | 46.9% | 1,212,435.87 |
| network / coverage | 234 | 23.3% | 520,947.63 |
| clinical review | 233 | 23.2% | 539,316.95 |
| billing error | 66 | 6.6% | 145,770.39 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 5845 | 5845 | 84.9% | 77.5% |
| adjusted | 731 | 731 | 84.5% | 77.9% |
| denied | 1004 | 939 | 0.0% | 77.1% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 243 | $632,936 | 26.2% | $2,605 |
| timely filing exceeded | 228 | $579,500 | 24.0% | $2,542 |
| not medically necessary | 233 | $539,317 | 22.3% | $2,315 |
| out-of-network provider | 234 | $520,948 | 21.5% | $2,226 |
| duplicate claim | 66 | $145,770 | 6.0% | $2,209 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 178 (188 later claims)
- Later claims denied as duplicate: 66
- Later claims still paid: 112 ($215,936 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 175 | 9.0% | $246,256 | 2.3% |
| 2 claims | 327 | 16.9% | $664,598 | 6.3% |
| 3 claims | 397 | 20.4% | $1,691,787 | 16.1% |
| 4+ claims | 1042 | 53.7% | $7,933,238 | 75.3% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2230 | 29.4% | $87,041 | 0.8% | 13.1% |
| $100-$999 | 3514 | 46.4% | $638,157 | 6.1% | 13.2% |
| $1,000-$9,999 | 1227 | 16.2% | $1,222,716 | 11.6% | 13.9% |
| $10,000+ | 609 | 8.0% | $8,587,964 | 81.5% | 13.0% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 7,580 | 7,580 | yes |
| claims: plan mix | 7,580 | 7,580 | yes |
| claims: plan performance | 7,580 | 7,580 | yes |
| claims: age bands | 7,580 | 7,580 | yes |
| claims: cost per member | 7,580 | 7,580 | yes |
| paid $: monthly view | 10,535,878.94 | 10,535,878.94 | yes |
| paid $: age bands | 10,535,883.23 | 10,535,878.94 | yes |
| denied claims: reasons | 1,004 | 1,004 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 2443 |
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
| HDHP | 462 | 1890 | 4.09 | $6,778 |
| PPO | 489 | 1858 | 3.80 | $5,130 |
| EPO | 497 | 1943 | 3.91 | $5,029 |
| HMO | 493 | 1889 | 3.83 | $4,861 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-1168 | 5 | 4 | 80.0% |
| MBR-0203 | 7 | 4 | 57.1% |
| MBR-0961 | 9 | 4 | 44.4% |
| MBR-1067 | 9 | 4 | 44.4% |
| MBR-1709 | 9 | 4 | 44.4% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 530 | $13,148,891 | $10,127,359 | 77.0% |
| 43239 | 678 | $1,399,262 | $1,079,431 | 77.1% |
| 85025 | 660 | $35,089 | $27,118 | 77.3% |
| 97110 | 622 | $74,945 | $57,997 | 77.4% |
| 99285 | 678 | $720,757 | $558,103 | 77.4% |
| 99213 | 673 | $80,898 | $62,667 | 77.5% |

## Paid-amount concentration

Share of total paid (7580 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 76 | 17.5% |
| top 5% | 379 | 65.8% |
| top 10% | 758 | 85.4% |

Gini coefficient of paid per claim: **0.873** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 243 | 70450 (12%), 97110 (12%), 85025 (12%) |
| out-of-network provider | 234 | 80053 (13%), 93000 (13%), 99285 (12%) |
| not medically necessary | 233 | 43239 (15%), 99285 (13%), 93000 (12%) |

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
| 27447 | 609 | $24,811 | $8,587,964 | 13.0% |
| 43239 | 792 | $2,052 | $910,786 | 14.4% |
| 99285 | 786 | $1,058 | $472,273 | 13.7% |
| 70450 | 743 | $651 | $282,335 | 12.0% |
| 99214 | 764 | $168 | $73,262 | 13.1% |

## Member utilization

1439 of 1941 synthetic members have 3+ claims and account for 91.3% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-0407 | 12 | $3,409 |
| MBR-1200 | 12 | $1,453 |
| MBR-0297 | 11 | $4,897 |
| MBR-0187 | 10 | $38,802 |
| MBR-1497 | 10 | $16,804 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 266 | not medically necessary | 66 |
| HDHP | 249 | missing prior authorization | 65 |
| HMO | 255 | not medically necessary | 61 |
| PPO | 234 | missing prior authorization | 60 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 1943 | 13.7% | 12.2% to 15.3% | no |
| HDHP | 1890 | 13.2% | 11.7% to 14.8% | no |
| HMO | 1889 | 13.5% | 12.0% to 15.1% | no |
| PPO | 1858 | 12.6% | 11.2% to 14.2% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $226 | $1,320 | $1,377 | $1,644 | $1,544 | $1,685 |
| HDHP | $333 | $1,880 | $1,725 | $1,526 | $1,970 | $2,547 |
| HMO | $260 | $1,771 | $1,656 | $1,478 | $1,335 | $1,346 |
| PPO | $254 | $1,376 | $1,663 | $1,338 | $1,625 | $1,732 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.2%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1439). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 777 | 54.0% |
| 1 denial | 472 | 32.8% |
| 2+ denials | 190 | 13.2% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1308 | 148 | 11.3% | missing prior authorization |
| 18-29 | 1158 | 148 | 12.8% | timely filing exceeded |
| 30-44 | 1261 | 173 | 13.7% | not medically necessary |
| 45-59 | 1255 | 162 | 12.9% | out-of-network provider |
| 60-74 | 1317 | 174 | 13.2% | not medically necessary |
| 75+ | 1281 | 199 | 15.5% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-05 | -10.4% | +48.8% | +3.30 pp |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +274.5% | +259.4% | +1.18 pp |
| 2026-10 | +0.2% | -7.1% | +1.17 pp |

## Potential duplicate services

178 groups share a member, procedure and service date (review queue, not a quality failure).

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

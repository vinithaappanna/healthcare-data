# Healthcare Data - claims pipeline report

Generated 2026-11-28 14:59 UTC. All data is synthetic - no real member, patient or plan information.

**7340 claims** in store. Billed $18,124,428, paid $10,289,828, denied 965 overall.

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
| 2026-08 | 643 | $1,662,210 | $1,274,811 | $939,923 | 12.0% |
| 2026-09 | 2334 | $5,669,778 | $4,354,242 | $3,306,143 | 13.0% |
| 2026-10 | 2336 | $5,453,688 | $4,116,036 | $3,019,937 | 14.0% |
| 2026-11 | 1673 | $4,437,241 | $3,406,340 | $2,445,462 | 13.3% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.2% |
| 2025-12 | 44 | 0.6% |
| 2026-01 | 31 | 0.4% |
| 2026-02 | 32 | 0.4% |
| 2026-03 | 45 | 0.6% |
| 2026-04 | 48 | 0.7% |
| 2026-05 | 43 | 0.6% |
| 2026-06 | 46 | 0.6% |
| 2026-07 | 47 | 0.6% |
| 2026-08 | 643 | 8.8% |
| 2026-09 | 2334 | 31.8% |
| 2026-10 (largest) | 2336 | 31.8% |
| 2026-11 | 1673 | 22.8% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1292 | $2,512 | $1,880,441 | 12.3% |
| R51 | Headache | 1314 | $2,518 | $1,764,793 | 13.2% |
| Z00.00 | General adult medical exam | 949 | $3,054 | $1,721,286 | 13.7% |
| J06.9 | Acute upper respiratory infection | 1281 | $2,357 | $1,683,700 | 13.4% |
| E11.9 | Type 2 diabetes without complications | 1244 | $2,315 | $1,631,894 | 13.5% |
| M54.5 | Low back pain | 1260 | $2,200 | $1,607,714 | 12.9% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 160 | 12.5% | $7,409 |
| J06.9 | 93000 | 157 | 14.0% | $9,062 |
| R51 | 93000 | 154 | 8.4% | $9,218 |
| M54.5 | 80053 | 148 | 10.8% | $6,676 |
| R51 | 43239 | 146 | 17.1% | $164,917 |
| I10 | 99214 | 141 | 9.2% | $13,958 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 5666 | 77.2% | $13,716,710 | $8,993,531 |
| adjusted | 709 | 9.7% | $2,031,390 | $1,296,297 |
| denied | 965 | 13.2% | $2,376,327 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 304 | missing prior authorization | 26.0% |
| 2026-10 | 326 | missing prior authorization | 28.5% |
| 2026-11 | 223 | not medically necessary | 24.2% |

## Denial reasons

- missing prior authorization (231)
- out-of-network provider (227)
- not medically necessary (225)
- timely filing exceeded (220)
- duplicate claim (62)

## Plan mix

- EPO: 1879
- HMO: 1830
- HDHP: 1824
- PPO: 1807

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 1879 | 13.4% | 55.5% |
| HMO | 1830 | 13.6% | 57.0% |
| HDHP | 1824 | 13.3% | 59.9% |
| PPO | 1807 | 12.3% | 54.4% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 1584 | 23.5% | 15.9% |
| HMO | 1582 | 22.8% | 15.4% |
| EPO | 1628 | 23.8% | 15.2% |
| HDHP | 1581 | 21.8% | 14.7% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $2,376,327.04 | 13.1% |
| Network discount | $3,605,876.56 | 19.9% |
| Member share | $1,852,396.07 | 10.2% |
| Plan paid | $10,289,828.10 | 56.8% |
| Total billed | $18,124,427.77 | 100.0% |

Unreconciled difference: $0.00.

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 7340 claims: chi2 = 1.414, df = 3, p = 0.7024. Plan is a synthetic label drawn independently of denial status, so a small p-value would point to a generator or data problem, not real plan behavior. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Claims per member: dispersion

Across 1939 members with claims: mean 3.785, variance 3.526, variance-to-mean ratio 0.931. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61120-B11-000031 | 80053 | 119.76 | 77.96 | 1.54x |
| CLM-61125-B09-000034 | 80053 | 119.92 | 77.96 | 1.54x |
| CLM-00007-000110 | 80053 | 119.06 | 77.96 | 1.53x |
| CLM-61120-B08-000041 | 80053 | 119.15 | 77.96 | 1.53x |
| CLM-61120-B09-000001 | 80053 | 119.59 | 77.96 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| PPO | 1807 | 12.3% | 700,718.40 | 15.4% |
| EPO | 1879 | 13.4% | 628,391.96 | 14.2% |
| HDHP | 1824 | 13.3% | 525,599.61 | 10.3% |
| HMO | 1830 | 13.6% | 521,617.07 | 12.8% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 451 | 46.7% | 1,181,997.13 |
| network / coverage | 227 | 23.5% | 518,673.62 |
| clinical review | 225 | 23.3% | 534,262.48 |
| billing error | 62 | 6.4% | 141,393.81 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 5666 | 5666 | 84.9% | 77.5% |
| adjusted | 709 | 709 | 84.5% | 77.8% |
| denied | 965 | 904 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 231 | $625,097 | 26.3% | $2,706 |
| timely filing exceeded | 220 | $556,901 | 23.4% | $2,531 |
| not medically necessary | 225 | $534,262 | 22.5% | $2,374 |
| out-of-network provider | 227 | $518,674 | 21.8% | $2,285 |
| duplicate claim | 62 | $141,394 | 5.9% | $2,281 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 172 (182 later claims)
- Later claims denied as duplicate: 62
- Later claims still paid: 110 ($215,205 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 193 | 10.0% | $250,951 | 2.4% |
| 2 claims | 356 | 18.4% | $778,287 | 7.6% |
| 3 claims | 385 | 19.9% | $1,627,455 | 15.8% |
| 4+ claims | 1005 | 51.8% | $7,633,135 | 74.2% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2161 | 29.4% | $84,487 | 0.8% | 13.0% |
| $100-$999 | 3401 | 46.3% | $615,203 | 6.0% | 13.1% |
| $1,000-$9,999 | 1181 | 16.1% | $1,180,602 | 11.5% | 13.5% |
| $10,000+ | 597 | 8.1% | $8,409,536 | 81.7% | 13.1% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 7,340 | 7,340 | yes |
| claims: plan mix | 7,340 | 7,340 | yes |
| claims: plan performance | 7,340 | 7,340 | yes |
| claims: age bands | 7,340 | 7,340 | yes |
| claims: cost per member | 7,340 | 7,340 | yes |
| paid $: monthly view | 10,289,828.1 | 10,289,828.1 | yes |
| paid $: age bands | 10,289,819.78 | 10,289,828.1 | yes |
| denied claims: reasons | 965 | 965 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 2203 |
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
| HDHP | 462 | 1824 | 3.95 | $6,590 |
| PPO | 488 | 1807 | 3.70 | $5,069 |
| EPO | 496 | 1879 | 3.79 | $4,951 |
| HMO | 493 | 1830 | 3.71 | $4,698 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-1168 | 5 | 4 | 80.0% |
| MBR-0203 | 7 | 4 | 57.1% |
| MBR-0961 | 9 | 4 | 44.4% |
| MBR-1709 | 9 | 4 | 44.4% |
| MBR-1120 | 10 | 4 | 40.0% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 519 | $12,873,236 | $9,917,653 | 77.0% |
| 43239 | 654 | $1,347,789 | $1,039,810 | 77.1% |
| 85025 | 633 | $33,567 | $25,938 | 77.3% |
| 97110 | 604 | $72,629 | $56,204 | 77.4% |
| 99214 | 639 | $106,786 | $82,659 | 77.4% |
| 99213 | 658 | $79,058 | $61,264 | 77.5% |

## Paid-amount concentration

Share of total paid (7340 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 74 | 17.5% |
| top 5% | 367 | 65.5% |
| top 10% | 734 | 85.5% |

Gini coefficient of paid per claim: **0.873** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 231 | 70450 (12%), 97110 (12%), 85025 (11%) |
| out-of-network provider | 227 | 80053 (14%), 93000 (14%), 99285 (12%) |
| not medically necessary | 225 | 43239 (15%), 99285 (13%), 93000 (13%) |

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
| 27447 | 597 | $24,819 | $8,409,536 | 13.1% |
| 43239 | 762 | $2,050 | $876,969 | 14.2% |
| 99285 | 753 | $1,058 | $455,148 | 13.6% |
| 70450 | 722 | $651 | $274,532 | 11.8% |
| 99214 | 732 | $168 | $70,236 | 12.7% |

## Member utilization

1390 of 1939 synthetic members have 3+ claims and account for 90.0% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1200 | 12 | $1,453 |
| MBR-0297 | 11 | $4,897 |
| MBR-0124 | 10 | $16,536 |
| MBR-0844 | 10 | $2,703 |
| MBR-1120 | 10 | $2,050 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 251 | not medically necessary | 63 |
| HDHP | 243 | missing prior authorization | 64 |
| HMO | 248 | not medically necessary | 61 |
| PPO | 223 | missing prior authorization | 57 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 1879 | 13.4% | 11.9% to 15.0% | no |
| HMO | 1830 | 13.6% | 12.1% to 15.2% | no |
| HDHP | 1824 | 13.3% | 11.8% to 15.0% | no |
| PPO | 1807 | 12.3% | 10.9% to 13.9% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $228 | $1,291 | $1,412 | $1,668 | $1,570 | $1,747 |
| HDHP | $332 | $1,933 | $1,663 | $1,575 | $1,968 | $2,578 |
| HMO | $262 | $1,797 | $1,665 | $1,422 | $1,309 | $1,369 |
| PPO | $260 | $1,407 | $1,670 | $1,361 | $1,684 | $1,717 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.2%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1390). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 760 | 54.7% |
| 1 denial | 449 | 32.3% |
| 2+ denials | 181 | 13.0% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1262 | 139 | 11.0% | out-of-network provider |
| 18-29 | 1125 | 142 | 12.6% | timely filing exceeded |
| 30-44 | 1231 | 169 | 13.7% | not medically necessary |
| 45-59 | 1210 | 159 | 13.1% | out-of-network provider |
| 60-74 | 1270 | 166 | 13.1% | not medically necessary |
| 75+ | 1242 | 190 | 15.3% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-05 | -10.4% | +48.8% | +3.30 pp |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1268.1% | +1215.3% | +3.47 pp |
| 2026-09 | +263.0% | +251.8% | +1.04 pp |
| 2026-10 | +0.1% | -8.7% | +0.94 pp |

## Potential duplicate services

172 groups share a member, procedure and service date (review queue, not a quality failure).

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

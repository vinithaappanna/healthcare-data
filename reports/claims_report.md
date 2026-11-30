# Healthcare Data - claims pipeline report

Generated 2026-11-30 12:07 UTC. All data is synthetic - no real member, patient or plan information.

**7880 claims** in store. Billed $19,217,523, paid $10,898,683, denied 1051 overall.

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
| 2026-09 | 2517 | $5,987,166 | $4,604,225 | $3,495,848 | 13.2% |
| 2026-10 | 2517 | $5,842,138 | $4,410,694 | $3,199,892 | 14.3% |
| 2026-11 | 1846 | $4,822,897 | $3,703,860 | $2,683,398 | 13.3% |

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
| 2026-05 | 43 | 0.5% |
| 2026-06 | 46 | 0.6% |
| 2026-07 | 47 | 0.6% |
| 2026-08 | 646 | 8.2% |
| 2026-09 (largest) | 2517 | 31.9% |
| 2026-10 (largest) | 2517 | 31.9% |
| 2026-11 | 1846 | 23.4% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1389 | $2,536 | $2,015,446 | 12.7% |
| R51 | Headache | 1408 | $2,466 | $1,856,760 | 13.1% |
| Z00.00 | General adult medical exam | 1010 | $3,016 | $1,816,928 | 13.8% |
| J06.9 | Acute upper respiratory infection | 1372 | $2,338 | $1,788,502 | 13.9% |
| M54.5 | Low back pain | 1357 | $2,154 | $1,714,356 | 13.0% |
| E11.9 | Type 2 diabetes without complications | 1344 | $2,266 | $1,706,692 | 13.7% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 170 | 11.8% | $7,863 |
| R51 | 93000 | 169 | 8.9% | $10,005 |
| J06.9 | 93000 | 166 | 13.2% | $9,599 |
| R51 | 43239 | 159 | 16.4% | $183,176 |
| M54.5 | 80053 | 158 | 11.4% | $7,091 |
| M54.5 | 85025 | 153 | 14.4% | $4,736 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 6063 | 76.9% | $14,535,341 | $9,549,059 |
| adjusted | 766 | 9.7% | $2,106,601 | $1,349,624 |
| denied | 1051 | 13.3% | $2,575,581 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 333 | missing prior authorization | 26.7% |
| 2026-10 | 360 | missing prior authorization | 28.3% |
| 2026-11 | 246 | timely filing exceeded | 24.8% |

## Denial reasons

- missing prior authorization (252)
- not medically necessary (243)
- out-of-network provider (241)
- timely filing exceeded (241)
- duplicate claim (74)

## Plan mix

- EPO: 2011
- HDHP: 1967
- HMO: 1966
- PPO: 1936

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2011 | 13.9% | 54.9% |
| HDHP | 1967 | 13.2% | 60.1% |
| HMO | 1966 | 13.5% | 56.8% |
| PPO | 1936 | 12.8% | 54.5% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 1688 | 23.2% | 15.9% |
| EPO | 1732 | 23.8% | 15.2% |
| HMO | 1701 | 23.0% | 15.1% |
| HDHP | 1708 | 21.6% | 14.4% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $2,575,581.20 | 13.4% |
| Network discount | $3,798,761.07 | 19.8% |
| Member share | $1,944,497.27 | 10.1% |
| Plan paid | $10,898,683.22 | 56.7% |
| Total billed | $19,217,522.76 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 1967 | $148.79 | $2,818.53 | $32,669.63 |
| PPO | 1936 | $150.54 | $2,512.14 | $32,550.06 |
| HMO | 1966 | $147.90 | $2,537.87 | $31,851.73 |
| EPO | 2011 | $145.22 | $2,550.97 | $31,171.83 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 7880 claims: chi2 = 1.05, df = 3, p = 0.7892. Plan is a synthetic label drawn independently of denial status, so a small p-value would point to a generator or data problem, not real plan behavior. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 7880 claims: chi2 = 10.795, df = 5, p = 0.0556. Age band is a synthetic label and denial status is generated independently of it, so a small p-value would point to a generator or data problem. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Claims per member: dispersion

Across 1955 members with claims: mean 4.031, variance 3.879, variance-to-mean ratio 0.962. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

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
| PPO | 1936 | 12.8% | 747,114.44 | 15.6% |
| EPO | 2011 | 13.9% | 693,083.17 | 15.0% |
| HMO | 1966 | 13.5% | 578,339.43 | 13.1% |
| HDHP | 1967 | 13.2% | 557,044.16 | 10.3% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 493 | 46.9% | 1,339,329.76 |
| clinical review | 243 | 23.1% | 559,930.22 |
| network / coverage | 241 | 22.9% | 524,858.35 |
| billing error | 74 | 7.0% | 151,462.87 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 6063 | 6063 | 84.9% | 77.5% |
| adjusted | 766 | 766 | 84.6% | 78.0% |
| denied | 1051 | 978 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 252 | $694,333 | 27.0% | $2,755 |
| timely filing exceeded | 241 | $644,996 | 25.0% | $2,676 |
| not medically necessary | 243 | $559,930 | 21.7% | $2,304 |
| out-of-network provider | 241 | $524,858 | 20.4% | $2,178 |
| duplicate claim | 74 | $151,463 | 5.9% | $2,047 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 189 (199 later claims)
- Later claims denied as duplicate: 74
- Later claims still paid: 114 ($217,173 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 174 | 8.9% | $225,305 | 2.1% |
| 2 claims | 297 | 15.2% | $593,537 | 5.5% |
| 3 claims | 379 | 19.4% | $1,530,194 | 14.0% |
| 4+ claims | 1105 | 56.5% | $8,549,648 | 78.5% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2319 | 29.4% | $90,505 | 0.8% | 13.1% |
| $100-$999 | 3658 | 46.4% | $662,017 | 6.1% | 13.3% |
| $1,000-$9,999 | 1271 | 16.1% | $1,269,003 | 11.6% | 13.9% |
| $10,000+ | 632 | 8.0% | $8,877,159 | 81.5% | 13.3% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 7,880 | 7,880 | yes |
| claims: plan mix | 7,880 | 7,880 | yes |
| claims: plan performance | 7,880 | 7,880 | yes |
| claims: age bands | 7,880 | 7,880 | yes |
| claims: cost per member | 7,880 | 7,880 | yes |
| paid $: monthly view | 10,898,683.22 | 10,898,683.22 | yes |
| paid $: age bands | 10,898,702.65 | 10,898,683.22 | yes |
| denied claims: reasons | 1,051 | 1,051 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 2743 |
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
| HDHP | 465 | 1967 | 4.23 | $6,968 |
| PPO | 492 | 1936 | 3.93 | $5,306 |
| EPO | 500 | 2011 | 4.02 | $5,069 |
| HMO | 498 | 1966 | 3.95 | $5,047 |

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
| 27447 | 548 | $13,552,252 | $10,452,970 | 77.1% |
| 43239 | 703 | $1,452,768 | $1,120,790 | 77.1% |
| 99285 | 703 | $747,272 | $578,438 | 77.4% |
| 85025 | 685 | $36,429 | $28,210 | 77.4% |
| 97110 | 647 | $77,790 | $60,243 | 77.4% |
| 99213 | 699 | $83,835 | $64,936 | 77.5% |

## Paid-amount concentration

Share of total paid (7880 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 79 | 17.6% |
| top 5% | 394 | 66.0% |
| top 10% | 788 | 85.4% |

Gini coefficient of paid per claim: **0.873** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 252 | 70450 (13%), 85025 (12%), 97110 (12%) |
| not medically necessary | 243 | 43239 (15%), 99285 (13%), 93000 (12%) |
| out-of-network provider | 241 | 80053 (13%), 93000 (13%), 99285 (13%) |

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
| 27447 | 632 | $24,761 | $8,877,159 | 13.3% |
| 43239 | 822 | $2,056 | $946,083 | 14.5% |
| 99285 | 816 | $1,056 | $489,392 | 13.9% |
| 70450 | 775 | $649 | $292,554 | 12.4% |
| 99214 | 790 | $168 | $75,678 | 13.2% |

## Member utilization

1484 of 1955 synthetic members have 3+ claims and account for 92.5% of paid dollars.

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
| EPO | 279 | not medically necessary | 70 |
| HDHP | 259 | missing prior authorization | 66 |
| HMO | 265 | timely filing exceeded | 64 |
| PPO | 248 | missing prior authorization | 63 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2011 | 13.9% | 12.4% to 15.4% | no |
| HDHP | 1967 | 13.2% | 11.7% to 14.7% | no |
| HMO | 1966 | 13.5% | 12.0% to 15.1% | no |
| PPO | 1936 | 12.8% | 11.4% to 14.4% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $224 | $1,263 | $1,352 | $1,660 | $1,492 | $1,624 |
| HDHP | $340 | $2,006 | $1,661 | $1,526 | $1,940 | $2,469 |
| HMO | $263 | $1,808 | $1,626 | $1,498 | $1,378 | $1,336 |
| PPO | $253 | $1,332 | $1,619 | $1,413 | $1,631 | $1,727 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.3%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1484). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 786 | 53.0% |
| 1 denial | 494 | 33.3% |
| 2+ denials | 204 | 13.8% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1358 | 156 | 11.5% | missing prior authorization |
| 18-29 | 1211 | 156 | 12.9% | timely filing exceeded |
| 30-44 | 1301 | 177 | 13.6% | not medically necessary |
| 45-59 | 1308 | 169 | 12.9% | out-of-network provider |
| 60-74 | 1368 | 184 | 13.5% | not medically necessary |
| 75+ | 1334 | 209 | 15.7% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-05 | -10.4% | +48.8% | +3.30 pp |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +289.6% | +271.4% | +1.31 pp |
| 2026-10 | +0.0% | -8.5% | +1.07 pp |

## Potential duplicate services

189 groups share a member, procedure and service date (review queue, not a quality failure).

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

# Healthcare Data - claims pipeline report

Generated 2026-11-30 07:03 UTC. All data is synthetic - no real member, patient or plan information.

**7820 claims** in store. Billed $19,061,057, paid $10,845,003, denied 1042 overall.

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
| 2026-09 | 2502 | $5,980,539 | $4,598,892 | $3,491,734 | 13.2% |
| 2026-10 | 2495 | $5,759,011 | $4,343,606 | $3,191,993 | 14.3% |
| 2026-11 | 1823 | $4,756,186 | $3,654,062 | $2,641,730 | 13.3% |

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
| 2026-08 | 646 | 8.3% |
| 2026-09 (largest) | 2502 | 32.0% |
| 2026-10 | 2495 | 31.9% |
| 2026-11 | 1823 | 23.3% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1377 | $2,475 | $1,985,899 | 12.5% |
| R51 | Headache | 1400 | $2,475 | $1,852,435 | 13.1% |
| Z00.00 | General adult medical exam | 1007 | $3,024 | $1,816,711 | 13.8% |
| J06.9 | Acute upper respiratory infection | 1363 | $2,349 | $1,785,925 | 13.9% |
| E11.9 | Type 2 diabetes without complications | 1330 | $2,285 | $1,702,801 | 13.8% |
| M54.5 | Low back pain | 1343 | $2,160 | $1,701,231 | 13.0% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 170 | 11.8% | $7,863 |
| R51 | 93000 | 168 | 8.9% | $9,968 |
| J06.9 | 93000 | 166 | 13.2% | $9,599 |
| M54.5 | 80053 | 157 | 11.5% | $7,025 |
| R51 | 43239 | 157 | 16.6% | $180,810 |
| M54.5 | 85025 | 151 | 13.9% | $4,689 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 6020 | 77.0% | $14,453,675 | $9,497,412 |
| adjusted | 758 | 9.7% | $2,103,364 | $1,347,591 |
| denied | 1042 | 13.3% | $2,504,018 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 331 | missing prior authorization | 26.6% |
| 2026-10 | 356 | missing prior authorization | 28.4% |
| 2026-11 | 243 | timely filing exceeded | 24.7% |

## Denial reasons

- missing prior authorization (250)
- not medically necessary (241)
- out-of-network provider (240)
- timely filing exceeded (238)
- duplicate claim (73)

## Plan mix

- EPO: 1997
- HDHP: 1955
- HMO: 1950
- PPO: 1918

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 1997 | 13.9% | 55.3% |
| HDHP | 1955 | 13.2% | 60.0% |
| HMO | 1950 | 13.4% | 56.8% |
| PPO | 1918 | 12.8% | 55.0% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 1673 | 23.1% | 15.8% |
| EPO | 1719 | 23.8% | 15.2% |
| HMO | 1688 | 22.9% | 15.1% |
| HDHP | 1698 | 21.7% | 14.5% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $2,504,017.68 | 13.1% |
| Network discount | $3,777,659.60 | 19.8% |
| Member share | $1,934,377.01 | 10.2% |
| Plan paid | $10,845,002.91 | 56.9% |
| Total billed | $19,061,057.20 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 1955 | $149.48 | $2,821.09 | $32,675.31 |
| PPO | 1918 | $150.61 | $2,494.34 | $32,328.31 |
| HMO | 1950 | $147.90 | $2,532.00 | $31,886.32 |
| EPO | 1997 | $145.22 | $2,555.08 | $31,167.78 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 7820 claims: chi2 = 1.194, df = 3, p = 0.7545. Plan is a synthetic label drawn independently of denial status, so a small p-value would point to a generator or data problem, not real plan behavior. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 7820 claims: chi2 = 11.195, df = 5, p = 0.0476. Age band is a synthetic label and denial status is generated independently of it, so a small p-value would point to a generator or data problem. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Claims per member: dispersion

Across 1952 members with claims: mean 4.006, variance 3.833, variance-to-mean ratio 0.957. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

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
| PPO | 1918 | 12.8% | 711,387.13 | 15.1% |
| EPO | 1997 | 13.9% | 660,370.64 | 14.4% |
| HMO | 1950 | 13.4% | 577,388.34 | 13.1% |
| HDHP | 1955 | 13.2% | 554,871.57 | 10.3% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 488 | 46.8% | 1,271,705.21 |
| clinical review | 241 | 23.1% | 559,096.30 |
| network / coverage | 240 | 23.0% | 523,855.31 |
| billing error | 73 | 7.0% | 149,360.86 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 6020 | 6020 | 84.9% | 77.5% |
| adjusted | 758 | 758 | 84.5% | 78.0% |
| denied | 1042 | 970 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 250 | $661,550 | 26.4% | $2,646 |
| timely filing exceeded | 238 | $610,155 | 24.4% | $2,564 |
| not medically necessary | 241 | $559,096 | 22.3% | $2,320 |
| out-of-network provider | 240 | $523,855 | 20.9% | $2,183 |
| duplicate claim | 73 | $149,361 | 6.0% | $2,046 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 186 (196 later claims)
- Later claims denied as duplicate: 73
- Later claims still paid: 113 ($216,334 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 175 | 9.0% | $223,249 | 2.1% |
| 2 claims | 300 | 15.4% | $620,168 | 5.7% |
| 3 claims | 382 | 19.6% | $1,535,338 | 14.2% |
| 4+ claims | 1095 | 56.1% | $8,466,247 | 78.1% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2300 | 29.4% | $89,814 | 0.8% | 13.0% |
| $100-$999 | 3632 | 46.5% | $657,244 | 6.1% | 13.4% |
| $1,000-$9,999 | 1261 | 16.1% | $1,259,664 | 11.6% | 13.9% |
| $10,000+ | 627 | 8.0% | $8,838,281 | 81.5% | 13.1% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 7,820 | 7,820 | yes |
| claims: plan mix | 7,820 | 7,820 | yes |
| claims: plan performance | 7,820 | 7,820 | yes |
| claims: age bands | 7,820 | 7,820 | yes |
| claims: cost per member | 7,820 | 7,820 | yes |
| paid $: monthly view | 10,845,002.91 | 10,845,002.91 | yes |
| paid $: age bands | 10,845,013.66 | 10,845,002.91 | yes |
| denied claims: reasons | 1,042 | 1,042 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 2683 |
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
| HDHP | 465 | 1955 | 4.20 | $6,924 |
| PPO | 492 | 1918 | 3.90 | $5,275 |
| EPO | 498 | 1997 | 4.01 | $5,084 |
| HMO | 497 | 1950 | 3.92 | $5,026 |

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
| 27447 | 545 | $13,491,331 | $10,407,476 | 77.1% |
| 43239 | 697 | $1,439,934 | $1,111,106 | 77.2% |
| 85025 | 679 | $36,161 | $27,995 | 77.4% |
| 97110 | 643 | $77,393 | $59,920 | 77.4% |
| 99213 | 691 | $82,996 | $64,260 | 77.4% |
| 99285 | 699 | $742,873 | $575,246 | 77.4% |

## Paid-amount concentration

Share of total paid (7820 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 79 | 17.7% |
| top 5% | 391 | 65.9% |
| top 10% | 782 | 85.4% |

Gini coefficient of paid per claim: **0.873** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 250 | 70450 (13%), 85025 (12%), 97110 (12%) |
| not medically necessary | 241 | 43239 (15%), 99285 (13%), 93000 (12%) |
| out-of-network provider | 240 | 80053 (13%), 93000 (13%), 99285 (12%) |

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
| 27447 | 627 | $24,753 | $8,838,281 | 13.1% |
| 43239 | 815 | $2,055 | $938,346 | 14.5% |
| 99285 | 811 | $1,056 | $486,866 | 13.8% |
| 70450 | 769 | $649 | $290,247 | 12.3% |
| 99214 | 782 | $168 | $74,931 | 13.2% |

## Member utilization

1477 of 1952 synthetic members have 3+ claims and account for 92.2% of paid dollars.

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
| EPO | 278 | not medically necessary | 70 |
| HDHP | 257 | missing prior authorization | 65 |
| HMO | 262 | not medically necessary | 62 |
| PPO | 245 | missing prior authorization | 63 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 1997 | 13.9% | 12.5% to 15.5% | no |
| HDHP | 1955 | 13.2% | 11.7% to 14.7% | no |
| HMO | 1950 | 13.4% | 12.0% to 15.0% | no |
| PPO | 1918 | 12.8% | 11.3% to 14.3% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $224 | $1,274 | $1,363 | $1,669 | $1,497 | $1,636 |
| HDHP | $342 | $1,966 | $1,661 | $1,526 | $1,955 | $2,485 |
| HMO | $264 | $1,815 | $1,631 | $1,500 | $1,390 | $1,321 |
| PPO | $254 | $1,336 | $1,633 | $1,393 | $1,657 | $1,742 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.3%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1477). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 785 | 53.1% |
| 1 denial | 489 | 33.1% |
| 2+ denials | 203 | 13.7% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1348 | 153 | 11.3% | missing prior authorization |
| 18-29 | 1203 | 156 | 13.0% | timely filing exceeded |
| 30-44 | 1293 | 176 | 13.6% | not medically necessary |
| 45-59 | 1301 | 169 | 13.0% | out-of-network provider |
| 60-74 | 1354 | 181 | 13.4% | not medically necessary |
| 75+ | 1321 | 207 | 15.7% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-05 | -10.4% | +48.8% | +3.30 pp |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +287.3% | +271.0% | +1.31 pp |
| 2026-10 | -0.3% | -8.6% | +1.04 pp |

## Potential duplicate services

186 groups share a member, procedure and service date (review queue, not a quality failure).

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

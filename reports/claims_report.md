# Healthcare Data - claims pipeline report

Generated 2026-12-10 22:37 UTC. All data is synthetic - no real member, patient or plan information.

**11000 claims** in store. Billed $26,957,848, paid $15,186,120, denied 1489 overall.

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
| 2026-09 | 3323 | $7,983,757 | $6,131,734 | $4,638,515 | 13.4% |
| 2026-10 | 3598 | $8,581,223 | $6,541,718 | $4,684,248 | 14.3% |
| 2026-11 | 2920 | $7,425,993 | $5,696,720 | $4,176,476 | 13.4% |
| 2026-12 | 159 | $401,554 | $305,258 | $167,335 | 17.0% |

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
| 2026-08 | 646 | 5.9% |
| 2026-09 | 3323 | 30.2% |
| 2026-10 (largest) | 3598 | 32.7% |
| 2026-11 | 2920 | 26.6% |
| 2026-12 | 159 | 1.5% |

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
| 2026-09 | generated | 1725 | 52.6% | 12.8% |
| 2026-09 | regenerated | 1553 | 47.4% | 11.5% |
| 2026-10 | generated | 1993 | 55.9% | 14.7% |
| 2026-10 | regenerated | 1571 | 44.1% | 12.0% |
| 2026-11 | generated | 1879 | 64.8% | 14.1% |
| 2026-11 | regenerated | 1022 | 35.2% | 10.6% |
| 2026-12 | generated | 159 | 100.0% | 17.0% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1941 | $2,494 | $2,786,587 | 12.6% |
| J06.9 | Acute upper respiratory infection | 1902 | $2,435 | $2,574,235 | 14.3% |
| M54.5 | Low back pain | 1943 | $2,232 | $2,520,531 | 13.3% |
| R51 | Headache | 1925 | $2,379 | $2,490,300 | 13.9% |
| Z00.00 | General adult medical exam | 1444 | $2,977 | $2,458,842 | 13.9% |
| E11.9 | Type 2 diabetes without complications | 1845 | $2,315 | $2,355,625 | 13.3% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 231 | 13.0% | $10,623 |
| R51 | 93000 | 225 | 12.0% | $12,910 |
| R51 | 43239 | 220 | 16.4% | $254,086 |
| J06.9 | 99285 | 215 | 13.0% | $128,988 |
| M54.5 | 85025 | 214 | 13.1% | $6,556 |
| M54.5 | 43239 | 212 | 14.6% | $238,664 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 8437 | 76.7% | $20,576,816 | $13,498,215 |
| adjusted | 1073 | 9.8% | $2,629,368 | $1,687,904 |
| denied | 1490 | 13.6% | $3,751,664 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 444 | missing prior authorization | 26.6% |
| 2026-10 | 515 | missing prior authorization | 26.6% |
| 2026-11 | 392 | out-of-network provider | 24.5% |
| 2026-12 | 27 | not medically necessary | 25.9% |

## Denial reasons

- out-of-network provider (352)
- missing prior authorization (343)
- not medically necessary (340)
- timely filing exceeded (321)
- duplicate claim (134)

## Plan mix

- EPO: 2819
- HMO: 2803
- PPO: 2717
- HDHP: 2661

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2819 | 13.9% | 54.8% |
| HMO | 2803 | 13.6% | 56.3% |
| PPO | 2717 | 13.0% | 55.0% |
| HDHP | 2661 | 13.6% | 59.1% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2363 | 22.6% | 16.3% |
| HMO | 2422 | 22.6% | 15.6% |
| EPO | 2427 | 23.5% | 15.1% |
| HDHP | 2298 | 22.2% | 14.4% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $3,751,664.18 | 13.9% |
| Network discount | $5,268,760.43 | 19.5% |
| Member share | $2,751,304.15 | 10.2% |
| Plan paid | $15,186,119.65 | 56.3% |
| Total billed | $26,957,848.41 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2661 | $151.22 | $2,678.47 | $32,502.91 |
| HMO | 2803 | $149.73 | $2,629.90 | $32,383.56 |
| PPO | 2717 | $148.95 | $2,541.28 | $32,198.31 |
| EPO | 2819 | $146.05 | $2,528.81 | $31,450.63 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 11000 claims: chi2 = 0.957, df = 3, p = 0.8116. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 11000 claims: chi2 = 14.423, df = 5, p = 0.0131. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1994 members with claims: mean 5.517, variance 5.691, variance-to-mean ratio 1.032. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61125-B09-000034 | 80053 | 119.92 | 78.55 | 1.53x |
| CLM-00007-000110 | 80053 | 119.06 | 78.55 | 1.52x |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.66 | 1.52x |
| CLM-61120-B08-000041 | 80053 | 119.15 | 78.55 | 1.52x |
| CLM-61120-B09-000001 | 80053 | 119.59 | 78.55 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 2819 | 13.9% | 1,007,763.48 | 15.6% |
| PPO | 2717 | 13.0% | 997,309.42 | 15.1% |
| HMO | 2803 | 13.6% | 955,823.01 | 13.9% |
| HDHP | 2661 | 13.6% | 790,768.27 | 11.2% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 664 | 44.6% | 1,877,204.69 |
| network / coverage | 352 | 23.6% | 851,849.32 |
| clinical review | 340 | 22.8% | 802,008.92 |
| billing error | 134 | 9.0% | 220,601.25 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 8437 | 8437 | 84.9% | 77.5% |
| adjusted | 1073 | 1073 | 84.7% | 78.1% |
| denied | 1490 | 1357 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 321 | $941,815 | 25.1% | $2,934 |
| missing prior authorization | 343 | $935,390 | 24.9% | $2,727 |
| out-of-network provider | 352 | $851,849 | 22.7% | $2,420 |
| not medically necessary | 340 | $802,009 | 21.4% | $2,359 |
| duplicate claim | 134 | $220,601 | 5.9% | $1,646 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 296 (317 later claims)
- Later claims denied as duplicate: 134
- Later claims still paid: 167 ($307,962 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 48 | 2.4% | $80,540 | 0.5% |
| 2 claims | 135 | 6.8% | $361,568 | 2.4% |
| 3 claims | 236 | 11.8% | $867,711 | 5.7% |
| 4+ claims | 1575 | 79.0% | $13,876,300 | 91.4% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3206 | 29.1% | $124,570 | 0.8% | 13.4% |
| $100-$999 | 5119 | 46.5% | $933,329 | 6.2% | 13.6% |
| $1,000-$9,999 | 1795 | 16.3% | $1,813,706 | 11.9% | 13.5% |
| $10,000+ | 880 | 8.0% | $12,314,515 | 81.1% | 13.9% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 11,000 | 11,000 | yes |
| claims: plan mix | 11,000 | 11,000 | yes |
| claims: plan performance | 11,000 | 11,000 | yes |
| claims: age bands | 11,000 | 11,000 | yes |
| claims: cost per member | 11,000 | 11,000 | yes |
| paid $: monthly view | 15,186,119.65 | 15,186,119.65 | yes |
| paid $: age bands | 15,186,123.59 | 15,186,119.65 | yes |
| denied claims: reasons | 1,490 | 1,490 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 5863 |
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
| HDHP | 470 | 2661 | 5.66 | $8,850 |
| HMO | 508 | 2803 | 5.52 | $7,621 |
| PPO | 503 | 2717 | 5.40 | $7,210 |
| EPO | 513 | 2819 | 5.50 | $6,878 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0150 | 9 | 5 | 55.6% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-1168 | 6 | 4 | 66.7% |
| MBR-0093 | 8 | 4 | 50.0% |
| MBR-0296 | 8 | 4 | 50.0% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 758 | $18,829,767 | $14,545,551 | 77.2% |
| 43239 | 999 | $2,069,370 | $1,601,939 | 77.4% |
| 99214 | 950 | $159,439 | $123,446 | 77.4% |
| 70450 | 954 | $626,832 | $485,624 | 77.5% |
| 99213 | 968 | $116,040 | $89,898 | 77.5% |
| 93000 | 1019 | $101,825 | $78,902 | 77.5% |

## Paid-amount concentration

Share of total paid (11000 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 110 | 17.4% |
| top 5% | 550 | 66.0% |
| top 10% | 1100 | 85.2% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 352 | 99285 (13%), 93000 (12%), 80053 (11%) |
| missing prior authorization | 343 | 70450 (12%), 85025 (11%), 97110 (11%) |
| not medically necessary | 340 | 43239 (13%), 99285 (11%), 99213 (11%) |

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
| 27447 | 880 | $24,890 | $12,314,515 | 13.9% |
| 43239 | 1166 | $2,066 | $1,353,262 | 14.3% |
| 99285 | 1153 | $1,056 | $700,206 | 13.4% |
| 70450 | 1091 | $654 | $411,544 | 12.6% |
| 99214 | 1102 | $168 | $104,899 | 13.8% |

## Member utilization

1811 of 1994 synthetic members have 3+ claims and account for 97.1% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-0297 | 15 | $5,095 |
| MBR-0963 | 13 | $48,128 |
| MBR-1693 | 13 | $43,506 |
| MBR-0187 | 13 | $40,104 |
| MBR-0220 | 13 | $26,164 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 392 | not medically necessary | 95 |
| HDHP | 363 | missing prior authorization | 90 |
| HMO | 381 | timely filing exceeded | 89 |
| PPO | 354 | out-of-network provider | 85 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2819 | 13.9% | 12.7% to 15.2% | no |
| HMO | 2803 | 13.6% | 12.4% to 14.9% | no |
| PPO | 2717 | 13.0% | 11.8% to 14.3% | no |
| HDHP | 2661 | 13.6% | 12.4% to 15.0% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $243 | $1,450 | $1,385 | $1,572 | $1,397 | $1,566 |
| HDHP | $322 | $1,902 | $1,921 | $1,622 | $1,698 | $1,994 |
| HMO | $266 | $1,897 | $1,791 | $1,503 | $1,559 | $1,514 |
| PPO | $251 | $1,345 | $1,693 | $1,274 | $1,713 | $1,658 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.6%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1811). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 823 | 45.4% |
| 1 denial | 633 | 34.9% |
| 2+ denials | 355 | 19.6% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1940 | 240 | 12.4% | out-of-network provider |
| 18-29 | 1719 | 210 | 12.2% | out-of-network provider |
| 30-44 | 1801 | 233 | 12.9% | out-of-network provider |
| 45-59 | 1796 | 249 | 13.9% | out-of-network provider |
| 60-74 | 1878 | 262 | 14.0% | not medically necessary |
| 75+ | 1866 | 296 | 15.9% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +414.4% | +392.8% | +1.44 pp |
| 2026-10 | +8.3% | +1.0% | +0.95 pp |
| 2026-11 | -18.8% | -10.8% | -0.89 pp |

## Potential duplicate services

296 groups share a member, procedure and service date (review queue, not a quality failure).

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

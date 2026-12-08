# Healthcare Data - claims pipeline report

Generated 2026-12-08 05:29 UTC. All data is synthetic - no real member, patient or plan information.

**10220 claims** in store. Billed $24,767,134, paid $14,031,740, denied 1372 overall.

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
| 2026-09 | 3174 | $7,526,271 | $5,762,076 | $4,355,927 | 13.4% |
| 2026-10 | 3297 | $7,616,142 | $5,796,683 | $4,165,265 | 14.2% |
| 2026-11 | 2645 | $6,887,146 | $5,289,577 | $3,902,062 | 13.2% |
| 2026-12 | 104 | $172,253 | $133,749 | $88,941 | 18.3% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.2% |
| 2025-12 | 44 | 0.4% |
| 2026-01 | 31 | 0.3% |
| 2026-02 | 32 | 0.3% |
| 2026-03 | 45 | 0.4% |
| 2026-04 | 48 | 0.5% |
| 2026-05 | 43 | 0.4% |
| 2026-06 | 46 | 0.4% |
| 2026-07 | 47 | 0.5% |
| 2026-08 | 646 | 6.3% |
| 2026-09 | 3174 | 31.1% |
| 2026-10 (largest) | 3297 | 32.3% |
| 2026-11 | 2645 | 25.9% |
| 2026-12 | 104 | 1.0% |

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
| 2026-09 | generated | 1576 | 50.4% | 12.9% |
| 2026-09 | regenerated | 1553 | 49.6% | 11.5% |
| 2026-10 | generated | 1692 | 51.8% | 14.5% |
| 2026-10 | regenerated | 1571 | 48.1% | 12.0% |
| 2026-11 | generated | 1604 | 61.1% | 13.8% |
| 2026-11 | regenerated | 1022 | 38.9% | 10.6% |
| 2026-12 | generated | 104 | 100.0% | 18.3% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1797 | $2,480 | $2,568,532 | 12.1% |
| J06.9 | Acute upper respiratory infection | 1794 | $2,409 | $2,418,820 | 14.4% |
| R51 | Headache | 1795 | $2,407 | $2,332,056 | 14.0% |
| Z00.00 | General adult medical exam | 1339 | $2,980 | $2,286,562 | 13.7% |
| M54.5 | Low back pain | 1787 | $2,146 | $2,238,890 | 13.1% |
| E11.9 | Type 2 diabetes without complications | 1708 | $2,251 | $2,186,880 | 13.4% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 215 | 12.1% | $9,924 |
| R51 | 93000 | 215 | 12.1% | $12,328 |
| J06.9 | 93000 | 205 | 12.7% | $12,000 |
| M54.5 | 85025 | 204 | 13.7% | $6,185 |
| R51 | 43239 | 201 | 16.4% | $235,361 |
| J06.9 | 99285 | 200 | 12.5% | $120,521 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 7843 | 76.7% | $18,869,785 | $12,381,306 |
| adjusted | 1004 | 9.8% | $2,567,787 | $1,650,434 |
| denied | 1373 | 13.4% | $3,329,561 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 426 | missing prior authorization | 26.3% |
| 2026-10 | 467 | missing prior authorization | 26.8% |
| 2026-11 | 349 | timely filing exceeded | 24.9% |
| 2026-12 | 19 | duplicate claim | 26.3% |

## Denial reasons

- out-of-network provider (319)
- missing prior authorization (316)
- not medically necessary (316)
- timely filing exceeded (300)
- duplicate claim (122)

## Plan mix

- EPO: 2605
- HMO: 2601
- PPO: 2515
- HDHP: 2499

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2605 | 14.0% | 54.6% |
| HMO | 2601 | 13.6% | 57.1% |
| PPO | 2515 | 12.7% | 55.1% |
| HDHP | 2499 | 13.5% | 59.5% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2195 | 22.7% | 16.3% |
| HMO | 2248 | 22.5% | 15.5% |
| EPO | 2241 | 23.6% | 15.3% |
| HDHP | 2163 | 22.2% | 14.3% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $3,329,561.38 | 13.4% |
| Network discount | $4,868,855.11 | 19.7% |
| Member share | $2,536,977.39 | 10.2% |
| Plan paid | $14,031,739.99 | 56.6% |
| Total billed | $24,767,133.87 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2499 | $149.57 | $2,673.04 | $32,574.71 |
| PPO | 2515 | $149.12 | $2,541.88 | $32,332.94 |
| HMO | 2601 | $148.88 | $2,604.49 | $32,038.69 |
| EPO | 2605 | $145.00 | $2,513.40 | $31,230.10 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 10220 claims: chi2 = 1.785, df = 3, p = 0.6182. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 10220 claims: chi2 = 11.556, df = 5, p = 0.0414. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1986 members with claims: mean 5.146, variance 5.24, variance-to-mean ratio 1.018. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.34 | 1.53x |
| CLM-61120-B09-000001 | 80053 | 119.59 | 78.16 | 1.53x |
| CLM-61120-B10-000020 | 80053 | 119.28 | 78.16 | 1.53x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 78.16 | 1.53x |
| CLM-61123-B06-000045 | 80053 | 119.45 | 78.16 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 2605 | 14.0% | 926,173.93 | 15.7% |
| PPO | 2515 | 12.7% | 904,597.56 | 14.9% |
| HMO | 2601 | 13.6% | 798,539.42 | 12.9% |
| HDHP | 2499 | 13.5% | 700,250.47 | 10.6% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 616 | 44.9% | 1,680,424.63 |
| network / coverage | 319 | 23.2% | 766,154.65 |
| clinical review | 316 | 23.0% | 674,653.10 |
| billing error | 122 | 8.9% | 208,329.00 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 7843 | 7843 | 84.9% | 77.5% |
| adjusted | 1004 | 1004 | 84.7% | 77.9% |
| denied | 1373 | 1252 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 300 | $854,556 | 25.7% | $2,849 |
| missing prior authorization | 316 | $825,868 | 24.8% | $2,614 |
| out-of-network provider | 319 | $766,155 | 23.0% | $2,402 |
| not medically necessary | 316 | $674,653 | 20.3% | $2,135 |
| duplicate claim | 122 | $208,329 | 6.3% | $1,708 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 271 (290 later claims)
- Later claims denied as duplicate: 122
- Later claims still paid: 154 ($290,773 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 62 | 3.1% | $89,451 | 0.6% |
| 2 claims | 180 | 9.1% | $499,153 | 3.6% |
| 3 claims | 267 | 13.4% | $949,510 | 6.8% |
| 4+ claims | 1477 | 74.4% | $12,493,625 | 89.0% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3014 | 29.5% | $117,312 | 0.8% | 13.3% |
| $100-$999 | 4743 | 46.4% | $863,418 | 6.2% | 13.6% |
| $1,000-$9,999 | 1653 | 16.2% | $1,680,773 | 12.0% | 13.2% |
| $10,000+ | 810 | 7.9% | $11,370,237 | 81.0% | 13.5% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 10,220 | 10,220 | yes |
| claims: plan mix | 10,220 | 10,220 | yes |
| claims: plan performance | 10,220 | 10,220 | yes |
| claims: age bands | 10,220 | 10,220 | yes |
| claims: cost per member | 10,220 | 10,220 | yes |
| paid $: monthly view | 14,031,739.99 | 14,031,739.99 | yes |
| paid $: age bands | 14,031,742.15 | 14,031,739.99 | yes |
| denied claims: reasons | 1,373 | 1,373 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 5083 |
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
| HDHP | 469 | 2499 | 5.33 | $8,376 |
| HMO | 505 | 2601 | 5.15 | $7,001 |
| PPO | 502 | 2515 | 5.01 | $6,679 |
| EPO | 510 | 2605 | 5.11 | $6,305 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0150 | 8 | 5 | 62.5% |
| MBR-1168 | 6 | 4 | 66.7% |
| MBR-0093 | 7 | 4 | 57.1% |
| MBR-0296 | 8 | 4 | 50.0% |
| MBR-0203 | 9 | 4 | 44.4% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 701 | $17,384,111 | $13,424,961 | 77.2% |
| 99214 | 882 | $148,105 | $114,510 | 77.3% |
| 43239 | 926 | $1,921,622 | $1,488,008 | 77.4% |
| 99213 | 906 | $108,781 | $84,275 | 77.5% |
| 93000 | 967 | $96,398 | $74,809 | 77.6% |
| 70450 | 874 | $575,172 | $446,472 | 77.6% |

## Paid-amount concentration

Share of total paid (10220 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 103 | 17.7% |
| top 5% | 511 | 66.3% |
| top 10% | 1022 | 85.2% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 319 | 93000 (13%), 99285 (12%), 80053 (12%) |
| missing prior authorization | 316 | 85025 (12%), 70450 (12%), 99214 (11%) |
| not medically necessary | 316 | 43239 (14%), 85025 (11%), 93000 (11%) |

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
| 27447 | 810 | $24,813 | $11,370,237 | 13.5% |
| 43239 | 1078 | $2,067 | $1,256,623 | 14.1% |
| 99285 | 1059 | $1,057 | $647,187 | 12.9% |
| 70450 | 1002 | $654 | $378,343 | 12.8% |
| 99214 | 1022 | $168 | $97,299 | 13.7% |

## Member utilization

1744 of 1986 synthetic members have 3+ claims and account for 95.8% of paid dollars.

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
| EPO | 364 | not medically necessary | 89 |
| HDHP | 336 | missing prior authorization | 84 |
| HMO | 353 | not medically necessary | 85 |
| PPO | 320 | out-of-network provider | 77 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2605 | 14.0% | 12.7% to 15.4% | no |
| HMO | 2601 | 13.6% | 12.3% to 14.9% | no |
| PPO | 2515 | 12.7% | 11.5% to 14.1% | no |
| HDHP | 2499 | 13.5% | 12.2% to 14.8% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $231 | $1,378 | $1,187 | $1,628 | $1,472 | $1,609 |
| HDHP | $314 | $1,895 | $1,910 | $1,561 | $1,759 | $2,033 |
| HMO | $267 | $1,834 | $1,740 | $1,587 | $1,512 | $1,452 |
| PPO | $256 | $1,331 | $1,629 | $1,349 | $1,728 | $1,620 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.4%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1744). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 830 | 47.6% |
| 1 denial | 603 | 34.6% |
| 2+ denials | 311 | 17.8% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1787 | 218 | 12.2% | missing prior authorization |
| 18-29 | 1591 | 196 | 12.3% | not medically necessary |
| 30-44 | 1685 | 222 | 13.2% | out-of-network provider |
| 45-59 | 1682 | 224 | 13.3% | out-of-network provider |
| 60-74 | 1752 | 244 | 13.9% | not medically necessary |
| 75+ | 1723 | 269 | 15.6% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +391.3% | +362.8% | +1.50 pp |
| 2026-10 | +3.9% | -4.4% | +0.74 pp |
| 2026-11 | -19.8% | -6.3% | -0.97 pp |

## Potential duplicate services

271 groups share a member, procedure and service date (review queue, not a quality failure).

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

# Healthcare Data - claims pipeline report

Generated 2026-12-08 00:27 UTC. All data is synthetic - no real member, patient or plan information.

**10160 claims** in store. Billed $24,620,842, paid $13,970,531, denied 1361 overall.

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
| 2026-09 | 3161 | $7,467,760 | $5,721,283 | $4,350,546 | 13.4% |
| 2026-10 | 3273 | $7,602,031 | $5,785,569 | $4,157,525 | 14.1% |
| 2026-11 | 2629 | $6,835,124 | $5,246,175 | $3,865,969 | 13.2% |
| 2026-12 | 97 | $150,605 | $115,539 | $76,946 | 16.5% |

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
| 2026-08 | 646 | 6.4% |
| 2026-09 | 3161 | 31.1% |
| 2026-10 (largest) | 3273 | 32.2% |
| 2026-11 | 2629 | 25.9% |
| 2026-12 | 97 | 0.9% |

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
| 2026-09 | generated | 1563 | 50.2% | 12.8% |
| 2026-09 | regenerated | 1553 | 49.8% | 11.5% |
| 2026-10 | generated | 1668 | 51.5% | 14.4% |
| 2026-10 | regenerated | 1571 | 48.5% | 12.0% |
| 2026-11 | generated | 1588 | 60.8% | 13.9% |
| 2026-11 | regenerated | 1022 | 39.2% | 10.6% |
| 2026-12 | generated | 97 | 100.0% | 16.5% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1785 | $2,480 | $2,547,953 | 12.1% |
| J06.9 | Acute upper respiratory infection | 1783 | $2,399 | $2,402,015 | 14.4% |
| R51 | Headache | 1788 | $2,415 | $2,329,294 | 14.0% |
| Z00.00 | General adult medical exam | 1328 | $2,959 | $2,271,567 | 13.6% |
| M54.5 | Low back pain | 1779 | $2,151 | $2,234,808 | 13.1% |
| E11.9 | Type 2 diabetes without complications | 1697 | $2,264 | $2,184,895 | 13.3% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 93000 | 215 | 12.1% | $12,328 |
| R51 | 80053 | 214 | 11.7% | $9,924 |
| J06.9 | 93000 | 205 | 12.7% | $12,000 |
| M54.5 | 85025 | 203 | 13.8% | $6,161 |
| R51 | 43239 | 200 | 16.5% | $233,971 |
| J06.9 | 99285 | 198 | 12.1% | $119,755 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 7803 | 76.8% | $18,784,514 | $12,323,236 |
| adjusted | 996 | 9.8% | $2,563,200 | $1,647,295 |
| denied | 1361 | 13.4% | $3,273,128 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 423 | missing prior authorization | 26.2% |
| 2026-10 | 463 | missing prior authorization | 26.6% |
| 2026-11 | 347 | timely filing exceeded | 24.8% |
| 2026-12 | 16 | not medically necessary | 25.0% |

## Denial reasons

- out-of-network provider (317)
- missing prior authorization (313)
- not medically necessary (313)
- timely filing exceeded (298)
- duplicate claim (120)

## Plan mix

- EPO: 2588
- HMO: 2578
- PPO: 2503
- HDHP: 2491

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2588 | 13.9% | 55.1% |
| HMO | 2578 | 13.5% | 57.0% |
| PPO | 2503 | 12.7% | 55.1% |
| HDHP | 2491 | 13.4% | 59.5% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2184 | 22.7% | 16.3% |
| HMO | 2229 | 22.6% | 15.4% |
| EPO | 2229 | 23.6% | 15.3% |
| HDHP | 2157 | 22.2% | 14.4% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $3,273,128.01 | 13.3% |
| Network discount | $4,853,468.03 | 19.7% |
| Member share | $2,523,714.19 | 10.2% |
| Plan paid | $13,970,531.28 | 56.7% |
| Total billed | $24,620,841.51 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2491 | $149.48 | $2,676.48 | $32,581.14 |
| PPO | 2503 | $149.12 | $2,545.01 | $32,351.49 |
| HMO | 2578 | $149.01 | $2,603.29 | $32,072.38 |
| EPO | 2588 | $144.93 | $2,491.26 | $31,180.13 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 10160 claims: chi2 = 1.465, df = 3, p = 0.6904. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 10160 claims: chi2 = 11.467, df = 5, p = 0.0429. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1986 members with claims: mean 5.116, variance 5.208, variance-to-mean ratio 1.018. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61120-B11-000031 | 80053 | 119.76 | 77.97 | 1.54x |
| CLM-61125-B09-000034 | 80053 | 119.92 | 77.97 | 1.54x |
| CLM-61205-B03-000009 | 80053 | 119.73 | 77.97 | 1.54x |
| CLM-00007-000110 | 80053 | 119.06 | 77.97 | 1.53x |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.34 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| PPO | 2503 | 12.7% | 903,751.58 | 14.9% |
| EPO | 2588 | 13.9% | 872,995.61 | 15.0% |
| HMO | 2578 | 13.5% | 797,713.88 | 13.0% |
| HDHP | 2491 | 13.4% | 698,666.94 | 10.6% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 611 | 44.9% | 1,643,721.33 |
| network / coverage | 317 | 23.3% | 763,541.48 |
| clinical review | 313 | 23.0% | 657,712.14 |
| billing error | 120 | 8.8% | 208,153.06 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 7803 | 7803 | 84.9% | 77.5% |
| adjusted | 996 | 996 | 84.7% | 77.9% |
| denied | 1361 | 1242 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 298 | $853,886 | 26.1% | $2,865 |
| missing prior authorization | 313 | $789,835 | 24.1% | $2,523 |
| out-of-network provider | 317 | $763,541 | 23.3% | $2,409 |
| not medically necessary | 313 | $657,712 | 20.1% | $2,101 |
| duplicate claim | 120 | $208,153 | 6.4% | $1,735 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 270 (288 later claims)
- Later claims denied as duplicate: 120
- Later claims still paid: 154 ($290,773 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 66 | 3.3% | $89,679 | 0.6% |
| 2 claims | 182 | 9.2% | $498,548 | 3.6% |
| 3 claims | 267 | 13.4% | $939,901 | 6.7% |
| 4+ claims | 1471 | 74.1% | $12,442,403 | 89.1% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2999 | 29.5% | $116,810 | 0.8% | 13.3% |
| $100-$999 | 4715 | 46.4% | $858,056 | 6.1% | 13.6% |
| $1,000-$9,999 | 1641 | 16.2% | $1,667,889 | 11.9% | 13.2% |
| $10,000+ | 805 | 7.9% | $11,327,777 | 81.1% | 13.3% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 10,160 | 10,160 | yes |
| claims: plan mix | 10,160 | 10,160 | yes |
| claims: plan performance | 10,160 | 10,160 | yes |
| claims: age bands | 10,160 | 10,160 | yes |
| claims: cost per member | 10,160 | 10,160 | yes |
| paid $: monthly view | 13,970,531.28 | 13,970,531.28 | yes |
| paid $: age bands | 13,970,543.17 | 13,970,531.28 | yes |
| denied claims: reasons | 1,361 | 1,361 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 5023 |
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
| HDHP | 469 | 2491 | 5.31 | $8,366 |
| HMO | 505 | 2578 | 5.10 | $6,907 |
| PPO | 502 | 2503 | 4.99 | $6,673 |
| EPO | 510 | 2588 | 5.07 | $6,292 |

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
| 27447 | 698 | $17,321,491 | $13,372,280 | 77.2% |
| 99214 | 877 | $147,230 | $113,804 | 77.3% |
| 43239 | 919 | $1,906,075 | $1,475,990 | 77.4% |
| 99213 | 900 | $108,099 | $83,759 | 77.5% |
| 70450 | 869 | $571,627 | $443,361 | 77.6% |
| 97110 | 860 | $103,282 | $80,157 | 77.6% |

## Paid-amount concentration

Share of total paid (10160 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 102 | 17.6% |
| top 5% | 508 | 66.2% |
| top 10% | 1016 | 85.2% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 317 | 93000 (14%), 99285 (12%), 80053 (12%) |
| missing prior authorization | 313 | 85025 (12%), 70450 (12%), 99214 (12%) |
| not medically necessary | 313 | 43239 (14%), 85025 (11%), 93000 (11%) |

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
| 27447 | 805 | $24,826 | $11,327,777 | 13.3% |
| 43239 | 1069 | $2,066 | $1,246,088 | 14.0% |
| 99285 | 1053 | $1,057 | $643,746 | 12.9% |
| 70450 | 996 | $654 | $375,628 | 12.8% |
| 99214 | 1017 | $168 | $96,702 | 13.8% |

## Member utilization

1738 of 1986 synthetic members have 3+ claims and account for 95.8% of paid dollars.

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
| EPO | 359 | not medically necessary | 87 |
| HDHP | 334 | missing prior authorization | 83 |
| HMO | 349 | not medically necessary | 84 |
| PPO | 319 | out-of-network provider | 77 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2588 | 13.9% | 12.6% to 15.3% | no |
| HMO | 2578 | 13.5% | 12.3% to 14.9% | no |
| PPO | 2503 | 12.7% | 11.5% to 14.1% | no |
| HDHP | 2491 | 13.4% | 12.1% to 14.8% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $231 | $1,385 | $1,193 | $1,643 | $1,476 | $1,617 |
| HDHP | $313 | $1,900 | $1,913 | $1,561 | $1,763 | $2,045 |
| HMO | $270 | $1,843 | $1,686 | $1,598 | $1,497 | $1,452 |
| PPO | $255 | $1,331 | $1,639 | $1,352 | $1,736 | $1,632 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.4%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1738). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 830 | 47.8% |
| 1 denial | 602 | 34.6% |
| 2+ denials | 306 | 17.6% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1775 | 215 | 12.1% | missing prior authorization |
| 18-29 | 1582 | 194 | 12.3% | out-of-network provider |
| 30-44 | 1674 | 222 | 13.3% | out-of-network provider |
| 45-59 | 1673 | 221 | 13.2% | out-of-network provider |
| 60-74 | 1742 | 243 | 14.0% | not medically necessary |
| 75+ | 1714 | 266 | 15.5% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +389.3% | +362.2% | +1.46 pp |
| 2026-10 | +3.5% | -4.4% | +0.77 pp |
| 2026-11 | -19.7% | -7.0% | -0.95 pp |

## Potential duplicate services

270 groups share a member, procedure and service date (review queue, not a quality failure).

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

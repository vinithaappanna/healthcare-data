# Healthcare Data - claims pipeline report

Generated 2026-12-11 03:39 UTC. All data is synthetic - no real member, patient or plan information.

**11060 claims** in store. Billed $27,044,528, paid $15,237,514, denied 1501 overall.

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
| 2026-09 | 3336 | $7,992,132 | $6,137,847 | $4,643,635 | 13.4% |
| 2026-10 | 3612 | $8,616,705 | $6,569,706 | $4,705,192 | 14.4% |
| 2026-11 | 2942 | $7,439,922 | $5,705,833 | $4,183,552 | 13.5% |
| 2026-12 | 170 | $430,448 | $330,855 | $185,590 | 16.5% |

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
| 2026-08 | 646 | 5.8% |
| 2026-09 | 3336 | 30.2% |
| 2026-10 (largest) | 3612 | 32.7% |
| 2026-11 | 2942 | 26.6% |
| 2026-12 | 170 | 1.5% |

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
| 2026-09 | generated | 1738 | 52.8% | 12.8% |
| 2026-09 | regenerated | 1553 | 47.2% | 11.5% |
| 2026-10 | generated | 2007 | 56.1% | 14.8% |
| 2026-10 | regenerated | 1571 | 43.9% | 12.0% |
| 2026-11 | generated | 1901 | 65.0% | 14.1% |
| 2026-11 | regenerated | 1022 | 35.0% | 10.6% |
| 2026-12 | generated | 170 | 100.0% | 16.5% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1950 | $2,485 | $2,787,764 | 12.7% |
| J06.9 | Acute upper respiratory infection | 1912 | $2,438 | $2,593,667 | 14.3% |
| M54.5 | Low back pain | 1953 | $2,226 | $2,525,891 | 13.3% |
| R51 | Headache | 1941 | $2,363 | $2,493,254 | 13.9% |
| Z00.00 | General adult medical exam | 1453 | $2,982 | $2,480,850 | 14.0% |
| E11.9 | Type 2 diabetes without complications | 1851 | $2,308 | $2,356,088 | 13.4% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 233 | 12.9% | $10,715 |
| R51 | 93000 | 227 | 12.3% | $12,965 |
| R51 | 43239 | 221 | 16.3% | $255,745 |
| M54.5 | 43239 | 216 | 14.8% | $243,635 |
| J06.9 | 99285 | 215 | 13.0% | $128,988 |
| M54.5 | 85025 | 214 | 13.1% | $6,556 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 8478 | 76.6% | $20,622,711 | $13,527,761 |
| adjusted | 1081 | 9.8% | $2,662,149 | $1,709,753 |
| denied | 1501 | 13.6% | $3,759,668 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 446 | missing prior authorization | 26.5% |
| 2026-10 | 519 | missing prior authorization | 26.8% |
| 2026-11 | 396 | out-of-network provider | 24.2% |
| 2026-12 | 28 | not medically necessary | 25.0% |

## Denial reasons

- out-of-network provider (353)
- missing prior authorization (346)
- not medically necessary (345)
- timely filing exceeded (321)
- duplicate claim (136)

## Plan mix

- EPO: 2838
- HMO: 2815
- PPO: 2730
- HDHP: 2677

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2838 | 14.0% | 54.7% |
| HMO | 2815 | 13.6% | 56.3% |
| PPO | 2730 | 13.1% | 55.0% |
| HDHP | 2677 | 13.7% | 59.1% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2373 | 22.6% | 16.3% |
| HMO | 2433 | 22.6% | 15.6% |
| EPO | 2442 | 23.5% | 15.1% |
| HDHP | 2311 | 22.2% | 14.5% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $3,759,667.85 | 13.9% |
| Network discount | $5,282,969.17 | 19.5% |
| Member share | $2,764,376.53 | 10.2% |
| Plan paid | $15,237,514.39 | 56.3% |
| Total billed | $27,044,527.94 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2677 | $150.91 | $2,677.28 | $32,484.19 |
| HMO | 2815 | $149.63 | $2,629.71 | $32,383.17 |
| PPO | 2730 | $148.94 | $2,541.28 | $32,196.91 |
| EPO | 2838 | $146.12 | $2,528.81 | $31,432.68 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 11060 claims: chi2 = 0.945, df = 3, p = 0.8145. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 11060 claims: chi2 = 13.246, df = 5, p = 0.0212. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1994 members with claims: mean 5.547, variance 5.716, variance-to-mean ratio 1.031. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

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
| EPO | 2838 | 14.0% | 1,013,755.28 | 15.7% |
| PPO | 2730 | 13.1% | 997,620.03 | 15.1% |
| HMO | 2815 | 13.6% | 955,884.01 | 13.9% |
| HDHP | 2677 | 13.7% | 792,408.53 | 11.2% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 667 | 44.4% | 1,877,441.84 |
| network / coverage | 353 | 23.5% | 854,649.02 |
| clinical review | 345 | 23.0% | 804,358.82 |
| billing error | 136 | 9.1% | 223,218.17 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 8478 | 8478 | 84.9% | 77.5% |
| adjusted | 1081 | 1081 | 84.7% | 78.0% |
| denied | 1501 | 1366 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 321 | $941,815 | 25.1% | $2,934 |
| missing prior authorization | 346 | $935,627 | 24.9% | $2,704 |
| out-of-network provider | 353 | $854,649 | 22.7% | $2,421 |
| not medically necessary | 345 | $804,359 | 21.4% | $2,331 |
| duplicate claim | 136 | $223,218 | 5.9% | $1,641 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 299 (320 later claims)
- Later claims denied as duplicate: 136
- Later claims still paid: 168 ($308,010 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 46 | 2.3% | $80,171 | 0.5% |
| 2 claims | 132 | 6.6% | $360,784 | 2.4% |
| 3 claims | 235 | 11.8% | $881,755 | 5.8% |
| 4+ claims | 1581 | 79.3% | $13,914,804 | 91.3% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3220 | 29.1% | $125,003 | 0.8% | 13.5% |
| $100-$999 | 5153 | 46.6% | $938,969 | 6.2% | 13.6% |
| $1,000-$9,999 | 1805 | 16.3% | $1,823,144 | 12.0% | 13.6% |
| $10,000+ | 882 | 8.0% | $12,350,398 | 81.0% | 13.8% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 11,060 | 11,060 | yes |
| claims: plan mix | 11,060 | 11,060 | yes |
| claims: plan performance | 11,060 | 11,060 | yes |
| claims: age bands | 11,060 | 11,060 | yes |
| claims: cost per member | 11,060 | 11,060 | yes |
| paid $: monthly view | 15,237,514.39 | 15,237,514.39 | yes |
| paid $: age bands | 15,237,510.04 | 15,237,514.39 | yes |
| denied claims: reasons | 1,501 | 1,501 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 5923 |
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
| HDHP | 470 | 2677 | 5.70 | $8,892 |
| HMO | 508 | 2815 | 5.54 | $7,631 |
| PPO | 503 | 2730 | 5.43 | $7,250 |
| EPO | 513 | 2838 | 5.53 | $6,891 |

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
| 27447 | 760 | $18,884,555 | $14,591,546 | 77.3% |
| 43239 | 1005 | $2,083,109 | $1,612,489 | 77.4% |
| 99214 | 955 | $160,231 | $124,037 | 77.4% |
| 70450 | 959 | $629,208 | $487,379 | 77.5% |
| 99213 | 971 | $116,400 | $90,162 | 77.5% |
| 93000 | 1028 | $102,751 | $79,614 | 77.5% |

## Paid-amount concentration

Share of total paid (11060 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 111 | 17.5% |
| top 5% | 553 | 66.1% |
| top 10% | 1106 | 85.2% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 353 | 99285 (13%), 93000 (12%), 80053 (11%) |
| missing prior authorization | 346 | 70450 (12%), 85025 (12%), 97110 (11%) |
| not medically necessary | 345 | 43239 (13%), 99285 (12%), 99213 (11%) |

## Data quality gates

15 of 15 checks passed on this run.

| Check | Issues | Result |
| --- | ---: | --- |
| amount consistency | 0 | pass |
| denial reasons | 0 | pass |
| status and payment consistency | 0 | pass |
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
| 27447 | 882 | $24,895 | $12,350,398 | 13.8% |
| 43239 | 1174 | $2,068 | $1,362,034 | 14.4% |
| 99285 | 1160 | $1,056 | $703,391 | 13.5% |
| 70450 | 1096 | $653 | $412,975 | 12.5% |
| 99214 | 1108 | $168 | $105,376 | 13.8% |

## Member utilization

1816 of 1994 synthetic members have 3+ claims and account for 97.1% of paid dollars.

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
| EPO | 396 | not medically necessary | 96 |
| HDHP | 366 | missing prior authorization | 91 |
| HMO | 382 | timely filing exceeded | 89 |
| PPO | 357 | not medically necessary | 85 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2838 | 14.0% | 12.7% to 15.3% | no |
| HMO | 2815 | 13.6% | 12.3% to 14.9% | no |
| PPO | 2730 | 13.1% | 11.9% to 14.4% | no |
| HDHP | 2677 | 13.7% | 12.4% to 15.0% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $245 | $1,440 | $1,367 | $1,570 | $1,387 | $1,563 |
| HDHP | $320 | $1,890 | $1,948 | $1,619 | $1,688 | $1,982 |
| HMO | $266 | $1,883 | $1,787 | $1,497 | $1,551 | $1,513 |
| PPO | $249 | $1,334 | $1,691 | $1,274 | $1,748 | $1,655 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.6%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative. 
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1188 | 13.5% | 11.6% to 15.5% | no |
| 43239 | 1174 | 14.4% | 12.5% to 16.5% | no |
| 99285 | 1160 | 13.5% | 11.6% to 15.5% | no |
| 80053 | 1127 | 13.5% | 11.6% to 15.6% | no |
| 99213 | 1123 | 13.5% | 11.7% to 15.7% | no |
| 85025 | 1116 | 13.5% | 11.7% to 15.7% | no |
| 99214 | 1108 | 13.8% | 11.9% to 16.0% | no |
| 70450 | 1096 | 12.5% | 10.7% to 14.6% | no |
| 97110 | 1086 | 13.7% | 11.8% to 15.9% | no |
| 27447 | 882 | 13.8% | 11.7% to 16.3% | no |

## Denial-reason mix by procedure

Among 1501 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 32.045, df = 36, p = 0.6572, Cramer's V = 0.0731. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1005 | 22.6% | 15.5% | $1,604 |
| 27447 | 760 | 22.7% | 15.4% | $19,199 |
| 93000 | 1028 | 22.5% | 15.3% | $77 |
| 99213 | 971 | 22.5% | 15.3% | $93 |
| 70450 | 959 | 22.5% | 15.3% | $508 |
| 97110 | 937 | 22.3% | 15.2% | $94 |
| 99285 | 1004 | 22.3% | 15.1% | $826 |
| 99214 | 955 | 22.6% | 15.0% | $130 |
| 85025 | 965 | 22.3% | 14.9% | $41 |
| 80053 | 975 | 21.9% | 14.9% | $62 |

## Member denial experience

Members with 3+ claims (1816). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 820 | 45.1% |
| 1 denial | 636 | 35.0% |
| 2+ denials | 360 | 19.8% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1950 | 242 | 12.4% | out-of-network provider |
| 18-29 | 1734 | 214 | 12.3% | out-of-network provider |
| 30-44 | 1812 | 236 | 13.0% | out-of-network provider |
| 45-59 | 1800 | 249 | 13.8% | out-of-network provider |
| 60-74 | 1891 | 264 | 14.0% | not medically necessary |
| 75+ | 1873 | 296 | 15.8% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +416.4% | +393.4% | +1.45 pp |
| 2026-10 | +8.3% | +1.3% | +1.00 pp |
| 2026-11 | -18.6% | -11.1% | -0.91 pp |

## Potential duplicate services

299 groups share a member, procedure and service date (review queue, not a quality failure).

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
